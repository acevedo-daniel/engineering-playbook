---
document: CI-TESTING-STANDARD
mode: decision
type: global-engineering-standard
status: active
scope: all-projects
authority: global-principles
---

# CI & Testing Standard

> Standard for continuous integration, automated testing, and merge quality gates across projects.

# AI READING CONTRACT

Mode: **decision** (Canonical contract: `USAGE.md`). Represents Layer 2 (Global Operational Standard).

Rules:
1. Standardize the contract and quality gates, not the specific technology stack.
2. Every repository protecting `main` MUST expose a single, stable `CI Gate` check for the repository Ruleset.
3. Tests MUST be placed at the lowest layer that verifies behavior reliably (`Unit → Integration → E2E`).
4. CI checks MUST be reproducible locally; dependency installations MUST be locked; external production services or credentials are strictly prohibited.

---

# 1. Purpose

This standard defines the minimum CI and automated testing structure used across projects.

The goal is to provide:

- predictable pull request validation;
- consistent quality gates across different technology stacks;
- fast identification of failures;
- reliable technical evidence before a change enters `main`;
- enough verification for production confidence without unnecessary enterprise complexity.

The implementation may change by project.

The contract does not.

---

# 2. Core principles

## 2.1 CI is a verification system

CI exists to answer:

> Is this change safe enough to merge into `main`?

It is not intended to reproduce every possible production scenario.

Checks included in CI must provide meaningful confidence or prevent known classes of errors.

---

## 2.2 Local validation and CI must agree

Anything required by CI SHOULD be reproducible locally when practical.

A developer should not routinely discover requirements only after opening a pull request.

Typical local commands SHOULD expose the same checks executed in CI.

Example:

```text
format
lint
typecheck
test
test:integration
test:e2e
build
```

Exact commands depend on the project.

---

## 2.3 Test the correct boundary

Tests MUST be placed at the lowest layer that can verify the behavior reliably.

Prefer:

```text
Unit → Integration → E2E
```

Do not use E2E tests when a unit or integration test can verify the same behavior more simply.

---

## 2.4 CI architecture is stable; implementation is flexible

Projects may use:

- Node.js;
- Python;
- Java;
- .NET;
- PostgreSQL;
- Docker;
- different testing frameworks.

The workflow structure SHOULD still map to the same conceptual gates:

```text
Quality
Tests
E2E
Production
CI Gate
```

Not every project needs every gate.

---

# 3. Standard CI gates

## 3.1 Quality

**Purpose:** detect static, structural, and repository-level problems quickly.

Typical responsibilities:

- formatting validation;
- linting;
- static analysis;
- type checking;
- schema or migration drift;
- generated-file consistency when relevant.

Examples:

```text
Prettier
ESLint
TypeScript
Ruff
mypy
dotnet format
Checkstyle
migration checks
```

Quality checks SHOULD:

- be deterministic;
- run without external production services;
- fail early;
- complete relatively quickly.

---

## 3.2 Tests

**Purpose:** validate application and domain behavior.

This gate MAY contain unit and integration testing.

### Unit tests

Use for:

- business rules;
- calculations;
- validation;
- transformations;
- pure services;
- permission logic;
- state transitions.

Unit tests SHOULD:

- be fast;
- avoid real external infrastructure;
- avoid network access;
- produce deterministic results.

### Integration tests

Use when behavior depends on actual infrastructure or boundaries.

Examples:

- PostgreSQL queries;
- relational constraints;
- transactions;
- repository implementations;
- migrations;
- framework integration;
- persistence behavior;
- API boundaries.

When production uses database-specific behavior, CI SHOULD verify against the production database technology.

Do not mock infrastructure whose real behavior is the purpose of the test.

---

# 4. End-to-end testing

## 4.1 Purpose

E2E tests verify critical user workflows through the running application.

They SHOULD focus on confidence rather than exhaustive coverage.

Examples:

- authentication;
- public entry;
- primary creation/update workflow;
- critical permissions;
- important error states;
- one representative happy path per major feature.

---

## 4.2 E2E rules

E2E tests MUST:

- use isolated test data;
- be deterministic;
- avoid production services;
- avoid dependency on execution order;
- retain useful diagnostics when failures occur.

When appropriate, retain:

```text
trace
screenshots
logs
test reports
```

E2E tests SHOULD NOT duplicate large amounts of lower-level test coverage.

---

## 4.3 Accessibility, responsive and localization checks

These MAY run as part of E2E when relevant to the product.

Examples:

- accessibility scans;
- critical viewport checks;
- language switching;
- keyboard navigation;
- important responsive states.

These checks do not need to exist in every project.

