<!--
TEMPLATE — ARCHITECTURE.md
Place: /docs/ARCHITECTURE.md
When: the project has meaningful component boundaries, data flow, or technical invariants.
Rules:
- Describe the architecture that exists, not aspirational patterns.
- Do not document every class or file.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# {{PROJECT_NAME}} — Architecture

> {{ONE_LINE_DOCUMENT_PURPOSE}}

## Summary

{{CONCISE_DESCRIPTION_OF_SYSTEM_SHAPE_AND_BOUNDARIES.}}

<!-- OPTIONAL: Use Mermaid or plain text only when it clarifies the topology. -->
```text
{{HIGH_LEVEL_TOPOLOGY}}
```

<!-- OPTIONAL: Component boundaries — include when there are meaningful modules or areas. -->
## Component boundaries

| Component | Owns | Boundary |
| --- | --- | --- |
| `{{AREA}}` | {{RESPONSIBILITIES}} | {{WHAT_IT_MUST_NOT_OWN}} |

<!-- OPTIONAL: Data — include when persistent state is important. -->
## Data and persistence

{{DATA_OWNERSHIP, STORE_ROLE, MIGRATION_MODEL, CONSISTENCY_RULES.}}

<!-- OPTIONAL: Hosted topology — include when hosting structure helps explain boundaries. -->
## Hosted topology

{{CONCISE_HOSTED_COMPONENT_BOUNDARIES}}

<!-- OPTIONAL: Invariants — include when the system has explicit technical constraints. -->
## Invariants

- **{{INVARIANT}}:** {{WHAT_MUST_REMAIN_TRUE}}
- **{{INVARIANT}}:** {{WHAT_MUST_REMAIN_TRUE}}

## Trade-offs

### {{TRADE_OFF_TITLE}}

{{WHAT_WAS_CHOSEN, WHY_IT_IS_ACCEPTABLE, AND_ITS_COST.}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{PATH}})
