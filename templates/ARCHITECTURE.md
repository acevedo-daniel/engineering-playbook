<!--
TEMPLATE CONTRACT
Target: /docs/ARCHITECTURE.md
Activation: create only when the project has meaningful component boundaries, data/integration flow, or technical invariants.
Mode: create-or-update
Responsibility: system structure, boundaries, dependency direction, data ownership, integrations/contracts, invariants, and trade-offs.
Sources: source tree/imports, manifests, database/schema, API/events, CI/deployment topology, accepted ADRs.
Rules:
- Describe the architecture that exists.
- Do not impose controller/service/repository, DDD, clean architecture, CQRS, microservices, or any other pattern unless verified in code.
- Do not document every class/file.
- Delete sections that do not apply.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Architecture

> {{ONE_LINE_ARCHITECTURE_DOCUMENT_PURPOSE}}

## Summary

{{CONCISE_DESCRIPTION_OF_THE_SYSTEM_SHAPE_AND_PRIMARY_BOUNDARIES.}}

<!-- OPTIONAL: Use Mermaid or text only when it clarifies the topology. -->
```text
{{HIGH_LEVEL_TOPOLOGY_OR_COMPONENT_FLOW}}
```

<!-- OPTIONAL: Include when there are meaningful components/workspaces/modules. -->
## Component boundaries

| Component / area | Owns | Must not own / boundary |
| --- | --- | --- |
| `{{AREA}}` | {{RESPONSIBILITIES}} | {{BOUNDARY_IF_MEANINGFUL}} |

<!-- OPTIONAL: Describe verified internal structure only if it materially guides future changes. -->
## {{COMPONENT_OR_LAYER}} structure

{{ACTUAL_DEPENDENCY_OR_REQUEST_FLOW}}

<!-- OPTIONAL: Include when persistent state is important. -->
## Data and persistence

{{DATA_OWNERSHIP, DATABASE/STORE_ROLE, MIGRATION_MODEL, IMPORTANT_CONSISTENCY_RULES.}}

<!-- OPTIONAL: Include when APIs, events, generated clients, webhooks, queues, or external services create a meaningful boundary. -->
## Integration / contract flow

```text
{{VERIFIED_CONTRACT_OR_INTEGRATION_FLOW}}
```

{{HOW_DRIFT, COMPATIBILITY, OR_FAILURE_IS_HANDLED_IF_RELEVANT.}}

<!-- OPTIONAL: Include for a browser/client application when its state boundaries matter. -->
## Client architecture

- **{{STATE_OR_RENDERING_CONCERN}}:** {{VERIFIED_APPROACH}}
- **{{STATE_OR_RENDERING_CONCERN}}:** {{VERIFIED_APPROACH}}

<!-- OPTIONAL: High-level hosted topology belongs here only when it helps explain system boundaries. Detailed release steps belong in DEPLOYMENT.md. -->
## Hosted topology

{{CONCISE_HOSTED_COMPONENT_BOUNDARIES}}

## Invariants

- **{{INVARIANT}}:** {{WHAT_MUST_REMAIN_TRUE_TECHNICALLY}}
- **{{INVARIANT}}:** {{WHAT_MUST_REMAIN_TRUE_TECHNICALLY}}

## Trade-offs

### {{TRADE_OFF_TITLE}}

{{WHAT_WAS_CHOSEN, WHY_IT_IS_ACCEPTABLE_NOW, AND ITS_COST/LIMITATION.}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{RELATIVE_PATH}})
