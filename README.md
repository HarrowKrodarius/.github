# Harrow Krodarius - GitHub Community Defaults

Centralized community health files, issue forms and repository
label definitions maintained by Harrow Krodarius.

## Purpose

This repository provides default GitHub issue templates for
repositories maintained under the HarrowKrodarius account.

It establishes consistent reporting requirements while avoiding
duplicated issue templates across individual repositories.

These defaults support the GrimWorld 40,000 unofficial
continuation collection, independent development tooling
and other maintained projects.

This repository contains no distributed game content or
runtime dependencies.

## Available Issue Forms

| Issue Form | Purpose | Default Label |
| --- | --- | --- |
| Bug Report | Broken functionality and unexpected behavior | bug |
| Mod Compatibility Report | Conflicts between RimWorld mods | compatibility |
| Feature Request | New functionality and improvements | enhancement |
| Texture and Rendering Report | Visual, texture, shader and apparel defects | rendering |
| Gameplay and Balance Feedback | Gameplay balance and progression suggestions | balance |
| Documentation and Localization | Documentation and translation corrections | documentation |
| Crash and Performance Report | Crashes, freezes and performance problems | performance |

All seven forms also request the needs-triage label.

General-purpose reports support projects outside the
GrimWorld collection.

RimWorld-specific forms collect additional information
about game versions, mod dependencies, rendering behavior,
gameplay systems and compatibility configurations.

Blank issues remain enabled for reports that do not fit
the available forms.

## Repository Structure

| Path | Purpose |
| --- | --- |
| .github/ISSUE_TEMPLATE/01-bug-report.yml | General bug report |
| .github/ISSUE_TEMPLATE/02-mod-compatibility.yml | RimWorld compatibility report |
| .github/ISSUE_TEMPLATE/03-feature-request.yml | Feature and improvement request |
| .github/ISSUE_TEMPLATE/04-texture-rendering.yml | Visual and rendering diagnostics |
| .github/ISSUE_TEMPLATE/05-gameplay-balance.yml | Gameplay and balance feedback |
| .github/ISSUE_TEMPLATE/06-documentation.yml | Documentation and localization |
| .github/ISSUE_TEMPLATE/07-crash-performance.yml | Crash and performance diagnostics |
| .github/ISSUE_TEMPLATE/config.yml | Issue chooser configuration |
| labels.yml | Standard repository label definitions |
| README.md | Central repository documentation |
| CONTRIBUTING.md | Contributor guide for people joining GrimWorld Unofficial development |
| docs/GrimWorld-Team-Workflow.md | Team Git workflow: branches, rebasing, pull requests, hotfixes and releases |

## Default Template Inheritance

GitHub uses the public account-level .github repository
to provide default community health files.

The active default issue templates are maintained on the
default branch of this repository.

Individual repositories may provide their own issue
templates or issue chooser configuration when their
requirements differ from the account-wide defaults.

Repository-specific overrides must be reviewed before
assuming that inherited templates remain available.

Template availability also depends on the receiving
repository's issue settings and GitHub inheritance rules.

See the official GitHub documentation:

- [Default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- [Configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)

## Standard Repository Labels

| Label | Color | Purpose |
| --- | --- | --- |
| bug | D73A4A | Broken functionality |
| compatibility | 7057FF | External compatibility |
| enhancement | A2EEEF | Features and improvements |
| rendering | 1D76DB | Visual and rendering defects |
| balance | FBCA04 | Gameplay balance |
| documentation | 0075CA | Documentation and localization |
| performance | E99695 | Crashes and performance |
| needs-triage | EDEDED | Awaiting initial review |

The canonical label definitions are stored in
[labels.yml](labels.yml).

GitHub repository labels are repository-specific.
The presence of this file does not create labels
or synchronize them automatically.

Labels referenced by inherited issue templates must
be available in the central repository and the
receiving repository for automatic assignment.

Label synchronization must preserve existing repository
labels unless an explicit change has been approved.

Do not delete unrelated labels or overwrite existing
label colors and descriptions without review.

## Reporting Guidelines

Before opening an issue:

- Search existing reports for duplicates.
- Select the most appropriate issue form.
- Provide the affected project and version.
- Include reproduction information where applicable.
- Describe expected and actual behavior.
- Provide available diagnostic evidence.
- Remove credentials and personal information from logs.

Reporters should accurately distinguish completed tests
from tests that have not been performed.

Feature requests and balance suggestions do not guarantee
implementation.

## Contributing

People who want to join development should start with
[CONTRIBUTING.md](CONTRIBUTING.md). The full team rules are in
[docs/GrimWorld-Team-Workflow.md](docs/GrimWorld-Team-Workflow.md).

## GrimWorld Collection

The central development documentation for the GrimWorld
40,000 unofficial continuation is maintained in the
GrimWorld Framework repository.

[GrimWorld Framework](https://github.com/HarrowKrodarius/GrimWorld-Framework)

Module-specific issues should normally be submitted to
the repository responsible for the affected content.

Shared rendering systems, apparel painting and shared
runtime defects should be reported to Framework when
Framework ownership has been established.

Shared content definitions and Core-owned functionality
should be reported to Core Imperialis when appropriate.

If ownership is uncertain, provide enough information
for maintainers to investigate and redirect the report.

## Development Workflow

| Branch | Purpose |
| --- | --- |
| main | Active account-wide community defaults |
| staging | Accepted template development |
| feature/* | Independent feature development |
| fix/* | Targeted corrections |
| docs/* | Documentation changes |

Each distinct development task follows four stages:

1. Investigation.
2. Implementation.
3. Validation.
4. Commit and integration.

Validate YAML syntax, GitHub issue form requirements,
label references and the intended change scope before
integrating template changes.

Integrate accepted changes into staging before promoting
them to the default branch.

Promotion of this repository's default branch activates
community template changes. It does not require promoting
the stable branches of individual content modules.

Verify actual issue chooser inheritance after publication.

## Maintainer

Harrow Krodarius.

Community defaults are maintained independently from the
runtime distributions of the projects that use them.
