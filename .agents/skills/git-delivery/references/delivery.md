# Delivery authority and lifecycle

Read this before any Git or GitHub mutation: commit, branch, push, pull request, merge, or branch cleanup.

## Authority

The controlling rule:

> Honor the user's commit choice for each task. A push, pull request or merge request never authorizes a new commit. An explicit exclusion stays in force until the user releases it for that scope. Preserve the configured identity and required attribution.

- Read intent, not magic phrases. `not committed`, `no commitees`, `don't commit yet`, and equivalent wording exclude a commit; `commit the changes`, `commiteá`, and equivalent wording request one. The phrases below are examples of intent in Spanish or English.
- An explicit action covers its ordinary necessary mechanics only within the named scope: the named task, delivery, PR, or repositories.
- A later explicit instruction naming excluded work may release that exclusion. When a broad request (`commit everything`, `close the full delivery`) conflicts with a still-active exclusion, leave that work out and report it.
- A task number, a proposed branch, a commit subject, or a plan's delivery row grants no authority. They identify work; the user's request authorizes it.
- Stop at the last authorized action and report what it would take to continue.
- Never edit authors, trailers, or attribution configuration to simulate human authorship. Use the configured Git identity and the trailers the user or tool requires.

## Decision table

| Request                                      | Maximum authorized outcome                                                                                                                                                                                                                  |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Implement only, no commit, or draft Git text | Verified local changes or requested text. Leave index, refs and remotes alone.                                                                                                                                                              |
| Commit this task                             | One scoped local commit. Reuse its branch or create one if required by the project's approved branch policy. No push.                                                                                                                       |
| Commit all pending in named repositories     | Verified, cohesive local commits per eligible repository. Honor exclusions, avoid direct commits on protected/default branches and report skipped paths.                                                                                    |
| Push                                         | Publish already authorized commits on the intended outcome branch. No new commits or PR.                                                                                                                                                    |
| Push and open a PR                           | Publish the intended commits, create or reuse the matching PR and report its CI state. Stop there.                                                                                                                                          |
| Merge this PR                                | Verify and merge that PR only. Report any remaining local cleanup.                                                                                                                                                                          |
| Close the full delivery                      | For the specified outcome, prepare its branch, commit eligible changes, push, create or reuse PR, wait for required checks, squash when permitted, refresh the base and clean the verified delivery branch. Earlier exclusions still apply. |
| Clean already merged branches                | Inspect and clean only proven merged branches within the authorized repository and ownership scope. No commit, push of changes or merge.                                                                                                    |

- Close the full delivery and clean merged branches are opt-in: only an explicit request for them authorizes their extra steps. Delete a branch only after its merge is proven; missing proof preserves it.
- If simple branch creation has no standing permission, request it once when necessary. Full delivery explicitly includes it.
- A task on the default branch with no commit stays local. Do not automatically move pre-existing commits off the default branch.
- A PR-only request with unpublished commits requires push authority. If the intended work is still uncommitted, identify it and stop before publishing an incomplete delivery.
- Opening a PR again for the same head branch reuses the existing open PR: update its title or body only when the branch outcome changed.
- Settings, destructive actions, and protected branches keep their own permission boundaries. Never bypass a protection or force-push to finish a request.

## Before committing or publishing

> Before committing or publishing, verify the exact changes in scope using the project's required checks. Stop the affected delivery if a required check fails, cannot run or no longer covers the outgoing changes. Report the command and reason.

A known limitation is a reason to stop that delivery, not a disclosure that permits it.

### Inventory

Before any mutation, inventory every requested repository:

- Resolve only the named repositories or a clearly bounded workspace. Never infer permission for unrelated repositories, nested dependencies, or other worktrees.
- Deduplicate by repository and worktree.
- For each one, inspect its local rules (`AGENTS.md`), default branch, remote ownership, current branch, divergence from its upstream and base, any ongoing merge, rebase, cherry-pick, or bisect, linked worktrees, an existing PR for the branch, and staged, unstaged, and untracked paths.

### Scope and staging

