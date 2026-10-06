# Usage Guide

> How to apply these templates — decision criteria, responsibility boundaries, and guardrails.

## Core rule

> Create only documentation that has a clear and distinct responsibility in the current project. If the information fits cleanly in an existing document, do not create another file.

Templates are starting structures, not checklists to fully materialize.

## When to create each document

| Document | Create when… |
| --- | --- |
| **README** | Always — every project needs an entry point |
| **PROJECT** | Product/domain scope needs a durable source of truth beyond the README |
| **ARCHITECTURE** | The system has meaningful components, boundaries, data flow, or invariants |
| **DEVELOPMENT** | Local setup or workflow is too detailed for the README |
| **TESTING** | Testing has multiple layers, special data, or release gates |
| **DEPLOYMENT** | Real deployment with non-trivial configuration or sequencing |
| **DEVELOPMENT-ROADMAP** | The project needs phase sequencing, scope boundaries, and exit criteria |
| **.gitattributes** | Always — normalizes LF line endings and protects binary files across OSs |
| **.editorconfig** | Always — enforces consistent UTF-8, indentation, and whitespace rules across editors |
| **LICENSE** | Always for public/open-source repositories |
| **SECURITY** | The project needs a vulnerability disclosure policy |
| **CONTRIBUTING** | The repository accepts external contributions |
| **CODE_OF_CONDUCT** | The project is public or community-driven; the template is based on Contributor Covenant 3.0 |
| **CHANGELOG** | The project tracks public versions or releases |
| **Issue templates** | The project accepts external bug reports or feature requests |
| **PR template** | The project has a PR-based workflow |
| **dependabot.yml** | The project uses GitHub Actions or package dependencies and benefits from scheduled, grouped update PRs |
| **AGENTS.md** | The project uses AI coding agents |
| **CLAUDE.md** | The project specifically uses Claude Code |
| **GEMINI.md** | The project specifically uses Gemini / Antigravity |
| **INFORME-MAESTRO** | Foundational research & taste discovery (Layer 1; kept in playbook, never loaded during implementation) |
| **CI-TESTING-STANDARD** | Minimum CI and automated testing structure, verification layers, and CI Gate contract (Layer 2; centralized in playbook, not copied to projects) |
| **GITHUB-RULESET-STANDARD** | Main branch Ruleset, pull request governance, merge policy, and recovery controls (Layer 2; centralized in playbook, not copied to projects) |
| **DESIGN-STANDARD** | Shared operational design principles across multiple projects (Layer 2; centralized in playbook, not copied to projects) |
| **DESIGN-REFERENCES** | Visual references with structured evaluation and extraction (Layer 2; centralized in playbook, not copied to projects) |
| **PROJECT-DESIGN** | Project visual identity and tokens adapting global standards (Layer 3; materialized in project repository) |
| **UI-SPEC** | View-level state, layout, and interaction specifications (Layer 3; materialized in project repository) |
| **ci.yml (workflow)** | The project protects main, runs automated verification gates, or uses GitHub Actions |

## Responsibility boundaries

