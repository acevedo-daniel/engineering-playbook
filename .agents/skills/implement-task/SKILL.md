---
name: implement-task
description: Use when the user asks to implement a concrete engineering task, task packet, approved plan item, feature slice, fix, refactor, or UI delivery. Reconcile the requested outcome with current repository reality, implement only the agreed scope, verify the smallest correct boundaries, and synchronize documentation that became true.
---

# Implement Task

Use this skill for decision-complete implementation work.

## Core contract

- Implement the requested durable outcome, not the planning label that contains it.
- Read root `AGENTS.md` first.
- Treat current source, tests, manifests, runtime configuration, and CI as evidence of what exists now.
- Treat approved decision documents as target-state authority for the requested scope.
- Reconcile the plan with repository reality before editing.
- Keep one dominant outcome and avoid opportunistic unrelated cleanup.
- Never invent product rules or silently change an approved invariant.
- Do not create repository delivery artifacts unless explicitly requested; use `$git-delivery` when they are requested.

## Load only useful context

Start with:

1. the user's requested outcome or implementation packet;
2. root `AGENTS.md`;
3. directly relevant code and tests.

Then read only the authoritative documents required by the affected boundary.

For UI work, prefer the project's approved product design and UI specification over broad visual research.

For testing or CI work, read the current test guide and workflow configuration.

For data, auth, integration, or deployment work, read the relevant architecture and operational contracts.

## Preflight

Before editing, verify:

- referenced paths and APIs still exist;
- assumptions in the plan remain true;
- the requested behavior is not already implemented;
- dependencies and generated artifacts are understood;
- the intended verification boundary exists.

If the plan is stale but the durable outcome is still clear, adapt the implementation to current repository reality without preserving obsolete file-level instructions.

If authoritative product rules conflict materially, surface the conflict rather than selecting a new business rule silently.

## Implementation rules

- Prefer a coherent vertical change over file-by-file work.
- Follow existing repository architecture unless the approved outcome requires changing it.
- Validate inputs at real boundaries.
- Preserve type safety and established error handling.
- Add dependencies only when the implementation genuinely needs them.
- Do not edit generated files manually; use the repository's generator when applicable.
- Keep user-facing copy in the product's intended language while keeping engineering artifacts in English.
- Do not use roadmap labels or phase identifiers in new code identifiers, filenames, test names, comments, or delivery text unless they are literally part of the product domain.

## Verification

Verify from narrow to broad:

1. focused tests for changed behavior;
2. relevant lint/type/contract checks;
3. broader repository gate when appropriate for the scope.

For meaningful UI work, also inspect the states and viewports required by the project's UI specification.

Never claim a check passed unless it actually ran successfully.

When a check cannot run because of the environment, report the exact limitation and preserve the distinction between passed, failed, and not run.

## Diff review

Before completion, inspect the resulting change for:

- scope creep;
- duplicated abstractions;
- accidental generated or temporary files;
- stale comments or docs;
- secrets or personal data;
- unrelated formatting churn;
- inconsistent product copy or engineering language;
- planning metadata leaking into repository-facing artifacts.

## Documentation sync

Update current-state documentation only for facts that became true because of this implementation.

Do not rewrite target-state specifications merely to mirror implementation details.

Do not create a new document when an existing source of truth already owns the information.

Keep temporary plans, review screenshots, audits, and scratch evidence local when the repository uses a local-docs boundary.

## Completion report

Return a concise completion report containing:

- what changed;
- verification actually performed and its status;
- any genuine blocker or follow-up.

Do not add PR, squash, or branch text unless requested.