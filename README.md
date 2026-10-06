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

The workflow skills in `.agents/skills/` are generic. Install them once per
machine so every project can use them:

```bash
mkdir -p ~/.agents/skills ~/.claude/skills
cp -R .agents/skills/. ~/.agents/skills/   # Codex
cp -R .agents/skills/. ~/.claude/skills/   # Claude Code
```

Re-run after pulling playbook updates. Copy them into a project's
`.agents/skills/` and `.claude/skills/` only when collaborators or cloud agents
need them inside the repository.

## What's inside

```text
docs/                                   Global standards and separated research (centralized in playbook)
├── CI-TESTING-STANDARD.md              Continuous integration, test boundaries, and CI Gate contract
├── GITHUB-RULESET-STANDARD.md          Main branch protection and merge governance
├── DESIGN-STANDARD.md                  Global design principles and quality expectations
├── DESIGN-REFERENCES.md                Curated visual references and extracted design patterns
└── research/                            Closed research; never an implementation input
    └── INFORME-MAESTRO-DIRECCION-VISUAL.md  Foundational design research and calibration evidence

templates/
├── project/                            Documentation
│   ├── README.template.md              Project entry point — the first thing anyone sees
│   ├── PROJECT.template.md             Product scope, domain rules, business constraints
│   ├── ARCHITECTURE.template.md        Components, boundaries, invariants, trade-offs
│   ├── DEVELOPMENT.template.md         Local setup, commands, database workflow
│   ├── TESTING.template.md             Test strategy, layers, CI gates
│   ├── DEPLOYMENT.template.md          Hosting topology, release flow, configuration
│   └── DEVELOPMENT-ROADMAP.template.md Phase sequencing, scope boundaries, exit criteria
│
├── github/                             GitHub presence & text hygiene (standard conventions)
│   ├── .gitignore                      Local working space, secrets, and personal agent configuration
│   ├── .gitattributes                  LF line endings & binary protection
│   ├── .editorconfig                   UTF-8, whitespace, indentation standards
│   ├── LICENSE-MIT                     MIT license
│   ├── SECURITY.md                     Vulnerability disclosure policy
│   ├── CONTRIBUTING.md                 Contribution guidelines
│   ├── CODE_OF_CONDUCT.md              Contributor Covenant v3.0
│   ├── CHANGELOG.md                    Release history (Keep a Changelog)
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md               Bug report template
│   │   └── feature_request.md          Feature request template
│   ├── PULL_REQUEST_TEMPLATE.md        PR template (Summary and Changes)
│   ├── dependabot.yml                  Low-noise monthly dependency update template
│   └── workflows/
│       └── ci.template.yml             Standard CI workflow (Quality, Tests, Production, CI Gate)
│
├── agents/                             AI coding agents
│   ├── AGENTS.template.md              Canonical agent instructions (architecture, commands, rules)
│   ├── CLAUDE.template.md              Claude Code pointer & tool-specific config
│   └── GEMINI.template.md              Gemini / Antigravity pointer & tool-specific config
│
└── design/                             Design documentation
    ├── README.md                       System guide, precedence, workflow, AI contract
    ├── PROJECT-DESIGN.template.md      Product-specific design direction (Layer 3)
    ├── UI-SPEC.template.md             View/component/state specification (Layer 3)
    └── maintenance/                    Layer 2 playbook maintenance templates (not copied to projects)
        ├── DESIGN-STANDARD.template.md
        └── DESIGN-REFERENCES.template.md
```

## How to use

### Start a new project

