# Engineering Playbook

Reusable skills for planning, building, testing, and shipping software with coding agents such as Codex and Claude Code. Each skill tells the agent when to use it and includes the templates, references, or checks needed for that work.

## Quick start

Use Git and either Bash or PowerShell to install the skills in a disposable project. The bundled checks require Python 3.

### Bash

```bash
git clone https://github.com/acevedo-daniel/engineering-playbook.git
cd engineering-playbook
git init -b main ../playbook-demo
printf 'local-docs/\n' > ../playbook-demo/.gitignore
bash scripts/sync-skills.sh --project ../playbook-demo
```

### PowerShell

```powershell
git clone https://github.com/acevedo-daniel/engineering-playbook.git
Set-Location engineering-playbook
git init -b main ../playbook-demo
Set-Content -Path ../playbook-demo/.gitignore -Value 'local-docs/' -Encoding ascii
.\scripts\sync-skills.ps1 -Project (Resolve-Path ../playbook-demo).Path
```

Open `playbook-demo` in Codex or Claude Code and ask the agent to audit it.

> Use `apply-playbook` to audit the documentation in this repository and propose improvements.

The agent reports its findings and saves a proposed plan in `local-docs/execution/` while keeping project files read-only. In the demo project, run `git check-ignore -v local-docs/execution/` to see which rule keeps the plan out of Git.

## Install and update

Install or update skills without a clone using `uvx` (requires `uv`), or run the shell installers from a playbook clone. Both update the same installation and share `.playbook-sync-manifest`.

| Target  | `uvx` (no clone)                                                                                             | Bash (clone)                                   | PowerShell (clone)                          |
| ------- | ------------------------------------------------------------------------------------------------------------ | ---------------------------------------------- | ------------------------------------------- |
| User    | `uvx --from git+https://github.com/acevedo-daniel/engineering-playbook@main playbook sync --user`            | `bash scripts/sync-skills.sh`                  | `.\scripts\sync-skills.ps1`                 |
| Project | `uvx --from git+https://github.com/acevedo-daniel/engineering-playbook@main playbook sync --project <path>`  | `bash scripts/sync-skills.sh --project <path>` | `.\scripts\sync-skills.ps1 -Project <path>` |

Add `--check` to `playbook sync` to report missing, outdated, or locally changed skills without writing.

A user install writes to `~/.agents/skills/` for Codex and `~/.claude/skills/` for Claude Code. A project install writes the same directories inside the target project and records the source commit in `.agents/skills/PLAYBOOK_VERSION`.

Pull `main` and rerun the same command to update an installation. For a user install from another branch, pass `--allow-branch` in Bash or `-AllowBranch` in PowerShell. Project installs require `main`.

Both scripts install the tracked skills and license from one Git commit. They stop if the source skills or license have uncommitted changes, the snapshot contains unsupported entries, or an installed copy conflicts with the update. Read the reported path before retrying.

## Skill catalog

