<!--
TEMPLATE — TESTING.md
Place: /docs/TESTING.md
When: testing has multiple meaningful layers, special data, or release gates.
Rules:
- Prefer the lowest reliable testing boundary: Unit → Integration → E2E.
- Include only test layers the repository actually runs.
- Do not invent target percentages or describe mocks as real-stack tests.
- Local test commands must reproduce CI validation checks.
- Use test commands from the project's manifests or scripts. Link to the test commands listed in AGENTS.md and list the rest here directly.
- Delete sections that do not apply.
- Remove this comment before use.
-->

# <FILL: Project Name> — Testing

> Test strategy, layers, data, and how to run them.

## Strategy

<FILL: what the project verifies, how confidence is distributed across test boundaries, and what isolation guarantees each layer provides.>

## Test layers

| Layer          | Purpose                                                                                     | Tool / location                |
| -------------- | ------------------------------------------------------------------------------------------- | ------------------------------ |
| Unit           | <FILL: isolated logic or behavior this layer verifies>                                      | `<FILL: runner and test path>` |
| Integration    | <OPTIONAL: describe real integration boundaries covered and delete this row if absent>      | `<FILL: runner and test path>` |
| Contract / CLI | <OPTIONAL: describe interface or CLI contracts checked and delete this row if absent>       | `<FILL: runner and test path>` |
| E2E            | <OPTIONAL: describe workflows tested through the full system and delete this row if absent> | `<FILL: runner and test path>` |

<!-- <OPTIONAL: include when tests require fixtures, databases, or non-obvious setup> -->
## Test data and dependencies

### <FILL: test area>

<FILL: how test data is provisioned, isolated, or reset (e.g. test containers, seed fixtures, deterministic data)>

## Run tests

<!-- <OPTIONAL: include when tests need extra setup> -->
<FILL: setup steps needed before running the tests, such as starting a test database>

<!-- <OPTIONAL: include when AGENTS.md lists test commands> -->
Use the test commands in [AGENTS.md › Commands](../AGENTS.md#commands).

<!-- <OPTIONAL: include for test commands without an entry in AGENTS.md, including projects without AGENTS.md> -->
```bash
<FILL: test commands from the project's manifests or scripts>
```

<!-- <OPTIONAL: include when browser or full-system flows require explanation> -->
## End-to-end verification

### <FILL: critical workflow name>

<FILL: boundary notes, browser requirements, or runtime constraints>

<!-- <OPTIONAL: include when the project has E2E or timing-sensitive tests> -->
## Reliability

- **Application readiness:** <FILL: explicit readiness signal and fixture path; delete this item when there are no browser tests>
- **Configured budgets:** <FILL: test, action, assertion, and async-utility budgets for each runner, and their configuration paths; no per-test or per-wait timeout overrides>
- **CI retry policy:** <FILL: E2E retry configuration (at most once); unit and integration suites never retry>
- **Flaky reporting:** <FILL: warning annotations and job-summary reporting for every flaky E2E result, plus retained diagnostic artifacts; delete this item when there are no E2E tests>
- **Lint guards:** <FILL: rules and configuration paths preventing fixed sleeps, timeout overrides, focused tests, and browser tests bypassing the readiness fixture, as applicable>

<!-- <OPTIONAL: include when CI has meaningful pipeline job stages> -->
## CI and quality gates

<FILL: pipeline jobs (Quality, Tests, Integration, Contract, E2E, Production, Docker; or scoped <Gate> / <Scope>) and the required CI Gate merge contract protecting main>

<!-- <OPTIONAL: include when related documents exist; list only those> -->
## Related documentation

- [<FILL: Document Name>](<FILL: relative path>)
