# Project Documentation Standard

> Adaptive documentation standard for small-team and solo software projects.

## Purpose

This standard exists to produce documentation that is:

- accurate enough to guide development;
- concise enough to maintain;
- clear enough for recruiters, clients, contributors, and future maintainers;
- consistent across projects without making different projects look artificially identical.

The standard is intentionally lightweight. It is not an enterprise documentation framework.

## Core rule

> Create only documentation that has a clear and distinct responsibility in the current project. If the information fits cleanly in an existing document, do not create another file.

Templates are starting structures, not checklists that must be fully materialized.

## Source of truth

When documentation and implementation disagree, verify the implementation before writing.

Use this evidence order:

1. current source code and runtime configuration;
2. manifests, lockfiles, schema/migrations, environment examples, and deployment configuration;
3. tests and CI workflows;
4. verified deployed behavior when it can be checked safely;
5. current project documentation;
6. historical notes and plans;
7. template defaults and assumptions.

Templates never override the project.

## Working principles

1. **Inspect before writing.** Read the repository before creating or changing documentation.
2. **Document the current system.** Do not describe planned features as implemented.
3. **Preserve verified knowledge.** Keep accurate domain rules, constraints, and project-specific rationale.
4. **Update in place.** Do not create `README-new.md`, `ARCHITECTURE-v2.md`, or similar parallel versions.
5. **One concern per document.** Put each fact in its natural source of truth and link instead of duplicating it.
6. **Evidence over adjectives.** Prefer concrete implementation and verification details over claims such as “production-grade”, “enterprise-ready”, or “highly scalable”.
7. **No architecture by aspiration.** Do not introduce DDD, CQRS, clean architecture, microservices, repositories, queues, caches, or other patterns in documentation unless the project actually uses them.
8. **Keep commands executable.** Setup, test, build, migration, and deployment commands must match the repository.
9. **Keep links real.** Link only to files and URLs that exist and are intended to remain active.
10. **Scale documentation with complexity.** Small projects should have small documentation sets.

## Document selection

### Always

#### `README.md`

Every public or shared repository needs an entry point.

For a portfolio project, the README also acts as the presentation layer: it should explain the product quickly and surface the strongest engineering evidence.

### Create when justified

#### `docs/PROJECT.md`

Create when the project has meaningful product/domain scope that benefits from a durable source of truth, such as:

- multiple actors or user types;
- non-trivial workflows;
- business/domain rules;
- important in-scope/out-of-scope boundaries;
- product constraints that code structure alone does not explain.

Do not create it for a tiny library, script, exercise, or utility when the README can explain the entire purpose clearly.

#### `docs/ARCHITECTURE.md`

Create when the system has meaningful technical structure, such as:

- multiple components or deployable units;
- important dependency boundaries;
- persistent data ownership;
- external integrations;
- contract or event flows;
- architectural invariants or trade-offs.

Do not create it only to restate the directory tree.

#### `docs/DEVELOPMENT.md`

Create when local setup or developer workflow is too detailed for a concise README.

Typical triggers:

- environment files;
- containers or local services;
- migrations/seeding;
- multiple workspaces;
- non-obvious generated artifacts;
- substantial command/workflow conventions.

#### `docs/TESTING.md`

Create when testing has meaningful structure beyond a single obvious command.

Typical triggers:

- multiple test layers;
- special databases/containers;
- E2E or smoke tests;
- contract verification;
- enforced coverage;
- CI/release gates.

#### `docs/DEPLOYMENT.md`

Create when the software is actually deployed or deployment knowledge is non-trivial.

Typical triggers:

- multiple hosted components;
- environment/secrets boundaries;
- database migrations;
- release sequencing;
- platform manifests;
- health/smoke verification.

### Exceptional / conditional

#### `docs/OPERATIONS.md`

Create only when a live system requires recurring operational knowledge that is not adequately covered by deployment documentation:

- incident runbooks;
- background-job operations;
- log/metric inspection;
- backup/restore procedures;
- scheduled maintenance.

A deployed portfolio app does not automatically need an operations runbook.

#### `SECURITY.md`

Create only when there is a real security-policy purpose, for example:

- a vulnerability disclosure channel;
- supported-version policy;
- a project-specific security procedure that maintainers/users need to follow.

Security implementation details normally belong in architecture, development, or deployment rather than requiring a standalone file.

#### `docs/adr/<NNN>-<slug>.md`

Create an ADR only for a durable technical decision with meaningful alternatives and meaningful cost to reverse later.

