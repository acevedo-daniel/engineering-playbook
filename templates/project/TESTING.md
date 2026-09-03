<!--
TEMPLATE — TESTING.md
Place: /docs/TESTING.md
When: testing has multiple meaningful layers, special data, or release gates.
Rules:
- Include only test layers the repository actually has.
- Do not invent target percentages or describe mocks as real-stack tests.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# {{PROJECT_NAME}} — Testing

> {{ONE_LINE_DOCUMENT_PURPOSE}}

## Strategy

{{WHAT_THE_PROJECT_VERIFIES_AND_WHY_TESTS_ARE_SPLIT_THIS_WAY.}}

## Test layers

| Layer | Purpose | Tool / location |
| --- | --- | --- |
| {{LAYER}} | {{WHAT_IT_PROVES}} | {{TOOL_AND_PATH}} |

<!-- OPTIONAL: Test data — include when tests require databases, containers, fixtures, or non-obvious setup. -->
## Test data and dependencies

### {{AREA}}

{{HOW_TEST_DATA_IS_PROVISIONED_OR_ISOLATED.}}

## Run tests

```bash
{{TEST_COMMANDS}}
```

<!-- OPTIONAL: E2E — include when browser or end-to-end tests need separate explanation. -->
## End-to-end verification

### {{WORKFLOW_NAME}}

```bash
{{E2E_COMMAND}}
```

{{BOUNDARY_NOTES}}

<!-- OPTIONAL: CI — include when CI has meaningful job structure. -->
## CI

{{JOBS_AND_WHAT_THEY_VERIFY}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{PATH}})