| Document | Owns | Must not own |
| --- | --- | --- |
| **README** | Identity, proof, capabilities, engineering signals, quick start, navigation | Deep domain rules, full architecture, exhaustive setup |
| **PROJECT** | Product purpose, scope, workflows, business rules | Technical implementation, setup, deployment |
| **ARCHITECTURE** | Components, boundaries, data flow, invariants, trade-offs | Product marketing, setup commands, ops procedures |
| **DEVELOPMENT** | Local setup, environment, commands, database workflow | Production config, release runbooks |
| **TESTING** | Strategy, layers, data/dependencies, commands | Product scope, testing theory |
| **DEPLOYMENT** | Topology, configuration, release flow, migrations | Generic cloud advice, hypothetical hosting |
| **DEVELOPMENT-ROADMAP** | Direction, phase sequencing, scope boundaries, exit criteria | Implementation details, issue tracking, changelog |
| **.gitattributes** | Git line-ending normalization, diff filters, binary protections | Editor-level formatting |
| **.editorconfig** | Editor indentation, UTF-8 charset, whitespace trimming | Git commit policies, git hooks |
| **CI-TESTING-STANDARD** | Global CI architecture, canonical gates (Quality, Tests, Integration, Contract, E2E, Production, Docker, CI Gate), scoped gates grammar (`<Gate> / <Scope>`), reproducible technical checks, and the single `CI Gate` contract | Approval counts, merge methods, bypass policy, branch deletion, or other GitHub governance settings |
| **GITHUB-RULESET-STANDARD** | Active Ruleset for `main`, pull request and review requirements, merge history, required `CI Gate`, branch safety, bypass policy, and post-merge branch cleanup | Test commands, test coverage, CI job implementation, or deployment correctness |
| **dependabot.yml** | Scheduled version updates, ecosystem locations, update grouping, and pull-request limits | CI verification, dependency lock policy, or security incident response |
| **DESIGN-STANDARD** | Global design principles, quality bar, anti-patterns | Product-specific visual identity, component specs |
| **PROJECT-DESIGN** | Product visual direction, color/type/geometry tokens | View-level specs, component implementation |
| **UI-SPEC** | View specs, states, responsive rules, component behavior | Visual direction, global principles |

## Canonical Operating Contract: Evidence Mode vs Decision Mode

All repository documents, templates, and agent interactions operate under one of two canonical modes. The mode may be explicit metadata or may be inferred from the artifact's responsibility.

| Mode | Authority | Target Artifacts | Core Principle |
|---|---|---|---|
| Evidence Mode (mode metadata optional) | **Code is King** | `README`, `PROJECT`, `ARCHITECTURE`, `DEVELOPMENT`, `TESTING`, `DEPLOYMENT` | **Current State.** Reflects actual repository facts. Never document speculative features or non-existent architecture. Verified against code, runtime, and tests. |
| Decision Mode (`mode: decision` when useful for AI execution) | **Specification is King** | `DEVELOPMENT-ROADMAP`, `PROJECT-DESIGN`, `UI-SPEC`, `GITHUB-RULESET-STANDARD` | **Target State.** **Generation IS decision and approval.** Defines the approved target reality. The specification commands the change; existing code is transformed to match it. Never output `<TBD>`, pending statuses, or candidate lists. |

Evidence Mode is governed by `AGENTS.md`, this guide, and the responsibility of the document. Public and operational Evidence documents do not need artificial YAML frontmatter when that responsibility already makes their mode clear.

Decision Mode artifacts MUST declare `mode: decision` explicitly whenever that metadata is useful for AI execution. Decision specifications and operational standards that benefit from machine-readable routing retain the explicit declaration.

The artifact lists above describe the default project-facing responsibilities. Centralized playbook standards MAY also declare an explicit mode when metadata is useful for tooling; this does not require project documents to copy that metadata.

```text
Evidence Mode = current verified reality
Decision Mode = approved target state
```

### Decision Mode Core Rules:
1. **Generation IS decision and approval:** When generating artifacts in `mode: decision`, the AI must be 100% concrete, decisive, and complete. All choices (colors, typography, geometry, wireframes, states, roadmap phases) are approved upon creation.
2. **Existing code is the transformation target:** During reworks or feature development, existing code is *what must be transformed*, not a justification to preserve deprecated patterns or doubt the specification. If `PROJECT-DESIGN.md` eliminates a sidebar, the code must be updated to remove it.
3. **Lean local contracts:** Individual templates and documents do not repeat this full contract. Decision artifacts declare `mode: decision` when that metadata is useful for AI execution. Evidence documents rely on their responsibility and governing files; do not add `mode: evidence` only to make metadata look uniform.
4. **Metadata truthfulness & Git history:** In templates that use frontmatter, declare `status: template`. When materialized for a project, specifications (`PROJECT-DESIGN.md`, `UI-SPEC.md`) become `status: approved`, and execution roadmaps (`DEVELOPMENT-ROADMAP.md`) become `status: active`. Never add YAML metadata to public or operational Evidence documents solely to label their mode. Never include manual `version:` or `last_reviewed:` metadata in project documents; Git commit history is the single source of truth for all revisions and timelines.
5. **Template source naming convention:** Template source files in this playbook use `.template.md` (e.g. `PROJECT.template.md`, `DEVELOPMENT.template.md`, `AGENTS.template.md`). When materialized into a target project, they drop `.template` (e.g. `PROJECT.md`, `AGENTS.md`). Files whose names represent native GitHub conventions (`SECURITY.md`, `LICENSE-MIT`, etc.) retain their canonical names.