Do not create ADRs for routine library choices, naming, or normal implementation detail.

#### `docs/plans/<NNN>-<slug>.md`

Use a plan as a temporary execution artifact for a complex change.

A plan is not durable product documentation. When the work is complete:

- move lasting product knowledge into `PROJECT.md`;
- move lasting architectural knowledge into `ARCHITECTURE.md`;
- move lasting workflow knowledge into `DEVELOPMENT.md`, `TESTING.md`, or `DEPLOYMENT.md`;
- then remove/archive the plan according to the project's workflow.

## Responsibility boundaries

| Document | Owns | Should not own |
| --- | --- | --- |
| `README.md` | Project identity, proof, strongest capabilities, strongest engineering signals, quick start, doc navigation | Deep domain rules, full architecture, exhaustive environment/deployment detail |
| `PROJECT.md` | Product purpose, actors, scope, workflows, domain concepts, business rules, product limitations | How invariants are technically implemented, detailed setup/deploy instructions |
| `ARCHITECTURE.md` | Components, boundaries, dependency direction, data/integration flow, technical invariants, trade-offs | Product marketing, exhaustive setup commands, operational procedures |
| `DEVELOPMENT.md` | Local setup, local environment, commands, local dependencies, migrations/seeds, contributor workflow | Hosted production configuration and release runbooks |
| `TESTING.md` | Test strategy, layers, data/dependencies, coverage/gates, test commands | Product scope or generic testing theory |
| `DEPLOYMENT.md` | Production topology, configuration boundary, release flow, migrations, validation | Generic cloud advice or hypothetical hosting alternatives |
| `OPERATIONS.md` | Recurring operational runbooks and recovery procedures | Architecture overview or invented SLO/SLA guarantees |
| `SECURITY.md` | Disclosure/support policy and explicit security procedures | Generic lists of controls the project may not implement |

## README standard for portfolio projects

The README is the first screen a recruiter, client, or developer sees. Optimize for both fast scanning and technical credibility.

A strong default order is:

1. project name;
2. one-line factual description;
3. short overview;
4. demo/live proof, if verified;
5. screenshots, if they materially show the product;
6. key capabilities;
7. engineering highlights;
8. high-level architecture, when helpful;
9. technology stack;
10. repository structure, when useful;
11. local development;
12. quality/verification;
13. documentation index.

Every section is conditional except the project identity.

### 60-second rule

The upper part of the README should let someone answer quickly:

- What is this?
- Who is it for?
- What can it do?
- Can I see it working?
- What makes the engineering worth inspecting?

### Engineering highlights

Choose approximately 3–5 verified decisions or properties that explain engineering judgment.

Possible categories include:

- domain/data integrity;
- authorization/security boundaries;
- transaction/concurrency handling;
- contract/schema synchronization;
- background processing;
- performance;
- reliability/failure handling;
- testing strategy;
- deployment/release discipline;
- observability.

Do not force every category into every project.

Bad:

> Uses PostgreSQL, Docker, and CI.

Better:

> Integration tests run against PostgreSQL so persistence-sensitive rules are verified against the same database model used by the application.

### Claims

Avoid self-awarded labels unless they have a concrete, documented meaning.

Prefer:

- “deployed application” over “production-grade platform”;
- “polls every 10 seconds” over “real-time” if it is not actually realtime;
- “serializable transaction protects this check-in invariant” over “eliminates race conditions”;
- “generated client keeps API and web schemas synchronized” over “enterprise contract architecture”.

Let tests, deployment, code structure, and technical decisions demonstrate quality.

## Screenshot standard

Screenshots are optional and belong primarily to user-facing projects.

Default guidance:

- desktop viewport: `1440 × 900`;
- zoom: 100%;
- no browser chrome or DevTools;
- use coherent demo data;
- never expose secrets or sensitive personal data;
- use the same viewport within a project;
- store repository screenshots under `docs/screenshots/`;
- use descriptive lowercase filenames;
- provide useful alt text;
- compress PNG/WebP files.

Typical portfolio project: **2–4 primary screenshots**.

Up to 5 is reasonable when each image proves a distinct important surface or workflow and the README layout remains compact.

Do not include screenshots for backend-only, library, CLI, or infrastructure repositories when they add no meaningful proof.

## Repository presentation

Before treating a portfolio repository as finished, verify:

### Description

Use one factual product sentence.

Avoid:

- “production-grade”;
- “enterprise-ready”;
- “next-generation”;
- long technology lists.

