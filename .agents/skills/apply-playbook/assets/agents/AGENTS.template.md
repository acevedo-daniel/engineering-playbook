<!--
TEMPLATE — AGENTS.md
Place: /AGENTS.md
When: the repository is maintained with coding agents.
Rules:
- Keep commands aligned with the project's actual manifests and scripts.
- Delete optional rows, lines, sentences, or sections that do not apply. Remove all template markers and this comment before use.
-->

# <FILL: Project Name> - Agent Instructions

## Project

<FILL: 1-2 sentences describing the product, repository purpose, and current runtime maturity.>

## Commands

| Task                     | Command                                                                                                                         |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------- |
| Verify (mirrors CI Gate) | `<FILL: one command that runs every CI Gate check locally>`                                                                     |
| Install                  | `<OPTIONAL: install command; delete the row if none>`                                                                           |
| Dev                      | `<OPTIONAL: development command; delete the row if none>`                                                                       |
| Format check             | `<OPTIONAL: format check command; delete the row if none>`                                                                      |
| Lint                     | `<OPTIONAL: lint command; delete the row if none>`                                                                              |
| Type check               | `<OPTIONAL: type-check command; delete the row if none>`                                                                        |
| Test                     | `<OPTIONAL: test command; delete the row if none>`                                                                              |
| E2E                      | `<OPTIONAL: E2E command; delete the row if none>`                                                                               |
| Build                    | `<OPTIONAL: build command; delete the row if none>`                                                                             |
| Screenshots              | `<OPTIONAL: command that regenerates README screenshots from deterministic demo data; delete the row if the project has no UI>` |

## Key paths

Source: `<FILL: source path>`; tests: `<FILL: test path>`; configuration: `<FILL: configuration path>`; documentation: `<FILL: documentation path>`.

## Technology

- **Language / Runtime:** <FILL: language and runtime version>
- **Framework:** <OPTIONAL: framework; delete this line if none>
- **Persistence:** <OPTIONAL: persistence technology; delete this line if none>
- **Package / Build tooling:** <FILL: package manager and build tool>
- **Key boundaries:** <OPTIONAL: short architecture or directory map; delete this line if unnecessary>

## Code rules

- <FILL: repository-specific module and ownership conventions>
- <FILL: validation, error handling, type-safety, or architectural invariants>
- Do not modify generated artifacts manually.
- Do not commit secrets, credentials, production data, or personal data.

## Always

- Run the Verify command before reporting work as done; never claim a check passed unless it ran.
- If the same check fails after two fix attempts, stop and report the command, the output, and your hypothesis.
- Never weaken, skip, or retry a check to make it pass.
- Engineering artifacts (code, docs, branches, commits, PRs) are in English.<OPTIONAL: User-facing copy follows design/DESIGN.md › Voice. Delete this sentence if the project has no UI.>
- Planning labels (phase, task, and milestone numbers) never appear in branches, commits, PRs, files, or identifiers.
- Git actions follow the `git-delivery` skill: honor the commit choice for each task (`not committed` holds until released), and stop at the last authorized action. A push, PR, or merge request never authorizes a new commit.
- Current code is evidence of what exists. `docs/DEVELOPMENT-ROADMAP.md`, `design/DESIGN.md`, and `design/UI-SPEC.md` are the approved target.
- For version-sensitive or fast-moving external libraries, check the installed version in lockfiles/manifests and local sources first; when external docs are needed, use Context7 if available in the session or official documentation for that version, and never send secrets, proprietary code, internal identifiers, or personal data in external queries.
- `local-docs/` is git-ignored and never linked from tracked files: active plans in `execution/`, issue drafts in `issues/`, human-kept material in `keep/`, and every other agent-written file (scripts, PR text, screenshots, build output) in `tmp/`. Deleting `tmp/` contents, plans whose PRs merged, and posted issue drafts needs no confirmation; never delete `keep/`.

## Ask before

- Adding, removing, or upgrading a dependency.
- Changing a database schema, migration, or persisted data.
- Deleting files, data, or public API surface.
- Changing CI workflows, repository settings, or branch protection.
- Editing an approved decision document (`docs/DEVELOPMENT-ROADMAP.md`, `design/DESIGN.md`, `design/UI-SPEC.md`).
- Creating branches, commits, pushes, or pull requests that were not requested.

## Skills

| Work                                                     | Skill                 |
| -------------------------------------------------------- | --------------------- |
| Plan a feature, phase, or refactor                       | `plan-implementation` |
| Implement a planned task, fix, or feature                | `implement-task`      |
| Write or repair tests                                    | `write-tests`         |
| Review changes or address review feedback                | `code-review`         |
| Set up or change CI or protect main                      | `setup-ci`            |
| Branch, commit, push, PR, merge, or branch cleanup       | `git-delivery`        |
| Visual direction, design tokens, UI-SPEC, redesign audit | `define-design`       |
| Any visible UI change, UI architecture, or visual review | `build-ui`            |
| Hand work to a teammate                                  | `delegate-task`       |
| Bootstrap or audit this project against the playbook     | `apply-playbook`      |
| Record a recurring agent mistake                         | `record-lesson`       |

<!-- <OPTIONAL: include when teammates receive tasks as GitHub issues> -->
## Delegation

- **Issue language:** <FILL: language of delegated issue titles and bodies, e.g. Spanish>
- **Tracker:** <FILL: GitHub Project owner and number, or repository issues only>

Delegated issues are written with the `delegate-task` skill or the Task issue form. If an issue does not match the repository or the next step is unclear, comment on the issue and wait.
