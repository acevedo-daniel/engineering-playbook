<!--
TEMPLATE — AGENTS.md
Place: /AGENTS.md (root)
When: the project uses AI coding agents (Claude Code, Gemini, Antigravity, Copilot, Cursor, etc.)
Purpose: canonical source of truth for agent instructions — project context, architecture, commands, conventions, invariants, and documentation rules.
Rules:
- Canonical source of truth for all AI agents. Tool-specific files (CLAUDE.md, GEMINI.md) point here.
- Language- and stack-agnostic. Fill placeholders with this project's specific conventions.
- Keep it factual and verifiable against the codebase.
- For large repositories or monorepos only, nested AGENTS.md files MAY define local scope; the file closest to the target code takes precedence for local instructions. Small repositories SHOULD keep one root AGENTS.md.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# <FILL: Project Name> — Agent Instructions

## Project overview

<FILL: 1-2 sentences explaining what the project is, its core purpose, and target outcome>

## Instruction scope

Keep the root `AGENTS.md` as the canonical source for project-wide knowledge and rules.

For large repositories or monorepos, nested `AGENTS.md` files MAY be added near specific components when local context genuinely differs. The file with the narrowest scope takes precedence for local instructions affecting its directory and descendants. Nested files SHOULD add only local rules and MUST NOT duplicate the root document.

Small repositories SHOULD keep a single root `AGENTS.md`; do not introduce nested instruction files unless the repository has a real scope boundary that needs them.

## Technology stack

- **Language / Runtime:** <FILL: primary language and runtime version>
- **Framework:** <FILL: core framework or libraries>
- **Data persistence:** <FILL: database or storage layer, or delete if not applicable>
- **Build / Package manager:** <FILL: build tool or package manager>

## Architecture

```text
<FILL: high-level component and data flow topology>
```

<FILL: 1-2 sentences clarifying boundaries and subsystem interactions>

## Key paths

- Source: `<FILL: src/ or app/ path>`
- Tests: `<FILL: tests/ path>`
- Config: `<FILL: configuration file paths>`

## Code conventions

- <FILL: organizational or module conventions>
- <FILL: naming and code style conventions>
- <FILL: error handling and validation standards>
- <FILL: type safety or linting rules>

## File structure

| Path | Contains |
| --- | --- |
| `<FILL: path/>` | <FILL: description of contents> |

## Commands

| Task | Command |
| --- | --- |
| Dev server | `<FILL: dev server command>` |
| Lint | `<FILL: lint command>` |
| Format | `<FILL: format command>` |
| Type check | `<FILL: typecheck command>` |
| Test | `<FILL: test command>` |
| Build | `<FILL: build command>` |

<!-- <OPTIONAL: Data storage & migrations — include only when project uses persistent storage> -->
## Data storage & migrations

- **Engine:** <FILL: database or storage engine>
- **Migrations:** `<FILL: migration execution command>`
- **Seed:** `<FILL: seed command>`
- **Schema location:** `<FILL: path to schema definition>`

## Testing expectations

- <FILL: unit test expectations and runner>
- <FILL: integration or end-to-end expectations>
- <FILL: verification criteria required before committing>
- Test the correct boundary: `Unit → Integration → E2E`. Do not use E2E when a unit or integration test verifies the behavior more simply.
- Local validation commands must match CI checks (`format`, `lint`, `typecheck`, `test`, `build`). Never push unverified code.

## Rules and invariants

- Do not modify generated files in `<FILL: generated files path>`.
- Do not add dependencies without justification; maintain locked dependencies in lockfiles.
- Never write tests that connect to production databases, external production APIs, or rely on non-deterministic data.
- Prefer the established structure. Change it when the approved task or architecture materially benefits from the change.
- Preserve accurate knowledge; update or remove stale comments and documentation.
- Follow the existing idiomatic patterns in the codebase.
- **Evidence Mode (Current State):** `README`, `PROJECT`, `ARCHITECTURE`, `DEVELOPMENT`, `TESTING`, `DEPLOYMENT` describe actual repository reality; source code and runtime config are the supreme authority.
- **Decision Mode (Target State):** `DEVELOPMENT-ROADMAP`, `PROJECT-DESIGN`, `UI-SPEC`, `GITHUB-RULESET-STANDARD` describe approved future reality; specifications are the supreme authority and command the transformation of existing code during reworks/features.
- **UI implementation scope:** consume ONLY Layer 3 (`PROJECT-DESIGN.md` and `UI-SPEC.md`). Never load or read `INFORME-MAESTRO-DIRECCION-VISUAL.md` during coding.
- **CI Gate contract:** every repository protecting `main` exposes a single required `CI Gate` check that gates pull requests.