### Homepage

Use the verified live app or meaningful demo when one exists.

### Topics

Use approximately 5–8 relevant technologies or project concepts.

Prefer signal over completeness.

### Social preview

Optional. Use only if it improves repository presentation.

### Provenance

Describe project origin honestly when relevant:

- personal project;
- academic project;
- team project;
- client work;
- open-source contribution.

Origin should provide context, not dominate the current project identity.

For a project that began academically and was later rebuilt, a concise note is enough:

> Started as an academic project and later rebuilt and maintained as a personal application.

Do not imply commercial/client work that did not occur.

## Documentation presentation

For materialized project docs, use a consistent identity:

```md
# Project Name — Architecture

> One-line description of this document's responsibility.
```

Guidelines:

- use sentence-case section headings;
- keep paragraphs short;
- use tables only when structure benefits from them;
- use code blocks for real commands, schemas, or flows;
- use relative links between repository documents;
- list only related docs that actually exist;
- do not add a manual table of contents unless the document genuinely needs it;
- keep public portfolio documentation in clear professional English unless the project's audience requires another language.

Consistency should come from hierarchy and writing discipline, not identical wording across projects.

## Optional-section syntax

Templates use HTML comments such as:

```md
<!-- OPTIONAL: Include only when the project has a verified deployment. -->
```

When materializing a template:

- remove the comment;
- keep the section only if it applies;
- otherwise delete the entire section.

Do not use custom opening/closing template tags inside Markdown tables or prose.

## Updating an existing project

Use this migration workflow:

1. **Inventory**
   - list existing documentation;
   - identify README fragments, specifications, plans, architecture notes, and historical files.

2. **Inspect implementation**
   - manifests/lockfiles;
   - source structure;
   - schemas/migrations;
   - tests;
   - CI;
   - environment examples;
   - deployment configuration.

3. **Map responsibilities**
   - `RETAIN`: already has a clear unique role;
   - `UPDATE`: role is correct but content is stale/incomplete;
   - `MERGE`: useful content belongs in another canonical document;
   - `REMOVE`: obsolete, duplicate, temporary, or unsupported.

4. **Materialize the minimum useful set**
   - do not create every template;
   - create only docs justified by current complexity.

5. **Remove duplication**
   - keep each durable fact in its canonical document;
   - cross-link where another audience needs it.

6. **Verify**
   - commands;
   - internal links;
   - deployment URLs;
   - screenshots;
   - terminology;
   - documented versions/configuration;
   - claims against implementation.

7. **Presentation pass**
   - README first;
   - consistent titles and doc navigation;
   - factual, concise prose.

## AI / coding-agent guardrails

When an AI or coding agent applies this standard:

- do not invent features;
- do not invent architecture;
- do not create documents because a template exists;
- do not replace project-specific terminology with generic SaaS language;
- do not turn implementation details into product claims;
- do not strengthen claims without evidence;
- do not add generic best practices that the project does not use;
- do not add badges, metrics, security controls, backup policies, SLOs, or compliance claims without verification;
- do not silently delete unique historical/project knowledge;
- do not preserve obsolete documentation only because it already exists;
- do not rewrite Git history to hide development tooling or AI assistance;
- do not expose internal agent instructions in the finished public documentation set unless they serve real contributors.

For a weaker agent, prefer deterministic instructions:

> Inspect these exact files, make these exact documentation changes, and do not modify unrelated code.

Do not ask a weak agent to broadly “improve the docs” once the desired structure and facts are already known.

## Final audit

A finished documentation set should pass all of these:

- [ ] README explains the project quickly.
- [ ] Live/demo links are verified or clearly omitted.
- [ ] Screenshots are current and useful when applicable.
- [ ] No unsupported capabilities or marketing claims.
- [ ] `PROJECT.md` contains product/domain truth, not implementation mechanisms.
- [ ] `ARCHITECTURE.md` describes the architecture that actually exists.
- [ ] `DEVELOPMENT.md` reproduces local setup.
- [ ] `TESTING.md` matches real test layers and commands.
- [ ] `DEPLOYMENT.md` matches actual hosted configuration.
- [ ] Optional docs exist only when justified.
- [ ] Cross-links point only to materialized documents.
- [ ] Commands match manifests/scripts.
- [ ] Versions and environment keys are current.
- [ ] No duplicate source of truth.
- [ ] No temporary plans, templates, or internal agent notes remain in the public project unless intentionally retained.
