<!--
TEMPLATE — ARCHITECTURE.md
Place: /docs/ARCHITECTURE.md
When: the project has meaningful component boundaries, public surface, data flow, or technical invariants.
Rules:
- Describe the architecture that exists, not aspirational patterns.
- Do not document every class or file.
- Include only the zoom levels that clarify this repository (system context, containers, components); a library or CLI often needs only Summary and Components.
- Use a diagram only when it is clearer than a table or two sentences. Draw it in Mermaid without hardcoded colors (style, classDef, fill, or theme overrides) so GitHub light and dark themes stay legible.
- Label each diagram box with its responsibility and technology, and each arrow with its action and protocol.
- Keep hosting platforms, CI pipelines, and rollback procedures in docs/DEPLOYMENT.md.
- Record a significant, durable, costly-to-reverse decision as an ADR in docs/adr/; keep routine trade-offs in this document.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# <FILL: Project Name> — Architecture

> How the system is structured, how it behaves at runtime, and why.

## Summary

<FILL: system shape, primary responsibility, and top-level boundaries in two to four sentences>

<!-- <OPTIONAL: include when users, roles, or external systems interact across the system boundary> -->
## System context

<!-- <OPTIONAL: include when a diagram is clearer than the table> -->
```mermaid
<FILL: flowchart of actors, the system as one box, and external systems; label arrows with action and protocol>
```

| Actor or external system | Kind                                 | Interaction                                       |
| ------------------------ | ------------------------------------ | ------------------------------------------------- |
| <FILL: name>             | <FILL: user role or external system> | <FILL: what it exchanges and over which protocol> |

<!-- <OPTIONAL: include when the system has two or more separately runnable or deployable units; keep hosting platforms and release ops in docs/DEPLOYMENT.md> -->
## Containers

| Container           | Technology            | Responsibility              | Communicates via                       |
| ------------------- | --------------------- | --------------------------- | -------------------------------------- |
| `<FILL: unit name>` | <FILL: runtime/stack> | <FILL: core responsibility> | <FILL: protocol and counterpart units> |

<!-- <OPTIONAL: include when internal subsystems have strict boundaries, or to map public API surface and module dependencies in a library or CLI> -->
## Components

| Component                                 | Owns                        | Boundary                                  |
| ----------------------------------------- | --------------------------- | ----------------------------------------- |
| `<FILL: module, package, or entry point>` | <FILL: core responsibility> | <FILL: what it must not own or depend on> |

<!-- <OPTIONAL: include for 1-3 critical runtime or data flows not obvious from static structure> -->
## Key flows

### <FILL: flow name>

<FILL: trigger and outcome in one sentence>

1. <FILL: actor or component, its action, and the protocol used>
2. <FILL: next step, including what happens when it fails>

<!-- <OPTIONAL: include when storage architecture or data consistency rules require documentation> -->
## Data and persistence

<FILL: data ownership, store roles, schema and migration model, consistency and retention rules>

<!-- <OPTIONAL: include when auth, authorization, untrusted input boundaries, or external failure isolation matter> -->
## Security and trust boundaries

- **<FILL: boundary name>:** <FILL: what crosses it, how it is authenticated, authorized, or validated, and how failures on the other side are contained>

<!-- <OPTIONAL: include when the system has non-negotiable technical constraints> -->
## Invariants

- **<FILL: invariant name>:** <FILL: condition that must remain true across all operations>

<!-- <OPTIONAL: include key architectural decisions and trade-offs; link docs/adr/ when separate ADRs exist> -->
## Decisions and trade-offs

### <FILL: decision title>

- **Chosen:** <FILL: what was chosen and why it fits this system>
- **Rejected:** <FILL: the main alternative and why it was not chosen>
- **Cost:** <FILL: operational cost or limitation accepted>

<!-- <OPTIONAL: include when docs/adr/ holds separate ADRs> -->
### Architecture decision records

- [<FILL: NNNN. Decision title>](adr/<FILL: NNNN-slug>.md)

<!-- <OPTIONAL: include when related documents exist; list only those> -->
## Related documentation

- [<FILL: Document Name>](<FILL: relative path>)
