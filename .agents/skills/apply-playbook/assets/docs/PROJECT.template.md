<!--
TEMPLATE — PROJECT.md
Place: /docs/PROJECT.md
When: product/domain scope needs a durable source of truth beyond the README. For small libraries, CLIs, and tools, keep purpose and scope in the README when it covers both fully.
Rules:
- State business rules, not their technical implementation.
- Do not duplicate architecture, setup, or deployment detail.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# <FILL: Project Name> — Project

> Product purpose, scope, workflows, and business rules.

## Product

<FILL: what the software is, who it is for, and its primary purpose>

## Problem

<FILL: the real-world problem or operational workflow the project addresses>

## Scope

### In scope

- <FILL: implemented capability or feature>
- <FILL: implemented capability or feature>

### Out of scope

- <FILL: explicit non-goal or deferred capability>
- <FILL: explicit non-goal or deferred capability>

<!-- <OPTIONAL: include when distinct user roles or permissions shape product behavior> -->
## Actors and roles

- **<FILL: actor or role>** — <FILL: responsibilities and permissions that affect product behavior>

<!-- <OPTIONAL: include when end-to-end flows clarify product behavior> -->
## Core workflows

### <FILL: workflow name>

```text
<FILL: sequential user or system interaction flow>
```

<!-- <OPTIONAL: include when domain invariants constrain implementation> -->
## Business rules

- <FILL: durable domain rule — describe WHAT must stay true, not technical HOW>

<!-- <OPTIONAL: include when deliberate limitations affect users or maintainers> -->
## Current limitations

- <FILL: verified constraint or boundary condition>

<!-- <OPTIONAL: include when project origin or licensing context matters> -->
## Provenance

<FILL: concise project origin, ownership, or historical context>

<!-- <OPTIONAL: include when domain terminology could be ambiguous across code, docs, or users> -->
## Glossary

| Term                | Definition                                  |
| ------------------- | ------------------------------------------- |
| <FILL: domain term> | <FILL: what the term means in this project> |

<!-- <OPTIONAL: include when related documents exist; list only those> -->
## Related documentation

- [<FILL: Document Name>](<FILL: relative path>)
