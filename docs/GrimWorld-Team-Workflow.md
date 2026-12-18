# GrimWorld Unofficial — Team workflow and contribution guidelines

**Revision:** 2026-12-18, final. Permanent workflow, approved by the maintainer (Harrow). Companion to `GrimWorld-Workflow-Git-and-Integrity-2026-12-18.md` (branch architecture, guarded integration, UTF-8/LF policy), `GrimWorld-Workflow-Development-and-Project-2026-12-18.md` (board stages, task IDs) and `GrimWorld-Workflow-Migration-and-Acceptance-2026-12-18.md` (migration and release gates). Section 16 lists where this document amends them.

**When this takes effect:** while Harrow works solo, the current guarded local integration into `staging` continues unchanged. Once the team grows beyond one person, **pull requests become the standard (and only) way into `staging`**, for every contributor, the maintainer included (§6). The GitHub settings in §13 are applied at that moment, not before.

## At a glance

- Every piece of work has a board task `GW-<id>` and its own branch `<type>/GW-<id>-<short-name>`, made from `main` when `staging` and `main` match, otherwise from `staging` (§2.2, §3).
- Before your branch goes into `staging`, **rebase it onto the current `staging`** and push with `--force-with-lease`. Conflicts are solved on your branch, never in `staging` (§5).
- Changes reach `staging` only through a reviewed pull request with test evidence, merged by fast-forward (§6, §11).
- **Only Harrow merges into `main`**, tags versions and uploads to the Steam Workshop (§7, §9).
- Urgent fixes for the published version: `hotfix/GW-<id>-...` from `main`, merged by Harrow, then `main` is merged back into `staging` the same day (§8).
- Changes in Framework, Core or Hammer that can break other modules are marked `[BREAKING]` and merged in dependency order (§10).
- `main` and `staging` are never rewritten or force pushed. Merged task branches are kept for **two weeks** after merging, then cleaned up (§12.1); nothing else is deleted without Harrow's approval.

Decisions behind these rules are recorded at the end of this document (D1-D7).

---

## 1. Roles

| Role | Who | Can |
| --- | --- | --- |
| Maintainer | Harrow (HarrowKrodarius) | Everything below, plus merge to `main`, publish releases, change branch protection, change the workflow documents, grant roles. |
| Integrator **[D1]** | For now the maintainer only. Later, team members the maintainer trusts can be given this role (Harrow, 2026-12-18) | Review and merge pull requests into `staging`. Never `main`. |
| Contributor | Anyone with write access, or a fork | Create task branches, push to their own branches, open pull requests, review others' work (review counts as described in §6.4). |

The maintainer stays responsible for every published release, exactly as in the AI-assistance notice.

## 2. Branch model (unchanged in principle)

```
Normal work:
feature/GW-123-short-name ─┐
fix/GW-124-short-name ─────┼──► staging ──► main   (release, §9)
docs/GW-125-short-name ────┘

Urgent hotfix (§8):
main ──► hotfix/GW-126-short-name ──► main ──► merged back into staging (same day)
```

- **`main`**: stable public baseline. Never pushed to directly by anyone. Changes arrive only by maintainer-approved promotion from `staging`, a docs-only pull request (existing rule), or an urgent hotfix (§8).
- **`staging`**: accepted development work. Changed only through reviewed pull requests, plus the maintainer's merge of `main` back into `staging` after a hotfix or docs change (§8.4). No direct pushes, no force pushes, no history rewrite.
- **Task branches**: where all work happens. One branch per task per repository.
- **Hotfix branches** (`hotfix/GW-<id>-...`): the only branches made from `main` for going back into `main`. Only for urgent fixes to the published version, merged by the maintainer only, and `main` is merged back into `staging` the same day so the fix is not lost (§8).

### 2.1 Branch naming

`<type>/GW-<id>-<short-kebab-description>`

