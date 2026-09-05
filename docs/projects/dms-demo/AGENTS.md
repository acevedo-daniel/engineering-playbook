# DMS — Agent Instructions

## Project overview

DMS is a public portfolio demo of a dental practice operations workspace. It brings appointments, patient records, a treatment catalog, and operational notes together for a single fictional practice (Atelier Dental).

## Technology stack

- **Runtime:** Node.js 24
- **Framework:** Next.js 16 (App Router), React 19
- **Language:** TypeScript (strict mode)
- **Styling:** Tailwind CSS v4 (`@theme inline`), Radix UI primitives, Lucide React
- **Database:** PostgreSQL via Drizzle ORM
- **Authentication:** Better Auth (session-gated demo identity)
- **Package manager:** pnpm 10

## Architecture

```text
Browser -> Next.js App Router -> Better Auth + Zod service layer -> Drizzle ORM -> PostgreSQL
```

The application is a modular monolith: server-rendered routes and route handlers compose focused domain services in `src/lib`, while Drizzle owns PostgreSQL access and SQL migrations.

## Code conventions

- Prefer server components; use `'use client'` only when interactive state or browser APIs require it.
- Use Zod schemas for all runtime input validation and API boundary parsing.
- English is mandatory for versioned code, identifiers, routes, API contracts, tests, documentation, commit messages, and product copy.
- Keep components small, accessible, and aligned with design system roles.
- Use Lucide icons consistently with text labels or accessible ARIA attributes.
- Avoid premature abstraction; do not introduce state libraries or component frameworks without justification.

## File structure

| Path | Contains |
| --- | --- |
| `src/app` | App Router pages, route handlers, metadata, layout, and workspace routes. |
| `src/components` | Product UI components, accessible primitives, sheets, and dialogs. |
| `src/components/ui` | Core headless UI primitives (Button, Dialog, Input, Table, Badge). |
| `src/lib` | Domain services, validation schemas, auth config, and demo helpers. |
| `src/db` | Drizzle database connection, schema definitions, and seed data. |
| `drizzle` | Versioned SQL migrations managed by Drizzle Kit. |
| `tests` | Unit tests (Vitest), integration tests (PostgreSQL), and E2E / accessibility suites (Playwright). |

## Commands

| Task | Command |
| --- | --- |
| Dev server | `pnpm dev` |
| Lint | `pnpm lint` |
| Format | `pnpm format` / `pnpm format:check` |
| Type check | `pnpm typecheck` |
| Unit tests | `pnpm test` |
| Start test DB | `pnpm db:test:up` |
| Integration tests | `pnpm test:integration` |
| E2E tests | `pnpm test:e2e` |
| Stop test DB | `pnpm db:test:down` |
| Production build | `pnpm build` |

## Database

- **ORM:** Drizzle ORM with PostgreSQL (`pg` driver)
- **Schema location:** `src/db/schema.ts`
- **Migrations:** `pnpm db:migrate` (runs `drizzle-kit migrate`)
- **Seed:** `pnpm db:seed` (deterministic fictional dataset)
- **Reset:** `pnpm db:reset` (`db:migrate` + `db:seed`)

## Testing expectations

- Unit tests verify domain logic, date calculations, and service layer rules.
- Integration tests verify PostgreSQL queries, migrations, and transactional behavior.
- E2E tests use Playwright to verify core user workflows and automated WCAG accessibility.
- The test database is isolated from local development via Docker (`compose.test.yaml`).
- All quality checks (`format:check`, `lint`, `typecheck`, tests, `build`) must pass before committing.

## Rules and invariants

- **Privacy boundary:** DMS is a privacy-safe demo. Never add real patient data, client identities, credentials, contact details, or clinical images.
- **Fictional environment:** Keep `.env.example` strictly fictional. Never commit real secrets.
- **Supported scope:** Do not invent unsupported features (billing, payments, clinical charting, insurance, analytics, messaging, multi-practice).
- **Internal planning & AI boundaries:** `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, roadmaps, and design specifications live locally in `docs/` and are excluded via `.gitignore` to prevent leaking internal AI workflows to the public repository.
- **Language consistency:** English is mandatory for code, identifiers, routes, commit messages, and product copy. Do not introduce Spanish names, labels, comments, or routes.
- **Evidence Mode (Current State):** `README.md`, `docs/PROJECT.md` describe actual repository facts; source code and runtime config are the supreme authority.
- **Decision Mode (Target State):** `docs/DEVELOPMENT-ROADMAP.md`, `docs/PROJECT-DESIGN.md`, and `docs/UI-SPEC.md` describe approved future reality; specifications command the transformation of existing code during reworks/features.
- **UI implementation scope:** Consume ONLY Layer 3 (`docs/PROJECT-DESIGN.md` and `docs/UI-SPEC.md`). Never load or read `INFORME-MAESTRO-DIRECCION-VISUAL.md` during coding.
- Follow existing patterns in the codebase and preserve existing documentation integrity.

<!-- BEGIN:nextjs-agent-rules -->

# This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->
