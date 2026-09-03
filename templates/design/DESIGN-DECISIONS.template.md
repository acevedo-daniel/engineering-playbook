---
document: DESIGN-DECISIONS
type: design-decision-log
status: template
project: <FILL: project name>
authority: decision-record
inherits_from:
  - DESIGN-STANDARD.md
  - DESIGN.md
version: 1.0
last_reviewed: <FILL: YYYY-MM-DD>
---

# <FILL: Project Name> — Design Decisions

> Concrete design decisions with context, alternatives, and rationale.

# AI READING CONTRACT

This document records approved design decisions. It is a source of truth for implementation.

The AI must:

1. Treat `APPROVED` decisions as binding constraints.
2. Treat `PROPOSED` decisions as pending — do not implement without confirmation.
3. Treat `SUPERSEDED` decisions as historical context only — follow the replacement.
4. Treat `REJECTED` decisions as explicitly excluded options.
5. Do not modify decision status without authorization.
6. When implementation conflicts with a recorded decision, flag the conflict instead of silently overriding.
7. Use decisions as constraints when generating UI code.

# 1. Decision index

| ID | Title | Status | Date | Area |
|---|---|---|---|---|
| DD-001 | <FILL> | <FILL> | <FILL> | <FILL> |

Status values: `PROPOSED`, `APPROVED`, `SUPERSEDED`, `REJECTED`.

Area: freeform (e.g. `color`, `typography`, `geometry`, `layout`, `navigation`, `component`, `interaction`).

# 2. Decision entries

Copy this block once per decision.

---

## DD-<FILL: number> — <FILL: title>

**Status:** <FILL: PROPOSED / APPROVED / SUPERSEDED / REJECTED>

**Date:** <FILL: YYYY-MM-DD>

**Area:** <FILL>

**Supersedes:** <OPTIONAL: DD-XXX>

**Superseded by:** <OPTIONAL: DD-XXX>

### Context

<FILL: what situation or problem prompted this decision>

### Options evaluated

| Option | Pros | Cons |
|---|---|---|
| <FILL> | <FILL> | <FILL> |
| <FILL> | <FILL> | <FILL> |

### Decision

<FILL: the chosen option and how it should be applied>

### Rationale

<FILL: why this option was chosen over alternatives>

### Consequences

<FILL: what this decision enables, constrains, or requires downstream>

### Related

- <OPTIONAL: links to DESIGN.md sections, UI-SPEC views, references, or other decisions>
