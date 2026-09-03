---
document: DEVELOPMENT-ROADMAP
type: project-roadmap
status: template
scope: single-project
authority: planning-and-prioritization
version: 1.0
last_reviewed: <FILL: YYYY-MM-DD>
---

# <FILL: Project Name> — Development Roadmap

> Modern roadmap for a solo developer or small engineering team.
>
> The roadmap defines **direction, priorities, sequencing, scope, dependencies, and completion criteria**.
> It is not intended to replace the issue tracker, project board, changelog, or technical documentation.

---

# AI READING CONTRACT

This document defines direction, priorities, and sequencing. It is not a technical specification.

The AI must:

1. Treat `APPROVED` decisions as authoritative.
2. Treat `<TBD>` as unresolved; do not invent values.
3. Use roadmap phases for planning context, not implementation detail.
4. Refer to `ARCHITECTURE.md`, `UI-SPEC.md`, and `DESIGN.md` for technical specification.
5. Not add phases, features, or scope items not explicitly in the roadmap.
6. Not invent metrics, timelines, or completion estimates.
7. Preserve the distinction between roadmap scope and issue-level detail.
8. `UI-SPEC.md` and `DESIGN-DECISIONS.md` are authoritative for implementation-level decisions.

---

> **Placeholder convention:** `<FILL: required decision>` · `<TBD: unresolved>` · `<OPTIONAL>` · `<N/A: not applicable>`
> Do not invent values for `<FILL>` or `<TBD>` fields.

---

## Document relationships

| Document | Relationship |
|---|---|
| `ARCHITECTURE.md` | Technical decisions that constrain phase scope; link, do not duplicate |
| `UI-SPEC.md` | Implementation-level view specs; roadmap defines *what*, UI-SPEC defines *how* |
| `DESIGN.md` | Visual direction; roadmap may reference design phases but defers to DESIGN.md |
| `DESIGN-DECISIONS.md` | Design decision rationale; link from Key Decisions when relevant |
| Issue tracker / Project board | Task-level detail; roadmap stays above this level |
| `CHANGELOG.md` | Release history; roadmap is not the changelog |

---

## 0. Document Metadata

**Project:** `<FILL: project name>`  
**Repository:** `<FILL: repository URL>`  
**Status:** `Planning | Active | Maintenance | Archived`  
**Current stage:** `<FILL: stage name>`  
**Last review:** `<FILL: YYYY-MM-DD>`  
**Next review:** `<FILL: YYYY-MM-DD>`  
**Maintainer(s):** `<FILL: name or team>`

---

# 1. Project Direction

## 1.1 Objective

Describe in one concise paragraph what the project is trying to become.

> <FILL: what the project is trying to become>

---

## 1.2 Current Focus

**Active phase:** `Phase X — <FILL: name>`

**Primary objective:**

> <FILL: what is the most important outcome right now>

---

## 1.3 Success Signals

The project is moving in the right direction when:

- <FILL: observable outcome specific to this product>
- <FILL: observable outcome specific to this product>
- <FILL: observable outcome specific to this product>

Consider: user behavior, system reliability, development velocity, and architectural stability.

---

# 2. Roadmap Rules

These rules define how this roadmap should be written and maintained.

## Rule 1 — Outcomes before tasks

Roadmap items describe meaningful results.

Prefer:

> Establish production-ready authentication.

Avoid:

> Create login page.  
> Add logout button.  
> Add middleware.  
> Add JWT helper.

Implementation details belong in Issues or the project board.

---

## Rule 2 — The roadmap is not the backlog

Do not place every implementation task here.

A roadmap item should normally represent:

- a product capability;
- an engineering capability;
- a milestone;
- an architectural change;
- a reliability improvement;
- a security improvement;
- a meaningful release objective.

If an item can be completed in one small commit, it probably belongs in an Issue.

---

## Rule 3 — Priorities before artificial dates

Use dependency order and priority as the primary sequencing mechanism.

Exact dates should only be used when there is a real external constraint.

Prefer:

- Active
- Next
- Planned
- Later

Avoid:

> Finish authentication on March 14

unless March 14 is an actual deadline.

---

## Rule 4 — Every phase needs a clear exit condition

A phase is not complete because "most tasks are done."

It must define explicit exit criteria.

---

