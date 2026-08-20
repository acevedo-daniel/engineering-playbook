<!--
TEMPLATE CONTRACT
Target: /README.md
Activation: always
Mode: create-or-update
Responsibility: project entry point, proof, strongest capabilities/engineering signals, quick setup, and navigation.
Sources: implementation, manifests, tests, CI, verified deployment, materialized docs.
Rules:
- Update an existing README in place.
- Keep the upper half highly scannable.
- Delete optional sections that do not apply.
- Do not invent badges, URLs, screenshots, features, metrics, status, or claims.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}}

> {{ONE_LINE_FACTUAL_DESCRIPTION}}

{{SHORT_OVERVIEW: WHAT_IT_IS, WHO_IT_IS_FOR, AND THE_MAIN_BOUNDARY_OR_PURPOSE.}}

<!-- OPTIONAL: Include only when a verified live app, API, package, or meaningful demo exists. -->
## Demo

- [{{DEMO_LABEL}}]({{VERIFIED_DEMO_URL}})
- [{{OPTIONAL_SECOND_DEMO_LABEL}}]({{VERIFIED_SECOND_URL}})

<!-- OPTIONAL: Include only when screenshots materially prove the product. -->
## Screenshots

| {{SCREEN_A_LABEL}} | {{SCREEN_B_LABEL}} |
| --- | --- |
| ![{{ALT_A}}]({{SCREEN_A_PATH}}) | ![{{ALT_B}}]({{SCREEN_B_PATH}}) |

<!-- OPTIONAL: A single full-width screenshot may be added for one especially important surface. -->

## Key capabilities

- **{{CAPABILITY_LABEL}}:** {{IMPLEMENTED_CAPABILITY}}
- **{{CAPABILITY_LABEL}}:** {{IMPLEMENTED_CAPABILITY}}
- **{{CAPABILITY_LABEL}}:** {{IMPLEMENTED_CAPABILITY}}
- **{{CAPABILITY_LABEL}}:** {{IMPLEMENTED_CAPABILITY}}

<!-- OPTIONAL: Include when the project has meaningful engineering decisions worth surfacing. Choose 3–5, not a fixed category list. -->
## Engineering highlights

- **{{VERIFIED_ENGINEERING_DECISION}}.** {{WHY_IT_MATTERS_OR_WHAT_INVARIANT_IT_PROTECTS}}
- **{{VERIFIED_ENGINEERING_DECISION}}.** {{WHY_IT_MATTERS_OR_WHAT_INVARIANT_IT_PROTECTS}}
- **{{VERIFIED_ENGINEERING_DECISION}}.** {{WHY_IT_MATTERS_OR_WHAT_INVARIANT_IT_PROTECTS}}

<!-- OPTIONAL: Include when a short topology/boundary summary helps the reader. -->
## Architecture

```text
{{HIGH_LEVEL_SYSTEM_FLOW}}
```

{{ONE_OR_TWO_SENTENCES_SUMMARIZING_COMPONENT_BOUNDARIES.}}

See [Architecture](docs/ARCHITECTURE.md) only if that document exists.

## Technology stack

- **{{CATEGORY}}:** {{TECHNOLOGIES}}
- **{{CATEGORY}}:** {{TECHNOLOGIES}}
- **{{CATEGORY}}:** {{TECHNOLOGIES}}

<!-- OPTIONAL: Include when top-level structure is informative. -->
## Repository structure

| Path | Responsibility |
| --- | --- |
| `{{PATH}}` | {{RESPONSIBILITY}} |
| `{{PATH}}` | {{RESPONSIBILITY}} |

## Local development

Prerequisites: {{VERIFIED_PREREQUISITES}}.

```bash
{{MINIMAL_SETUP_AND_RUN_COMMANDS}}
```

{{LOCAL_URLS_OR_PLATFORM_NOTE_IF_NEEDED}}

<!-- OPTIONAL: Include when the project has meaningful automated verification. -->
## Quality

```bash
{{VERIFIED_QUALITY_COMMANDS}}
```

{{SHORT_DESCRIPTION_OF_WHAT_CI_OR_RELEASE_CHECKS_VERIFY.}}

<!-- OPTIONAL: Include only materialized documents. -->
## Documentation

- [{{DOC_NAME}}]({{RELATIVE_PATH}}) — {{ONE_LINE_RESPONSIBILITY}}.