### Evidence Mode Core Rules:
1. **Current verified reality:** Evidence documents describe what exists now, verified against source code, runtime configuration, tests, and other authoritative repository facts.
2. **Responsibility defines the mode:** `README`, `PROJECT`, `ARCHITECTURE`, `DEVELOPMENT`, `TESTING`, and `DEPLOYMENT` do not need `mode: evidence` frontmatter when their document responsibility is unambiguous.
3. **Canonical governance:** Evidence Mode remains governed by `AGENTS.md`, `USAGE.md`, and the responsibility of the document. Do not contaminate public documentation with unnecessary YAML.

## README standard for portfolio projects

The README is the first screen a recruiter, client, or developer sees. Optimize for scanning and credibility.

### 60-second rule

The upper half should answer:

- What is this?
- Who is it for?
- What can it do?
- Can I see it working?
- What makes the engineering worth inspecting?

### Engineering highlights

Choose 3–5 verified decisions that show engineering judgment. Let tests, deployment, structure, and decisions demonstrate quality — not adjectives.

**Prefer:**
- "Integration tests run against PostgreSQL" over "production-grade testing"
- "Serializable transaction protects this invariant" over "eliminates race conditions"
- "Generated client keeps schemas synchronized" over "enterprise contract architecture"

### Screenshot standard

- Desktop viewport: `1440 × 900`, zoom 100%, no browser chrome
- Use coherent demo data, never expose secrets
- Store under `docs/screenshots/`, use descriptive filenames
- Compress as WebP, provide useful alt text
- Typical: 2–4 primary screenshots

## Apply checklist

When applying templates to an existing project:

### 1. Inventory

List existing docs, manifests, source structure, tests, CI, and deployment config. Do not modify yet.

### 2. Select documents

Use the "When to create" table above. Do not create a document when it's not justified.

### 3. Map existing docs

Classify each existing document:

- **RETAIN** — already has a clear unique role
- **UPDATE** — role is correct but content is stale
- **MERGE** — useful content belongs in another document
- **REMOVE** — obsolete, duplicate, or temporary

### 4. Materialize

Replace all `<FILL: instruction>` markers with concrete, verified project facts or decisive design specifications. Delete template comments, `<OPTIONAL: condition>` sections that don't apply, and placeholder text.

### 5. Verify

- [ ] Commands match manifests and scripts
- [ ] Internal links point to real files
- [ ] URLs and screenshots are current
- [ ] Versions and environment keys are accurate
- [ ] No invented features, badges, or metrics
- [ ] No duplicate source of truth
- [ ] No unfilled `<FILL:` markers remain

### 6. Polish

- [ ] README explains the project in under 60 seconds
- [ ] Consistent titles (`Project Name — Document`)
- [ ] Factual, concise prose
- [ ] No temporary plans or internal notes in the final set

## Git workflow and delivery standard

Keep delivery linear, verifiable, and free of bureaucratic ceremony:

### 1. Delivery lifecycle

```text
branch → implement → verify → PR → squash merge → delete branch
```