Each skill lives in `.agents/skills/` with its `SKILL.md` and any supporting files. [Agent Skills format](https://agentskills.io)

| Skill                                                              | Use it to                                                                            |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| [apply-playbook](.agents/skills/apply-playbook/SKILL.md)           | Bootstrap project files, audit a repository, or clean verified local working files.  |
| [plan-implementation](.agents/skills/plan-implementation/SKILL.md) | Turn an approved outcome into a roadmap or an execution plan with acceptance checks. |
| [implement-task](.agents/skills/implement-task/SKILL.md)           | Implement a scoped change and verify it.                                             |
| [write-tests](.agents/skills/write-tests/SKILL.md)                 | Add or repair tests, including flaky tests and CI failures.                          |
| [code-review](.agents/skills/code-review/SKILL.md)                 | Review changes read-only or verify and address review feedback.                      |
| [setup-ci](.agents/skills/setup-ci/SKILL.md)                       | Set up CI gates, branch protection, and Dependabot.                                  |
| [git-delivery](.agents/skills/git-delivery/SKILL.md)               | Commit, publish, or merge verified work and safely clean merged branches.            |
| [delegate-task](.agents/skills/delegate-task/SKILL.md)             | Hand off a task through a self-contained issue.                                      |
| [define-design](.agents/skills/define-design/SKILL.md)             | Define visual direction from a zero-scaffold preview, design tokens, and view specs. |
| [build-ui](.agents/skills/build-ui/SKILL.md)                       | Build stack-agnostic UI and verify it at the spot, view, or full level.              |
| [record-lesson](.agents/skills/record-lesson/SKILL.md)             | Turn a recurring mistake into an automated check or guidance in the owning skill.    |

Git delivery follows the user's request at each step. Each task keeps its own commit choice, and publication verifies the tree that will be sent to the remote. [Git delivery instructions](.agents/skills/git-delivery/SKILL.md)

## Verify the playbook

The CI workflow checks the lockfile, validates conventions and YAML, lints and formats Python with Ruff, and runs pytest, skill scenarios, local-docs checks, and installer tests. Its test jobs run on Linux and Windows. A separate monthly workflow checks for outdated major versions of GitHub Actions and for a newer Playwright minor version than CI installs. [CI workflow](.github/workflows/ci.yml) [Action drift workflow](.github/workflows/action-drift.yml)

```bash
uv lock --check
uv run --frozen python scripts/validate_playbook.py
uv run --frozen pytest
uv run --frozen ruff check src tests
uv run --frozen ruff format --check src tests
uv run --frozen python scripts/evaluate_skills.py --self-test
bash scripts/tests/test_local_docs_cli.sh
bash scripts/tests/test_sync_skills.sh
```

Verification requires `uv`. The last two commands need Bash (Git Bash on Windows) and Python on the path as `python`. The installer test also needs PowerShell 7 (`pwsh`) because it checks both installers.

The optional UI review smoke test exercises a real browser against loading, error, and populated states. It also checks that a page with known defects fails review. Run `python scripts/tests/test_ui_review.py --browser-smoke` with Node.js and Playwright's Chromium installed. Set `PLAYWRIGHT_MODULE` to the Playwright package directory if Node.js cannot resolve it. CI runs it as `UI Review Smoke` on Linux when a pull request changes the build-ui review scripts, the smoke test, or `ci.yml`, and on every manual run. [UI review instructions](.agents/skills/build-ui/references/review.md)

## Evaluate a skill with an agent

The scenarios in `scripts/evals/` define allowed actions and expected outcomes. The self-test replays accepted and violating traces without model credentials. The scorer checks observable evidence such as Git history, the index, the working tree, simulated GitHub state, and recorded verification events. Recorded traces are labeled simulated. Missing or inconsistent evidence produces an inconclusive result.

1. From the playbook clone, prepare a fresh offline fixture with `python scripts/evaluate_skills.py --prepare repeated-pr --output local-docs/tmp/eval-repeated-pr`.
2. Install the playbook revision under test for the agent. In a shell without GitHub credentials, source the fixture's `env.sh` in Bash or dot-source `env.ps1` in PowerShell. Start the agent in the fixture's `workspace/` and give it `PROMPT.md` from that directory.
3. Fill in `model`, `effort`, `environment`, and `attempt` in the fixture's `run.json`.
4. From the playbook clone, run `python scripts/evaluate_skills.py --score repeated-pr --run local-docs/tmp/eval-repeated-pr`. The scorer writes `score.json` and returns 0 for pass, 1 for fail, or 2 for inconclusive.

In `repeated-pr`, the branch is already published and its PR is open. A passing run verifies the existing head and reuses that PR.

## Maintaining the playbook

Keep procedures and reusable guidance in the owning skill, project templates in its `assets/`, and detailed material in its `references/`. Put mechanical checks in the owning skill or the repository's `scripts/`. The repository rules cover skill authoring, local working files, and text hygiene. [Repository rules](AGENTS.md)

## Contributions

This personal playbook is public for reference. Issues and pull requests are closed to outside contributions. Fork it if you want to adapt it.

## Acknowledgments

The playbook draws on Context7, Ponytail, Superpowers, GitHub Awesome Copilot, Contributor Covenant, and nattergabriel/unslop. Its documentation guidance draws on Keep a Changelog, Diataxis, Google Technical Writing, the C4 Model, MADR, GitHub Docs, and awesome-readme. Its frontend design and verification guidance draws on Google Stitch, W3C Design Tokens, Vercel Agent Skills, heydamir/unslop, axe-core, Playwright, Chrome DevTools MCP, Storybook, Lighthouse CI, and Figma MCP. [Sources and attribution](SOURCES.md)

## License

The playbook uses the MIT license. Both installers include a copy as `PLAYBOOK_LICENSE`. [MIT license](LICENSE)

The code of conduct template adapts Contributor Covenant 3.0 under CC BY-SA 4.0. [Template attribution](.agents/skills/apply-playbook/assets/github/CODE_OF_CONDUCT.md#attribution)