- `<type>`: `feature`, `fix`, `migration`, `docs`, `chore` (tooling, `.gitignore`, attributes), and `hotfix` (only for urgent fixes branched from `main`, see §8).
- `GW-<id>`: the registered task ID from the board. **No branch without a task.** If the work is not registered yet, register it first (maintainer allocates IDs, existing rule against arbitrary IDs).
- Examples: `migration/GW-006-regiments-1.7`, `fix/GW-053-chimera-ce-ammo`, `docs/GW-052-layout-readme`.
- A task that spans several repositories uses the **same branch name in every repository**, so reviewers can find all parts.

Existing branches such as `feature/rimworld-1.7-migration` are grandfathered; the rule applies to new branches.

### 2.2 Where to branch from

Check first whether `staging` and `main` point to the same commit:

```bash
git fetch origin
git rev-parse origin/main origin/staging   # two identical IDs = they match
```

- **`staging` and `main` match:** branch from `origin/main` (Harrow, 2026-12-18).
- **`staging` is ahead of `main`:** branch from `origin/staging`.
- **The module has no `staging` yet:** branch from `origin/main` (Git workflow §1).
- Urgent hotfixes always branch from `main` (§8).

Whatever you branched from, before merging you still rebase onto the current `origin/staging` (§5); when the two matched, that is the same commit.

Never branch from another person's unfinished branch unless you agree on it with them (see stacked branches, §5.5).

## 3. Claiming work and avoiding collisions

1. **Claim on the board first.** Assign yourself to the issue and set Status/Current Step as the Development workflow already describes. An assigned issue is "taken": ask its assignee before working on it.
2. **Check who else is in the same module.** Before starting, look at the board for other open tasks on the same module and at the repository's open branches/pull requests. If someone else is active there, tell them which areas you will touch.
3. **Announce hot-spot files.** Some files are touched by almost every change and cause most merge conflicts. Say in the pull request or task comment when you change one:
   - `About/About.xml`, `LoadFolders.xml`
   - `.gitattributes`, `.gitignore`
   - Patches folders, shared `Common/` assets
   - README, ROADMAP, NOTICE
   - C# project files and anything under `Assemblies/`
4. **Def names are shared namespace.** Before adding or renaming a Def, search all GrimWorld modules for that defName (duplicates across modules already exist and are a known problem). New defNames use the module's prefix.
5. **Cross-module work** (for example Core changes that a content module needs): open the dependency pull request first; the dependent branch waits for it or is stacked on it (§5.5).

## 4. Commits

- **Message format:** `GW-<id>: <imperative summary, max ~72 chars>`, blank line, then what and why. Example: `GW-006: Rename duplicate heavy stubber bullet to GW_ROR_Bullet_HeavyStubber`.
- **Scope:** one logical change per commit. Keep source/configuration and generated distribution (e.g. built DLLs) in separate commits (existing rule). Docs specific to a feature are a separate commit on the same branch.
- **Stage explicitly.** Never `git add .` or `git add -A` for scoped changes (existing rule). Review `git diff --cached` before committing.
- **Line endings:** follow the UTF-8/LF policy. Do not run `git add --renormalize .` and do not change global `core.autocrlf`. Contributors on Windows must check `git config --show-origin core.autocrlf` once when they join.
- **Never commit:** IDE folders (`.vs/`, `.idea/`), `obj/`, local settings, game saves, logs, secrets, or third-party/game binaries without permission.
- **Attribution:** keep original credits and legal notices intact. AI-assisted changes follow the existing AI notice; the person committing is responsible for the change.
- **Licence of contributions [D5]:** "inbound = outbound": a contribution is published under the same licence as the module it goes into (CC 4.0, as established for the original GrimWorld team). This is also the default in GitHub's Terms of Service for contributions to a public repository; no separate contributor agreement is used. Third-party assets (textures, sounds, code from other mods) need the original author's permission and a credit in NOTICE before they are committed.

## 5. Keeping a branch up to date: the rebasing protocol

This is the core of working in parallel on the same module. Two people working on separate features for the same module will each see `staging` move while their branch is still open.

### 5.1 The rule in one sentence

**Before a task branch goes into `staging`, its author first rebases it onto the current `origin/staging`, so every conflict is resolved on the task branch and never in `staging`.** `staging` then only ever moves forward by fast-forward. **[D3]**