They SHOULD exist where the feature is materially important.

---

# 5. Production verification

## 5.1 Purpose

Production verification answers:

> Can the application artifact that we intend to deploy actually be produced and started correctly?

Depending on the project, this MAY include:

- production build;
- Docker image build;
- framework production configuration checks;
- startup smoke test;
- migration validation;
- health endpoint verification;
- generated asset validation.

---

## 5.2 Build verification

A production build SHOULD run in CI for deployable applications.

Examples:

```text
next build
vite build
dotnet publish
mvn package
docker build
```

A successful unit test suite does not replace a production build check.

---

## 5.3 Container verification

If Docker is part of the real deployment architecture, CI SHOULD at minimum verify that the production image builds.

A runtime smoke test SHOULD be added when startup correctness, environment configuration, generated assets, health checks, or runtime packaging represent meaningful failure risks.

Docker verification is not mandatory for projects that do not deploy through Docker.

---

# 6. CI Gate

Every repository that protects `main` SHOULD expose one stable final required check:

```text
CI Gate
```

`CI Gate` represents the final merge contract.

Conceptually:

```text
Quality ─────┐
Tests ───────┤
E2E ─────────┼──> CI Gate
Production ──┘
```

The repository Ruleset MUST require:

```text
CI Gate
```

They SHOULD NOT directly depend on implementation-specific jobs such as:

```text
Python 3.14
Node 24
PostgreSQL 18
Playwright Chromium
Docker smoke test
```

Runtime versions are implementation details and may change without changing repository governance.

---

## 6.1 Gate behavior

`CI Gate` MUST fail when any required upstream CI job:

- fails;
- is cancelled;
- does not complete successfully.

Optional checks MUST NOT accidentally block the final gate.

Example structure:

```yaml
ci-gate:
  name: CI Gate
  if: always()
  needs:
    - quality
    - tests
    - e2e
    - production
  runs-on: ubuntu-latest

  steps:
    - name: Verify required jobs
      run: |
        test "${{ needs.quality.result }}" = "success"
        test "${{ needs.tests.result }}" = "success"
        test "${{ needs.e2e.result }}" = "success"
        test "${{ needs.production.result }}" = "success"
```

Adapt the dependency list to the project.

---

# 7. Workflow naming

Use conceptual and stable job names.

Preferred:

```text
Quality
Tests
Integration
E2E
Production
Docker
CI Gate
```

Avoid protected-check names tied to versions:

```text
Python 3.14
Node 24
PostgreSQL 18
Chromium 140
```

Versions belong inside workflow configuration, not governance.

---

# 8. Workflow triggers

The primary CI workflow SHOULD run on:

```yaml
pull_request:
  branches:
    - main

push:
  branches:
    - main
```

Pull request execution validates changes before merge.

Execution after push to `main` validates the final merged commit and provides repository health history.

---

# 9. Concurrency

CI SHOULD cancel obsolete executions for the same branch or pull request.

Recommended:

```yaml
concurrency:
  group: ci-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

A new commit supersedes CI runs for older commits on the same branch.

---

# 10. Timeouts

Long-running jobs SHOULD define explicit timeouts.

Example:

```yaml
timeout-minutes: 15
```

Choose a reasonable value for the project.

Timeouts prevent infrastructure failures or hanging tests from consuming runners indefinitely.

---

# 11. Dependencies and reproducibility

CI MUST use locked dependency installation where supported.

Examples:

```text
pnpm install --frozen-lockfile
npm ci
uv sync --locked
dotnet restore --locked-mode
```

Changes to declared dependencies MUST include the corresponding lockfile changes.

A dependency installation failure is a valid CI failure.

## 11.1 Supply-chain hygiene

Projects MUST keep dependency resolution reproducible with lockfiles and locked installation commands wherever the ecosystem supports them.

Workflows MUST use official GitHub Actions or well-maintained, trusted third-party actions with clear provenance. Workflows that handle secrets, publish packages, deploy, or request write access SHOULD prefer pinning each action to a full commit SHA, while retaining a human-readable version comment for maintenance.

Use Dependabot to maintain GitHub Actions and keep action references current. [`templates/github/dependabot.yml`](../templates/github/dependabot.yml) provides a monthly, low-noise baseline and must be adapted to the project's actual package ecosystems.

Workflow and job permissions MUST follow least privilege. Keep the baseline at:

```yaml
permissions:
  contents: read
```

Add permissions only when a specific step requires them. SLSA provenance, SBOMs, and artifact attestations are optional controls for projects that publish packages, binaries, or container images; they are not general requirements in this standard.

---

# 12. CI permissions

GitHub Actions SHOULD use minimum required permissions.

Default baseline:

```yaml
permissions:
  contents: read
