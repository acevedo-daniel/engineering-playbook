<!--
TEMPLATE CONTRACT
Target: /docs/DEPLOYMENT.md
Activation: create when the project has a real deployment with non-trivial configuration, sequencing, migrations, or validation.
Mode: create-or-update
Responsibility: how current source becomes the current hosted system safely and repeatably.
Sources: deployment manifests, CI/release config, env definitions, migration tooling, verified provider settings.
Rules:
- Describe the deployment that exists, not hypothetical alternatives.
- Do not assume frontend/backend/database, a health endpoint, or any hosting provider.
- Never include secret values.
- Delete sections that do not apply.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Deployment

> {{ONE_LINE_DEPLOYMENT_DOCUMENT_PURPOSE}}

## Production topology

```text
{{CURRENT_HOSTED_TOPOLOGY}}
```

| Component | Platform / target | Responsibility |
| --- | --- | --- |
| {{COMPONENT}} | {{TARGET}} | {{RESPONSIBILITY}} |

## Release flow

```text
{{VERIFIED_RELEASE_SEQUENCE}}
```

{{WHAT_CI_DOES_AND_WHAT_ACTUALLY_TRIGGERS_OR_PERFORMS_DEPLOYMENT.}}

<!-- OPTIONAL: Repeat one subsection per hosted component only when concrete commands/configuration are useful. -->
## {{DEPLOYED_COMPONENT}}

- **Configuration:** `{{MANIFEST_OR_CONFIG_PATH}}`
- **Build:** `{{VERIFIED_BUILD_COMMAND_OR_PROCESS}}`
- **Start / output:** `{{VERIFIED_START_COMMAND_OR_OUTPUT}}`
- **Validation:** {{HEALTH_OR_SMOKE_BEHAVIOR_IF_PRESENT}}

## Production configuration

| Variable / setting | Component | Requirement |
| --- | --- | --- |
| `{{NAME}}` | {{COMPONENT}} | {{RULE_WITHOUT_SECRET_VALUE}} |

<!-- OPTIONAL: Include only when production schema/data migrations exist. -->
## Database / data migrations

```bash
{{VERIFIED_PRODUCTION_MIGRATION_COMMAND}}
```

Safety rules:

- {{PROJECT_SPECIFIC_MIGRATION_RULE}}
- {{PROJECT_SPECIFIC_MIGRATION_RULE}}

<!-- OPTIONAL: Include only when current deployment has meaningful post-release verification. -->
## Validation

### {{CHECK_NAME}}

```bash
{{VERIFIED_SMOKE_OR_HEALTH_COMMAND}}
```

{{WHAT_IT_PROVES_AND_ANY_SIDE_EFFECTS}}

<!-- OPTIONAL: Include rollback/recovery only when a real supported procedure exists. -->
## Recovery

{{VERIFIED_RECOVERY_OR_ROLL_FORWARD_PROCEDURE}}

## Deployment boundaries

- {{IMPORTANT_HOSTING_OR_SECRET_BOUNDARY}}
- {{IMPORTANT_HOSTING_OR_DATA_BOUNDARY}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{RELATIVE_PATH}})