### 5.2 When to rebase

- Fetch at the start of every working session: `git fetch origin`.
- Check how far behind you are: `git log --oneline HEAD..origin/staging`.
- **Required:** rebase onto `origin/staging` right before requesting review, and again right before merging if `staging` moved in the meantime.
- **Recommended:** also rebase whenever `staging` gains a commit that touches files you are changing. Small, frequent rebases give small conflicts; do not let a branch drift for weeks.

### 5.3 Procedure

```bash
git fetch origin
git switch feature/GW-123-short-name
git status --porcelain            # must be empty
old_tip=$(git rev-parse HEAD)     # recovery point, keep it until the branch is merged
git branch "backup/GW-123-$(date +%Y%m%d)" "$old_tip"   # optional local safety ref
git rebase origin/staging
# resolve conflicts per 5.5, then re-run the validation affected by the conflicts
git push --force-with-lease=feature/GW-123-short-name:"$old_tip" origin feature/GW-123-short-name
```

- Always `--force-with-lease` with the expected old tip, **never plain `--force`**. It refuses the push if someone else pushed to the branch meanwhile.
- If the rebase goes wrong, `git rebase --abort` returns to the state before it. After a finished rebase, the backup ref or `old_tip` is the recovery point.
- If you are not comfortable rebasing yet, ask the maintainer or an integrator to pair with you; do not fall back to `git merge origin/staging` into your branch (it breaks the fast-forward rule in §6).

### 5.4 Rebasing while others are involved

Rebasing rewrites the branch, so anyone else holding it must know.

- **Branch in review:** rebasing is allowed. Say so in the pull request ("rebased onto staging, conflicts in X resolved"). The reviewer compares the new branch with the old one (`git range-diff <old_base>..<old_tip> origin/staging..HEAD`) instead of re-reading everything. Approvals given before the rebase are dismissed automatically if branch protection is set as in §13.
- **Branch with more than one author:** agree who does the rebase. Everyone else pushes their commits first and stops pushing until it is done, then updates with `git fetch origin && git reset --keep origin/<branch>` (only after confirming they have no unpushed commits) or `git pull --rebase`.
- **Stacked branches (B builds on A):** only by agreement between the two authors. When A has been rebased or merged, B's author moves B with:
  ```bash
  git rebase --onto origin/staging <A's old tip that B was built on> feature/GW-B-...
  ```

### 5.5 Resolving conflicts

- **The author of the branch being rebased resolves.** Whatever is already in `staging` is the base; your changes are re-applied on top.
- **Never discard the other person's change silently.** If a conflict involves their work and the right result is not obvious, ask them before resolving. Note non-trivial resolutions in the pull request description.
- **XML Defs:** after resolving, check that both sides' Defs still exist, no defName appears twice, and parent/abstract references still resolve.
- **Binary files** (textures, DLLs): there is no merge. Agree with the other author which version wins, or rebuild the DLL from the rebased source in a separate commit.
- **About.xml / LoadFolders.xml:** keep both sides' entries; check load order and `IfModActive` conditions afterwards.
- After any conflict resolution, re-run at least the validation that covers the conflicted files (proportionate validation, Development workflow §4). Validation results from before the rebase do not count for conflicted areas.
- Keep the separation of source and generated-distribution commits intact while rebasing; if a rebuilt DLL is needed, it is a new commit at the end.

### 5.6 What is never allowed

- Rebasing, resetting or force pushing `staging` or `main`.
- Force pushing someone else's branch without their agreement.
- `git push --force` without `--with-lease`.
- Merging a branch into `staging` that is not rebased on the current `origin/staging`.
- `git clean` to tidy up unexpected files (existing rule).

## 6. Pull requests into `staging`

Once the team has more than one member, every change reaches `staging` through a pull request, the maintainer's own work included, so others can see and review what is changing. No direct pushes to `staging` from then on. While the maintainer works solo, the existing local guarded integration may still be used.

