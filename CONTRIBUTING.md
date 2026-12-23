# Contributing to GrimWorld Unofficial

Thank you for your interest in helping with GrimWorld Unofficial. This guide is for anyone who wants to join development: modders, artists, testers and writers. It explains how the project is organised, how to get started and what we expect from contributions.

**GrimWorld Unofficial** is an unofficial continuation of the **GrimWorld 40,000** mod collection for RimWorld, maintained by **Harrow** ([HarrowKrodarius](https://github.com/HarrowKrodarius)). The original GrimWorld team created most of the content we build on. Their credits are always kept.

---

## 1. Where the project stands

- All modules are being migrated to **RimWorld 1.7**, one module at a time.
- Live status, planned work and known issues are on the **[GrimWorld Unofficial Development Board](https://github.com/users/HarrowKrodarius/projects/2)**. That board is the main source for what is happening right now.
- Every piece of work is a task on the board with an ID such as `GW-123`.

## 2. The modules

| Module | Repository | Needs |
| --- | --- | --- |
| GrimWorld Framework | [GrimWorld-Framework](https://github.com/HarrowKrodarius/GrimWorld-Framework) | Harmony |
| Core Imperialis | [Core-Imperialis](https://github.com/HarrowKrodarius/Core-Imperialis) | Framework, Vanilla Expanded Framework |
| Aspectus Imperialis | [Aspectus-Imperialis](https://github.com/HarrowKrodarius/Aspectus-Imperialis) | Framework, Core |
| Angels of Death | [Angels-of-Death](https://github.com/HarrowKrodarius/Angels-of-Death) | Framework, Core |
| Hammer of the Imperium | [Hammer-of-the-Imperium](https://github.com/HarrowKrodarius/Hammer-of-the-Imperium) | Framework, Core |
| Regiments of Renown | [Regiments-of-Renown](https://github.com/HarrowKrodarius/Regiments-of-Renown) | Framework, Core, Hammer |
| Dead Men | [Dead-Men](https://github.com/HarrowKrodarius/Dead-Men) | Framework, Core, Hammer |
| Talons of the Emperor | [Talons-of-the-Emperor](https://github.com/HarrowKrodarius/Talons-of-the-Emperor) | Framework, Core |
| Scattered Sons | [Scattered-Sons](https://github.com/HarrowKrodarius/Scattered-Sons) | Framework, Core |
| Masters of Mankind | [Masters-of-Mankind](https://github.com/HarrowKrodarius/Masters-of-Mankind) | Framework, Core |
| Legions Awakened (planned) | [Legions-Awakened](https://github.com/HarrowKrodarius/Legions-Awakened) | Framework, Genetics and Constructs, Core-Necrodermis |

Framework and Core are used by everything else, and Hammer by Regiments of Renown and Dead Men. Changes there need extra care (see §8).

Vehicles are optional in each faction module and only load when Vehicle Framework is active. Combat Extended compatibility patches are maintained inside Combat Extended itself, not in these repositories.

## 3. Ways to help

You don't need to be a programmer to contribute.

- **Report bugs:** clear reports with a log are one of the most useful contributions (§10).
- **Test:** play the development versions and report what breaks, especially with other popular mods.
- **XML content and balance:** Defs, patches, recipes, research, factions, pawn kinds.
- **C# programming:** Framework features, comps, Harmony patches, compatibility code.
- **Art and sound:** textures, icons, sounds. Only your own work, or work you have written permission to use (§9).
- **Documentation:** READMEs, guides, descriptions and in-game text.
- **Compatibility:** patches for other mods, in an optional `Mods/<OtherMod>` folder so they only load when that mod is active.

Not sure where you fit? Ask (§4); there is usually something that matches your skills.

## 4. How to join

1. **Get in touch** in [GrimWorld Unofficial Discussions](https://github.com/HarrowKrodarius/GrimWorld-Framework/discussions) on GitHub, or on the GrimWorld Unofficial Discord server once it is open (**[Discord invite link: to be added]**). Say what you would like to work on and what experience you have. Experience is welcome but not required.
2. **Read this guide** and the short workflow summary in §6.
3. **Start small.** Your first contributions are usually a bug fix, a small content addition or a documentation improvement. This lets you learn the workflow and lets us get to know your work.
4. **Work from a fork.** New contributors fork the repository on GitHub and send pull requests from there.
5. **Become a team member.** After some good contributions, Harrow can give you direct access to the repositories and the board. Trusted team members may later also review and merge work into the development branch.

Harrow is the maintainer and has the final say on what goes into GrimWorld Unofficial and when it is released.

## 5. Setting up

**You need:**
- RimWorld **1.7**, and the mods the module needs (see §2): at least Harmony, and Vanilla Expanded Framework for anything using Core.
- **Git** and a GitHub account.
- A text editor that saves **UTF-8** and can keep **LF** line endings (for example VS Code).
- For C# work: the **.NET SDK** and an IDE (Visual Studio, Rider or VS Code). Each module with source code has a `BUILDING.md` with build instructions.
- Optional: a decompiler such as ILSpy, to look up RimWorld and other mods' code.

**Git setup:**
```bash
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"
git config --show-origin core.autocrlf   # Windows: check this before your first commit
```
The repositories contain a `.gitattributes` file that controls line endings. Do not change it, and do not run `git add --renormalize .`.

**Getting a copy:** fork the repository on GitHub, clone your fork, and add the original as `upstream`:
```bash
git clone https://github.com/<you>/Hammer-of-the-Imperium.git
cd Hammer-of-the-Imperium
git remote add upstream https://github.com/HarrowKrodarius/Hammer-of-the-Imperium.git
```
To test in game, put the module (with its dependencies) in RimWorld's `Mods` folder or link it there. Close RimWorld before switching branches in a folder the game loads.

## 6. How work flows (summary)

```
staging ──► your branch ──► pull request ──► review ──► staging ──► main (release)
```

- **`main`** is the published, stable version. Nobody pushes to it directly; only Harrow merges into it.
- **`staging`** is the development version, where accepted work collects before a release.
- **Your branch** is where you work, one branch per task.

The steps:
1. **Pick or agree on a task** on the board, so two people don't do the same thing.
2. **Create a branch** named `<type>/GW-<id>-<short-name>`, for example `fix/GW-130-missing-lasgun-texture`. Types: `feature`, `fix`, `docs`, `chore`. Branch from `main` when `staging` and `main` are the same, otherwise from `staging`.
3. **Commit** in small, logical steps. Message format: `GW-130: Fix missing lasgun texture path`.
4. **Before opening the pull request, rebase your branch onto the latest `staging`**, so any conflicts are solved on your branch:
   ```bash
   git fetch upstream
   git rebase upstream/staging
   git push --force-with-lease
   ```
   Never use plain `--force`.
5. **Open a pull request into `staging`**. Say what changed, why, and how you tested it (§7).
6. **Review:** Harrow (or later a trusted reviewer) reviews and may ask for changes. When it is approved, it is merged.

Urgent fixes for the published version follow a separate hotfix procedure that only Harrow carries out. The complete rules are in the [team workflow document](docs/GrimWorld-Team-Workflow.md).

## 7. Quality expectations

**Test your change** in proportion to what it touches:
- **XML changes:** start RimWorld with a small mod list (Harmony, the needed frameworks, GrimWorld Framework, Core and the module) and check that there are no new red errors. Include the relevant lines from `Player.log` in your pull request. On Windows, RimWorld 1.7 writes it to `%LOCALAPPDATA%Low\Ludeon Studios\RimWorld by Ludeon Studios\Logs\Player.log`.
- **Patches for other mods:** test once with that mod and once without.
- **C#:** it builds without new warnings, and you tested the behaviour in game.
- **Textures and sounds:** check them in game.
- **Documentation:** no game test needed.

Say what you did **not** test. That is fine, as long as it is clear.

**Conventions:**
- Follow the existing folder layout of the module: shared assets in `Common/`, version-specific content in `1.7/` (`Defs/`, `Patches/`, `Assemblies/`), optional mod integrations in `1.7/Mods/<OtherMod>/`, C# source in `Source/`. Don't touch older version folders such as `1.5/` and `1.6/`.
- New defNames start with `GW_`, usually followed by a module tag (for example `GW_ROR_` for Regiments of Renown). Search all modules first to make sure your defName is not already used.
- Keep changes focused. One task per pull request; no unrelated clean-ups mixed in.
- Never commit IDE folders, `obj/` or `bin/` build output, logs, saves or personal settings.

## 8. Changes that affect other modules

Renaming or removing a defName, an abstract Def, a public C# class or method, a texture path or a package ID can break other modules and players' saves. If you need to do that:
- mention it before you start,
- mark the pull request `[BREAKING]` and list the affected modules,
- prefer keeping the old name working for a while over removing it straight away.

Harrow approves all breaking changes.

## 9. Licensing, credits and assets

- GrimWorld Unofficial is published under **Creative Commons 4.0** licensing, like the original GrimWorld team's work. Each repository's `LICENSE` and `NOTICE.md` give the details.
- **Your contribution is published under the same licence as the module it goes into.** By opening a pull request you agree to that. There is no separate contributor agreement.
- **Only submit work you made yourself or have written permission to use.** Do not copy textures, sounds or code from other mods without the author's permission, and credit them in `NOTICE.md`.
- **Credits are never removed.** You will be credited for your contributions, and the original GrimWorld team's credits always stay.
- **AI-assisted tools** may be used, but you are responsible for what you submit: review it, test it, and make sure it is correct and that you are allowed to share it.

## 10. Reporting bugs

Open an issue in the module's repository. For problems that affect the whole collection, use the [GrimWorld-Framework](https://github.com/HarrowKrodarius/GrimWorld-Framework/issues) repository. Pick the matching issue form (bug report, mod compatibility, crash or performance, texture or rendering, gameplay balance, documentation or feature request); new reports are added to the Development Board automatically. Include:
- what happened and what you expected,
- steps to reproduce it,
- your RimWorld version and which GrimWorld modules you use,
- your mod list, or at least other big mods such as Combat Extended or Vehicle Framework,
- your `Player.log` (see §7 for where to find it), attached or shared via a paste site,
- whether it also happens in a new game or with fewer mods.

## 11. Working together

- Be respectful and constructive, in reviews as well. Comment on the work, not the person.
- Communicate early: say what you're working on, and say when you can't continue, so the task can be picked up by someone else.
- Disagreements about direction are discussed openly; the maintainer makes the final decision.
- It's a hobby project: real life comes first. Just let us know if you step away.

Welcome aboard, and thank you for helping keep GrimWorld Unofficial going.
