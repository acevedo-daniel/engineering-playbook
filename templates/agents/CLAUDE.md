<!--
TEMPLATE — CLAUDE.md
Place: /CLAUDE.md (root)
When: the project uses Claude Code as a coding agent.
Purpose: Claude-specific memory and project instructions.
Format: Claude reads this file automatically at the start of each session.
Rules:
- Keep it concise — Claude has limited context window.
- Use imperative directives.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# {{PROJECT_NAME}}

{{ONE_LINE_DESCRIPTION}}

## Stack

{{RUNTIME}}, {{FRAMEWORK}}, {{LANGUAGE}}, {{DATABASE}}, {{PACKAGE_MANAGER}}

## Architecture

```text
{{HIGH_LEVEL_FLOW}}
```

## Key paths

- Source: `{{SRC_PATH}}`
- Tests: `{{TESTS_PATH}}`
- Schema: `{{SCHEMA_PATH}}`
- Config: `{{CONFIG_FILES}}`

## Commands

```bash
{{INSTALL_COMMAND}}         # Install dependencies
{{DEV_COMMAND}}             # Start dev server
{{LINT_COMMAND}}            # Lint
{{FORMAT_COMMAND}}          # Format
{{TYPECHECK_COMMAND}}       # Type check
{{TEST_COMMAND}}            # Run tests
{{BUILD_COMMAND}}           # Production build
```

## Conventions

- {{e.g., Named exports only, no default exports.}}
- {{e.g., Server components by default; 'use client' only when needed.}}
- {{e.g., Colocate tests as *.test.ts next to source.}}
- {{e.g., Validate all inputs with Zod.}}
- {{e.g., Explicit return types on exported functions.}}
- {{e.g., Use absolute imports via @ alias.}}

## Testing

- {{e.g., Unit: Vitest for services and domain logic.}}
- {{e.g., Integration: Vitest against PostgreSQL.}}
- {{e.g., E2E: Playwright for critical workflows.}}
- All checks must pass before commit.

## Documentation

When updating documentation, follow the templates and conventions from the engineering-playbook:
- Use the template section order for consistency.
- When documenting existing code: reflect verified repository facts accurately.
- When generating design or roadmap artifacts: be 100% decisive, concrete, and complete; all generated specifications are approved and ready for execution upon creation.
- Preserve accurate project-specific content and remove stale or duplicated information.

## Do not

- Modify generated files in `{{GENERATED_PATH}}`.
- Add dependencies without justification.
- Create files outside the established structure.
- Remove existing comments or documentation.
- Use `any` type without explicit justification.
- Skip error handling in async operations.
