<!--
TEMPLATE — README.md
Place: /README.md
When: always — every project needs an entry point.
Rules:
- Keep the upper half highly scannable (60-second rule).
- Delete optional sections that do not apply.
- Do not invent badges, URLs, screenshots, features, or metrics.
- Remove this comment before use.
-->

# {{PROJECT_NAME}}

<!-- OPTIONAL: CI badge — include only when CI is configured. -->
[![CI]({{CI_BADGE_URL}})]({{CI_WORKFLOW_URL}})

> {{ONE_LINE_DESCRIPTION}}

{{SHORT_OVERVIEW}}

<!-- OPTIONAL: Live link — include only when a verified live app, API, or demo exists. -->
**[{{CTA_LABEL}}]({{VERIFIED_URL}})**

<!-- OPTIONAL: Screenshots — include only when images materially prove the product. -->
## Screenshots

### {{VIEW_LABEL}}

| {{SCREEN_A_LABEL}} | {{SCREEN_B_LABEL}} |
| --- | --- |
| ![{{ALT_A}}](docs/screenshots/{{SCREEN_A}}.webp) | ![{{ALT_B}}](docs/screenshots/{{SCREEN_B}}.webp) |

<!-- OPTIONAL: A single full-width screenshot for one especially important surface. -->

![{{ALT_MAIN}}](docs/screenshots/{{SCREEN_MAIN}}.webp)

## Key capabilities

- **{{CAPABILITY}}:** {{DESCRIPTION}}
- **{{CAPABILITY}}:** {{DESCRIPTION}}
- **{{CAPABILITY}}:** {{DESCRIPTION}}
- **{{CAPABILITY}}:** {{DESCRIPTION}}

<!-- OPTIONAL: Engineering highlights — choose 3–5 verified decisions that show judgment. -->
## Engineering highlights

- **{{DECISION}}.** {{WHY_IT_MATTERS}}
- **{{DECISION}}.** {{WHY_IT_MATTERS}}
- **{{DECISION}}.** {{WHY_IT_MATTERS}}

<!-- OPTIONAL: Architecture — include when a short topology summary helps the reader. -->
## Architecture

```text
{{HIGH_LEVEL_SYSTEM_FLOW}}
```

{{ONE_OR_TWO_SENTENCES_ON_BOUNDARIES}}

<!-- OPTIONAL: Technology stack — include when the stack has meaningful components to surface. -->
## Technology stack

- **{{CATEGORY}}:** {{TECHNOLOGIES}}
- **{{CATEGORY}}:** {{TECHNOLOGIES}}
- **{{CATEGORY}}:** {{TECHNOLOGIES}}

<!-- OPTIONAL: Repository structure — include when top-level layout is informative. -->
## Repository structure

| Path | Responsibility |
| --- | --- |
| `{{PATH}}` | {{RESPONSIBILITY}} |
| `{{PATH}}` | {{RESPONSIBILITY}} |

## Local development

Prerequisites: {{PREREQUISITES}}.

```bash
{{SETUP_AND_RUN_COMMANDS}}
```

{{LOCAL_URLS_OR_NOTES}}

<!-- OPTIONAL: Quality — include when the project has meaningful automated verification. -->
## Quality

```bash
{{QUALITY_COMMANDS}}
```

{{SHORT_CI_DESCRIPTION}}

<!-- OPTIONAL: Documentation — list only materialized documents. -->
## Documentation

- [{{DOC_NAME}}]({{PATH}}) — {{ONE_LINE_PURPOSE}}.