```

Additional permissions MUST be added only when required by the workflow.

---

# 13. External services

CI MUST NOT depend on production databases, production APIs, or personal credentials for ordinary validation.

Use:

- service containers;
- test databases;
- deterministic fixtures;
- fake credentials;
- local emulators where appropriate.

Tests MUST NOT modify production data.

---

# 14. Secrets

Secrets MUST NOT be hardcoded into the repository.

Fake CI-only values MAY be declared directly when:

- they provide no real access;
- they exist only to satisfy application configuration;
- they are clearly non-production values.

Real credentials MUST use GitHub Secrets or another appropriate secret store.

---

# 15. Test data

Automated tests SHOULD use deterministic data.

Avoid tests that rely on:

- the current production state;
- random uncontrolled values;
- existing developer databases;
- execution order;
- external network availability.

Seeds intended for test automation SHOULD produce predictable identifiers and states when practical.

---

# 16. Coverage

Code coverage is a diagnostic metric, not a primary quality objective.

Projects MAY measure coverage.

Global coverage thresholds are NOT required by default.

A threshold SHOULD only be introduced when it prevents a demonstrated regression in test discipline.

Do not add meaningless tests solely to increase coverage percentages.

---

# 17. Flaky tests

Flaky tests are defects.

A test that intermittently fails MUST NOT be normalized as acceptable behavior.

When a flaky test appears:

1. identify the instability;
2. fix the test or underlying application race;
3. quarantine it temporarily only when necessary;
4. restore deterministic coverage as soon as practical.

Retries MAY help diagnose transient browser behavior, but MUST NOT hide consistently unstable tests.

---

# 18. Pull request verification rule

A pull request is technically merge-ready only when:

```text
required CI passed
```

Review approvals, conversation resolution, merge method, bypass policy, and branch safety are governed by [`GITHUB-RULESET-STANDARD.md`](GITHUB-RULESET-STANDARD.md), not by this document.

Manual statements such as:

```text
"tested locally"
"works on my machine"
"tests passed yesterday"
```

do not override a failing required CI gate.

---

# 19. Failure interpretation

A CI failure does not automatically mean the application tests failed.

Failures SHOULD be interpreted by layer.

Examples:

```text
Dependency installation failed
→ reproducibility problem

Format failed
→ repository quality problem

Lint failed
→ static quality problem

Unit test failed
→ behavior regression

Integration test failed
→ infrastructure/application contract regression

E2E failed
→ user workflow regression or test instability

Build failed
→ production artifact regression
```

Fix the failing boundary instead of bypassing CI.

---

# 20. Required baseline by project type

## Small library or utility

Recommended:

```text
Quality
Tests
CI Gate
```

---

## Backend API

Recommended:

```text
Quality
Tests
Integration
Production
CI Gate
```

Add E2E or contract testing when justified.

---

## Web application

Recommended:

```text
Quality
Tests
Integration
E2E
Production
CI Gate
```

---

## Docker-deployed application

Recommended:

```text
Quality
Tests
E2E
Production
Docker
CI Gate
```

Only include layers that provide meaningful verification.

---

# 21. What is not standardized

The following MAY vary between projects:

- programming language;
- framework;
- package manager;
- exact test framework;
- database;
- number of test cases;
- coverage percentage;
- Docker usage;
- E2E framework;
- internal job implementation.

The following SHOULD remain consistent:

```text
clear verification layers
stable CI job semantics
isolated tests
locked dependencies
production verification
single CI Gate contract
protected main branch
```

---

# 22. Definition of Done for CI

A project's CI configuration is considered complete when:

- [ ] Pull requests to `main` trigger CI.
- [ ] Pushes to `main` trigger CI.
- [ ] Dependencies install reproducibly.
- [ ] Formatting and linting are validated.
- [ ] Static/type checks run where applicable.
- [ ] Meaningful automated tests exist.
- [ ] Integration tests use isolated infrastructure where necessary.
- [ ] Critical browser flows have E2E coverage when relevant.
- [ ] Production build or artifact is verified.
- [ ] Jobs use clear conceptual names.
- [ ] Obsolete runs are cancelled.
- [ ] Long jobs have timeouts.
- [ ] Workflow permissions are minimal.
- [ ] No production credentials are required.
- [ ] A stable `CI Gate` exists.
- [ ] The repository Ruleset can require the stable `CI Gate` check.
- [ ] Required checks and workflow job names are synchronized.

---

# 23. Guiding rule

> Standardize the contract, not the technology.

Every project may test differently.

Every project should make the answer to this question equally clear:

> Is this pull request safe to merge?