- Distinguish an explicit bulk request (`commit all pending`) from incidental pending work found while doing something else. Incidental work stays out unless the user names it.
- Group eligible changes by outcome; one cohesive outcome per commit.
- Preserve unrelated staging: stage paths explicitly and leave other index entries as they were.
- Review the full outgoing commits and diff against the current intended base, including generated artifacts, secrets, unrelated edits, and planning labels.
- Never use blind bulk staging (`git add -A`, `git commit -a`), force pushes, resets, stashes, direct pushes to the default branch, or a new branch per task.

### Branch

- Reuse an aligned outcome branch: one whose commits all belong to the same outcome and whose base is the intended base.
- Create a branch from the verified base only within authority and when the changes can be carried over safely.
- Stop that repository for mixed inseparable changes, a detached HEAD, unexpected divergence, or conflicting ownership, and report why.
- Never silently omit intended work from a PR; name what is missing and stop that delivery.

### Verification

- Run focused checks first, then the repository's actual Verify command, with diff hygiene (`git diff --check` and `git diff --cached --check`) and every applicable UI check.
- When only part of a dirty worktree is outgoing, verify that part in a disposable isolated tree (for example a temporary worktree at the staged tree) instead of the mixed checkout.
- Compare tree identities: the tested tree must equal the staged tree before commit (`git write-tree`) and the committed tree before push (`git rev-parse HEAD^{tree}`).
- Reuse earlier evidence only for the identical tree, the same relevant base, and the same verification configuration. Anything else needs a new run.
- Recheck local and remote refs immediately before publishing. If the head moved after verification, verify again; a stale result never publishes a different tree.
- A PR request for a head that is already on the remote still requires verification of that head.
- Repeating a request for an unchanged verified result adds no commit and no PR: report the existing ones.

### Multiple repositories

- Process independent repositories separately; one failure does not stop the others.
- Hold a dependent delivery while its prerequisite fails or is blocked.
- Never roll back a successful repository automatically.
- Do not report success for the whole batch when only part of it succeeded.

### Report

For each repository, report its scope, branch, verified SHA and tree, checks and limitations, the action reached, PR and CI state when applicable, exclusions, remaining local and remote branches, and the next blocking action. When closing a delivery, also report whether the working tree is clean and whether the local base matches the fetched remote tip. Mention only verified state, and keep this report in the response, never in the PR body.

Use one compact table:

| Repository | Branch / SHA                | Checks              | Last action / PR      | Local and remote branches | Pending work                 |
| ---------- | --------------------------- | ------------------- | --------------------- | ------------------------- | ---------------------------- |
| `api`      | `fix/session-expiry@1a2b3c` | Verify passed       | Committed, not pushed | local only                | none                         |
| `web`      | `feat/filters@4d5e6f`       | Verify failed: lint | Stopped before commit | local only                | `src/filters.ts` uncommitted |

## Lifecycle

For a multi-task implementation plan, use one outcome branch for the complete coherent delivery unless the user explicitly requests a different split:

```text
base branch
→ outcome branch
→ task 1 commit
→ task 2 commit
→ task N commit
→ pull request
→ squash merge
```

- Do not create a new branch merely because execution moved to the next numbered task. Queued task prompts continue on the existing outcome branch when it is the branch created for that plan.
- Each commit holds one cohesive task. Never fold a previous uncommitted task into a later narrow commit.
- The user may commit between tasks. Compare their commit to the recorded work for that task, treat it as the task's commit, and keep their authorship.
- A later agent may publish commits it did not create when the user asks; verify them first and add no new commit.

## Examples

- `Implementá la Task 1. No commitees.` Verify and leave the changes local. When the user then commits them manually, recognize that commit and preserve the author's choice.
- `Implement Task 2. Commit the changes.` Verify, then create one local commit for that task on the delivery branch. Do not push.
- `Pusheá y abrí el PR.` Verify the committed work and stop at the PR. A later `Ya lo mergeé, dejá el repo limpio` resumes at merge confirmation and cleans only the proven merged branch.
- `Open the PR` again after it exists: reuse the same PR; one delivery has at most one PR.
- `Commiteá todo lo pendiente en api y web.` Inspect both repositories, commit each eligible outcome locally, and report exclusions. Do not open PRs.
- `Cerrá la entrega completa en api y web con lo que ya está commiteado.` Deliver the existing commits only. If uncommitted edits are part of that outcome, stop that delivery and identify the gap.
