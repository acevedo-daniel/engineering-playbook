---
name: git-delivery
description: Use whenever the user asks to create, name, draft, or prepare Git delivery artifacts such as branches, commits, pull requests, or squash merge messages, or to push, merge, close a full delivery, or clean up merged branches. Enforce per-task commit choices, the last authorized action, English delivery language, outcome-oriented naming, exact PR structure, and the roadmap-metadata boundary. Also use for "commit the changes", "push", "open the PR", "commit all pending", "merge it", "close the full delivery", "clean merged branches", "haz commit", "crea la rama", "pusheá", "abrí el PR", "commiteá todo lo pendiente", "mergeá", "cerrá la entrega completa", "limpiá las ramas ya integradas", or "mensaje de squash".
---

# Git Delivery

Use this skill for branch names or creation, commit messages or creation, pull request titles or bodies, and squash merge titles or bodies.

## Core contract

- Write all Git delivery artifacts in English.
- Describe the durable engineering or product outcome.
- Planning metadata (roadmap labels, phase, task, and milestone numbers) never appears in delivery text.
- The product UI language is independent from Git delivery language.
- Do not invent verification, behavior, metrics, issue numbers, or affected areas.
- Perform Git or GitHub mutations only when the user explicitly asks for the action, and stop at the last authorized action. Otherwise return text only.

## Authority

This rule controls every Git action, including those other skills and plans trigger:

> Honor the user's commit choice for each task. A push, pull request or merge request never authorizes a new commit. An explicit exclusion stays in force until the user releases it for that scope. Preserve the configured identity and required attribution.

Read [delivery](references/delivery.md) before any mutation. It holds the decision table mapping each request to its maximum outcome, the lifecycle, and examples. In summary:

- implement-only, `not committed`, or `no commitees` leaves index, refs, and remotes alone;
- `commit the changes` creates one scoped local commit and pushes nothing;
- push publishes existing authorized commits; push and open a PR stops at the PR, reusing an existing one;
- merge handles that PR only; closing the full delivery and cleaning merged branches happen only when explicitly requested;
- a task number, proposed branch, commit subject, or plan delivery row grants no authority.

## Delivery lifecycle

