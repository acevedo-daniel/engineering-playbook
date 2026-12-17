# Documentation standards

Load this reference from `apply-playbook` when choosing which documents a project needs, where they live, and how they should read. It applies to bootstrap and to sync/audit. Each template's `Place:` and `When:` header stays the per-document authority; this reference explains how the set fits together.

## 1. Canonical layout

New projects use these locations:

| Location      | Documents                                                                                                                             |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| Root          | `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `CODE_OF_CONDUCT.md`, `LICENSE` |
| `docs/`       | `PROJECT.md`, `ARCHITECTURE.md`, `DEVELOPMENT.md`, `TESTING.md`, `DEPLOYMENT.md`, `DEVELOPMENT-ROADMAP.md`, `adr/NNNN-<slug>.md`      |
| `design/`     | `DESIGN.md`, `UI-SPEC.md`, `ui-spec/<view>.md`, `references/NN-<name>.png`                                                            |
| `.github/`    | `pull_request_template.md`, `ISSUE_TEMPLATE/*`                                                                                        |
| `local-docs/` | Git-ignored working files: plans, issue drafts, kept notes, and scratch output; never linked from tracked files                       |

- The layout says where a document goes once it is justified; it never makes a document required. Create a document only when the matrix below and its template's `When:` condition both hold.
- `CONTRIBUTING.md`, `SECURITY.md`, and `CODE_OF_CONDUCT.md` may live under `.github/` when the project keeps community files there.
- In an existing repository, valid documentation at another path stays where it is. Audits classify it `RETAIN` or `UPDATE` in place; they never propose moving, renaming, or merging documents only to match this layout. Propose a migration only for concrete drift, a broken contract (for example, a link or tool that expects the canonical path), or an explicit user request, and never perform it automatically.

## 2. Project archetypes

Pick the archetype from observable signals, not from how the project describes itself:

| Archetype             | Observable signals                                                                             |
| --------------------- | ---------------------------------------------------------------------------------------------- |
| Web / full-stack app  | A UI framework or rendered views, routes or pages, and usually a hosted deployment             |
| Backend API / service | A server entrypoint, HTTP, RPC, or queue handlers, persistence, and a hosted runtime           |
| Library / SDK         | A package manifest exporting a public API, published or meant to be published to a registry    |
| CLI / tool            | An executable entrypoint (`bin`, console script, or compiled binary) users run directly        |
| Knowledge / playbook  | Mostly Markdown or configuration content, with scripts that only validate or sync that content |

A repository that combines archetypes (for example, a monorepo with an API and a web client, or a library that ships a CLI) takes the union of the rows each part triggers.

### Document selection matrix

- **Required:** create it for every project of that archetype.
- **Conditional:** create it only when the trigger is observable in the repository or its hosting.
- **Optional:** create it only when the owner asks or an existing document cannot hold the content.
- **N/A:** the typical project of that archetype has no trigger. When a specific project does show the trigger (for example, a CLI that also runs a hosted service), treat the cell as Conditional.

| Document                                           | Web / full-stack | Backend API | Library / SDK | CLI / tool  | Knowledge   | Conditional trigger                                                                                                                                                        |
| -------------------------------------------------- | ---------------- | ----------- | ------------- | ----------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `README.md`                                        | Required         | Required    | Required      | Required    | Required    | -                                                                                                                                                                          |
| `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`              | Conditional      | Conditional | Conditional   | Conditional | Conditional | Coding agents maintain the repository; agent files only for agents in use                                                                                                  |
| `LICENSE`                                          | Conditional      | Conditional | Required      | Conditional | Conditional | The code or content is public or distributed to others                                                                                                                     |
| `CONTRIBUTING.md`                                  | Conditional      | Conditional | Conditional   | Conditional | Conditional | The repository accepts external contributions                                                                                                                              |
| `SECURITY.md`                                      | Conditional      | Conditional | Conditional   | Conditional | Optional    | Public or distributed code and a verified private reporting channel exists                                                                                                 |
| `CHANGELOG.md`                                     | Optional         | Conditional | Conditional   | Conditional | Optional    | Versions or releases are published for consumers                                                                                                                           |
| `CODE_OF_CONDUCT.md`                               | Conditional      | Conditional | Conditional   | Conditional | Conditional | The repository is public and welcomes community participation                                                                                                              |
| `docs/PROJECT.md`                                  | Conditional      | Conditional | Optional      | Optional    | N/A         | Product or domain rules outgrow the README                                                                                                                                 |
| `docs/ARCHITECTURE.md`                             | Conditional      | Conditional | Conditional   | Conditional | Optional    | Component boundaries, public surface, data flow, or invariants are not obvious                                                                                             |
| `docs/DEVELOPMENT.md`                              | Conditional      | Conditional | Conditional   | Conditional | Optional    | Local setup or workflow is too detailed for the README                                                                                                                     |
| `docs/TESTING.md`                                  | Conditional      | Conditional | Conditional   | Conditional | Optional    | Several test layers, special test data, or release gates exist                                                                                                             |
| `docs/DEPLOYMENT.md`                               | Conditional      | Conditional | N/A           | N/A         | N/A         | Hosted infrastructure with non-trivial configuration, sequencing, or migrations                                                                                            |
| `docs/DEVELOPMENT-ROADMAP.md`                      | Conditional      | Conditional | Conditional   | Conditional | Conditional | Multi-phase direction needs sequencing and exit criteria                                                                                                                   |
| `docs/adr/NNNN-<slug>.md`                          | Conditional      | Conditional | Conditional   | Conditional | Conditional | A decision is significant, durable, and costly or risky to reverse                                                                                                         |
| `design/DESIGN.md`                                 | Required         | N/A         | N/A           | Conditional | N/A         | The product has a visual user interface, including a full-screen terminal UI                                                                                               |
| `design/UI-SPEC.md`                                | Conditional      | N/A         | N/A           | Conditional | N/A         | The product has more than one view whose content order or states are not obvious, or the project is greenfield or a redesign with a multi-step flow or more than one route |
| `.github/pull_request_template.md`                 | Conditional      | Conditional | Conditional   | Conditional | Conditional | Changes are delivered through GitHub pull requests                                                                                                                         |
| `.github/ISSUE_TEMPLATE/` bug, feature, and config | Conditional      | Conditional | Conditional   | Conditional | Conditional | The repository accepts issues from people outside the maintainers                                                                                                          |
| `.github/ISSUE_TEMPLATE/task.yml`                  | Conditional      | Conditional | Conditional   | Conditional | Conditional | `AGENTS.md` defines a `Delegation` section                                                                                                                                 |

An ADR answers decision significance, not decision count. Write one when a choice shapes the system for a long time and undoing it would cost real migration work or risk; keep routine or easily reversed trade-offs inline in `docs/ARCHITECTURE.md`. Never require a minimum or maximum number of ADRs.

## 3. Reader intent

Each document serves one dominant reader need. Use this to decide where content belongs and how it is written:

| Reader need                    | Documents                                             | Writing style                                                 |
| ------------------------------ | ----------------------------------------------------- | ------------------------------------------------------------- |
| Get oriented and start quickly | `README`                                              | Outcome first, shortest working path, links onward            |
| Complete a specific task       | `DEVELOPMENT`, `DEPLOYMENT`                           | Ordered steps with real commands and a visible success signal |
| Look up an exact fact          | `AGENTS`, `TESTING`, `CHANGELOG`, `DESIGN`, `UI-SPEC` | Tables and lists, consistent structure, no narrative          |
| Understand why it is this way  | `PROJECT`, `ARCHITECTURE`, ADRs                       | Context, constraints, alternatives, and consequences          |

- Keep each section in one mode: a how-to step does not stop to explain design history, and an explanation does not hide setup commands.
- Do not split a small repository into separate tutorial, how-to, reference, and explanation folders. Split a document only when it serves two different readers and has outgrown one file.

## 4. Architecture views and diagrams

- Describe architecture at the zoom levels that help this repository, and skip the rest:
  - **Context:** the system as one box, with its users, roles, and external systems.
  - **Containers:** separately runnable or deployable units (apps, services, databases, workers) and how they talk.
  - **Components:** the major internal modules of one container, or the public surface and module dependencies of a library or CLI.
  - Never hand-maintain code-level diagrams; the source is the authority at that depth.
- Use a diagram only when it is clearer than a table or two sentences. A linear flow or fewer than four elements usually reads better as a list or table.
- Draw diagrams in Mermaid so they live in version control and render on GitHub. Do not hardcode colors (`style`, `classDef`, `fill`, or theme overrides) so both light and dark themes stay legible.
- Label each box with its responsibility and technology, and each arrow with the action and protocol:

```mermaid
flowchart LR
  user([Customer]) -->|places orders via HTTPS| web[Web app<br/>Next.js]
  web -->|reads and writes via SQL| db[(Orders database<br/>PostgreSQL)]
```

- Keep hosting platforms, CI pipelines, and rollback procedures in `docs/DEPLOYMENT.md`, not in architecture views.

## 5. Writing quality

- State the audience and prerequisites at the top of any guide that assumes tools, access, or prior knowledge.
- Give consumers of a library, SDK, CLI, or API a minimal runnable example and its expected output.
- End every setup path with an observable verification signal (a command that passes, a version that prints, or an endpoint that responds).
- Document only commands that exist in the project's manifests or scripts. `AGENTS.md` is the command reference for coding agents; `docs/DEVELOPMENT.md` carries the human day-one path (setup, run locally, verify) and links to `AGENTS.md` for the rest. When both exist, their shared commands must match.
- Write `alt` text that says what an image proves, not what it is called.
- Add a glossary when a domain term means different things across code, docs, or users.
- Add troubleshooting entries only for failures actually observed in this project, each as symptom, cause, and fix.
- Do not write a manual table of contents; GitHub renders a document outline from the headings.
- Define each shared concept once in its canonical owner document and link to it from other pages instead of re-explaining it with drifting wording.
- Describe the system in its current state and keep the history of replaced or removed behavior in Git and `CHANGELOG.md`, except in documents whose purpose is history or transition, such as ADRs, migration or upgrade guides, and deprecation notices.
- In reference entries and capability descriptions, document behavior a reader cannot infer from the name or signature alone (failure modes, limits, units, or caveats) instead of restating the signature in prose.
- Reserve admonition callouts for the few warnings a reader must not miss, not routine steps.
- Include project statistics, planned work, or competitor comparisons only when they are real and sourced; link planned work to its tracking issue or `docs/DEVELOPMENT-ROADMAP.md`.
