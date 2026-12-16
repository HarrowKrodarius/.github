import unittest
from project_intake import eligible, synchronize, REPOS


class FakeApi:
    def __init__(self):
        self.members = {"old"}
        self.added = []
        self.scanned = []
        self.candidate_map = {REPOS[0]: [("old", 1), ("new", 2), ("new", 2), ("closed", 3)]}

    def inventory(self):
        return set(self.members)

    def candidates(self, repo):
        self.scanned.append(repo)
        return self.candidate_map.get(repo, [])

    def still_eligible(self, repo, number, identity):
        return identity != "closed"

    def add(self, identity):
        self.added.append(identity)
        self.members.add(identity)


class IntakeTests(unittest.TestCase):
    def test_eligibility(self):
        issue = {"state": "open", "labels": [{"name": "needs-triage"}]}
        self.assertTrue(eligible(issue))
        self.assertFalse(eligible(dict(issue, state="closed")))
        self.assertFalse(eligible(dict(issue, labels=[])))
        self.assertFalse(eligible(dict(issue, pull_request={})))

    def test_dry_run(self):
        api = FakeApi()
        result = synchronize(api, True)
        self.assertEqual(api.added, [])
        self.assertEqual(result["preview"], 1)
        self.assertEqual(api.scanned, list(REPOS))

    def test_add_and_repeat(self):
        api = FakeApi()
        self.assertEqual(synchronize(api)["added"], 1)
        self.assertEqual(synchronize(api)["added"], 0)
        self.assertEqual(api.added, ["new"])

    def test_discovery_failure_no_writes(self):
        api = FakeApi()
        original = api.candidates
        def fail(repo):
            if repo == REPOS[-1]:
                raise RuntimeError("unavailable")
            return original(repo)
        api.candidates = fail
        with self.assertRaises(RuntimeError):
            synchronize(api)
        self.assertEqual(api.added, [])

    def test_native_race(self):
        api = FakeApi()
        original = api.still_eligible
        def race(repo, number, identity):
            if identity == "new":
                api.members.add(identity)
            return original(repo, number, identity)
        api.still_eligible = race
        self.assertEqual(synchronize(api)["added"], 0)
        self.assertEqual(api.added, [])


if __name__ == "__main__":
    unittest.main()
