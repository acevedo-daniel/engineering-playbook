<!--
TEMPLATE — DEPLOYMENT.md
Place: /docs/DEPLOYMENT.md
When: the project has a real deployment with non-trivial configuration, sequencing, or migrations.
Rules:
- Describe the deployment that exists, not hypothetical alternatives.
- Never include secret values.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# {{PROJECT_NAME}} — Deployment

> {{ONE_LINE_DOCUMENT_PURPOSE}}

## Production topology

```text
{{HOSTED_TOPOLOGY}}
```

| Component | Platform | Responsibility |
| --- | --- | --- |
| {{COMPONENT}} | {{TARGET}} | {{RESPONSIBILITY}} |

## Release flow

```text
{{RELEASE_SEQUENCE}}
```

{{WHAT_CI_DOES_AND_WHAT_TRIGGERS_DEPLOYMENT.}}

<!-- OPTIONAL: Per-component detail — repeat for each hosted component when commands/config are useful. -->
## {{COMPONENT_NAME}}

- **Config:** `{{MANIFEST_PATH}}`
- **Build:** `{{BUILD_COMMAND}}`
- **Start:** `{{START_COMMAND}}`
- **Validation:** {{HEALTH_CHECK}}

## Production configuration

| Variable | Component | Requirement |
| --- | --- | --- |
| `{{NAME}}` | {{COMPONENT}} | {{RULE_WITHOUT_SECRET}} |

<!-- OPTIONAL: Migrations — include only when production schema/data migrations exist. -->
## Database migrations

```bash
{{MIGRATION_COMMAND}}
```

Safety rules:

- {{MIGRATION_RULE}}

<!-- OPTIONAL: Validation — include when deployment has post-release verification. -->
## Validation

```bash
{{SMOKE_COMMAND}}
```

{{WHAT_IT_PROVES}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{PATH}})
