# Engineering Playbook

Reusable agent skills that carry a way of working across projects. Each skill owns its procedure, output templates in `assets/`, and any detail loaded on demand in `references/`.

## Install and sync

From this repository, install the skills for both Codex and Claude Code:

```bash
bash scripts/sync-skills.sh
bash scripts/sync-skills.sh --project /path/to/project
```

In PowerShell:

```powershell
.\scripts\sync-skills.ps1
.\scripts\sync-skills.ps1 -Project C:\path\to\project
```

Run after every pull; run with `--project` (PowerShell: `-Project`) to vendor into a repo. Machine installs go to `~/.agents/skills/` and `~/.claude/skills/`; project installs use those directories inside the target project and stamp `.agents/skills/PLAYBOOK_VERSION` with the playbook's short commit SHA. Sync from `main`: a project sync is refused on any other branch, and a machine sync from another branch, for trying unmerged skills, needs `--allow-branch` (PowerShell: `-AllowBranch`).

Sync records the skills it installs in each target's `.playbook-sync-manifest`. It installs missing skills, adopts identical copies, updates only copies unchanged since the last sync, and removes unchanged explicitly retired names, preserving project-specific skills and `synced/`. It stops before changing either target when a local skill would be overwritten, naming each conflicting path, and rejects uncommitted changes under the playbook's `.agents/skills/`.

## Skill catalog

| Skill                                                              | Use when                                                                     | Owns                                                                                                                                                                     |
| ------------------------------------------------------------------ | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [apply-playbook](.agents/skills/apply-playbook/SKILL.md)           | Bootstrap project documents, audit playbook conformance, or clean local-docs | Agent instructions; README, PROJECT, ARCHITECTURE, DEVELOPMENT, TESTING, DEPLOYMENT; repository configuration, policies, bug/feature issue forms, and local-docs hygiene |
| [plan-implementation](.agents/skills/plan-implementation/SKILL.md) | Turn an approved outcome into an execution plan                              | PLAN and DEVELOPMENT-ROADMAP templates                                                                                                                                   |
| [implement-task](.agents/skills/implement-task/SKILL.md)           | Implement a concrete task or feature slice and verify it                     | No assets                                                                                                                                                                |
| [write-tests](.agents/skills/write-tests/SKILL.md)                 | Write or repair tests, including flaky tests and CI failures                 | Stack testing references and lint guards                                                                                                                                 |
| [setup-ci](.agents/skills/setup-ci/SKILL.md)                       | Set up CI gates, branch protection, or Dependabot                            | CI workflow, ruleset, and Dependabot assets                                                                                                                              |
| [git-delivery](.agents/skills/git-delivery/SKILL.md)               | Prepare requested branches, commits, PRs, or squash messages                 | Pull request template                                                                                                                                                    |
| [delegate-task](.agents/skills/delegate-task/SKILL.md)             | Hand off a task through a self-contained issue                               | Task issue form                                                                                                                                                          |
| [define-design](.agents/skills/define-design/SKILL.md)             | Define or revise a product's visual direction                                | PROJECT-DESIGN and UI-SPEC templates                                                                                                                                     |
| [build-ui](.agents/skills/build-ui/SKILL.md)                       | Build visible UI and review screenshots                                      | Craft, pattern, visual review, and stack references; no assets                                                                                                           |
| [record-lesson](.agents/skills/record-lesson/SKILL.md)             | Turn a recurring agent mistake into a skill rule or check                    | No assets                                                                                                                                                                |

## How to change the playbook

Follow [AGENTS.md](AGENTS.md) for authoring, text hygiene, and verification. Edit the owning skill and its assets together. Use [record-lesson](.agents/skills/record-lesson/SKILL.md) to route recurring mistakes into checks, skill guidance, or an always-on rule.

The monthly Action drift workflow fails when any `actions/*@vN` reference in the repository is behind that action's latest major release; update every reference it lists in one change.

## License

[MIT](LICENSE)
