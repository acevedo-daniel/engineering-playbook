---
mode: decision
status: active
---

# GitHub ruleset standard

> Standard for protecting `main` and governing pull request merges across personal projects and small teams.

## AI reading contract

Mode: **decision** (Canonical contract: [apply-playbook](../.agents/skills/apply-playbook/SKILL.md#evidence-and-decisions)). Represents Layer 2 (Global Operational Standard).

Rules:
1. Protect `main` with one active GitHub Ruleset targeted at the `main` branch.
2. Keep merge governance here; keep technical verification and the `CI Gate` implementation in `docs/CI-TESTING-STANDARD.md`.
3. Keep the default configuration small. Add stricter controls only when a concrete project risk justifies them.

---

## 1. Purpose

This standard defines the minimum GitHub configuration for a protected `main` branch in personal repositories and small teams.

It provides:

- a pull request boundary for every change;
- a predictable review rule for solo and team work;
- one stable technical merge signal, `CI Gate`;
- a linear, squash-based history;
- recovery protection against accidental deletion and force pushes;
- enough governance to keep `main` trustworthy without enterprise process.

The standard governs how changes enter `main`. It does not define the project's test framework, CI commands, deployment pipeline, or product review process.

---

## 2. Responsibility boundary

The two standards work together but have different authorities:

| Document | Owns | Must not own |
|---|---|---|
| [`CI-TESTING-STANDARD.md`](CI-TESTING-STANDARD.md) | Technical verification layers, reproducible CI, workflow semantics, and the stable `CI Gate` check | Approval counts, merge methods, bypass policy, branch deletion, or other GitHub governance settings |
| `GITHUB-RULESET-STANDARD.md` | Ruleset targeting, pull request requirements, review policy, merge history, status-check requirements, recovery controls, and post-merge branch cleanup | Test commands, test coverage, CI job implementation, or deployment correctness |

The dependency is intentionally one-way:

```text
CI workflow produces `CI Gate`
        ->
Ruleset requires `CI Gate` before merge
```

`CI Gate` is the only required check in the Ruleset. The Ruleset does not replace CI, and CI does not replace the Ruleset.

---

## 3. Baseline ruleset

Create one branch Ruleset with:

```text
Name: Protect main
Enforcement status: Active
Target branch: main
```

The baseline is:

| Area | Setting | Standard |
|---|---|---|
| Pull requests | Require a pull request before merging | Enabled |
| Pull request reviews | Required approvals | `0` for solo work; `1` for a small team |
| Conversations | Require conversation resolution before merging | Enabled |
| History | Require linear history | Enabled |
| Merge methods | Allow squash merging | Enabled and recommended as the only method |
| Merge methods | Allow merge commits | Disabled |
| Merge methods | Allow rebase merging | Disabled |
| Status checks | Require status checks to pass before merging | Enabled |
| Status checks | Required check | Exactly one: `CI Gate` |
| Status checks | Expected source | `GitHub Actions`, when GitHub provides the source selector |
| Status checks | Require branches to be up to date before merging | Enabled |
| Branch safety | Restrict deletions / block branch deletion | Enabled |
| Branch safety | Block force pushes | Enabled |
| Bypass | Ruleset bypass actors | Administrative recovery only |

The Ruleset must be **Active**, not only in evaluation mode, for the configuration to protect `main`.

Rulesets are enforced on private repositories only on GitHub plans that support them; on a plan without enforcement, the Ruleset is advisory and a failing `CI Gate` does not block merges. Check the plan before relying on this baseline.

### 3.1 Solo projects

Use `0` required approvals when one person owns and operates the repository. The pull request remains mandatory; the approval count is zero so the owner does not create a ceremonial self-review.

The required merge conditions are still:

```text
pull request exists
+ CI Gate passes
+ all conversations are resolved
+ the merge uses squash
```

### 3.2 Small teams

Use `1` required approval when two or more people regularly contribute. The approval must come from an authorized collaborator who is not the person whose change is being merged when the repository's normal review model makes that distinction possible.

Do not increase the count, add mandatory Code Owners, or introduce multi-stage approval flows by default. Add them only for a specific, documented risk.

---

## 4. Merge policy

Squash is the only recommended and enabled merge method.

Repository settings must therefore:

- enable **Allow squash merging**;
- disable **Allow merge commits**;
- disable **Allow rebase merging**.

The linear-history rule prevents merge commits on `main`. Disabling the other two methods makes the intended history policy explicit and ensures that normal merges produce one focused commit per pull request.

The delivery path is:

```text
short-lived branch -> pull request -> CI Gate -> review rule -> squash merge -> delete branch
```

Do not push directly to `main` as a normal delivery path, even when the contributor has administrative access.

---

## 5. Required status check

The Ruleset must require exactly this check:

```text
CI Gate
```

`CI Gate` is the stable final result of the project's technical checks. The workflow may contain `Quality`, `Tests`, `E2E`, `Production`, or other implementation jobs, but the Ruleset must not require those version- or stack-specific jobs individually.

When GitHub exposes an **Expected source** or equivalent source selector for the required check, select **GitHub Actions**. This prevents an unrelated integration from satisfying the same check name. If the selector is not available, keep `CI Gate` uniquely named and verify that the check is produced by the repository's intended workflow.

Branch freshness is required: enable **Require branches to be up to date before merging**. CI runs on the pull request and not again on `main` (see [`CI-TESTING-STANDARD.md`](CI-TESTING-STANDARD.md) §8), so the pull request's run must verify the exact tree that the squash merge produces. When concurrent merge volume makes repeated branch updates costly, adopt a merge queue instead of relaxing freshness.

The technical contract for creating and maintaining `CI Gate` lives in [`CI-TESTING-STANDARD.md`](CI-TESTING-STANDARD.md).

---

## 6. Recovery and bypass

Bypass is an emergency recovery capability, not a second merge workflow.

Configure bypass only for the repository owner or a narrowly defined administrator role that can recover the repository when the normal path is unavailable. Do not grant routine bypass to contributors, teams, bots, or CI integrations.

Use bypass only for cases such as:

- restoring a damaged branch reference;
- repairing a broken Ruleset or workflow configuration;
- recovering from an incident that makes the normal pull request path unavailable.

After a bypass:

1. record why the bypass was necessary;
2. restore the Ruleset or workflow condition that was bypassed;
3. open a follow-up pull request when a repository change was made;
4. confirm that `main` again satisfies the baseline.

Administrative access is not permission to skip review or CI for ordinary feature work.

---

## 7. Branch lifecycle

Enable GitHub's **Automatically delete head branches** repository setting. After a pull request merges, its feature branch should disappear from the remote repository.

This applies to every short-lived branch named according to the `git-delivery` skill.

Keep long-lived branches only when the project has a concrete release or maintenance need. They are outside this baseline and must not become an alternative path into `main`.

---

## 8. Disabled by default

The following controls are intentionally outside the baseline:

| Control | Default | Reason |
|---|---|---|
| Merge queue | Disabled | Upgrade path when concurrent merge volume makes up-to-date branch updates costly; unnecessary for personal projects and small teams |
| Required signed commits | Disabled | Adds key-management work without being necessary for the baseline merge contract |
| Required deployments | Disabled | Deployment readiness belongs to the project when it has a real environment and a concrete pre-merge need |

These defaults are deliberate, not omissions. Enabling one requires a project-specific reason and a documented workflow that contributors can actually operate.

---

## 9. Application checklist

Configure the repository in this order:

1. Create an active branch Ruleset targeting `main`.
2. Enable the pull request, conversation resolution, linear history, deletion block, and force-push block rules; require up-to-date branches.
3. Set required approvals to `0` for solo work or `1` for a small team.
4. Require only `CI Gate`; select `GitHub Actions` as its expected source when the field is available.
5. Leave merge queue, signed commits, and required deployments disabled unless a documented project need says otherwise.
6. Configure repository merge settings for squash only.
7. Enable automatic deletion of head branches.
8. Confirm that normal contributors cannot bypass the Ruleset.
9. Test the configuration with a small pull request before relying on it for delivery.

---

## 10. Definition of done

A repository meets this standard when:

- [ ] An active Ruleset targets `main`.
- [ ] Every change to `main` requires a pull request.
- [ ] Required approvals are `0` for solo work or `1` for a small team.
- [ ] Conversations must be resolved.
- [ ] Linear history is required.
- [ ] Squash is enabled and merge commits and rebase merges are disabled.
- [ ] Deletion and force pushes are blocked.
- [ ] Exactly one required status check exists: `CI Gate`.
- [ ] The expected source is `GitHub Actions` when GitHub provides that option.
- [ ] Branches must be up to date before merging.
- [ ] Merge queue, signed commits, and required deployments remain disabled by default.
- [ ] Bypass is limited to administrative recovery.
- [ ] Feature branches are automatically deleted after merge.
- [ ] The repository's CI implements `CI Gate` according to [`CI-TESTING-STANDARD.md`](CI-TESTING-STANDARD.md).

---

## 11. Guiding rule

> Protect `main` enough to make the normal path trustworthy, then keep the normal path simple.