1. **Open early as a draft** if you want feedback; mark ready when validation is done.
2. **Title:** `GW-<id>: <summary>`. **Description:** link the board issue, what changed, which modules/consumers are affected, what was validated (and what was not: syntax only, runtime startup, gameplay checklist), hot-spot files touched, and any conflict resolutions.
3. **Rebased before merge:** the branch must be rebased onto the current `origin/staging` (§5) and its validation must have been run on top of it.
4. **Review** **[D2]**: while the maintainer is the only integrator, the maintainer reviews every pull request. Once there are more integrators: at least one approval from someone other than the author, and the maintainer must still approve changes to hot-spot files, licensing/credits, `Assemblies/`, and breaking changes (§10). Evidence requirements: §11.
5. **Merge method** **[D4]**: **fast-forward only**. Because the branch is already rebased onto `staging`, `staging` simply moves to the branch tip: linear history, every individual commit kept, and it matches the existing fast-forward-only rule. Squash is not used, because it would lose the separation between source and generated-distribution commits. (On GitHub this is the "Rebase and merge" button, or a local `git merge --ff-only` plus push by an integrator.)
6. **Who presses merge:** an Integrator (§1). Authors do not merge their own pull requests unless they are the maintainer.
7. **Multi-repository tasks:** merge the dependency repository first (Framework → Core → content module), and verify the dependent module still starts against the merged dependency.
8. **After merge:** the author updates the board per the Development workflow. The task branch stays for two weeks and is then cleaned up (§12.1).

## 7. Promotion from `staging` to `main`

- **Only the maintainer (Harrow) may merge into `main`, permanently [D1].** This responsibility is not delegated, even to integrators.
- Only at the release gates in the Migration and Acceptance workflow §5; a merge to `staging` never implies release.
- Docs-only updates to `main` go through a `docs/GW-<id>-...` pull request reviewed by the maintainer, and `main` is then merged back into `staging` (existing ancestry rule).

## 8. Urgent hotfixes

A hotfix repairs something that is broken **for players on the published version** (`main`, and the Workshop release built from it) and cannot wait for the next normal `staging` → `main` promotion.

### 8.1 What counts as urgent

Use the hotfix path only for:
- The mod fails to load, or causes red errors that break the game, on the published version.
- Save corruption, or saves that can no longer be loaded.
- A crash or breakage caused by a RimWorld or dependency update (Harmony, VEF, Vehicle Framework, Combat Extended and so on) affecting the published version.
- A legal, licensing or credits problem that must be corrected in the published files.

Not hotfixes: balance changes, new content, cosmetic fixes, refactoring, and bugs that exist only on `staging`. Those follow the normal path (§5, §6). When in doubt, the maintainer decides; a problem only becomes a hotfix when the maintainer says so.

### 8.2 Roles

- Anyone may report a suspected urgent problem and prepare the fix.
- **Only the maintainer (Harrow) declares a hotfix, merges it into `main`, and publishes it** (D1: `main` is never delegated).
- Review **[D7]**: a second person reviews the hotfix if one is available within a reasonable time; if not, the maintainer may merge alone and a review is done afterwards.

### 8.3 Procedure

1. **Register the task.** Create or reuse the board issue (`GW-<id>`), label/status it as a hotfix. If the problem is severe, the branch may be started right away and the issue registered immediately after, but before the merge.
2. **Branch from `main`, not from `staging`:**
   ```bash
   git fetch origin
   git switch -c hotfix/GW-<id>-<short-name> origin/main
   ```
3. **Smallest possible fix.** Only what is needed to remove the breakage. No cleanups, no layout changes, no unrelated files. Every other workflow rule (explicit staging, UTF-8/LF policy, separate source and distribution commits, preserved credits) still applies.
4. **Validate against the published state:** reproduce the problem on unfixed `main`, confirm the fix removes it, run a startup check (runtime test runner or live mod list) for the affected module and its direct consumers. Record what was and was not tested.
5. **Pull request into `main`** (title `HOTFIX GW-<id>: <summary>`), describing the problem, the fix, how it was validated, and whether `staging` is affected.
6. **Before merging, rebase onto `origin/main`** if `main` moved, then the maintainer merges by **fast-forward** into `main`.
7. **Version and release:** bump the patch number of `<modVersion>` (for example `1.0.0` → `1.0.1`) as part of the hotfix, subject to the versioning rules of GW-022. Publish the update and note it in the changelog/release notes.
8. **Bring the fix back into `staging` the same day** (§8.4), so it is not lost at the next promotion.
9. **Close the task** with an evidence comment as usual.

