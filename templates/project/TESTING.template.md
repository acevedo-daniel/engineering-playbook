<!--
TEMPLATE — TESTING.md
Place: /docs/TESTING.md
When: testing has multiple meaningful layers, special data, or release gates.
Canonical Standard: docs/CI-TESTING-STANDARD.md (Layer 2 playbook standard)
Rules:
- Test the correct boundary: Unit → Integration → E2E.
- Include only test layers the repository actually has.
- Do not invent target percentages or describe mocks as real-stack tests.
- Local test commands must reproduce CI validation checks.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# <FILL: Project Name> — Testing

> <FILL: one-line document purpose>

## Strategy

<FILL: what the project verifies and why test layers are partitioned this way (test pyramid, boundaries, and isolation guarantees)>

## Test layers

| Layer | Purpose | Tool / location |
| --- | --- | --- |
| Unit | <FILL: domain logic, rules, pure services without external infrastructure> | `<FILL: runner and path, e.g. vitest tests/unit>` |
| Integration | <FILL: queries, transactions, repository implementations, framework boundaries> | `<FILL: runner and path, e.g. vitest tests/integration>` |
| E2E | <FILL: critical user journeys and browser flows through the running application> | `<FILL: runner and path, e.g. playwright tests/e2e>` |

<!-- <OPTIONAL: Test data — include when tests require fixtures, databases, or non-obvious setup> -->
## Test data and dependencies

### <FILL: test area>

<FILL: how test data is provisioned, isolated, or reset (e.g. test containers, seed fixtures, deterministic data)>

## Run tests

```bash
<FILL: commands to execute test suites locally (e.g. pnpm test, pnpm test:integration)>
```

<!-- <OPTIONAL: End-to-end verification — include when browser or full-system flows require explanation> -->
## End-to-end verification

### <FILL: critical workflow name>

```bash
<FILL: e2e test execution command>
```

<FILL: boundary notes, browser requirements, or runtime constraints>

<!-- <OPTIONAL: CI & Quality Gates — include when CI has meaningful pipeline job stages> -->
## CI and quality gates

<FILL: pipeline jobs (Quality, Tests, E2E, Production) and the required CI Gate merge contract protecting main>

## Related documentation

<!-- List only documents that actually exist. -->
- [<FILL: Document Name>](<FILL: relative path>)
