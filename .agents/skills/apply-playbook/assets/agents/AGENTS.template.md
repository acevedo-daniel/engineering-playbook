<!--
TEMPLATE — AGENTS.md
Place: /AGENTS.md
Purpose: canonical project-wide instructions for AI coding agents.

Keep this file short. It defines stable repository rules and points agents to the
right sources of truth. Repeated task procedures belong in skills, not in
AGENTS.md.

For large monorepos, nested AGENTS.md files MAY add truly local rules. Do not
repeat the root instructions in nested files.

Remove this comment before use.
-->

# <FILL: Project Name> — Agent Instructions

## Project

<FILL: 1-2 sentences describing the product, repository purpose, and current runtime maturity.>

## Instruction hierarchy

Use this order when instructions overlap:

1. explicit user request;
2. nearest applicable `AGENTS.md`;
3. invoked skill;
4. approved project decision documents;
5. current source, tests, manifests, runtime configuration, and CI for evidence of what exists now.

Do not infer repository workflow from task wording when an explicit rule or skill exists.

## Language boundary

Engineering artifacts are always written in English, including:

- code identifiers and technical comments;
- repository documentation;
- branch names;
- commit messages;
- pull request titles and descriptions;
- squash merge titles and descriptions;
- test names and technical fixtures unless the fixture intentionally represents localized product copy.

User-facing product copy may use the product's configured language. Product language does not change engineering language. When a Delegation section exists, delegated issues use its issue language.

Product language, product locale, and writing register are separate concerns. Product language determines the language of user-facing copy. Locale controls regional behavior and formatting, including dates, numbers, currencies, and related localization behavior. Writing register controls voice, tone, grammatical choices, pronouns, regionalisms, and conversational style. Never infer writing register, pronouns, slang, or regional conversational style from a locale identifier. When an approved project design or copy specification exists, user-facing copy must follow it.

## Planning and delivery boundary

Roadmap labels, phase numbers, task packet numbers, milestone labels, and similar planning metadata are planning-only context.

They may be used to locate work inside planning documents, but do not copy them into repository-facing delivery artifacts. In particular, never generate the word `phase` in branch names, commit subjects, PR titles or bodies, squash messages, tags, filenames, directories, identifiers, or labels unless the user explicitly requests literal roadmap documentation.

Translate planning context into the durable implementation outcome.

## Skills

Use skills for repeated workflows when available:

- Use the `plan-implementation` skill for turning roadmap, phase, milestone, or feature intent into an implementation-ready plan;
- Use the `implement-task` skill for implementing one concrete task from an approved plan, including sequential queued task execution;
- Use the `write-tests` skill for writing, changing, or repairing tests, including flaky or timing-out tests;
- Use the `git-delivery` skill for branches, commits, PRs, and squash merge messages;
- Use the `delegate-task` skill for turning a plan task or ad-hoc request into an issue for a teammate.

Typical workflow:

```text
plan intent
→ use the `plan-implementation` skill
→ create outcome branch with the `git-delivery` skill when requested
→ use the `implement-task` skill for each task
→ commit each completed task with the `git-delivery` skill when requested
→ open the PR with the `git-delivery` skill after the final task when requested
```

A skill owns the procedure and exact output shape for its workflow. Do not recreate a competing format in project documentation.

<!-- <OPTIONAL: include when teammates receive tasks as GitHub issues> -->
## Delegation

- **Issue language:** <FILL: language of delegated issue titles and bodies, e.g. Spanish>
- **Tracker:** <FILL: GitHub Project owner and number, or repository issues only>

Delegated issues are written with the `delegate-task` skill or the Task issue form. If an issue does not match the repository or the next step is unclear, comment on the issue and wait.

## Sources of truth

### Current state / evidence

Current source code, tests, manifests, runtime configuration, and CI are the strongest evidence for what is implemented now.

