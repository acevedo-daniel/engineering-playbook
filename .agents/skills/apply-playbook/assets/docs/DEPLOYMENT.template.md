<!--
TEMPLATE — DEPLOYMENT.md
Place: /docs/DEPLOYMENT.md
When: the project operates hosted infrastructure with non-trivial configuration, sequencing, or migrations. Libraries, CLIs, and tools use this guide only when they operate hosted infrastructure.
Rules:
- Describe the deployment that exists, not hypothetical alternatives.
- Use one Components section and repeat its subsection for each hosted component.
- Never include secret values.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# <FILL: Project Name> — Deployment

> Production topology, configuration, release flow, and rollback.

## Production topology

```text
<FILL: hosted infrastructure topology flow>
```

| Component                | Platform                          | Responsibility                     |
| ------------------------ | --------------------------------- | ---------------------------------- |
| `<FILL: component name>` | <FILL: hosting platform / target> | <FILL: operational responsibility> |

## Release flow

```text
<FILL: release sequence from commit to live environment>
```

<FILL: what CI automates and what triggers deployment>

## Rollback

<FILL: how to return to the previous release, how long it takes, and what cannot be rolled back, such as applied migrations>

<!-- <OPTIONAL: include per hosted component> -->
## Components

### <FILL: Component Name>

- **Config:** `<FILL: manifest / dockerfile / config path>`
- **Build:** `<FILL: build command>`
- **Start:** `<FILL: startup command>`
- **Validation:** <FILL: health check endpoint or verification command>

## Production configuration

| Variable                | Component           | Requirement                        |
| ----------------------- | ------------------- | ---------------------------------- |
| `<FILL: VARIABLE_NAME>` | `<FILL: component>` | <FILL: rule without secret values> |

<!-- <OPTIONAL: include only when production database migrations exist> -->
## Database migrations

```bash
<FILL: production migration command>
```

Safety rules:
- <FILL: pre-deployment backup, rolling migration rule, or backward-compatibility constraint>

<!-- <OPTIONAL: include when deployment has post-release verification> -->
## Validation

```bash
<FILL: smoke test or post-deployment validation command>
```

<FILL: what the validation proves>

<!-- <OPTIONAL: include when logs, metrics, health checks, or alert channels are configured in production> -->
## Observability and health

<FILL: what production signals are available, where operators find them, and where any alerts are routed>

<!-- <OPTIONAL: include when related documents exist; list only those> -->
## Related documentation

- [<FILL: Document Name>](<FILL: relative path>)