## Rule 5 — Dependencies must be visible

If a phase depends on another phase, state it.

Do not rely on hidden assumptions.

---

## Rule 6 — Active scope stays controlled

Do not continuously expand an active phase.

New work should normally be:

- added to a later phase;
- moved to `Candidate Work`;
- tracked as a separate Issue;
- or explicitly swapped with existing scope.

---

## Rule 7 — No speculative architecture

Do not introduce infrastructure or abstractions because they may be useful someday.

Examples:

- microservices;
- queues;
- Redis;
- Kubernetes;
- event buses;
- generic repositories;
- custom abstraction layers;
- complex CI/CD infrastructure.

Add them only when a current requirement justifies the cost.

---

## Rule 8 — Refactoring must have a reason

Avoid roadmap items such as:

> Refactor everything.

Prefer:

> Simplify persistence boundaries before implementing the new booking workflow.

Refactoring should support:

- maintainability;
- reliability;
- performance;
- security;
- developer experience;
- removal of meaningful technical debt.

---

## Rule 9 — Technical debt competes with feature work

Important technical debt must be explicitly prioritized.

Do not keep critical debt as invisible side work.

---

## Rule 10 — Completed work becomes stable history

Once a phase is completed:

- mark it completed;
- record important decisions if needed;
- link the main PR, release, or tracking issue;
- do not continuously rewrite its original scope.

The roadmap should preserve development history without becoming a changelog.

---

# 3. Priority Model

| Priority | Meaning | Use |
|---|---|---|
| **P0 — Critical** | Blocks the product, security, delivery, or next major dependency | Rare |
| **P1 — Important** | Strongly advances the product or engineering foundation | Common |
| **P2 — Valuable** | Useful but not required for the main development path | Selective |
| **P3 — Optional** | Polish, experimentation, convenience, or future enhancement | Later |

### Priority rules

- Not everything can be P0 or P1.
- Dependencies may override preference.
- New ideas do not automatically become active work.
- P0 should remain exceptional.
- P3 work should never block P0/P1 delivery.

---

# 4. Status Model

Use only these statuses unless the project has a strong reason to add more.

| Status | Meaning |
|---|---|
| `📋 Planned` | Accepted into the roadmap but not imminent |
| `⏳ Next` | Expected to begin after the current phase |
| `🔄 Active` | Currently being executed |
| `🚧 Blocked` | Cannot continue because of a known dependency or issue |
| `✅ Completed` | Exit criteria satisfied |
| `⏸ Deferred` | Intentionally postponed |
| `❌ Cancelled` | No longer part of the plan |

### Concurrency guideline

**Solo developer:** normally one major `Active` phase.

**Small team:** multiple active phases are acceptable only when the workstreams are genuinely independent.

---

# 5. Roadmap Overview

Keep this table short.

| Phase | Outcome | Priority | Status |
|---|---|---:|---|
| Phase 1 | <FILL: foundation outcome> | P0 | ✅ Completed |
| Phase 2 | <FILL: current outcome> | P0 | 🔄 Active |
| Phase 3 | <FILL: next outcome> | P1 | ⏳ Next |
| Phase 4 | <FILL: future outcome> | P1 | 📋 Planned |
| Phase 5 | <FILL: later outcome> | P2 | 📋 Planned |

---

# 6. Current Snapshot

> For projects in **Planning** status, this section may be minimal. Expand as phases are activated.

## Active

**Phase X — <FILL: name>**

> <FILL: one-sentence summary of the current objective>

## Next

**Phase X — <FILL: name>**

> <FILL: what should naturally follow the active phase>

## Later

- <FILL: initiative>
- <FILL: initiative>

## Blocked

`None`

or:

- <FILL: blocked item> — <FILL: reason>

---

# 7. Phase Template

Copy this section for every major phase.

---

## Phase X — <FILL: outcome-oriented name>

**Priority:** `P0 | P1 | P2 | P3`  
**Status:** `📋 Planned | ⏳ Next | 🔄 Active | 🚧 Blocked | ✅ Completed | ⏸ Deferred | ❌ Cancelled`  
**Depends on:** `<FILL: Phase X | external dependency | None>`

### Goal

Describe the concrete result this phase should produce.

Focus on the system state or capability that should exist when the phase is complete.

> <FILL: goal>

