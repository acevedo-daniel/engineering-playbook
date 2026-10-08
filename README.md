# Engineering Playbook

> Curated project templates for solo developers and small teams — optimized for 2026.

A minimal, opinionated set of templates that give every new project a professional foundation: documentation, GitHub presence, licensing, and AI agent instructions — without the overhead of enterprise frameworks.

## Quick start

Copy what you need into your project:

```bash
# Core essentials
cp templates/project/README.template.md   my-project/README.md
cp templates/github/.gitignore            my-project/.gitignore
cp templates/github/.gitattributes        my-project/.gitattributes
cp templates/github/.editorconfig         my-project/.editorconfig
cp templates/agents/AGENTS.template.md    my-project/AGENTS.md

# Replace placeholders with your project's real information
```

### Install the agent skills

The skills in `.agents/skills/` are generic: `apply-playbook`, `plan-implementation`,
`implement-task`, `write-tests`, `git-delivery`, and `delegate-task`. Install them
once per machine so every project can use them:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills
cp -R .agents/skills/. ~/.agents/skills/   # Codex
cp -R .agents/skills/. ~/.claude/skills/   # Claude Code
```

Re-run after pulling playbook updates. Copy them into a project's
`.agents/skills/` and `.claude/skills/` only when collaborators or cloud agents
need them inside the repository.

## Inventory

| Source | Destination | Create when |
|---|---|---|
| `.agents/skills/*` | User scope: `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code | Install once per machine when using the playbook skills; refresh after playbook updates. |
| `docs/research/INFORME-MAESTRO-DIRECCION-VISUAL.md` | Keep centralized in the playbook | Foundational design discovery only; never load during implementation. |
| `docs/CI-TESTING-STANDARD.md` | Keep centralized in the playbook | Setting up CI, automated tests, or verification gates. |
| `docs/GITHUB-RULESET-STANDARD.md` | Keep centralized in the playbook | Protecting `main` or configuring PR and merge governance. |
| `docs/DESIGN-STANDARD.md` | Keep centralized in the playbook | Applying shared design principles across products. |
| `docs/DESIGN-REFERENCES.md` | Keep centralized in the playbook | Evaluating visual references or extracting design patterns. |
| `templates/project/README.template.md` | `/README.md` | Always; every project needs an entry point. |
| `templates/project/PROJECT.template.md` | `/docs/PROJECT.md` | When product scope, workflows, or business rules need a durable home. |
| `templates/project/ARCHITECTURE.template.md` | `/docs/ARCHITECTURE.md` | When the system has meaningful components, boundaries, data flow, or invariants. |
| `templates/project/DEVELOPMENT.template.md` | `/docs/DEVELOPMENT.md` | When setup and developer workflow exceed the README. |
| `templates/project/TESTING.template.md` | `/docs/TESTING.md` | When testing has multiple layers, special data, or release gates. |
| `templates/project/DEPLOYMENT.template.md` | `/docs/DEPLOYMENT.md` | For real deployments with non-trivial configuration or sequencing. |
| `templates/project/DEVELOPMENT-ROADMAP.template.md` | `/docs/DEVELOPMENT-ROADMAP.md` | When work needs phases, scope boundaries, and exit criteria. |
| `templates/github/.gitignore` | `/.gitignore` | Always. |
| `templates/github/.gitattributes` | `/.gitattributes` | Always; normalize line endings and protect binary files. |
| `templates/github/.editorconfig` | `/.editorconfig` | Always; keep editor settings consistent. |
| `templates/github/LICENSE-MIT` | `/LICENSE` | For public or open-source repositories. |
| `templates/github/SECURITY.md` | `/SECURITY.md` or `/.github/SECURITY.md` | When the project needs a vulnerability disclosure policy. |
| `templates/github/CONTRIBUTING.md` | `/CONTRIBUTING.md` | When accepting external contributions. |
| `templates/github/CODE_OF_CONDUCT.md` | `/CODE_OF_CONDUCT.md` | For public or community-driven projects. |
| `templates/github/CHANGELOG.md` | `/CHANGELOG.md` | When tracking public releases. |
| `templates/github/ISSUE_TEMPLATE/bug_report.yml` | `/.github/ISSUE_TEMPLATE/bug_report.yml` | When accepting external bug reports. |
| `templates/github/ISSUE_TEMPLATE/feature_request.yml` | `/.github/ISSUE_TEMPLATE/feature_request.yml` | When accepting external feature requests. |
| `templates/github/ISSUE_TEMPLATE/config.yml` | `/.github/ISSUE_TEMPLATE/config.yml` | With SECURITY.md; links the issue chooser to private vulnerability reporting. |
| `templates/github/ISSUE_TEMPLATE/task.yml` | `/.github/ISSUE_TEMPLATE/task.yml` | Teammates receive tasks as issues; translate field labels and descriptions to the project's issue language. |
| `templates/github/PULL_REQUEST_TEMPLATE.md` | `/.github/PULL_REQUEST_TEMPLATE.md` | When using a PR-based workflow. |
| `templates/github/dependabot.yml` | `/.github/dependabot.yml` | When scheduled, grouped dependency updates are useful. |
| `templates/github/workflows/ci.template.yml` | `/.github/workflows/ci.yml` | When using GitHub Actions or requiring automated verification. |
| `templates/agents/AGENTS.template.md` | `/AGENTS.md` | When using AI coding agents. |
| `templates/agents/CLAUDE.template.md` | `/CLAUDE.md` | When using Claude Code. |
| `templates/agents/GEMINI.template.md` | `/GEMINI.md` | When using Gemini / Antigravity. |
| `templates/design/README.md` | Keep centralized in the playbook | When applying the design layers, precedence, or workflow. |
| `templates/design/PROJECT-DESIGN.template.md` | `/design/PROJECT-DESIGN.md` | When defining product visual identity and design tokens. |
| `templates/design/UI-SPEC.template.md` | `/design/UI-SPEC.md` | When specifying views, states, responsive behavior, and interactions. |

## Fill the template

All templates use `<FILL: instruction>` for required content and `<OPTIONAL: condition>` for optional sections. Sources containing `.template.` drop that segment when materialized (for example, `PROJECT.template.md` becomes `PROJECT.md` and `ci.template.yml` becomes `ci.yml`). Native GitHub filenames stay canonical; install `LICENSE-MIT` as `LICENSE`. Decide choices concretely, ask for missing facts instead of inventing them (see `USAGE.md`), and delete optional sections that do not apply. Delete the `<OPTIONAL: ...>` marker of every section you keep as well; the CI placeholder guard rejects leftovers.

## Philosophy

- **Create only what has a purpose.** If a document doesn't earn its place, don't create it.
- **Document what exists.** Don't describe planned features as implemented.
- **Evidence over adjectives.** Let code, tests, and deployments speak for themselves.
- **Scale with complexity.** Small projects get small documentation.
- **Optimize for the reader.** Recruiters, clients, and contributors scan — make scanning effective.

See [USAGE.md](USAGE.md) for the complete standard, decision criteria, and AI agent guardrails.

## License

[MIT](LICENSE)
