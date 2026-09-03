<!--
TEMPLATE — PROJECT.md
Place: /docs/PROJECT.md
When: product/domain scope needs a durable source of truth beyond the README.
Rules:
- State business rules, not their technical implementation.
- Do not duplicate architecture, setup, or deployment detail.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# {{PROJECT_NAME}} — Project

> {{ONE_LINE_DOCUMENT_PURPOSE}}

## Product

{{WHAT_THE_SOFTWARE_IS, WHO_IT_IS_FOR, AND_ITS_PURPOSE.}}

## Problem

{{THE_REAL_PROBLEM_OR_WORKFLOW_THE_PROJECT_ADDRESSES.}}

## Scope

### In scope

- {{IMPLEMENTED_SCOPE_ITEM}}
- {{IMPLEMENTED_SCOPE_ITEM}}

### Out of scope

- {{EXPLICIT_NON_GOAL}}
- {{EXPLICIT_NON_GOAL}}

<!-- OPTIONAL: Core workflows — include when end-to-end flows clarify product behavior. -->
## Core workflows

### {{WORKFLOW_NAME}}

```text
{{USER_OR_SYSTEM_FLOW}}
```

<!-- OPTIONAL: Business rules — include when durable rules constrain implementation. Describe WHAT must stay true, not HOW. -->
## Business rules

- {{DURABLE_RULE}}
- {{DURABLE_RULE}}

<!-- OPTIONAL: Current limitations — include deliberate limitations that affect users or maintainers. -->
## Current limitations

- {{VERIFIED_LIMITATION}}

<!-- OPTIONAL: Provenance — include when origin/context matters. -->
## Provenance

{{CONCISE_PROJECT_ORIGIN_AND_OWNERSHIP_CONTEXT}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{PATH}})
