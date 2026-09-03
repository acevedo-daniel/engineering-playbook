<!--
TEMPLATE — DEVELOPMENT.md
Place: /docs/DEVELOPMENT.md
When: local setup or developer workflow is too detailed for the README.
Rules:
- Do not assume any specific database, container runtime, or package manager.
- Keep production config and release steps in DEPLOYMENT.md.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# {{PROJECT_NAME}} — Development

> {{ONE_LINE_DOCUMENT_PURPOSE}}

## Requirements

| Tool | Version | Source |
| --- | --- | --- |
| {{TOOL}} | {{VERSION}} | `{{SOURCE_FILE}}` |

## Setup

```bash
{{SETUP_COMMANDS}}
```

{{OS_SPECIFIC_NOTES}}

<!-- OPTIONAL: Local environment — include when env vars or config files matter locally. -->
## Local environment

| Variable | Required | Purpose |
| --- | :---: | --- |
| `{{NAME}}` | {{YES_NO}} | {{PURPOSE}} |

Never include real secrets.

## Run locally

```bash
{{DEV_COMMAND}}
```

{{LOCAL_URLS}}

## Commands

| Task | Command | Purpose |
| --- | --- | --- |
| {{TASK}} | `{{COMMAND}}` | {{PURPOSE}} |

<!-- OPTIONAL: Database workflow — include when a local database requires workflow knowledge. -->
## Database workflow

```bash
{{DATABASE_COMMANDS}}
```

{{MIGRATION_AND_SEED_RULES}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{PATH}})
