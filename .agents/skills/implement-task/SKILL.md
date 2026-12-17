---
name: implement-task
description: Use when the user asks to implement a concrete engineering task, task packet, approved plan item, feature slice, fix, refactor, or UI delivery. Reconcile the requested outcome with current repository reality, implement only the agreed scope, verify the smallest correct boundaries, and synchronize documentation that became true. Also handles queued task execution, honoring each task's commit choice, such as "commit the changes", "not committed", or "no commitees", and any later push or PR request. Also use for "implementa la Task N", "implementar", or "arreglar este bug".
---

# Implement Task

Use this skill for decision-complete implementation work.

## Core contract

- Implement the requested durable outcome, not the planning label that contains it.
- Read root `AGENTS.md` first.
- Resolve overlapping instructions in this order: explicit user request, nearest applicable `AGENTS.md`, invoked skill, approved decision documents, then current source, tests, manifests, runtime configuration, and CI as evidence of what exists.
- Treat current source, tests, manifests, runtime configuration, and CI as evidence of what exists now.
- Treat approved decision documents as target-state authority for the requested scope.
- Reconcile the plan with repository reality before editing.
- Keep one dominant outcome and avoid opportunistic unrelated cleanup.
- Never invent product rules or silently change an approved invariant.
- Do not create repository delivery artifacts unless explicitly requested; use the `git-delivery` skill when they are requested.

## Plan addressing

The user may identify work with planning coordinates such as `Task 2`, `Phase: Billing - Task 2`, or a milestone label. These coordinates are valid for locating the requested plan item.

They are navigation metadata only:

1. resolve the referenced plan item;
2. extract its durable outcome, scope, acceptance criteria, dependencies, and verification;
3. implement that outcome;
4. keep the coordinates out of repository-facing artifacts (see the `git-delivery` skill).

## Queued execution contract

Support sequential prompts such as:

```text
Implement Task 1. Commit the changes.
Implement Task 2. Do not commit.
Implement Task 3. Commit the changes, push, and open a PR.
```

Treat each requested task as an atomic execution unit.

Git actions follow the `git-delivery` skill's Authority rule: honor the user's commit choice for each task, and stop at the last authorized action. A push, pull request, or merge request never authorizes a new commit, and an exclusion such as `not committed` or `no commitees` holds until the user releases it for that scope.

When the plan has an `Execution protocol` and a `Progress` table (plans written from the plan-implementation template), follow that protocol, honor its stop conditions over continuing, and update the task's Progress row after each task. The plan's Decisions are settled; do not reopen them. Skip rows marked `delegated`; their issue tracks them.

An issue written from the project's Task issue form is a complete task packet: implement it like a plan task and follow its Deliver field.

When the user asks to commit or open a PR, finish and verify the task first, then follow the git-delivery skill. Never commit a known-broken or incomplete task. A PR is derived from the full branch diff against the base branch.

Before committing or publishing, verify the exact changes in scope with the project's required checks. A required check that fails, cannot run, or no longer covers the outgoing changes stops that delivery: report the command and reason. Commit or publish only the tree that passed, and process each requested repository independently, as the `git-delivery` skill's delivery reference describes.

Without a commit request, leave the verified changes local, leave the Progress Commit cell blank, and record the changed paths and verification in Notes so a later agent can compare them.

## Load only useful context

Start with:

1. the user's requested outcome or implementation packet;
2. root `AGENTS.md`;
3. the referenced execution plan when one exists;
4. directly relevant code and tests.

Then read only the authoritative documents required by the affected boundary.

For UI work, follow the `build-ui` skill.

For testing or CI work, read the current test guide and workflow configuration.

For data, auth, integration, or deployment work, read the relevant architecture and operational contracts.

## Preflight

Before each queued task:

- inspect the current branch and working tree;
- confirm the task is not already completed and its predecessor tasks are present in the branch history or repository state;
- a previous verified uncommitted task may remain when its Notes identify its exact changes; never include it in this task's commit;
- when the user committed a previous task manually, compare that commit to the recorded work and record it as that task's commit;
- do not absorb unexplained or unresolved changes from a previous or failed task into the new task; stop on unexplained overlap.

Before editing, verify:

- referenced paths and APIs still exist;
- assumptions in the plan remain true;
- the requested behavior is not already implemented;
- affected callers, fixtures, configuration, exports, and data or contract breakage risks are traced before changing shared behavior;
- dependencies and generated artifacts are understood;
- version-sensitive external APIs match the installed version per [external documentation](references/external-docs.md) when local sources are not enough;
- the intended verification boundary exists.

If the plan is stale but the durable outcome is still clear, adapt the implementation to current repository reality without preserving obsolete file-level instructions.

If authoritative product rules conflict materially, surface the conflict rather than selecting a new business rule silently.

## Implementation rules