1. **Branch:** Create a focused short-lived branch from latest `main`.
2. **Implement:** Make atomic, cohesive changes focused on one task or feature.
3. **Verify:** Run automated checks locally (lint, format, test, typecheck, build) matching the CI gates defined in `docs/CI-TESTING-STANDARD.md`. Never push unverified code.
4. **Pull request:** Open a concise PR using the PR template (`Summary`, `Changes`, `Verification`, `Risk or notes`, `Checklist`). The repository Ruleset must require a PR, and all technical checks must converge on the single `CI Gate` check before merge.
5. **Squash merge:** Rebase and squash merge into `main` to preserve a clean, linear, bisectable commit history.
6. **Delete branch:** Delete the feature branch immediately after merge; enable GitHub's automatic head-branch deletion for the normal path.

### 2. Branch naming conventions

Use lowercase kebab-case with descriptive prefixes:

| Prefix | Purpose | Example |
|---|---|---|
| `feat/` | New user capability or feature | `feat/auth-session-recovery` |
| `fix/` | Bug fix or regression repair | `fix/dark-mode-table-contrast` |
| `refactor/` | Code or structural reorganization without changing behavior | `refactor/split-dashboard-shell` |
| `docs/` | Documentation additions or revisions | `docs/sync-git-workflow-spec` |
| `chore/` | Tooling, dependencies, or repository maintenance | `chore/update-typescript-config` |

### 3. Commit messages and PR titles

- **Imperative mood:** Use imperative verbs (`Add feature`, `Fix layout bug`, `Refactor state store`), never past tense (`Added`, `Fixed`).
- **Conventional format:** `<type>: <concise description in 72 characters or less>`
- **No punctuation at end:** Omit trailing period.
- **Good:** `feat: add collapsible navigation sidebar`
- **Good:** `fix: resolve mobile gutter overflow in table views`
- **Avoid:** `WIP`, `fixed stuff`, `changes as discussed`, `updates`.

## AI documentation workflow

When an AI agent updates or creates documentation for a project using these templates:

### Creating new docs

1. Read the target template from this playbook.
2. Inspect the project's source code, manifests, tests, CI, and deployment config.
3. Fill the template according to its operating mode: for Evidence documents, use verified repository facts; for Decision documents, derive concrete approved specifications from the requirements, product context, existing constraints, and target state. Do not add mode metadata to Evidence documents unless it is useful for execution.
4. Delete the template contract comment at the top.
5. Delete every optional section that does not apply.
6. Delete every placeholder line that was not filled.
7. Verify all commands, paths, and links against the real project.

### Updating existing docs

1. Read the corresponding template to understand the intended structure and responsibility boundaries.
2. Compare the existing document against the template's section order and scope.
3. Update in place — do not create parallel versions.
4. Preserve project-specific content, terminology, and knowledge that is accurate.
5. Remove content that is stale, duplicated, or outside the document's responsibility.
6. Add missing sections only when the project has real information to fill them.
7. Verify all commands and links still work.

### Cross-project consistency

When running a documentation pass across multiple projects, use the template section order and heading conventions to maintain visual consistency, but let each project's unique content and scope determine which sections appear.

## AI agent operating modes and guardrails

When an AI or coding agent operates in the repository:

### 1. Evidence Mode — Documenting existing code (README, PROJECT, ARCHITECTURE, DEVELOPMENT, TESTING, DEPLOYMENT)
- **Code is king:** Strictly document what actually exists in the repository right now. Verify against code, manifests, tests, and runtime config.
- Do not invent features, architecture, endpoints, or speculative capabilities.
- Do not add badges, metrics, or compliance claims without verification.
- Follow existing codebase patterns.

### 2. Decision Mode — Generating & executing design/planning specs (PROJECT-DESIGN.md, UI-SPEC.md, DEVELOPMENT-ROADMAP.md, GITHUB-RULESET-STANDARD.md)
- **Specification is king:** The target specification defines what must be built or changed.
- **Generation IS decision and approval:** be 100% decisive, concrete, and complete. Never output `<TBD>`, pending statuses, or approval blockers.
- **Target state, not fantasy:** Generating target-state specifications does not authorize inventing fictional business requirements or unprompted modules outside the approved product scope.
- **Transform the code:** When implementing specs, the existing code is *the target of transformation*, not a justification to doubt the specification. If `PROJECT-DESIGN.md` or `UI-SPEC.md` requires removing or redesigning a component, do so boldly according to the spec.

