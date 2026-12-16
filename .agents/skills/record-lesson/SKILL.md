---
name: record-lesson
description: Use when the user says an agent keeps making the same mistake, asks to "add this to the playbook", "remember this for every project", or "agregalo al playbook", or when a fix reveals a rule every project should follow. Also use when evaluating, adopting, or retiring practices from an external repository, skill catalog, or tool. Records the lesson in the playbook skill that owns that work, as a check when it can be mechanical, and prepares a pull request to the playbook.
---

# Record Lesson

Use this skill to turn an observed, recurring mistake into a durable playbook change.

## Core contract

- One lesson, one owner: the skill whose work produced the mistake. Never create a standalone document.
- Prefer a mechanical check (a CI step, lint rule, or template guard), then a line in the owning skill, then an `AGENTS.md` Always rule only when it applies to every task.
- Rank each fix on the prevention ladder, highest practical rung first: **Control** (the invalid action cannot be expressed: types, constraints, schemas, permissions, required template fields) > **Warning** (a linter, validator, CI check, or runtime assertion rejects it) > **Detection** (tests, review, or logging catch it afterward) > **Rung 0** (prose: a skill line, comment, or reminder).
- When closing a recurring failure, name the device (the concrete mechanism) and the rung it reaches. When the fix stops at Detection or Rung 0 because Control is impractical, state that limit and why instead of calling it prevention.
- Record only what was observed. Cite the project and the file, PR, or session where it happened.
- Write the lesson in the form that matches the failure mode: a positive ordered contract for output shapes, an imperative testable rule for discipline slips, or a required template field for omissions; express real exceptions as observable conditions rather than vague nuance clauses.
- When a recurring failure can be verified against repository, index, or GitHub state, add or update an evaluation scenario in `scripts/evals/` alongside the skill edit.
- When a practice comes from an external repository, skill catalog, or tool, evaluate, adopt, update, or retire it with [references/external-sources.md](references/external-sources.md).

## Steps

1. Ask for the playbook path when it is unknown; never guess it.
2. State the mistake, where it happened, the device that would have prevented it, and its rung on the prevention ladder. Confirm this with the user before editing.
3. Find the owning skill in the playbook README's skill catalog. When none fits, stop and propose a new skill or owner instead of forcing the lesson somewhere.
4. Search the owner for a line that already covers the case. Tighten that line instead of adding a second one.
5. Make the change. For a check, edit the owning skill's asset or reference. For a rule, add a line under `## Gotchas` at the end of the owning SKILL.md, creating that section if it is missing. When the failure is behaviorally verifiable in the offline evaluator, add or update a case in `scripts/evals/` and run `python scripts/evaluate_skills.py --self-test`.
6. Follow the `git-delivery` skill for the branch, commit, and PR when the user asks for them.
7. Remind the user to run the playbook sync script after the merge so machines and projects receive the change.
