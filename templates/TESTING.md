<!--
TEMPLATE CONTRACT
Target: /docs/TESTING.md
Activation: create when testing has multiple meaningful layers, special data/dependencies, coverage, E2E/smoke checks, or release gates.
Mode: create-or-update
Responsibility: what is verified, at which boundary, with which data/dependencies, and how to run it.
Sources: tests, runner configs, fixtures, containers, scripts, CI.
Rules:
- Include only test layers the repository actually has.
- Coverage is optional.
- Do not invent target percentages or describe mocked flows as real-stack tests.
- Delete sections that do not apply.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Testing

> {{ONE_LINE_TEST_STRATEGY_PURPOSE}}

## Strategy

{{WHAT_THE_PROJECT_VERIFIES_AND_WHY_THE_TEST_BOUNDARIES_ARE_SPLIT_THIS_WAY.}}

## Test layers

| Layer | Purpose | Tool / location |
| --- | --- | --- |
| {{VERIFIED_LAYER}} | {{WHAT_IT_PROVES}} | {{TOOL_AND_PATH}} |

<!-- OPTIONAL: Include when tests require databases, external services, fixtures, factories, containers, or non-obvious mocks. -->
## Test data and dependencies

### {{AREA}}

{{HOW_TEST_DATA_AND_DEPENDENCIES_ARE_PROVISIONED_OR_ISOLATED.}}

<!-- OPTIONAL: Useful for domain-heavy projects. -->
## Critical behavior

- {{IMPORTANT_BEHAVIOR_OR_INVARIANT_UNDER_TEST}}
- {{IMPORTANT_BEHAVIOR_OR_INVARIANT_UNDER_TEST}}

## Run tests

```bash
{{VERIFIED_TEST_COMMANDS}}
```

<!-- OPTIONAL: Include only when thresholds are configured in code. -->
## Coverage thresholds

| Area | Lines | Functions | Statements | Branches |
| --- | ---: | ---: | ---: | ---: |
| `{{AREA}}` | {{VALUE}} | {{VALUE}} | {{VALUE}} | {{VALUE}} |

<!-- OPTIONAL: Contract/schema drift, snapshot, generated artifact, or compatibility checks. -->
## Contract / consistency verification

{{WHAT_IS_CHECKED_AND_THE_VERIFIED_COMMAND}}

<!-- OPTIONAL: Include when browser/E2E/smoke tests need separate explanation. -->
## End-to-end / smoke verification

### {{WORKFLOW_NAME}}

```bash
{{VERIFIED_COMMAND}}
```

{{MOCKED_VS_REAL_BOUNDARY_AND_SIDE_EFFECT_NOTES}}

<!-- OPTIONAL: Include when CI has meaningful test job structure. -->
## CI

{{JOBS_AND_WHAT_THEY_VERIFY}}

<!-- OPTIONAL: Include when there is a defined pre-release verification sequence. -->
## Release verification

```bash
{{VERIFIED_RELEASE_CHECK_COMMAND}}
```

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{RELATIVE_PATH}})
