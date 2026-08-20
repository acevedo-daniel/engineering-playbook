<!--
TEMPLATE CONTRACT
Target: /docs/plans/<NNN>-<slug>.md
Activation: one non-trivial implementation effort benefits from explicit scope, steps, acceptance criteria, and verification.
Mode: temporary execution artifact.
Responsibility: bridge approved scope/design into deterministic implementation work.
Rules:
- Do not use plans as permanent product specifications.
- On completion, move durable knowledge into canonical docs and remove/archive this plan according to project policy.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Plan: {{PLAN_TITLE}}

- **Status:** {{proposed | approved | in-progress | completed | superseded}}
- **Scope:** {{ONE_LINE_SCOPE}}

## Goal

{{EXACT_OUTCOME}}

## Context

{{WHY_THE_CHANGE_IS_NEEDED_AND_CURRENT_STATE}}

## Sources of truth

- `{{PATH_OR_DOC}}` — {{WHY_IT_MATTERS}}

## Decisions to preserve

- **{{LOCKED_DECISION_OR_INVARIANT}}**

## Scope

### Included

- {{WORK_ITEM}}

### Excluded

- {{NON_GOAL}}

## Design / contract

{{ONLY_THE_DESIGN_DETAIL_REQUIRED_TO_IMPLEMENT_THE_CHANGE}}

## Implementation steps

### 1. {{STEP}}

**Outcome:** {{EXPECTED_OUTCOME}}

- {{ACTION}}
- {{ACTION}}

**Affected areas:** `{{PATHS}}`

## Acceptance criteria

- [ ] {{OBSERVABLE_CRITERION}}
- [ ] {{OBSERVABLE_CRITERION}}

## Verification

- [ ] `{{TEST_OR_CHECK_COMMAND}}`
- [ ] `{{LINT_TYPE_BUILD_COMMAND}}`
- [ ] {{MANUAL_OR_SMOKE_CHECK_IF_NEEDED}}

## Risks and edge cases

- **{{RISK}}:** {{MITIGATION}}

## Durable documentation impact

- **PROJECT.md:** {{CHANGE_OR_NONE}}
- **ARCHITECTURE.md:** {{CHANGE_OR_NONE}}
- **DEVELOPMENT.md:** {{CHANGE_OR_NONE}}
- **TESTING.md:** {{CHANGE_OR_NONE}}
- **DEPLOYMENT.md:** {{CHANGE_OR_NONE}}

## Completion notes

{{RESULTS_DEVIATIONS_AND_WHERE_DURABLE_KNOWLEDGE_WAS_MOVED}}