Public current-state documentation such as `README.md`, `PROJECT.md`, `ARCHITECTURE.md`, `DEVELOPMENT.md`, `TESTING.md`, and `DEPLOYMENT.md` must describe repository reality, not planned capabilities.

### Target state / decisions

Approved target-state documents such as `DEVELOPMENT-ROADMAP.md`, `PROJECT-DESIGN.md`, and `UI-SPEC.md` define intended future outcomes where applicable.

Existing code is the baseline to transform, not proof that the target is already implemented.

Do not create a second source of truth when an existing document already owns the decision.

## Technology and architecture

- **Language / Runtime:** <FILL: language and runtime version>
- **Framework:** <FILL: framework>
- **Persistence:** <OPTIONAL: persistence technology; delete this line if none>
- **Package / Build tooling:** <FILL: package manager and build tool>

Key boundaries:

```text
<FILL: short architecture or directory map>
```

## Key paths

- Source: `<FILL: source path>`
- Tests: `<FILL: test path>`
- Configuration: `<FILL: configuration path>`
- Documentation: `<FILL: documentation path>`

## Commands

| Task | Command |
| --- | --- |
| Verify (mirrors CI Gate) | `<FILL: one command that runs every CI Gate check locally>` |
| Install | `<FILL: install command>` |
| Dev | `<FILL: development command>` |
| Format check | `<OPTIONAL: format check command; delete the row if none>` |
| Lint | `<FILL: lint command>` |
| Type check | `<FILL: type-check command>` |
| Test | `<FILL: test command>` |
| E2E | `<OPTIONAL: E2E command; delete the row if none>` |
| Build | `<FILL: build command>` |
| Screenshots | `<OPTIONAL: command that regenerates README screenshots from deterministic demo data; delete the row if the project has no UI>` |

## Code rules

- <FILL: repository-specific module and ownership conventions>
- <FILL: validation, error handling, type-safety, or architectural invariants>
- Prefer established idiomatic patterns unless an approved change explicitly replaces them.
- Do not modify generated artifacts manually.
- Do not commit secrets, credentials, production data, or personal data.

## Ask before

Stop and ask the user before:

- adding, removing, or upgrading a dependency;
- changing a database schema, migration, or persisted data;
- deleting files, data, or public API surface;
- changing CI workflows, repository settings, or branch protection;
- editing an approved decision document (`DEVELOPMENT-ROADMAP.md`, `PROJECT-DESIGN.md`, `UI-SPEC.md`);
- creating branches, commits, pushes, or pull requests that were not requested.

## Testing rules

- Test the smallest correct boundary: unit → integration → E2E.
- Add or update tests for changed behavior when the repository has that test boundary.
- Never claim a command passed unless it was actually run successfully.
- Local validation commands should match the repository's CI contract.
- Timeouts are budgets set once in test configuration; never add per-test or per-wait timeout overrides. A test that hits its budget has a cause to fix.
- Browser tests interact only after the project's application-readiness signal: <FILL: readiness signal and fixture path, or delete this line when there are no browser tests>.
- CI retries E2E tests at most once; a flaky warning is a defect to fix with the `write-tests` skill, not a pass.
- Run the Verify command before reporting work as done.
- If the same check still fails after two fix attempts, stop and report the command, the failure output, and your hypothesis. Never weaken, skip, or retry a check to make it pass.

## Documentation rules

- Update current-state docs only when implementation makes a new fact true.
- Keep target-state decisions in their existing authoritative documents.
- When a change alters a view listed in UI-SPEC's README screenshot column, regenerate that screenshot with the Screenshots command in the same change.
- Remove stale claims instead of layering contradictory notes.
- `local-docs/` is git-ignored working space for plans, audits, review screenshots, and scratch notes. Tracked documents never link to it.

## Repository delivery

- Use focused, outcome-oriented branches and pull requests.
- Keep one dominant outcome per PR.
- Use the repository's normal protected-branch workflow.
- Keep the default branch runnable after each coherent delivery.
- Follow the `git-delivery` skill for naming and delivery text.
