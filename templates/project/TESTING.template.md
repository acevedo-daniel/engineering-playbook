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

# <FILL: Project Name> — Testing

> <FILL: one-line document purpose>

## Strategy

<FILL: what the project verifies and why test layers are partitioned this way>

## Test layers

| Layer | Purpose | Tool / location |
| --- | --- | --- |
| <FILL: unit / integration / e2e> | <FILL: what this layer proves> | `<FILL: tool and test directory path>` |

<!-- <OPTIONAL: Test data — include when tests require fixtures, databases, or non-obvious setup> -->
## Test data and dependencies

### <FILL: test area>

<FILL: how test data is provisioned, isolated, or reset>

## Run tests

```bash
<FILL: commands to execute test suites locally>
```

<!-- <OPTIONAL: End-to-end verification — include when browser or full-system flows require explanation> -->
## End-to-end verification

### <FILL: critical workflow name>

```bash
<FILL: e2e test execution command>
```

<FILL: boundary notes, browser requirements, or runtime constraints>

<!-- <OPTIONAL: CI — include when CI has meaningful pipeline job stages> -->
## CI

<FILL: pipeline jobs and what each verifies>

## Related documentation

<!-- List only documents that actually exist. -->
- [<FILL: Document Name>](<FILL: relative path>)
