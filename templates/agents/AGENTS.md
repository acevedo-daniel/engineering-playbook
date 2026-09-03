<!--
TEMPLATE — AGENTS.md
Place: /AGENTS.md (root)
When: the project uses AI coding agents (Gemini, Copilot, Windsurf, Cursor, etc.)
Purpose: give agents the context they need to produce correct, consistent code.
Rules:
- Keep it factual and verifiable against the codebase.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# {{PROJECT_NAME}} — Agent Instructions

## Project overview

{{WHAT_THE_PROJECT_IS_AND_ITS_CORE_PURPOSE. ONE_TO_TWO_SENTENCES.}}

## Technology stack

- **Runtime:** {{e.g., Node.js 24, Python 3.13}}
- **Framework:** {{e.g., Next.js 15 (App Router), FastAPI}}
- **Language:** {{e.g., TypeScript (strict mode)}}
- **Database:** {{e.g., PostgreSQL via Drizzle ORM}}
- **Package manager:** {{e.g., pnpm 10}}

## Architecture

```text
{{HIGH_LEVEL_COMPONENT_FLOW}}
```

{{BRIEF_BOUNDARY_DESCRIPTION}}

## Code conventions

- {{e.g., Use named exports, no default exports.}}
- {{e.g., Prefer server components; use 'use client' only when necessary.}}
- {{e.g., Colocate tests next to source files as *.test.ts.}}
- {{e.g., Use Zod for all runtime validation.}}
- {{e.g., Prefer explicit return types on exported functions.}}

## File structure

| Path | Contains |
| --- | --- |
| `{{PATH}}` | {{DESCRIPTION}} |

## Commands

| Task | Command |
| --- | --- |
| Dev server | `{{COMMAND}}` |
| Lint | `{{COMMAND}}` |
| Format | `{{COMMAND}}` |
| Type check | `{{COMMAND}}` |
| Test | `{{COMMAND}}` |
| Build | `{{COMMAND}}` |

<!-- OPTIONAL: Database — include only when the project uses a database. -->
## Database

- **ORM:** {{e.g., Drizzle ORM}}
- **Migrations:** `{{MIGRATION_COMMAND}}`
- **Seed:** `{{SEED_COMMAND}}`
- **Schema location:** `{{SCHEMA_PATH}}`

## Testing expectations

- {{e.g., Unit tests for domain logic and services.}}
- {{e.g., Integration tests run against PostgreSQL.}}
- {{e.g., E2E tests use Playwright.}}
- {{e.g., All tests must pass before committing.}}

## Rules

- Do not modify generated files in `{{GENERATED_PATH}}`.
- Do not add dependencies without justification.
- Do not create files outside the established structure.
- Preserve existing comments and documentation.
- Follow the existing patterns in the codebase.
- When creating design or roadmap docs from templates: be 100% decisive, concrete, and complete; generated specifications are approved and actionable immediately.
