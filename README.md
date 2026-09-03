# Engineering Playbook

> Curated project templates for solo developers and small teams — optimized for 2026.

A minimal, opinionated set of templates that give every new project a professional foundation: documentation, GitHub presence, licensing, and AI agent instructions — without the overhead of enterprise frameworks.

## Quick start

Copy what you need into your project:

```bash
# Core essentials
cp templates/project/README.template.md   my-project/README.md
cp templates/github/.gitattributes        my-project/.gitattributes
cp templates/github/.editorconfig         my-project/.editorconfig
cp templates/agents/AGENTS.template.md    my-project/AGENTS.md

# Replace placeholders with your project's real information
```

## What's inside

```text
templates/
├── project/                        Documentation
│   ├── README.template.md          Project entry point — the first thing anyone sees
│   ├── PROJECT.template.md         Product scope, domain rules, business constraints
│   ├── ARCHITECTURE.template.md    Components, boundaries, invariants, trade-offs
│   ├── DEVELOPMENT.template.md     Local setup, commands, database workflow
│   ├── TESTING.template.md         Test strategy, layers, CI
│   ├── DEPLOYMENT.template.md      Hosting topology, release flow, configuration
│   └── DEVELOPMENT-ROADMAP.template.md Phase sequencing, scope boundaries, exit criteria
│
├── github/                         GitHub presence & text hygiene (standard conventions)
│   ├── .gitattributes              LF line endings & binary protection
│   ├── .editorconfig               UTF-8, whitespace, indentation standards
│   ├── LICENSE-MIT                 MIT license
│   ├── SECURITY.md                 Vulnerability disclosure policy
│   ├── CONTRIBUTING.md             Contribution guidelines
│   ├── CODE_OF_CONDUCT.md          Contributor Covenant v2.1
│   ├── CHANGELOG.md                Release history (Keep a Changelog)
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md           Bug report template
│   │   └── feature_request.md      Feature request template
│   └── PULL_REQUEST_TEMPLATE.md    PR template
│
├── agents/                         AI coding agents
│   ├── AGENTS.template.md          Canonical agent instructions (architecture, commands, rules)
│   ├── CLAUDE.template.md          Claude Code pointer & tool-specific config
│   └── GEMINI.template.md          Gemini / Antigravity pointer & tool-specific config
│
└── design/                         Design documentation
    ├── README.md                   System guide, precedence, workflow, AI contract
    ├── DESIGN-STANDARD.template.md Global design principles and quality bar
    ├── DESIGN-REFERENCES.template.md Curated visual reference library
    ├── PROJECT-DESIGN.template.md    Project-specific design direction
    └── UI-SPEC.template.md           View/component/state specification
```

## How to use

### Start a new project

1. **Always copy:** `README.template.md`, `.gitattributes`, and `.editorconfig`.
2. **Copy if public / open-source:** `LICENSE-MIT`.
3. **Copy if using AI agents:** `AGENTS.template.md` (canonical source of truth), plus `CLAUDE.template.md` and/or `GEMINI.template.md` as needed.
4. **Copy if accepting external contributions:** `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, issue and PR templates.
5. **Copy if public vulnerability disclosure is needed:** `SECURITY.md`.
6. **Copy if designing UI:** Design templates (`DESIGN-STANDARD.template.md`, `PROJECT-DESIGN.template.md`, `UI-SPEC.template.md`).
7. **Copy as needed:** other templates when project complexity justifies them (`ARCHITECTURE.template.md`, `DEVELOPMENT.template.md`, etc.).

### Destination map

| Template (Source) | Destination (Target Project) |
|---|---|
| `README.template.md` | `/README.md` |
| `PROJECT.template.md` | `/docs/PROJECT.md` |
| `ARCHITECTURE.template.md` | `/docs/ARCHITECTURE.md` |
| `DEVELOPMENT.template.md` | `/docs/DEVELOPMENT.md` |
| `TESTING.template.md` | `/docs/TESTING.md` |
| `DEPLOYMENT.template.md` | `/docs/DEPLOYMENT.md` |
| `DEVELOPMENT-ROADMAP.template.md` | `/docs/DEVELOPMENT-ROADMAP.md` |
| `.gitattributes` | `/.gitattributes` |
| `.editorconfig` | `/.editorconfig` |
| `LICENSE-MIT` | `/LICENSE` |
| `SECURITY.md` | `/SECURITY.md` or `/.github/SECURITY.md` |
| `CONTRIBUTING.md` | `/CONTRIBUTING.md` |
| `CODE_OF_CONDUCT.md` | `/CODE_OF_CONDUCT.md` |
| `CHANGELOG.md` | `/CHANGELOG.md` |
| `bug_report.md` | `/.github/ISSUE_TEMPLATE/bug_report.md` |
| `feature_request.md` | `/.github/ISSUE_TEMPLATE/feature_request.md` |
| `PULL_REQUEST_TEMPLATE.md` | `/.github/PULL_REQUEST_TEMPLATE.md` |
| `AGENTS.template.md` | `/AGENTS.md` |
| `CLAUDE.template.md` | `/CLAUDE.md` |
| `GEMINI.template.md` | `/GEMINI.md` |
| `DESIGN-STANDARD.template.md` | `/design/DESIGN-STANDARD.md` |
| `DESIGN-REFERENCES.template.md` | `/design/DESIGN-REFERENCES.md` |
| `PROJECT-DESIGN.template.md` | `/design/PROJECT-DESIGN.md` |
| `UI-SPEC.template.md` | `/design/UI-SPEC.md` |

### Fill the template

All templates use a single unified syntax: `<FILL: instruction>` for required content and `<OPTIONAL: condition>` for optional sections. When filling templates, be decisive and concrete—generated specifications are considered approved and authoritative upon creation. Delete any optional section that doesn't apply.

## Philosophy

- **Create only what has a purpose.** If a document doesn't earn its place, don't create it.
- **Document what exists.** Don't describe planned features as implemented.
- **Evidence over adjectives.** Let code, tests, and deployments speak for themselves.
- **Scale with complexity.** Small projects get small documentation.
- **Optimize for the reader.** Recruiters, clients, and contributors scan — make scanning effective.

See [USAGE.md](USAGE.md) for the complete standard, decision criteria, and AI agent guardrails.

## License

[MIT](LICENSE)