### 8.4 Bringing the hotfix into `staging`

`staging` and `main` have different histories, so the hotfix cannot simply be fast-forwarded into `staging`.

- **Default:** the maintainer merges `main` into `staging` (`git merge --no-ff origin/main`), the same way docs-only changes on `main` are already brought into `staging`. This merge commit is the one allowed exception to linear history on `staging`, and only the maintainer makes it.
- **If `staging` no longer has the same files** (for example because the 1.7 migration reorganized the layout), the fix is re-applied in `staging`'s layout while resolving that merge, or, if that is not clean, as a separate `fix/GW-<id>-...` branch through the normal pull request path. The hotfix task stays open until `staging` also carries the fix.
- **If the bug does not exist on `staging`**, the merge still happens (so `main` stays an ancestor of `staging`), resolving in favour of `staging`'s content; note this in the task.
- After `staging` moves, open task branches rebase onto it as usual (§5).

### 8.5 Several modules at once

If one breakage needs fixes in several repositories (for example Framework and a content module), use the same `hotfix/GW-<id>-...` branch name in each, merge in dependency order (Framework → Core → content modules) and publish them together.

## 9. Releases and Workshop uploads

Usual practice in larger RimWorld mod projects (for example Combat Extended): contributors send pull requests to a development branch, and the maintainers alone publish releases from the stable branch. GrimWorld Unofficial follows the same model.

- **Only the maintainer (Harrow)** tags versions, creates GitHub releases and uploads to the Steam Workshop. The Workshop items stay owned by the maintainer's Steam account.
- **Do not add team members as Steam Workshop contributors** unless they should be able to upload; on Steam that role gives update rights. Credit people in `About.xml` (`author`/`authors`), README and NOTICE instead.
- **Release flow:**
  1. The release gates in the Migration and Acceptance workflow §5 are met.
  2. **Freeze `staging`:** announce it; from then on only fixes for the release are merged until it is published.
  3. Bump `<modVersion>` and write the release notes (§9.1) in a `chore/GW-<id>-release-x.y.z` pull request into `staging`.
  4. The maintainer promotes `staging` to `main` by **fast-forward** (possible because `main` is always merged back into `staging`, §8.4).
  5. Tag the release commit on `main`: annotated tag `vX.Y.Z` (one tag per repository, each module versions on its own).
  6. Upload to the Workshop **from a clean export of the tag**, not from a development checkout, so no `.git`, `Source/`, IDE files or local settings are shipped. Check the uploaded file list once.
  7. Lift the freeze.
- **Version numbers (SemVer, subject to GW-022):** patch (`1.0.1`) for fixes, minor (`1.1.0`) for new content that keeps saves working, major (`2.0.0`) for changes that can break existing saves (removed or renamed defs, changed packageId) or need a new game.

### 9.1 Release notes

- The maintainer writes them at release time from the titles of the merged pull requests, which is why PR titles must be clear (§6.2).
- Always list: new content, fixes, compatibility changes, **save-breaking changes** (with what players must do), and known issues.
- Use the same notes for the GitHub release and the Workshop change notes.

## 10. Breaking changes across modules

Framework and Core Imperialis are used by every content module, and Hammer is used by Regiments of Renown and Dead Men, so a change there can break modules the author is not working on.

