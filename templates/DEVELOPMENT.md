<!--
TEMPLATE CONTRACT
Target: /docs/DEVELOPMENT.md
Activation: create when local setup/environment/workflow is too detailed for README.
Mode: create-or-update
Responsibility: reproducible local development workflow.
Sources: manifests, lockfiles, scripts, env examples, container/local-service configs, migration tooling.
Rules:
- Do not assume a database, Docker, backend/frontend split, or a specific package manager.
- Keep production hosting/secrets/release instructions in DEPLOYMENT.md when that doc exists.
- Delete sections that do not apply.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Development

> {{ONE_LINE_LOCAL_DEVELOPMENT_PURPOSE}}

## Requirements

| Tool / dependency | Version / requirement | Source |
| --- | --- | --- |
| {{TOOL}} | {{VERSION_OR_RULE}} | `{{SOURCE_FILE}}` |

## Initial setup

```bash
{{COPY_ENV_IF_NEEDED}}
{{INSTALL_COMMAND}}
{{START_LOCAL_DEPENDENCIES_IF_NEEDED}}
{{MIGRATE_OR_SEED_IF_NEEDED}}
{{DEV_COMMAND}}
```

{{OS_SPECIFIC_OR_WORKSPACE_NOTE_IF_NEEDED}}

<!-- OPTIONAL: Include when environment variables/config files matter locally. -->
## Local environment

| Variable / file | Required locally | Purpose |
| --- | :---: | --- |
| `{{NAME}}` | {{YES_NO}} | {{PURPOSE}} |

Never include real secrets.

## Run locally

```bash
{{DEV_COMMAND}}
```

{{LOCAL_URLS_OR_PROCESS_DESCRIPTION}}

## Commands

| Task | Command | Purpose |
| --- | --- | --- |
| {{TASK}} | `{{COMMAND}}` | {{PURPOSE}} |

<!-- OPTIONAL: Include only for multi-package/module repositories where workflow boundaries matter. -->
## Workspace / module workflow

| Area | Responsibility | Example command |
| --- | --- | --- |
| `{{AREA}}` | {{RESPONSIBILITY}} | `{{COMMAND}}` |

<!-- OPTIONAL: Include only when the project has a local database or persistent service requiring workflow knowledge. -->
## Database / data workflow

```bash
{{VERIFIED_DATABASE_COMMANDS}}
```

{{MIGRATION, RESET_SAFETY, AND_SEED_RULES}}

<!-- OPTIONAL: Include when generated source/artifacts must be handled deliberately. -->
## Generated artifacts

{{WHAT_IS_GENERATED, HOW_TO_REGENERATE_IT, AND_WHETHER_IT_IS_COMMITTED.}}

<!-- OPTIONAL: Include only when a dependency override/pin or unusual tooling rule needs maintainer context. -->
## Dependency notes

{{VERIFIED_MAINTENANCE_NOTE_AND_REVISIT_CONDITION}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{RELATIVE_PATH}})
