# 📋 Engineering Playbook

> Curated project templates for solo developers and small teams — optimized for 2026.

A minimal, opinionated set of templates that give every new project a professional foundation: documentation, GitHub presence, licensing, and AI agent instructions — without the overhead of enterprise frameworks.

## Quick start

Copy what you need into your project:

```bash
# Core essentials
cp templates/project/README.md   my-project/README.md
cp templates/github/LICENSE-MIT   my-project/LICENSE
cp templates/agents/CLAUDE.md     my-project/CLAUDE.md

# Replace placeholders with your project's real information
```

## What's inside

```text
templates/
├── project/                        Documentation
│   ├── README.md                   Project entry point — the first thing anyone sees
│   ├── PROJECT.md                  Product scope, domain rules, business constraints
│   ├── ARCHITECTURE.md             Components, boundaries, invariants, trade-offs
│   ├── DEVELOPMENT.md              Local setup, commands, database workflow
│   ├── TESTING.md                  Test strategy, layers, CI
│   ├── DEPLOYMENT.md               Hosting topology, release flow, configuration
│   └── DEVELOPMENT-ROADMAP.md      Phase sequencing, scope boundaries, exit criteria
│
├── github/                         GitHub presence & text hygiene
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
│   ├── AGENTS.md                   Generic agent instructions (Copilot, Cursor, etc.)
│   ├── CLAUDE.md                   Claude Code project memory
│   └── GEMINI.md                   Gemini / Antigravity project memory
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

1. **Always copy:** `README.md`, `LICENSE-MIT`, `.gitattributes`, and `.editorconfig`.
2. **Copy if public:** `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`.
3. **Copy if using AI agents:** `CLAUDE.md`, `GEMINI.md`, and/or `AGENTS.md`.
4. **Copy if designing UI:** Design templates (`DESIGN-STANDARD.md`, `DESIGN.md`, `UI-SPEC.md`, etc.).
5. **Copy as needed:** other templates when the project's complexity justifies them.

### Placement guide

| Template | Place in your project |
| --- | --- |
| `README.md` | `/README.md` |
| `PROJECT.md` | `/docs/PROJECT.md` |
| `ARCHITECTURE.md` | `/docs/ARCHITECTURE.md` |
| `DEVELOPMENT.md` | `/docs/DEVELOPMENT.md` |
| `TESTING.md` | `/docs/TESTING.md` |
| `DEPLOYMENT.md` | `/docs/DEPLOYMENT.md` |
| `DEVELOPMENT-ROADMAP.md` | `/docs/DEVELOPMENT-ROADMAP.md` |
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
| `AGENTS.md` | `/AGENTS.md` |
| `CLAUDE.md` | `/CLAUDE.md` |
| `GEMINI.md` | `/GEMINI.md` |
| `DESIGN-STANDARD.md` | `/design/DESIGN-STANDARD.md` |
| `DESIGN-REFERENCES.md` | `/design/DESIGN-REFERENCES.md` |
| `DESIGN.md` | `/design/DESIGN.md` |
| `UI-SPEC.md` | `/design/UI-SPEC.md` |

### Fill the template

Project, GitHub, and agent templates use `{{PLACEHOLDER}}` syntax. Design and roadmap templates use `<FILL>` markers. When filling templates, be decisive and concrete—generated specifications are considered approved and authoritative upon creation. Delete any optional section that doesn't apply.

## Philosophy

- **Create only what has a purpose.** If a document doesn't earn its place, don't create it.
- **Document what exists.** Don't describe planned features as implemented.
- **Evidence over adjectives.** Let code, tests, and deployments speak for themselves.
- **Scale with complexity.** Small projects get small documentation.
- **Optimize for the reader.** Recruiters, clients, and contributors scan — make scanning effective.

See [USAGE.md](USAGE.md) for the complete standard, decision criteria, and AI agent guardrails.

## License

[MIT](templates/github/LICENSE-MIT)
