"""Add eligible collection issues to the central project without editing existing items."""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

OWNER = "HarrowKrodarius"
PROJECT_ID = "PVT_kwHOAUXyT84BwD4g"
REPOS = (
    ".github", "GrimWorld-Framework", "Core-Imperialis", "Angels-of-Death",
    "Aspectus-Imperialis", "Hammer-of-the-Imperium", "Regiments-of-Renown",
    "Dead-Men", "Scattered-Sons", "Talons-of-the-Emperor", "Masters-of-Mankind",
    "Undying-Legions", "Sabbat-s-Blight", "RimWorld-RuntimeTestRunner",
)


class Api:
    def __init__(self, token):
        if not token:
            raise RuntimeError("GRIMWORLD_PROJECT_TOKEN is not configured")
        self.token = token

    def request(self, path, payload=None):
        request = urllib.request.Request(
            "https://api.github.com" + path,
            data=None if payload is None else json.dumps(payload).encode(),
            headers={"Authorization": "Bearer " + self.token,
                     "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json",
                     "X-GitHub-Api-Version": "2022-11-28",
                     "User-Agent": "GrimWorld-project-intake"},
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            raise RuntimeError(f"GitHub HTTP {error.code} ({path.split('?')[0]})") from None

    def graphql(self, query, variables):
        result = self.request("/graphql", {"query": query, "variables": variables})
        if result.get("errors"):
            raise RuntimeError("GitHub GraphQL request failed; inspect API permissions and schema")
        return result["data"]

    def inventory(self):
        cursor = None
        seen = set()
        identities = set()
        while True:
            project = self.graphql('''query($id:ID!,$cursor:String) {
              node(id:$id) { ... on ProjectV2 {
                id number closed owner { ... on User { login } }
                items(first:20,after:$cursor) {
                  totalCount pageInfo { hasNextPage endCursor }
                  nodes { id content { ... on Issue { id } } }
                }
              } }
            }''', {"id": PROJECT_ID, "cursor": cursor})["node"]
            if not project or project["id"] != PROJECT_ID or project["number"] != 2 or project["closed"] or project["owner"].get("login") != OWNER:
                raise RuntimeError("Unexpected project identity or state")
            items = project["items"]
            for item in items["nodes"]:
                if item["id"] in identities:
                    raise RuntimeError("Project inventory changed during pagination")
                identities.add(item["id"])
                content = item.get("content") or {}
                if content.get("id"):
                    seen.add(content["id"])
            if not items["pageInfo"]["hasNextPage"]:
                if len(identities) != items["totalCount"]:
                    raise RuntimeError("Incomplete project inventory; retry later")
                return seen
            new_cursor = items["pageInfo"]["endCursor"]
            if not new_cursor or new_cursor == cursor:
                raise RuntimeError("Invalid project pagination cursor")
            cursor = new_cursor

    def candidates(self, repo):
        page = 1
        while True:
            query = urllib.parse.urlencode({"state": "open", "labels": "needs-triage", "per_page": 100, "page": page})
            items = self.request(f"/repos/{OWNER}/{repo}/issues?{query}")
            if not isinstance(items, list):
                raise RuntimeError("Unexpected issue inventory response")
            for item in items:
                if eligible(item):
                    yield item["node_id"], item["number"]
            if len(items) < 100:
                return
            page += 1

    def still_eligible(self, repo, number, identity):
        item = self.request(f"/repos/{OWNER}/{repo}/issues/{number}")
        return item.get("node_id") == identity and eligible(item)

    def add(self, identity):
        result = self.graphql('''mutation($project:ID!,$content:ID!) {
          addProjectV2ItemById(input:{projectId:$project,contentId:$content}) {
            item { id }
          }
        }''', {"project": PROJECT_ID, "content": identity})
        if not result["addProjectV2ItemById"]["item"]["id"]:
            raise RuntimeError("Missing project item identity after add")


def eligible(item):
    return ("pull_request" not in item and item.get("state") == "open"
            and any(label.get("name") == "needs-triage" for label in item.get("labels", [])))


def synchronize(api, dry_run=False):
    existing = api.inventory()
    pending = {}
    skipped = 0
    # Complete discovery before any writes; fail closed on inaccessible repositories.
    for repo in REPOS:
        for identity, number in api.candidates(repo):
            if identity in existing or identity in pending:
                skipped += 1
            else:
                pending[identity] = (repo, number)
    added = 0
    preview = 0
    for identity, (repo, number) in pending.items():
        if not api.still_eligible(repo, number, identity):
            skipped += 1
            continue
        if dry_run:
            print(f"[PREVIEW] {OWNER}/{repo}#{number}")
            preview += 1
            continue
        # Recheck membership for native workflow races, and never write field values.
        if identity in api.inventory():
            skipped += 1
            continue
        api.add(identity)
        added += 1
        print(f"[ADDED] {OWNER}/{repo}#{number}")
    if not dry_run and pending:
        final = api.inventory()
        if not existing.issubset(final):
            raise RuntimeError("Existing issue membership changed concurrently; review project")
    return {"repositories": len(REPOS), "added": added, "preview": preview, "skipped": skipped}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        result = synchronize(Api(os.environ.get("GRIMWORLD_PROJECT_TOKEN")), args.dry_run)
        print(json.dumps(result, sort_keys=True))
    except (RuntimeError, OSError, ValueError, KeyError) as error:
        print(f"Intake failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