One outcome branch carries a coherent multi-task delivery: one commit per task, one pull request, one squash merge. Do not create a new branch merely because execution moved to the next numbered task. See [delivery](references/delivery.md#lifecycle) for manual commits between tasks.

## Derive the delivery outcome

When the request references a roadmap item:

1. Read the requested roadmap item when available.
2. Extract the durable implementation outcome.
3. Discard the roadmap container and numbering.
4. Generate delivery artifacts from the implementation outcome only.

Example transformation:

```text
Input context: roadmap item about improving patient filters
Durable outcome: improve patient filters
Branch: feat/patient-filters
PR title: feat: improve patient filters
```

## Change types

Use the smallest accurate Conventional Commit type:

- `feat` — new product capability
- `fix` — incorrect behavior or regression
- `refactor` — structural change without intended behavior change
- `perf` — performance improvement
- `test` — test-only change
- `docs` — documentation-only change
- `ci` — CI/CD or GitHub Actions
- `build` — build, packaging, or dependency infrastructure
- `chore` — repository maintenance with no better type
- `revert` — revert of a previous change

Use an optional scope only when it materially improves clarity.

## Branch

Format:

```text
<type>/<short-kebab-case-outcome>
```

Rules: lowercase, concise kebab-case, and outcome-oriented, with no planning labels or numbering, personal initials, or temporary implementation wording.

Examples:

```text
feat/patient-filters
fix/auth-return-path
refactor/session-service
ci/stable-gate
```

When explicitly asked to create the branch, create it from the requested base or from the repository's normal base branch after deriving the name.

If the current branch is already the correct outcome branch for the active plan, continue using it instead of creating another branch for the next task. Without standing permission to create a branch, ask once when a commit needs one; never move existing commits off the default branch automatically.

## Commit

Subject format:

```text
<type>(<optional-scope>): <imperative summary>
```

Rules: English, imperative wording, lowercase after the colon, no trailing period, concise (preferably 72 characters or fewer), one cohesive outcome per commit, and no roadmap, phase, milestone, or task numbering.

When explicitly asked to commit changes:

1. inventory each requested repository and its pending paths as [delivery](references/delivery.md#before-committing-or-publishing) describes;
2. ensure the diff belongs to the requested task or cohesive outcome, and stage only its paths, never with blind bulk staging or by disturbing unrelated staged entries;
3. derive the subject from the actual durable change;
4. commit only the tree that passed verification, under this rule:

> Before committing or publishing, verify the exact changes in scope using the project's required checks. Stop the affected delivery if a required check fails, cannot run or no longer covers the outgoing changes. Report the command and reason.

A task coordinate such as `Task 2` may identify what to inspect, but it must not appear in the commit subject merely because it identified the task.

## Pull request

When `gh` needs a body file, write it to `local-docs/tmp/`.

Title format:

```text
<type>(<optional-scope>): <final outcome>
```

Body format is exact:

```md
## Summary

- <concise outcome or reason>
- <optional second summary bullet>

## Changes

- <meaningful final change>
- <meaningful final change>
```

PR rules:

- Use exactly `Summary` and `Changes`, in that order.
- Every content line under both sections is a hyphen bullet.
- Do not add `Verification`, `Testing`, `Test plan`, `Risk`, `Notes`, `Checklist`, `Screenshots`, or any other section unless the user explicitly requests it for that PR.
- Do not list every touched file.
- Do not repeat the title as a bullet.
- Never put the PR number in the PR title (no `(#54)`); the squash title adds it on merge.
- When the delivery resolves a tracked issue, the last Summary bullet is `- Closes #<number>`.
- Keep the body concise and factual.

When authorized to open a pull request, create or reuse one per requested delivery. A delivery row is planning information only. Stop at the last authorized action.

When explicitly asked to open the PR:

1. confirm the branch contains the intended completed delivery and verify its exact head, even when it is already on the remote; if part of it is still uncommitted, identify it and stop, and push unpublished commits only with push authority;
2. inspect the full branch diff against the requested or normal base branch;
3. derive the PR from the complete branch outcome, not only the most recent commit;
4. use the repository's normal base branch unless another base is requested;
5. reuse the open PR for the same head branch instead of opening a second one.

## Squash merge

Squash title:

```text
<type>(<optional-scope>): <final outcome> (#<number>)
```

Use the final PR title followed by its pull request number (`(#<number>)`), which is GitHub's default squash title. Keep that suffix: it links each commit on `main` to its PR. It is a PR reference, not planning metadata, so never strip it. When merging with `gh pr merge --squash`, do not pass `--subject` unless it ends with the same suffix.

Squash body format is exact:

```text
- <durable final change>
- <durable final change>
- <durable final change>
```

Squash rules:

- hyphen bullets only;
- no headings;
- no paragraphs;
- no verification section;
- no checklist;
- no review discussion;
- no planning metadata;
- keep only information worth preserving in `main` history.

## Merge and cleanup

Merge only when asked to merge that PR or to close the full delivery; clean up branches only within that request or an explicit request to clean merged branches. Never bypass a protection: an open, queued, or blocked PR is pending, so preserve its branches and report the actual state.

Before deleting any branch, prove its merge with the read-only checker, run from this skill's `scripts/` directory after `git fetch --prune <remote>`:

```bash
python check_branch_cleanup.py --repo PATH --remote NAME --base BRANCH --branch BRANCH --pr NUMBER
```

Exit 0 means eligible or already clean, 1 preserved work, 2 unavailable or inconsistent evidence; only exit 0 permits deletion. The merge, switch, fast-forward, and guarded deletion steps are in [delivery](references/delivery.md#merge-and-cleanup).

## Final check

Before returning or creating an artifact, verify:

- English delivery language;
- no `phase` or roadmap numbering leaked into repository-facing text;
- correct type and optional scope;
- PR title has no `(#<number>)`; squash title ends with ` (#<number>)`;
- exact requested output shape;
- no unrequested sections;
- no invented facts;
- multi-line bodies use real line breaks, never a literal \n;
- trailers the user or tool requires (for example `Co-authored-by:`) go after a blank line at the end of the message and are not body bullets;
- queued tasks remain on the intended outcome branch unless a new delivery was explicitly requested;
- no action went past the last authorized one, no excluded work was committed or published, and every outgoing tree is the verified one, reported per repository in the [delivery report](references/delivery.md#report).