- **What counts as breaking:** renaming or removing a defName, an abstract parent Def, a public C# class, method or field, a `DefModExtension` or comp, a Harmony patch target, a texture or sound path, a `packageId`, or changing load order or dependencies.
- **Before starting:** search all GrimWorld repositories for the name you change and list the affected modules in the task.
- **In the pull request:** mark it **breaking** in the title (`GW-<id>: [BREAKING] ...`), list every affected module, and open matching pull requests in those modules with the same branch name (§2.1). The maintainer must approve, and the pull requests are merged in dependency order (Framework → Core → Hammer → other content modules).
- **Keep old saves working where possible:** prefer adding the new thing and keeping the old one for one version (marked obsolete) over removing it straight away; for renamed defs use RimWorld's back-compatibility mechanisms where practical. If saves will break anyway, it is a major version (§9).
- **Never break a dependency only on `staging` of one module:** all affected modules' `staging` branches must work together after the merges.

## 11. Validation evidence in pull requests

Every pull request says what was tested, so the reviewer does not have to guess. What is needed depends on what changed (proportionate validation, Development workflow §4):

| Change | Minimum evidence |
| --- | --- |
| XML Defs, patches | Game starts with a **minimal mod list** (Harmony, required frameworks such as VEF, GrimWorld Framework, Core Imperialis, the module and its GrimWorld dependencies) with no new red errors; the relevant `Player.log` lines (RimWorld 1.7: `...\RimWorld by Ludeon Studios\Logs\Player.log`) attached or pasted. |
| Patches for optional mods (CE, Vehicle Framework, etc.) | The above, once with and once without the optional mod. |
| C# | Builds without new warnings, plus the startup check above; describe how the changed behaviour was tested in game. |
| Textures, sounds | Screenshot or short description of where it was checked in game. |
| New content / gameplay | The relevant items of the module's gameplay checklist, ticked. |
| Docs only | No game test needed; check links and wording. |

- Contributors without the maintainer's runtime test runner use the minimal mod list check; the maintainer may run the full runner and live mod list before merging.
- Say clearly what was **not** tested. "Untested" is acceptable in a draft pull request, not in one marked ready.
- A pull request template with these headings can be added to the `.github` repository later.

## 12. Inactive branches

- A task branch with **no commits for 60 days** counts as inactive. The maintainer pings the author on the issue.
- If there is **no answer within 14 days**, the maintainer may unassign the task on the board, take the work over, or give it to someone else.
- Inactive (unmerged) branches are **not deleted without the maintainer's approval** (existing preservation rule). When cleanup is approved, first keep the tip with an annotated tag `archive/<branch-name>`, then delete the branch.

### 12.1 Cleaning up merged branches (Harrow, 2026-12-18)

- A development branch (`feature/`, `fix/`, `migration/`, `docs/`, `chore/`) **stays for two weeks after it is merged into `staging`**, so follow-up fixes and comparisons are easy. After that it is deleted, locally and on GitHub. This standing rule is the maintainer's approval for that cleanup.
- A `hotfix/` branch stays for two weeks after the fix is in **both** `main` and `staging` (§8.4).
- Before deleting, confirm the branch is fully contained in `staging` (nothing is lost, because branches enter `staging` by fast-forward):
  ```bash
  git fetch origin
  git merge-base --is-ancestor origin/<branch> origin/staging && echo "fully merged"
  git push origin --delete <branch>      # only if "fully merged" was printed
  git branch -d <branch>                 # local copy; -d refuses if not merged
  ```
- If the check fails, the branch is **not** deleted: ask the maintainer.
- Cleanup is done by the maintainer (or an integrator, once there are any); authors may delete their own branch after the two weeks using the same check.
- Never delete `main`, `staging`, `archive/*` tags or another person's unmerged branch.

## 13. GitHub settings (apply when the team grows)

Branch protection / rulesets on `main` and `staging` in every module repository:

| Setting | `main` | `staging` |
| --- | --- | --- |
| Require pull request before merging | yes | yes |
| Required approvals | 1, maintainer (code owner) **[D2]** | 1 **[D2]** |
| Dismiss stale approvals on new commits | yes | yes |
| Require branch to be up to date before merging | yes | yes |
| Block force pushes | yes | yes |
| Block deletion | yes | yes |
| Restrict who can push/merge | maintainer | integrators **[D1]** |
| Bypass allowed (for merging `main` back into `staging` after a hotfix or docs change) | none | maintainer only |
| Require linear history | yes | yes **[D4]** |
| Allowed merge methods | fast-forward / rebase only | fast-forward / rebase only **[D4]** |

