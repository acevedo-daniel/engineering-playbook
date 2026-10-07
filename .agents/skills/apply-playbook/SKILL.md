---
name: apply-playbook
description: Bootstrap selected playbook templates into a new project, or audit an existing project for playbook conformance and write a fix plan. Use when the user asks to "apply the playbook", "bootstrap docs", "sync with the playbook", or "audit playbook conformance".
---

# Apply Playbook

Use this skill to bootstrap selected playbook documents into a new project or to inspect an existing project for playbook conformance.

## Core contract

- Use the playbook path or repository URL supplied by the user. If neither is available, ask for it. Never guess the playbook location.
- Use the target project path supplied by the user, or the current workspace only when the user clearly identifies it as the target.
- Bootstrap creates the selected documents. Sync/audit keeps target-project files read-only: report findings and write only a plan under `local-docs/`; wait for `Implement Task N` before changing target files.
- Preserve accurate project-specific content. Do not invent product facts, architecture, commands, or legal requirements.

## Choose a mode

- **Bootstrap:** the user is starting a project and wants selected playbook documents materialized.
- **Sync/audit:** the user wants an existing project checked or aligned with the playbook. Keep this mode read-only.

If the target or mode is unclear, ask before acting.

## Bootstrap a new project

1. Read the playbook README's **Inventory** table and **Fill the template** rules. Select only documents justified by the project's purpose and tooling; keep centralized Layer 2 standards in the playbook.
2. Inspect the target project's requirements, source, manifests, tests, CI, and deployment configuration for facts needed by the selected documents.
3. Copy each selected template to its destination and adapt its content in place.
4. For Evidence documents, use verified current facts. For Decision documents, make design and planning choices concrete; ask for required missing facts before generating and wait for the user's acceptance before treating the specification as approved. Follow `USAGE.md`'s Evidence/Decision contract.
5. Remove template header comments, inapplicable optional sections, and all unfilled placeholders. Verify commands, paths, links, versions, environment keys, URLs, and screenshots against the project.
6. Keep headings and section order consistent with the templates while retaining only content relevant to this project.

## Sync or audit an existing project

Keep all inspection read-only. Inventory its documentation, manifests, source tree, tests, CI, deployment configuration, agent instructions, and installed skills. Classify relevant documents as **RETAIN**, **UPDATE**, **MERGE**, or **REMOVE**, with evidence for each proposed action.

Check these conformance points when they apply:

- Compare project documents with their corresponding playbook templates. For `AGENTS.md`, compare the section headings and order with `templates/agents/AGENTS.template.md`, preserving valid project-specific instructions.
- Inspect `.github/workflows/ci.yml` for a placeholder guard that rejects unfilled `<FILL: ...>` and `<OPTIONAL: ...>` markers and template headers left in the project.
- Confirm the workflow defines the stable `CI Gate` job.
- Resolve `OWNER` and `REPO` from the target repository's configured GitHub remote before querying its Ruleset.
- When GitHub access is available, inspect the main branch Ruleset read-only with `gh api "repos/$OWNER/$REPO/rulesets"`. Check that an active Ruleset targets `main` and requires `CI Gate`; report unavailable access rather than guessing.
- Compare each installed skills directory with the playbook using `diff -r /path/to/playbook/.agents/skills /path/to/installed/skills`. Check project-level and user-level installs that are in scope; do not assume project copies are required.
- Preserve accurate project-specific details. Flag stale, duplicate, missing, or out-of-scope content rather than editing it.

## Report findings

Return a findings table with these columns: **ID**, **File**, **Evidence** (`path:line`), **Severity**, and **Action**. Keep evidence specific and distinguish verified facts from inferences.

Write a queue-ready plan from the adjacent `../plan-implementation/PLAN.template.md` to `local-docs/execution/<slug>.md`. Include only actions supported by findings, resolve missing facts before marking the plan ready, and do not edit the target project until the user asks for `Implement Task N`.