1. **Always copy:** `README.template.md`, `.gitignore`, `.gitattributes`, and `.editorconfig`.
2. **Copy if public / open-source:** `LICENSE-MIT`.
3. **Copy if using AI agents:** `AGENTS.template.md` (canonical source of truth), plus `CLAUDE.template.md` and/or `GEMINI.template.md` as needed.
4. **Copy if accepting external contributions:** `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, issue and PR templates.
5. **Copy if public vulnerability disclosure is needed:** `SECURITY.md`.
6. **If automating CI:** `templates/github/workflows/ci.template.yml` into `.github/workflows/ci.yml`.
7. **If maintaining dependencies automatically:** `templates/github/dependabot.yml` into `.github/dependabot.yml`, then keep the Actions entry and adapt the package ecosystem entries to the real stack.
8. **When protecting `main`:** configure an active Ruleset using `docs/GITHUB-RULESET-STANDARD.md`.
9. **Use from playbook when verifying CI and tests:** `docs/CI-TESTING-STANDARD.md` (Layer 2 global engineering standard remains centralized in the playbook).
10. **Use from playbook when configuring merge governance:** `docs/GITHUB-RULESET-STANDARD.md` (Layer 2 global engineering standard remains centralized in the playbook).
11. **Use from playbook when designing UI:** `docs/DESIGN-STANDARD.md` and relevant sections of `docs/DESIGN-REFERENCES.md` (Layer 2 global standards remain centralized in the playbook).
12. **Materialize into the project for UI:** `PROJECT-DESIGN.template.md` and `UI-SPEC.template.md` (Layer 3 product specifications).
13. **Copy as needed:** other documentation templates when project complexity justifies them (`ARCHITECTURE.template.md`, `DEVELOPMENT.template.md`, `TESTING.template.md`, etc.).

### Destination map

| Template (Source) | Destination (Target Project) | Purpose |
|---|---|---|
| `README.template.md` | `/README.md` | Project entry point |
| `PROJECT.template.md` | `/docs/PROJECT.md` | Product domain and scope |
| `ARCHITECTURE.template.md` | `/docs/ARCHITECTURE.md` | System topology and invariants |
| `DEVELOPMENT.template.md` | `/docs/DEVELOPMENT.md` | Local setup and developer workflow |
| `TESTING.template.md` | `/docs/TESTING.md` | Testing strategy and test layers |
| `DEPLOYMENT.template.md` | `/docs/DEPLOYMENT.md` | Hosting topology and release pipeline |
| `DEVELOPMENT-ROADMAP.template.md` | `/docs/DEVELOPMENT-ROADMAP.md` | Project phases and target milestones |
| `.gitattributes` | `/.gitattributes` | Line endings and binary protection |
| `.gitignore` | `/.gitignore` | Local working space, secrets, personal agent config |
| `.editorconfig` | `/.editorconfig` | Formatting and text hygiene |
| `LICENSE-MIT` | `/LICENSE` | Public/open-source license |
| `SECURITY.md` | `/SECURITY.md` or `/.github/SECURITY.md` | Vulnerability disclosure policy |
| `CONTRIBUTING.md` | `/CONTRIBUTING.md` | Community contribution guidelines |
| `CODE_OF_CONDUCT.md` | `/CODE_OF_CONDUCT.md` | Community standards |
| `CHANGELOG.md` | `/CHANGELOG.md` | Public release history |
| `bug_report.md` | `/.github/ISSUE_TEMPLATE/bug_report.md` | Issue template |
| `feature_request.md` | `/.github/ISSUE_TEMPLATE/feature_request.md` | Feature template |
| `PULL_REQUEST_TEMPLATE.md` | `/.github/PULL_REQUEST_TEMPLATE.md` | Summary and Changes PR description |
| `dependabot.yml` | `/.github/dependabot.yml` | Monthly, grouped dependency and GitHub Actions updates |
| `ci.template.yml` | `/.github/workflows/ci.yml` | Standard GitHub Actions CI pipeline with `CI Gate` contract |
| `AGENTS.template.md` | `/AGENTS.md` | Canonical agent instructions |
| `CLAUDE.template.md` | `/CLAUDE.md` | Claude Code pointer |
| `GEMINI.template.md` | `/GEMINI.md` | Gemini / Antigravity pointer |
| `PROJECT-DESIGN.template.md` | `/design/PROJECT-DESIGN.md` | Product visual identity and tokens (Layer 3) |
| `UI-SPEC.template.md` | `/design/UI-SPEC.md` | View wireframes and states (Layer 3) |

> [!NOTE]
> **Global standards centralization:** Layer 2 standards (`docs/CI-TESTING-STANDARD.md`, `docs/GITHUB-RULESET-STANDARD.md`, `docs/DESIGN-STANDARD.md`, and `docs/DESIGN-REFERENCES.md`) remain centralized in this playbook and are referenced during development, CI setup, and repository configuration, never copied into individual repositories. Only Layer 3 (`PROJECT-DESIGN.md` and `UI-SPEC.md`) and project docs are materialized per project.

### Fill the template

All templates use a single unified syntax: `<FILL: instruction>` for required content and `<OPTIONAL: condition>` for optional sections. Decide design and planning choices concretely; ask for missing facts instead of inventing them (see `USAGE.md`, Decision mode). Delete any optional section that doesn't apply.

## Philosophy

- **Create only what has a purpose.** If a document doesn't earn its place, don't create it.
- **Document what exists.** Don't describe planned features as implemented.
- **Evidence over adjectives.** Let code, tests, and deployments speak for themselves.
- **Scale with complexity.** Small projects get small documentation.
- **Optimize for the reader.** Recruiters, clients, and contributors scan — make scanning effective.

See [USAGE.md](USAGE.md) for the complete standard, decision criteria, and AI agent guardrails.

## License

[MIT](LICENSE)