---

### Why now

Explain why this work deserves its current position.

Possible reasons:

- blocks another capability;
- reduces meaningful technical risk;
- enables users;
- fixes a structural limitation;
- improves security;
- stabilizes development;
- satisfies a validated requirement.

> <FILL: reason>

---

### In scope

Keep this high-level.

- <FILL: deliverable>
- <FILL: deliverable>
- <FILL: deliverable>

Implementation details belong in Issues.

---

### Out of scope

Explicitly defer adjacent work.

- <FILL: deferred capability>
- <FILL: future optimization>
- <FILL: optional enhancement>

---

### Key decisions

Record only decisions that materially constrain this phase.

- <FILL: decision>
- <FILL: decision>

Do not duplicate `ARCHITECTURE.md`, ADRs, API specifications, or setup documentation.

Link them when necessary.

---

### Dependencies

- <FILL: dependency>

If none:

`None`

---

### Risks

#### Risk — <FILL: description>

**Impact:** `Low | Medium | High`

**Mitigation:**

> <FILL: mitigation>

---

### Exit criteria

The phase is complete when:

- [ ] The main objective works end-to-end.
- [ ] Critical edge cases are handled.
- [ ] Required automated checks pass.
- [ ] Relevant documentation is updated.
- [ ] No unresolved P0 defect remains.
- [ ] No known blocker prevents the next phase.

Add phase-specific criteria below:

- [ ] <FILL: criterion>
- [ ] <FILL: criterion>

---

### Tracking

**GitHub Project:** `<FILL: link or N/A>`  
**Tracking Issue / Epic:** `<FILL: #issue or N/A>`  
**Primary PR(s):** `<FILL: link or N/A>`  
**Release:** `<FILL: version or N/A>`

---

### Completion note

> Fill only when the phase is completed.

**Completed:** `<FILL: YYYY-MM-DD>`

**Result:**

> <FILL: short summary>

**Deferred from this phase:**

- <FILL: item>

---

# 8. Definition of Ready

A phase should not become `Active` until:

- its objective is understood;
- major dependencies are known;
- scope is bounded;
- exit criteria exist;
- critical architectural uncertainty is acceptable;
- the team knows what not to include.

Not every implementation detail needs to be known.

The goal is **sufficient clarity**, not exhaustive specification.

---

# 9. Definition of Done

A roadmap phase is `Done` when:

- the intended outcome exists;
- the implementation is integrated;
- required checks pass;
- relevant documentation is current;
- known blocking defects are resolved;
- abandoned temporary code has been removed;
- the next phase can safely build on the result.

> `Code written` is not equivalent to `Done`.

---

# 10. Engineering Quality Gates

These standards apply throughout all phases.

| Gate | Standard | Reference |
|---|---|---|
| Correctness | Core workflows pass; invalid states rejected; errors handled deliberately | — |
| Testing | Prioritize by risk, not coverage %; protect critical logic, security, data integrity | `TESTING.md` |
| Security | Auth, authz, secrets externalized, input validation before public exposure | — |
| Maintainability | Explicit code, small understandable modules, clear boundaries, minimal abstraction | `ARCHITECTURE.md` |
| Developer Experience | Deterministic setup, useful scripts, linting, fast local feedback | `DEVELOPMENT.md` |
| Documentation | Update when changing architecture, env vars, APIs, deployment, or major conventions | respective docs |

---

# 11. Scope Control

Before adding work to the roadmap, ask:

1. Does this solve a current problem?
2. Does it contribute directly to the project objective?
3. Does it unlock another priority?
4. Is there evidence that it is needed now?
5. Can it safely be deferred?
6. Is this actually roadmap-level work, or should it be an Issue?

If the answers indicate low urgency or low impact, move the item to `Candidate Work` or discard it.

---

# 12. Candidate Work

Potential future initiatives that are **not commitments**.

| Candidate | Why it may matter | Trigger to promote |
|---|---|---|
| <FILL: feature> | <FILL: reason> | <FILL: condition> |
| <FILL: optimization> | <FILL: reason> | <FILL: metric / scale / need> |
| <FILL: infrastructure> | <FILL: reason> | <FILL: real operational trigger> |

A candidate becomes a roadmap phase only after explicit prioritization.

---

# 13. Explicit Non-Goals

