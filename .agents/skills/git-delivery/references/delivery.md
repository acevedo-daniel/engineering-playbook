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
