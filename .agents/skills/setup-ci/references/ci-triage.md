# CI failure triage

Load this reference when a required check fails on a pull request or branch, when a command passes locally but fails in CI, or before anyone re-runs a red build. A red check is a claim, not a diagnosis: establish what failed, which class of failure it is, and whether the change under test caused it before editing code or re-running.

## 1. Get the real log

Fetch the failing job's log, not the check summary:

```bash
gh pr checks <pr-number>
gh run view <run-id> --log-failed
gh run view <run-id> --job <job-id> --log
```

Record the commit SHA under test, the runner image, and the tool versions the log prints. A failure on an older SHA is a different problem from a failure on the current head. When `gh` access is unavailable or the log is truncated or summarized, ask for the full job log; never diagnose from a summary line such as `Process completed with exit code 1`.

## 2. Read from the first error

Read the failing step from the top. The first error is usually the cause; later errors are cascade from it or from the runner giving up. Quote the exact lines and name the step and command that produced them.

## 3. Classify

Assign exactly one class and write one sentence of evidence for it. A failure that cannot be classified is not ready for a fix.

| Class       | Signal                                                                                                                         | Confirmed by                                                                                                    |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Bug         | Deterministic failure in repository code or tests                                                                              | The same assertion or error on every run of the same SHA                                                        |
| Flaky       | Intermittent result from timing, ordering, shared state, or network inside the test                                            | A green run of the same job on the same SHA, or a repeated local run that fails intermittently                  |
| Environment | Runner, tool version, cache, disk, or memory mismatch, or a transient infrastructure failure outside the project's code        | A version that differs from local, a failure before project code runs, or runner, network, or registry evidence |
| Pipeline    | The workflow itself is wrong: YAML error, path filter, working directory, missing install step, or a target the PR cannot meet | The command passes against the PR's own build and the workflow line or target is demonstrably wrong             |

Transient infrastructure evidence is concrete log text: a runner that failed to start or lost communication, a registry or network `5xx` or connection reset, or a rate-limit response. A timeout inside a test is not infrastructure evidence; treat it as flaky or bug.

## 4. Decide ownership

Compare with the base branch before calling any failure pre-existing or unrelated:

```bash
gh run list --branch <base> --workflow <workflow> --limit 10
gh run list --commit <sha> --workflow <workflow>
```

If the same job fails on recent base-branch runs, the failure is pre-existing: say so and link the run. To test the base directly, run the failing command in a disposable worktree and remove it afterwards:

```bash
base_dir="$(mktemp -d)"
git worktree add "$base_dir" "$(git merge-base HEAD origin/<base>)"
(cd "$base_dir" && <failing command>)
git worktree remove --force "$base_dir"
```

When a job runs only on pull requests, no base-branch run exists: say so instead of implying a comparison, and establish ownership from the diff. For a dependency bump, inspect the lockfile diff and the resolved tool versions, not only the source diff.

## 5. Reproduce with CI's versions

Run the failing command with the runtime and tool versions from the log, the same working directory, environment variables, and install step. If it does not reproduce, list every concrete difference found (OS, runtime, dependency resolution, environment variable, timezone, parallelism, cached state); "cannot reproduce" is a finding, not a reason to retry.

## 6. Choose exactly one action

- **Retry** only with cited evidence of a transient infrastructure failure, or of a confirmed flaky test on the same SHA. Re-run only the failed jobs (`gh run rerun <run-id> --failed`). A flaky test still gets its follow-up through the [write-tests flake protocol](../../write-tests/SKILL.md#flake-protocol); a passing retry is not a repair.
- **Fix code** for a deterministic bug: name the file, line, and change.
- **Fix pipeline** for a demonstrably broken workflow definition or target: name the workflow file and line.

Environment failures that are not transient (a tool version or image mismatch) are fixed in code or pipeline, whichever owns the version.

Never:

- re-run without evidence for a transient failure or a flake;
- skip, delete, or weaken a failing test to turn the check green;
- add `continue-on-error`, `if: always()`, or a path filter to hide a real failure;
- call a failure unrelated without the base-branch comparison above.

## 7. Report

Re-run the check after the fix and report:

```text
Check:       <name> on <SHA>
First error: <quoted line> (<step>, <command>)
Class:       bug | flaky | environment | pipeline (<one-sentence evidence>)
Ownership:   introduced by <commit or file:line> | pre-existing (<run link>) | PR-only job, judged from the diff
Reproduced:  yes (<command>) | no (<differences>)
Action:      retry | fix code | fix pipeline (<reason>)
Result:      <run link>
```