### 3. Execution Scope and Design Precedence
- **Strict design precedence order:** When design decisions disagree, apply this hierarchy:
  1. Explicit current product requirements
  2. `UI-SPEC.md` (authoritative for views, layout, states, and interactions)
  3. `PROJECT-DESIGN.md` (authoritative for visual direction, brand identity, and tokens)
  4. `DESIGN-STANDARD.md` (global quality benchmark and operational principles)
  5. `DESIGN-REFERENCES.md` (inspiration and extracted patterns only)
  6. External inspiration
- **Layer 1 is NEVER loaded during coding:** Never load `INFORME-MAESTRO-DIRECCION-VISUAL.md` into context during implementation tasks. It is Layer 1 foundational research and closed calibration evidence, not an active development input.
- **Consume ONLY Layer 3 for UI coding:** For all UI coding tasks, consume ONLY Layer 3 (`PROJECT-DESIGN.md` for tokens/styling and `UI-SPEC.md` for wireframes/states/interactions). Refer back to Layer 2 (`DESIGN-STANDARD.md`) only when auditing shared quality rules.

### 4. CI & Automated Testing Guardrails
- **Standardize the contract, not the technology:** Configure and maintain conceptual gates (`Quality`, `Tests`, `Integration`, `Contract`, `E2E`, `Production`, `Docker`, `CI Gate`, using `<Gate> / <Scope>` for scoped boundaries) per `docs/CI-TESTING-STANDARD.md`.
- **Test at the lowest viable boundary:** Prefer `Unit → Integration → E2E`. Do not write slow, brittle E2E tests when unit or integration tests verify the logic reliably.
- **Local reproducibility & isolated data:** Never write tests connecting to production databases or external production APIs. Keep test data deterministic; use locked dependencies (`--frozen-lockfile`, `npm ci`, `uv sync --locked`).
- **Single Ruleset check:** Repositories protecting `main` must require exactly the stable `CI Gate` check, never version-specific job names (e.g. `Node 24` or `Python 3.14`). Configure the surrounding merge governance with `docs/GITHUB-RULESET-STANDARD.md`.

## Documentation presentation

- Use sentence-case section headings.
- Keep paragraphs short.
- Use tables when structure benefits from them.
- Use code blocks for real commands and schemas.
- Use relative links between documents.
- List only related docs that actually exist.
- Keep public documentation in clear professional English.

## Text quality and hygiene standards

Every document and source file in the repository must adhere to strict text hygiene:

- **Encoding:** Always UTF-8 without BOM.
- **Line endings:** Strictly LF (`\n`). Windows environments must rely on `.gitattributes` (`* text=auto eol=lf`) to prevent CRLF pollution.
- **Trailing whitespace:** Prohibited. Stripped automatically via `.editorconfig`. Do not rely on invisible trailing spaces for markdown line breaks; use explicit blank lines or `<br>`.
- **Final newline:** Every text file must terminate with a single trailing newline (`\n`).
- **Markdown hierarchy:** Maintain a strict heading sequence (`#` title, `##` section, `###` subsection). Never skip levels (e.g. jumping from `#` directly to `###`).
- **Code fences:** Always specify a language identifier for syntax highlighting (e.g. ````bash`, ````json`, ````css`, ````text`).
- **Typography & punctuation:** Use clean standard ASCII quotes and punctuation in code, config, and technical documentation. Avoid curly quotes (U+201C, U+201D) and unexpected unicode characters. Enforced by CI.
- **Table formatting:** Keep markdown table pipes aligned and clean for easy human inspection in raw diffs.