- Prefer a coherent vertical change over file-by-file work.
- Follow existing repository architecture unless the approved outcome requires changing it.
- Choose the simplest solution that preserves clarity, maintainability, and approved requirements, not merely the fewest lines: reuse existing repository helpers, components, or patterns first, then standard library or native platform capabilities unless the project has its own convention or component, then already-installed dependencies, and write new code only when those do not cleanly fit.
- Justify abstractions, wrappers, options, and configuration by concrete current requirements, approved architecture, or expected load rather than speculative future use.
- Preserve validation and error handling when moving or merging code, and among equally clear options prefer the one that handles edge cases correctly.
- Validate inputs at real boundaries, preserve type safety and established error handling, and never cut trust-boundary validation, data-loss protection, security, accessibility, or requested behavior to make a change smaller. In new internal code where callers, prior validation, or the type system already guarantee an invariant, do not add redundant null, emptiness, or type guards.
- Add dependencies only when the implementation genuinely needs them, not for behavior a few clear lines or the platform can own.
- Do not edit generated files manually; use the repository's generator when applicable.
- Write comments and docstrings only for durable information the code cannot show (non-obvious reasons, invariants, or units); omit comments that narrate the current edit or restate a signature in prose.
- Name modules and identifiers for their specific responsibility and match established codebase verbs for sibling operations; avoid introducing catch-all modules (`utils`, `helpers`, `common`, `misc`) or revision suffixes (`V2`, `Final`, `New`, `Enhanced`) unless an existing project convention or public versioned contract requires them.
- Keep user-facing copy in the product's intended language while keeping engineering artifacts in English.

## Fixes

A flaky or timing-out test is a bug: follow the `write-tests` skill's flake protocol.

For a bug fix:

1. Reproduce the bug with a test at the lowest boundary that shows it, and confirm the test fails for the reported reason.
2. Inspect affected callers before editing and fix the root cause once in shared code rather than patching a symptom in one caller.
3. Confirm the test passes and keep it.

When the root cause is non-obvious, spans multiple components, or resists a first fix attempt, follow [debugging](references/debugging.md). If repeated attempts reveal symptoms elsewhere or point to an architectural or coupling defect, stop and align with the user instead of guessing further.

If the bug cannot be reproduced, stop and report what you tried instead of guessing a fix.

## Verification

When adding, changing, or repairing tests, follow the `write-tests` skill. Keep test coverage proportional to risk: add focused tests for new or changed non-trivial logic (domain branches, loops, parsers, money, data writes, or security) without adding ceremonial tests for trivial changes.

Verify from narrow to broad:

1. focused tests for changed behavior;
2. relevant lint/type/contract checks;
3. broader repository gate when appropriate for the scope.

For visible UI changes, after focused tests and lint or type checks, run build-ui verification at the level the task names, or choose it from build-ui [review](../build-ui/references/review.md) › Verification levels. Record the level (`spot`, `view`, or `full`) with the evidence.

Never claim a check passed unless it actually ran successfully against the exact current tree after the latest edit, and read the full output and exit code before reporting success. Do not extrapolate across boundaries (lint passing does not prove compilation; unit tests passing do not prove all acceptance criteria), and do not accept another agent's success report without inspecting the diff and verification output. Avoid redundant full-suite reruns when fresh verification already covers the identical tree and configuration.

When a check cannot run because of the environment, report the exact limitation and preserve the distinction between passed, failed, and not run. A required check that did not run still blocks a requested commit or publication.

Apply the repeated-failure rule in the project's `AGENTS.md`.

## Diff review

Before completion or commit, read all pending state with `git status --short --untracked-files=all`, `git diff`, and `git diff --cached`, so files inside new untracked directories are not missed. Then inspect the resulting change for:

- scope creep, checked per hunk: split mixed hunks into their logical changes and keep each only when the stated outcome, an acceptance check, or a required security or validation constraint needs it; revert your own unrelated edits, and report unrelated changes you did not make instead of discarding them;
- duplicated or speculative abstractions, redundant internal guards, catch-all modules or revision-suffixed names, and unused options or configuration;
- accidental generated or temporary files;
- stale or edit-narrating comments and docs;
- secrets or personal data;
- unrelated formatting churn;
- inconsistent product copy or engineering language;
- planning metadata leaking into repository-facing artifacts.

## Documentation sync

Update current-state documentation only for facts that became true because of this implementation.

Do not rewrite target-state specifications merely to mirror implementation details.

Do not create a new document when an existing source of truth already owns the information, and do not create unrequested session-summary files at the repository root (such as `SUMMARY.md`, `IMPLEMENTATION_NOTES.md`, or `CHANGES_MADE.md`).

When a change alters a view listed in UI-SPEC's README screenshot column, regenerate that screenshot with the Screenshots command in the same change.

Remove stale claims instead of layering contradictory notes.

Write scratch files (scripts, PR text, screenshots, build output) only to `local-docs/tmp/`, never to the `local-docs/` root or `execution/`. When a plan's final task is done, set its Plan status to `done`.

## Completion report

Return a concise completion report containing:

- what changed;
- verification actually performed and its status;
- commit created when explicitly requested, or the uncommitted paths left local;
- PR opened when explicitly requested, and the last Git action reached;
- for a request spanning several repositories, the per-repository table from the `git-delivery` skill;
- any known risk, deliberate limit, genuine blocker, or follow-up.

Do not add unrequested branch, PR, squash, or merge text.