Document what the project intentionally does **not** optimize for right now.

Examples:

- massive scale;
- multi-region infrastructure;
- native mobile applications;
- plugin ecosystems;
- advanced analytics;
- enterprise customization;
- premature abstraction.

Project-specific non-goals:

- <FILL: non-goal>
- <FILL: non-goal>
- <FILL: non-goal>

---

# 14. Roadmap Maintenance

## When to update

Update the roadmap when:

- requirements change;
- new technical constraints appear;
- assumptions are invalidated;
- user feedback changes priorities;
- risk changes materially;
- a better implementation path is discovered;
- a phase finishes;
- a significant blocker appears.

## Review cadence

For most solo developers and small teams:

> Every **2–4 weeks** is enough.

## During review

- Remove obsolete work.
- Reconsider priorities.
- Verify upcoming dependencies.
- Inspect accumulated technical debt.
- Check whether `Candidate Work` is becoming an uncontrolled backlog.
- Confirm the roadmap still matches the real project.

Avoid editing the roadmap every day. The roadmap should guide development, not become administrative overhead.

## When changing the roadmap

1. Update the affected phase.
2. Explain significant priority changes.
3. Remove obsolete work; preserve completed history.
4. Synchronize the change with Issues/Projects.

---

# 15. Anti-Patterns

## ❌ Giant checklist roadmap

Hundreds of implementation tasks belong in the issue tracker.

---

## ❌ Fake precision

Do not estimate distant work using exact dates, hours, or percentages unless they have real operational value.

The further away the work is, the less detail it should contain.

---

## ❌ Everything is critical

If everything is P0, priority has no meaning.

---

## ❌ Architecture wishlist

Do not add technologies simply because they are popular or interesting.

---

## ❌ Permanent refactor phase

Large refactors require a concrete outcome.

Continuous cleanup should happen alongside development.

---

## ❌ Moving finish line

Do not continuously add requirements to an active phase.

---

## ❌ Roadmap as documentation dump

Do not duplicate:

- README;
- architecture documents;
- API specifications;
- deployment guides;
- ADRs;
- issue descriptions.

Link to them.

---

## ❌ Roadmap as changelog

Record meaningful milestones and completed phases.

Do not document every commit.

---

## ❌ Percent-complete theater

Avoid values such as:

> Phase is 73% complete.

Prefer objective state:

- exit criteria remaining;
- unresolved blockers;
- completed capabilities.

---

# 16. Decision Rule

When choosing between implementation paths:

> Prefer the option that satisfies current requirements with the least unnecessary complexity, while preserving future changeability and remaining easy to understand and verify.

Optimize for **clarity, maintainability, and sustainable delivery** — not theoretical sophistication.

---

# 17. Release Horizon `<OPTIONAL>`

Use only if releases are meaningful for the project.

## Current

`<FILL: vX.Y.Z>`

> <FILL: current production state>

## Next

`<FILL: vX.Y.Z>`

**Target outcome:**

> <FILL: release outcome>

## Later

- <FILL: possible release>
- <FILL: possible release>

Avoid assigning version numbers too far into the future.

---

# 18. Roadmap Change Log `<OPTIONAL>`

Track only meaningful changes to the roadmap itself.

| Date | Change | Reason |
|---|---|---|
| `<FILL: YYYY-MM-DD>` | Initial roadmap created | Project planning |
| `<FILL: YYYY-MM-DD>` | <FILL: change> | <FILL: reason> |

Do not use this as the product changelog.

---

# 19. Maintenance Checklist

Before considering the roadmap healthy:

- [ ] Current phase matches actual development.
- [ ] Only justified work is marked P0/P1.
- [ ] Active scope is bounded.
- [ ] Dependencies are explicit.
- [ ] Every active/next phase has exit criteria.
- [ ] Completed phases are stable.
- [ ] Detailed tasks live outside the roadmap.
- [ ] Candidate work is clearly non-committed.
- [ ] Obsolete items have been removed or cancelled.
- [ ] Documentation references remain valid.

---

# End State

A good roadmap should let a developer understand, in a few minutes:

- where the project is;
- what matters now;
- what comes next;
- why that order exists;
- what is intentionally deferred;
- what must be true before moving forward.

If the document cannot answer those questions clearly, it should be simplified.
