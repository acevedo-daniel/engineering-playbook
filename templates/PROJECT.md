<!--
TEMPLATE CONTRACT
Target: /docs/PROJECT.md
Activation: create only when product/domain scope needs a durable source of truth.
Mode: create-or-update
Responsibility: what the project is, why it exists, what belongs in scope, and which product/domain rules must remain true.
Sources: current implementation, product requirements, domain models, tests, accepted decisions.
Rules:
- State business rules, not their technical implementation mechanisms.
- Do not duplicate architecture, setup, endpoint catalogs, or deployment detail.
- Delete sections that do not apply.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Project

> {{ONE_LINE_DESCRIPTION_OF_THIS_DOCUMENT}}

## Product

{{WHAT_THE_SOFTWARE_IS, WHO_IT_IS_FOR, AND ITS_CORE PURPOSE.}}

## Problem

{{THE_REAL_PROBLEM_OR_WORKFLOW_THE_PROJECT_ADDRESSES.}}

<!-- OPTIONAL: Include when distinct actors/audiences matter. -->
## Actors

| Actor | Capabilities / responsibility |
| --- | --- |
| {{ACTOR}} | {{WHAT_THEY_CAN_DO}} |

## Scope

### In scope

- {{IMPLEMENTED_SCOPE_ITEM}}
- {{IMPLEMENTED_SCOPE_ITEM}}
- {{IMPLEMENTED_SCOPE_ITEM}}

### Out of scope

- {{EXPLICIT_NON_GOAL}}
- {{EXPLICIT_NON_GOAL}}

<!-- OPTIONAL: Include when end-to-end workflows clarify product behavior. -->
## Core workflows

### {{WORKFLOW_NAME}}

```text
{{USER_OR_SYSTEM_FLOW}}
```

<!-- OPTIONAL: Include only when the project has meaningful domain concepts/entities. -->
## Domain model

### {{DOMAIN_CONCEPT}}

{{IDENTITY, OWNERSHIP, LIFECYCLE, OR SEMANTIC_MEANING.}}

<!-- OPTIONAL: Include only when state transitions are meaningful. -->
```text
{{STATE_TRANSITIONS}}
```

<!-- OPTIONAL: Include when durable rules constrain implementation. Describe WHAT must stay true, not HOW the database/framework enforces it. -->
## Business rules

- {{DURABLE_PRODUCT_OR_DOMAIN_RULE}}
- {{DURABLE_PRODUCT_OR_DOMAIN_RULE}}
- {{DURABLE_PRODUCT_OR_DOMAIN_RULE}}

<!-- OPTIONAL: Include deliberate current limitations that materially affect users or maintainers. -->
## Current limitations

- {{VERIFIED_LIMITATION}}

<!-- OPTIONAL: Include when origin/context matters, especially academic/team/client history. -->
## Provenance

{{CONCISE_HONEST_PROJECT_ORIGIN_AND_CURRENT_OWNERSHIP_CONTEXT}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{RELATIVE_PATH}})
