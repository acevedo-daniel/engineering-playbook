# Engineering Playbook

Agent skills that carry one way of planning, building, testing, and delivering software across projects.

This is a personal playbook for working with coding agents such as Codex and Claude Code. Each practice lives in the skill that owns that kind of work, as a procedure, a template, or an automated check, so an agent loads it only when a task needs it.

## Try it in a test project

You need Git, Bash or PowerShell, and Python 3 for the bundled checks. Start in an empty directory.

```bash
git clone https://github.com/acevedo-daniel/engineering-playbook.git
cd engineering-playbook
git init -b main ../playbook-demo
printf 'local-docs/\n' > ../playbook-demo/.gitignore
bash scripts/sync-skills.sh --project ../playbook-demo
```

In PowerShell:

```powershell
git clone https://github.com/acevedo-daniel/engineering-playbook.git
Set-Location engineering-playbook
git init -b main ../playbook-demo
Set-Content -Path ../playbook-demo/.gitignore -Value 'local-docs/' -Encoding ascii
.\scripts\sync-skills.ps1 -Project (Resolve-Path ../playbook-demo).Path
```

Open `playbook-demo` in Codex or Claude Code and ask:

> Use `apply-playbook` to audit the documentation in this repository and propose improvements.

The agent returns a findings table and saves a proposed plan under `local-docs/execution/`. Run `git status --short --untracked-files=all` in the test project to confirm Git ignores the plan.

## Install on your machine

From the playbook clone:

```bash
bash scripts/sync-skills.sh
```

In PowerShell:

```powershell
.\scripts\sync-skills.ps1
```

Machine installs go to `~/.agents/skills/` for Codex and `~/.claude/skills/` for Claude Code. Project installs use `.agents/skills/` and `.claude/skills/` inside the target project and record the playbook commit in `.agents/skills/PLAYBOOK_VERSION`.

Run sync after pulling `main`. To try committed skills from another branch on your machine, pass `--allow-branch` in Bash or `-AllowBranch` in PowerShell. Both scripts install the skills and LICENSE from a single snapshot of the checked-out commit, so ignored and untracked files in the playbook are never copied. Sync stops when playbook skill or LICENSE changes are uncommitted, when that commit holds links, submodules or unsafe paths, or when a local skill would be overwritten. The message gives the conflicting path. Move that skill aside or reconcile its changes before retrying.

## Skill catalog

| Skill                                                              | Use when                                                                     | Ships                                                                                                         |
| ------------------------------------------------------------------ | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| [apply-playbook](.agents/skills/apply-playbook/SKILL.md)           | Bootstrap project documents, audit playbook conformance, or clean local-docs | Agent instruction, project document, repository configuration, and issue form templates; the local-docs check |
| [plan-implementation](.agents/skills/plan-implementation/SKILL.md) | Turn an approved outcome into an execution plan                              | Plan and roadmap templates                                                                                    |
| [implement-task](.agents/skills/implement-task/SKILL.md)           | Implement a concrete task or feature slice and verify it                     | Procedure only                                                                                                |
| [write-tests](.agents/skills/write-tests/SKILL.md)                 | Write or repair tests, including flaky tests and CI failures                 | Playwright and Testing Library references with lint guards                                                    |
| [setup-ci](.agents/skills/setup-ci/SKILL.md)                       | Set up CI gates, branch protection, or Dependabot                            | CI workflow, ruleset, and Dependabot templates                                                                |
| [git-delivery](.agents/skills/git-delivery/SKILL.md)               | Commit, push, open PRs, or merge, stopping at the authorized action          | Pull request template; delivery authority reference; read-only merged-branch check                            |
| [delegate-task](.agents/skills/delegate-task/SKILL.md)             | Hand off a task through a self-contained issue                               | Task issue form                                                                                               |
| [define-design](.agents/skills/define-design/SKILL.md)             | Define or revise a product's visual direction                                | Project design and UI spec templates                                                                          |
| [build-ui](.agents/skills/build-ui/SKILL.md)                       | Build visible UI and review it from screenshots                              | Craft, pattern, review, and stack references                                                                  |
| [record-lesson](.agents/skills/record-lesson/SKILL.md)             | Turn a recurring agent mistake into a check or skill rule                    | Procedure only                                                                                                |

## How it works

- **Skills instead of standards.** Every skill in `.agents/skills/` follows the [Agent Skills](https://agentskills.io) format: a `SKILL.md` whose description says when to use it, output templates in `assets/`, and on-demand detail in `references/`. The repository has no standalone standard documents.
- **Checks before prose.** A lesson becomes a CI check when it can be mechanical, guidance in its owning skill when it cannot, and an always-on rule in [AGENTS.md](AGENTS.md) only when it applies to every task.
- **Plans another agent can execute.** [plan-implementation](.agents/skills/plan-implementation/SKILL.md) writes plans with settled decisions, exact acceptance criteria, and a progress table, so a different agent or a smaller model can run each task without the planning conversation.
- **Git actions stop where the request stops.** [git-delivery](.agents/skills/git-delivery/SKILL.md) honors each task's commit choice: a task can stay uncommitted, and a later push or PR request publishes only commits that already exist. Closing a full delivery or cleaning merged branches happens only when asked.
- **Cross-platform checks.** CI tests both sync scripts on Linux and Windows.

## Repository layout

| Path                 | Contains                                                                             |
| -------------------- | ------------------------------------------------------------------------------------ |
| `.agents/skills/`    | The skills, each with its `SKILL.md` and any `assets/`, `references/`, or `scripts/` |
| `scripts/`           | Sync scripts and the repository checks CI runs                                       |
| `.github/workflows/` | CI and the monthly Action drift check                                                |
| `AGENTS.md`          | Rules for agents changing this repository                                            |

## Changing the playbook

[AGENTS.md](AGENTS.md) holds the authoring, text hygiene, and verification rules. Edit a skill and its assets together, and route recurring agent mistakes through [record-lesson](.agents/skills/record-lesson/SKILL.md) into a check, skill guidance, or an always-on rule.

The monthly Action drift workflow fails when any `actions/*@vN` reference in the repository is behind that action's latest major release; update every reference it lists in one change.

## Contributions

This is a personal playbook, public for reference. Issues and pull requests are not accepted; fork it and adapt it under the license.

## License

The playbook is available under the MIT license. Both sync scripts include the license as `PLAYBOOK_LICENSE` in each installation. [MIT license](LICENSE)

The code of conduct template adapts Contributor Covenant 3.0 under CC BY-SA 4.0. [Template attribution](.agents/skills/apply-playbook/assets/github/CODE_OF_CONDUCT.md#attribution)
