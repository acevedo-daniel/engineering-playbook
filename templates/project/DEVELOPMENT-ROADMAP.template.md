---
document: DEVELOPMENT-ROADMAP
mode: decision
type: project-roadmap
status: template
scope: single-project
authority: planning
---

# <FILL: Project Name> — Development Roadmap

> Actionable planning roadmap: sequencing, deliverables, dependencies, and exit criteria.

# AI READING CONTRACT

Mode: **decision** (Canonical contract: `USAGE.md`). Defines approved target reality and planning order.

Rules:
1. Derive the number, names, and sequence of phases from the current project state and desired target state (greenfield, redesign, refactor, hardening, public-repository pass, migration, etc.). Never force a generic lifecycle.
2. Establish concrete, observable deliverables and testable exit criteria for every phase.
3. Keep the active phase focused and refer to relevant architectural or design specifications (`ARCHITECTURE.md`, `PROJECT-DESIGN.md`, `UI-SPEC.md`).
4. Treat phase labels, phase numbers, task numbers, and milestone labels as planning metadata only. They may appear in this roadmap, but they must not be copied into branch names, commit subjects, PR titles or bodies, squash messages, tags, filenames, directories, identifiers, or labels.
5. When converting roadmap work into implementation or delivery language, use the durable product or engineering outcome instead of the planning container. Use `$plan-implementation` for execution planning and `$git-delivery` for repository-facing delivery text when those skills are available.

---

## 1. Project Objective & Focus

### 1.1 Objective
<FILL: 1-2 sentences describing the project's goal, the problem it solves, and the nature of the initiative (e.g. greenfield build, visual redesign, architectural refactor, performance hardening, open-source preparation)>

### 1.2 Current Focus
- **Active Phase:** Phase <FILL: X> — <FILL: Phase Name>
- **Immediate Outcome:** <FILL: single most important capability or milestone being delivered right now>

---

## 2. Roadmap Overview

<!-- Generate rows for the exact phases derived for this initiative (e.g. 2, 3, 5, or 7 phases). -->

| Phase | Milestone / Outcome | Priority | Status |
|---|---|:---:|:---:|
| **Phase 1** | <FILL: first milestone based on current state and desired outcome> | P0 | Active |
| **Phase <N>** | <FILL: subsequent milestone derived from the initiative's actual path> | <FILL: P0/P1> | Next |

*Status values: `Active`, `Next`, `Planned`, `Completed`, `Deferred`.*

---

## 3. Phase Specifications

<!-- Repeat this specification block for each phase derived in the overview table above. -->

### Phase <N> — <FILL: Phase Name / Outcome>

- **Priority:** <FILL: P0 / P1 / P2>
- **Status:** <FILL: Active / Next / Planned>
- **Depends on:** <FILL: None / Previous Phase Name>

#### Objective
<FILL: what specific capability, architectural state, or verified outcome will exist when this phase is done?>

#### In Scope (Deliverables)
- <FILL: concrete deliverable 1 — what code, module, migration, or view is created or transformed?>
- <FILL: concrete deliverable 2 — what behavior, workflow, or testable integration is delivered?>
- <FILL: concrete deliverable 3 — what specific quality, performance, or documentation criteria is met?>

#### Out of Scope
<FILL: what is intentionally deferred to subsequent phases or future work to maintain execution focus?>

#### Technical Dependencies
<FILL: prerequisites, existing modules, third-party services, or runtime configurations required>

#### Exit Criteria
- [ ] <FILL: automated test, typecheck, build, or linter check that must pass>
- [ ] <FILL: observable runtime behavior, flow verification, or interface inspection>
- [ ] <FILL: documentation, schema, or configuration update reflecting the new state>

---

## 4. Roadmap Maintenance

- **When to update:** Update this roadmap when a phase completes, when real technical constraints arise, or when project priorities shift.
- **How to update:** Edit this document directly in place. Mark completed phases as `Completed`. Move the next phase to `Active`. Avoid separate backlog bureaucracy—keep this file as the single living source of planning truth.