A `CODEOWNERS` file can route hot-spot files to the maintainer automatically. These guidelines could later live as `CONTRIBUTING.md` in the `.github` repository so every module shows them.

## 14. Local working setup for contributors

- Do development in a clone or worktree outside the live RimWorld `Mods` folder, or follow the existing guidance on primary checkouts (Git workflow §1) if you test in place.
- Close RimWorld before switching branches in a checkout the game loads.
- Keep your own evidence/logs outside the repository (the `$GW_TOOLS_DIR` convention).

## 15. Joining and leaving the team

1. Read this document and the three workflow documents.
2. Get access **[D6]**: outside and new contributors work from a **fork** and send pull requests. Team members get write access to the GrimWorld repositories so they can push task branches there; `main` and `staging` stay protected (§13). The maintainer grants board access.
3. Configure Git: name/email, check `core.autocrlf`, confirm `git check-attr` shows the repo's LF rules.
4. Pick a task on the board, assign yourself, branch per §2.1.

### 15.1 Leaving the team or going quiet

- Tell the maintainer, push all work in progress to your branch, and write the current state in each assigned issue (what is done, what is left).
- The maintainer reassigns the tasks, removes repository and board access, and removes any Workshop contributor role.
- Team members inactive for **six months** have write access removed; it is restored on request.
- **Credits are never removed.** Contributions stay credited in About.xml, README/NOTICE and the Git history, also after someone leaves.


## 16. Amendments to the existing workflow documents

| Existing rule | Amendment |
| --- | --- |
| Git workflow §2: "No ... rebase, force push ..." | Still absolute for `main` and `staging`. **New exception:** a task branch's author rebases it onto `staging` before merging and pushes it with `--force-with-lease` (§5). Other people's branches only with their agreement. |
| Git workflow §2: fast-forward-only merges on checked-out branches | Unchanged and extended: task branches enter `staging` only by fast-forward, after being rebased (§6.5). The guarded local procedures stay valid for the maintainer's own integration work. |
| Maintainer integrates locally into `staging` and pushes | Unchanged while solo. Once the team grows, pull requests become the standard way into `staging` for everyone (§6). |
| No release, breaking-change, evidence or inactive-branch rules for contributors | Added as §9-§12 and §15.1. |
| Git workflow §1: preserve feature branches unless cleanup is explicitly approved | Standing approval: merged development branches are deleted two weeks after merging, after the containment check (§12.1). Unmerged branches stay protected. |
| No hotfix procedure | Urgent fixes branch from `main` as `hotfix/GW-<id>-...`, merge into `main` by the maintainer only, then `main` is merged into `staging` the same day (§8). |
| Branch names were free-form | `<type>/GW-<id>-<slug>` for new branches (§2.1). |

## Decision record

| ID | Question | Decision |
| --- | --- | --- |
| D1 | Who may merge to `staging`; who may merge to `main` | **Decided (Harrow):** `main`: only Harrow, always. `staging`: only Harrow for now; trusted team members may later become integrators. |
| D2 | Review requirement | **Common modding practice, adopted at Harrow's request:** maintainer reviews all PRs while sole integrator; later 1 approval from a non-author, maintainer for hot spots and breaking changes. |
| D3 | Rebasing protocol | **Decided (Harrow):** author rebases the branch onto `staging` first, then it goes in (§5). |
| D4 | Merge method into `staging` | **Follows from D3:** fast-forward only (linear history). |
| D5 | Licence of contributions | **Common modding practice, adopted at Harrow's request:** inbound = outbound, CC 4.0 like the module; no CLA. |
| D6 | Forks or direct branches for contributors | **Common modding practice, adopted at Harrow's request:** forks for outside/new contributors, write access for team members. |
| D7 | Hotfix review | **Decided (Harrow):** second reviewer if available in reasonable time; otherwise maintainer merges alone and review follows afterwards. |

All decisions dated 2026-12-18.
