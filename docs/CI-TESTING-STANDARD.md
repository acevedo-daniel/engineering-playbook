---
mode: decision
status: active
---

# CI and testing standard

> Standard for continuous integration, automated testing, and merge quality gates across projects.

## AI reading contract

Mode: **decision** (Canonical contract: [apply-playbook](../.agents/skills/apply-playbook/SKILL.md#evidence-and-decisions)). Represents Layer 2 (Global Operational Standard).

Rules:
1. Standardize the contract and quality gates, not the specific technology stack.
2. Every repository protecting `main` MUST expose a single, stable `CI Gate` check for the repository Ruleset.
3. Tests MUST be placed at the lowest layer that verifies behavior reliably (`Unit → Integration → E2E`).
4. CI checks MUST be reproducible locally; dependency installations MUST be locked; external production services or credentials are strictly prohibited.

---

## 1. Purpose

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

## 2. Core principles

### 2.1 CI is a verification system

CI exists to answer:

> Is this change safe enough to merge into `main`?

It is not intended to reproduce every possible production scenario.

Checks included in CI must provide meaningful confidence or prevent known classes of errors.

---

### 2.2 Local validation and CI must agree

Anything required by CI SHOULD be reproducible locally when practical.

A developer should not routinely discover requirements only after opening a pull request.

Typical local commands SHOULD run the same checks executed in CI.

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

### 2.3 Test the correct boundary

Tests MUST be placed at the lowest layer that can verify the behavior reliably.

Prefer:

```text
Unit → Integration → E2E
```

Do not use E2E tests when a unit or integration test can verify the same behavior more simply.

---

### 2.4 CI architecture is stable; implementation is flexible

Projects may use:

- Node.js;
- Python;
- Java;
- .NET;
- PostgreSQL;
- Docker;
- different testing frameworks.

The workflow structure SHOULD still map to the canonical conceptual gates:

```text
Quality
Tests
Integration
Contract
E2E
Production
Docker
CI Gate
```

Not every project needs every gate. When a category must be divided across stable architectural boundaries, use the scoped grammar `<Gate> / <Scope>` (see §7).

---

## 3. Standard CI gates

### 3.1 Quality

**Purpose:** detect static, structural, and repository-level problems quickly.

Typical responsibilities:

- formatting validation;
- linting;
- static analysis;
- type checking;
- schema or migration drift;
- generated-file consistency when relevant.
- unfilled template placeholders or template headers;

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

### 3.2 Tests

**Purpose:** validate application and domain behavior.

This gate MAY contain unit and integration testing.

#### Unit tests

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

#### Integration tests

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

## 4. End-to-end testing

### 4.1 Purpose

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

### 4.2 E2E rules

E2E tests MUST:

- use isolated test data;
- be deterministic;
- avoid production services;
- avoid dependency on execution order;
- wait for an explicit application-readiness signal (for example hydration) before interacting;
- set an action timeout so a missing element fails fast with its locator instead of exhausting the test budget;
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

### 4.3 Accessibility, responsive and localization checks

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

## 5. Production verification

### 5.1 Purpose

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

### 5.2 Build verification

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

### 5.3 Container verification

If Docker is part of the real deployment architecture, CI SHOULD at minimum verify that the production image builds.

A runtime smoke test SHOULD be added when startup correctness, environment configuration, generated assets, health checks, or runtime packaging represent meaningful failure risks.

Docker verification is not mandatory for projects that do not deploy through Docker.

---

## 6. CI Gate

Every repository that protects `main` MUST expose one stable final required check:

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

### 6.1 Gate behavior

`CI Gate` MUST fail when any required upstream CI job:

- fails;
- is cancelled;
- does not complete successfully.

Optional checks MUST NOT accidentally block the final gate.

Optional jobs are not listed in `needs`; every listed job is required.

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
      env:
        RESULTS: ${{ join(needs.*.result, ' ') }}
      run: |
        for result in $RESULTS; do
          if [ "$result" != "success" ]; then echo "::error::A required job finished with: $result"; exit 1; fi
        done
```

Adapt the needs list to the project; listing a job in needs is the only edit required to make it required.

---

## 7. Workflow and gate naming

CI check names in GitHub are a public contract: they communicate health and progress to contributors and provide stable hooks for branch protection.

A consistent naming grammar ensures that workflows across different technology stacks present a predictable, recognizable interface.

### 7.1 Workflow name

The primary CI workflow file (`.github/workflows/ci.yml`) MUST define its top-level conceptual name as:

```yaml
name: CI
```

GitHub formats check results by combining the workflow name with the job name:

```text
CI / Quality
CI / Tests
CI / Tests / API
CI / E2E
CI / Production
CI / CI Gate
```

The execution event suffixes displayed by GitHub (such as `(pull_request)` or `(push)`) belong to GitHub's runtime event tracking and are not part of the authored naming convention.

### 7.2 Canonical gate vocabulary

Workflows SHOULD compose verification from this canonical vocabulary:

| Gate | Purpose |
| --- | --- |
| `Quality` | Static repository health: formatting, linting, type checks, authored text, static schemas. |
| `Tests` | Behavior verification: unit, domain, route, or combined workspace test suites. |
| `Integration` | Boundary verification requiring external services, real databases, or multi-component interaction when separated from standard tests. |
| `Contract` | Interface drift detection: OpenAPI validation, generated API clients, schema compatibility, or consumer/provider contracts. |
| `E2E` | Critical end-to-end user workflows through running applications. |
| `Production` | Deployable artifact verification: production builds, package assembly, or deployment smoke checks. |
| `Docker` | Container build and container runtime smoke validation when Docker is part of the delivery architecture. |
| `CI Gate` | Stable aggregate result required by branch protection and repository Rulesets. |

Not every project requires every gate. Only configure gates that provide meaningful confidence for the repository.

### 7.3 Scoped gates

When a single conceptual gate must be subdivided across stable architectural boundaries (such as a monorepo with multiple independent workspaces or services), use the standard scoped grammar:

```text
<Gate> / <Scope>
```

Valid examples:

```text
Tests / API
Tests / Web
Integration / API
E2E / Web
```

Scope rules:

- The scope MUST represent a stable architectural or product boundary (e.g. `API`, `Web`, `Admin`, `Worker`).
- The scope MUST NOT represent tools, test frameworks, versions, or transient execution strategies (do not use `Tests / Vitest`, `Tests / Jest`, or `E2E / Playwright`).

When a project does not require subdivision within a category, use the unscoped canonical gate name directly (e.g. `Tests`, not `Tests / All`).

### 7.4 Semantic correctness over uniform job counts

Do not combine multiple distinct conceptual layers into a single mixed name.

Avoid mixed names such as:

```text
API Tests and Integration
Web Lint and Unit Tests
Build and Smoke Test
```

If two distinct responsibilities exist:

- model them as distinct jobs when separating them provides engineering value (such as `Tests / API` and `Integration`); or
- if they remain combined in one job, name the job by its predominant responsibility (e.g. `Tests / API`).

Do not split jobs purely for visual aesthetics. Real CI workflows may group verifications when grouping is faster, cheaper, or easier to maintain. The guiding principle is:

> Semantic correctness > forcing every project into identical job counts.

Standardize the vocabulary and grammar across repositories without forcing every repository into an identical job topology.

### 7.5 Avoid implementation-specific check names

Public gate and check names MUST remain neutral to implementation tools, runtime versions, databases, browser engines, and internal execution strategies.

Avoid check names such as:

```text
Real stack E2E
Local E2E
Playwright E2E
PostgreSQL Integration
Node 24 Tests
Chromium E2E
Python 3.14
```

Technologies, runtime versions, browser binaries, and service containers belong inside workflow configuration, documentation, or step names, never in public check names.

Example:

- **Canonical public check:** `E2E`
- **Internal implementation:** Playwright Chromium executing against a local production preview, API service, and disposable PostgreSQL instance.

Execution details (such as whether an E2E suite runs against mocked routes or a real local stack) may be documented in project docs or workflow step names, but MUST NOT alter the canonical check name.

### 7.6 Contract gate

Use `Contract` when the repository verifies interface compatibility or schema synchronization:

- OpenAPI schema drift against committed specifications;
- generated API client synchronization;
- database schema compatibility or migration contract checks;
- consumer/provider contract verification (e.g. Pact).

Do not expand the gate name into redundant phrases like `API Contract Check` or `OpenAPI Drift Validation` when `Contract` is already unambiguous within the CI workflow.

### 7.7 CI Gate stability and ruleset decoupling

`CI Gate` is the single global check name that MUST remain stable across all repositories.

The repository Ruleset on `main` MUST require:

```text
CI Gate
```

The Ruleset MUST NOT require upstream job names. Upstream jobs (such as `Quality`, `Tests / API`, `Tests / Web`, `Contract`, `E2E`, or `Production`) may evolve, split, merge, or be renamed without changing branch protection governance.

`CI Gate` evaluates all required upstream jobs and fails if any required job fails, is cancelled, or is skipped.

### 7.8 Display names vs implementation IDs

GitHub Actions distinguishes between the internal YAML job ID and the visible `name:` property.

- **Job IDs (`job_id`):** Internal YAML identifiers used for dependencies (`needs:`) and workflow graph construction (e.g. `quality`, `tests_api`, `tests_web`, `contract`, `e2e`, `production`, `ci_gate`). Job IDs should remain simple, lowercase, and compliant with YAML syntax.
- **Display names (`name:`):** The public, human-facing contract displayed in GitHub pull requests, commit checks, and UI interfaces (e.g. `name: Tests / API`, `name: CI Gate`).

The naming standard defined here governs the visible `name:` properties. YAML job IDs may use snake_case or kebab-case as appropriate for the repository.

### 7.9 Topology examples

#### Unscoped simple model (e.g. single-service project or utility)

Repositories with a single primary application or shared library do not need scoped gates:

```text
Quality
Tests
E2E
Production
Docker
CI Gate
```

Example: A backend service with unit/integration tests grouped in `Tests`, container verification in `Docker`, and final validation in `CI Gate`.

#### Scoped multi-boundary model (e.g. full-stack monorepo)

Repositories with multiple distinct boundaries divide gates by scope while preserving canonical naming:

```text
Quality
Tests / API
Tests / Web
Contract
E2E
Production
CI Gate
```

Example: A full-stack application separating API and web test suites, validating OpenAPI client drift under `Contract`, running real-stack browser journeys under `E2E`, and verifying deployable builds under `Production`.

---

## 8. Workflow triggers

The primary CI workflow runs on pull requests targeting `main` and on manual dispatch.

```yaml
on:
  pull_request:
    branches:
      - main
  workflow_dispatch:
```

CI does not rerun after a push to `main`. The Ruleset requires up-to-date branches, so the pull request's run already verified the exact tree the squash merge produces. A rerun adds no evidence, doubles exposure to nondeterministic tests, and records unrelated failures in `main` history. Use `workflow_dispatch` for an on-demand health check of `main`.

---

## 9. Concurrency

CI SHOULD cancel obsolete executions for the same pull request.

Recommended:

```yaml
concurrency:
  group: ci-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
```

A new commit supersedes runs for the same pull request. Runs on `main` are never cancelled.

---

## 10. Timeouts

**Job timeouts.** Long-running jobs SHOULD define explicit timeouts.

Example:

```yaml
timeout-minutes: 15
```

Choose a reasonable value for the project.

Timeouts prevent infrastructure failures or hanging tests from consuming runners indefinitely.

**Test budgets.** Set test, action, assertion, and async-utility timeouts once in the framework configuration, sized for CI hardware. Never override them per test or per wait. Inner waits stay below the test budget. A test that exceeds its budget is a defect: find the condition that never happened.

---

## 11. Dependencies and reproducibility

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

### 11.1 Supply-chain hygiene

Projects MUST keep dependency resolution reproducible with lockfiles and locked installation commands wherever the ecosystem supports them.

Workflows MUST use official GitHub Actions or well-maintained, trusted third-party actions with clear provenance. Workflows that handle secrets, publish packages, deploy, or request write access SHOULD prefer pinning each action to a full commit SHA, while retaining a human-readable version comment for maintenance.

Check out code with `persist-credentials: false` unless a later step in the same job pushes with git.

Use Dependabot to maintain GitHub Actions and keep action references current. [`.agents/skills/setup-ci/assets/dependabot.yml`](../.agents/skills/setup-ci/assets/dependabot.yml) provides a monthly, low-noise baseline and must be adapted to the project's actual package ecosystems.

Workflow permissions MUST follow least privilege. See §12 CI permissions.

SLSA provenance, SBOMs, and artifact attestations are optional controls for projects that publish packages, binaries, or container images; they are not general requirements in this standard.

---

## 12. CI permissions

GitHub Actions SHOULD use minimum required permissions.

Default baseline:

```yaml
permissions:
  contents: read
```

Additional permissions MUST be added only when required by the workflow.

---

## 13. External services

CI MUST NOT depend on production databases, production APIs, or personal credentials for ordinary validation.

Use:

- service containers;
- test databases;
- deterministic fixtures;
- fake credentials;
- local emulators where appropriate.

Tests MUST NOT modify production data.

---

## 14. Secrets

Secrets MUST NOT be hardcoded into the repository.

Fake CI-only values MAY be declared directly when:

- they provide no real access;
- they exist only to satisfy application configuration;
- they are clearly non-production values.

Real credentials MUST use GitHub Secrets or another appropriate secret store.

---

## 15. Test data

Automated tests SHOULD use deterministic data.

Avoid tests that rely on:

- the current production state;
- random uncontrolled values;
- existing developer databases;
- execution order;
- external network availability.

Seeds intended for test automation SHOULD produce predictable identifiers and states when practical.

---

## 16. Coverage

Code coverage is a diagnostic metric, not a primary quality objective.

Projects MAY measure coverage.

Global coverage thresholds are NOT required by default.

A threshold SHOULD only be introduced when it prevents a demonstrated regression in test discipline.

Do not add meaningless tests solely to increase coverage percentages.

---

## 17. Flaky tests

Flaky tests are defects.

A test that intermittently fails MUST NOT be normalized as acceptable behavior.

When a flaky test appears:

1. identify the instability;
2. fix the test or underlying application race;
3. quarantine it temporarily only when necessary;
4. restore deterministic coverage as soon as practical.

CI MAY retry E2E tests at most once, to separate a flaky result from a deterministic failure and to capture diagnostics. Every flaky result MUST be surfaced as a warning annotation and in the job summary, and MUST be fixed through the `write-tests` skill's flake protocol. Unit and integration suites MUST NOT retry. Quarantine requires a tracked issue.

---

## 18. Pull request verification rule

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

## 19. Failure interpretation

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

## 20. Required baseline by project type

| Project type | Recommended gates |
|---|---|
| Small library or utility | Quality, Tests, CI Gate |
| Backend API | Quality, Tests, Integration, Production, CI Gate; add E2E or Contract when justified. |
| Web application | Quality, Tests, Integration, E2E, Production, CI Gate |
| Docker-deployed application | Quality, Tests, E2E, Production, Docker, CI Gate |

---

## 21. What is not standardized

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

## 22. Definition of done for CI

A project's CI configuration is considered complete when:

- [ ] Pull requests to `main` trigger CI.
- [ ] CI runs on pull requests and manual dispatch; the Ruleset requires up-to-date branches.
- [ ] Dependencies install reproducibly.
- [ ] Formatting and linting are validated.
- [ ] Static/type checks run where applicable.
- [ ] Meaningful automated tests exist.
- [ ] Integration tests use isolated infrastructure where necessary.
- [ ] Critical browser flows have E2E coverage when relevant.
- [ ] Production build or artifact is verified.
- [ ] Jobs use clear conceptual names.
- [ ] Obsolete pull request runs are cancelled; runs on `main` are never cancelled.
- [ ] Long jobs have timeouts.
- [ ] Test budgets are configured once; no per-test timeout overrides.
- [ ] Flaky E2E results are surfaced as warnings.
- [ ] Workflow permissions are minimal.
- [ ] No production credentials are required.
- [ ] A stable `CI Gate` exists.
- [ ] The repository Ruleset can require the stable `CI Gate` check.
- [ ] Required checks and workflow job names are synchronized.

---

## 23. Guiding rule

> Standardize the contract, not the technology.

Every project may test differently.

Every project should make the answer to this question equally clear:

> Is this pull request safe to merge?
