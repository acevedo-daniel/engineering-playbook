---
document: UI-SPEC
type: implementation-interface-specification
status: template
project: <FILL: project name>
authority: implementation-ui
inherits_from:
  - DESIGN-STANDARD.md
  - DESIGN.md
version: 1.0
last_reviewed: <FILL: YYYY-MM-DD>
---

# <FILL: Project Name> — UI Specification

> Detailed interface, state, responsive, and interaction specification.

# AI READING CONTRACT

This document is the implementation-level source of truth for the UI.

The AI must:

1. Follow specified hierarchy and behavior.
2. Preserve approved flows.
3. Do not add unrequested sections or metrics.
4. Do not interpret pseudo-wireframes as pixel-perfect unless explicitly stated.
5. Preserve semantic meaning when responsive layout changes.
6. Implement all required states.
7. Mark conflicts with `DESIGN.md` instead of silently overriding them.
8. Do not invent missing business rules.

# 1. Global interface rules

## Application shell

<FILL>

## Navigation

<FILL: define public navigation, authenticated navigation, mobile navigation, sidebar usage, and breadcrumbs if applicable>

## Page container

<FILL>

## Standard spacing

<FILL>

## Repeated interaction patterns

<FILL>

## Feedback patterns

<FILL: define toast behavior, inline feedback, and confirmation dialog rules>

## System states

Every production feature should consider: default, hover, focus, active, selected, disabled, loading, success, warning, error, empty, unavailable, permission denied.

# 2. Route inventory

| Route | View | Access | Primary purpose | Priority |
|---|---|---|---|---|
| <FILL> | <FILL> | <public/private> | <FILL> | <P0/P1/P2> |

# 3. View specification template

Copy this entire section for each important view.

---

# View: <FILL: View Name>

## Overview

```text
Route:
Access:
Priority:
Primary user:
Related workflow:
```

**Purpose:** <FILL>

**User goal:** <FILL>

**Success condition:** <FILL>

## Information hierarchy

1. <FILL>
2. <FILL>
3. <FILL>

**Primary action:** <FILL>

**Secondary actions:** <FILL>

**Destructive actions:** <OPTIONAL>

## Layout

### Pseudo-wireframe

```text
┌────────────────────────────────────────────────────────────┐
│ <FILL: header / title / actions>                           │
├────────────────────────────────────────────────────────────┤
│                                                            │
│ <FILL: primary content>                                    │
│                                                            │
├────────────────────────────────────────────────────────────┤
│ <FILL: secondary content>                                  │
└────────────────────────────────────────────────────────────┘
```

**Wireframe notes:** <FILL>

### Responsive behavior

| Viewport | Layout | Key changes |
|---|---|---|
| Desktop | <FILL> | <FILL> |
| Tablet | <FILL> | <FILL> |
| Mobile | <FILL> | <FILL> |

**Maximum width:** <TBD>

**Columns:** <TBD>

**Sticky elements:** <TBD>

## Content sections

Repeat per section.

### Section: <FILL>

**Purpose:** <FILL>

**Content:** <FILL>

**Components:** <FILL>

**Interaction:** <FILL>

**Responsive:** <OPTIONAL: section-specific reflow rules if different from the view-level responsive table>

### Component inventory

| Component | Purpose | Variant | Reusable |
|---|---|---|---|
| <FILL> | <FILL> | <FILL> | <YES/NO> |

## Data

**Required data:** <FILL>

**Optional data:** <FILL>

**Derived data:** <FILL>

**Formatting rules:** <FILL>

## Interactions

### Action: <FILL>

**Trigger:** <FILL>

**Behavior:** <FILL>

**Success:** <FILL>

**Failure:** <FILL>

**Loading:** <FILL>

### Form behavior

If applicable:

| Field | Type | Required | Validation | Help text |
|---|---|---|---|---|
| <FILL> | <FILL> | <YES/NO> | <FILL> | <FILL> |

**Submission:** <FILL>

**Validation timing:** <TBD>

**Server errors:** <FILL>

**Unsaved changes:** <TBD>

### Table/list behavior

If applicable:

**Columns/fields:** <FILL>

**Default sort:** <TBD>

**Search:** <TBD>

**Filters:** <TBD>

**Pagination:** <TBD>

**Row actions:** <FILL>

**Bulk actions:** <OPTIONAL>

**Mobile adaptation:** <FILL>

### Status behavior

| Status | Meaning | Visual treatment | Available actions |
|---|---|---|---|
| <FILL> | <FILL> | <FILL> | <FILL> |

Status must never rely only on color.

### Dialogs and overlays

#### Dialog: <FILL>

**Trigger:** <FILL>

**Purpose:** <FILL>

**Content:** <FILL>

**Primary action:** <FILL>

**Cancel/dismiss:** <FILL>

**Mobile behavior:** <FILL>

## States

| State | Behavior |
|---|---|
| Default | <FILL> |
| Loading | <FILL> |
| Empty | <FILL> |
| Error | <FILL> |
| Partial data | <OPTIONAL> |
| Permission denied | <OPTIONAL> |
| Offline/unavailable | <OPTIONAL> |

## Accessibility

**Heading structure:** <FILL>

**Landmark structure:** <FILL>

**Keyboard order:** <FILL>

**Focus behavior:** <FILL>

**Labels:** <FILL>

**Announcements:** <FILL>

**Contrast:** <FILL>

## Microcopy

| Element | Text |
|---|---|
| Page title | <FILL> |
| Description | <FILL> |
| Primary CTA | <FILL> |
| Empty-state message | <FILL> |
| Error message | <FILL> |
| Confirmation | <FILL> |

## Acceptance criteria

- [ ] <FILL>
- [ ] Loading state implemented.
- [ ] Empty state implemented.
- [ ] Error state implemented.
- [ ] Keyboard interaction verified.
- [ ] Mobile layout verified.
- [ ] No unrequested UI added.

# 4. Shared component specification

## Component: <FILL: name>

**Purpose:** <FILL>

**Variants:** <FILL>

### Anatomy

```text
<Component>
 ├── <FILL>
 ├── <FILL>
 └── <FILL>
```

**Props / inputs:** <FILL>

**States:** default, hover, focus, active, disabled, loading, selected, error.

**Responsive behavior:** <FILL>

**Accessibility:** <FILL>

**Do not:** <FILL>

# 5. Global state matrix

| Feature | Loading | Empty | Error | Disabled | Permission |
|---|---:|---:|---:|---:|---:|
| <FILL> | ✓/— | ✓/— | ✓/— | ✓/— | ✓/— |

# 6. Responsive matrix

| View | Mobile | Tablet | Desktop | Notes |
|---|---|---|---|---|
| <FILL> | <FILL> | <FILL> | <FILL> | <FILL> |

# 7. Accessibility checklist

- [ ] Semantic headings.
- [ ] Keyboard navigation.
- [ ] Visible focus.
- [ ] Dialog focus management.
- [ ] Form labels.
- [ ] Error association.
- [ ] Status not color-only.
- [ ] Appropriate touch targets.
- [ ] Reduced motion.
- [ ] Meaningful image alternatives.
- [ ] Screen-reader announcements where needed.

# 8. Implementation drift log

| Area | Specification | Implementation | Reason | Approved |
|---|---|---|---|---|
| <FILL> | <FILL> | <FILL> | <FILL> | <YES/NO> |

Unapproved drift should be treated as a defect.

# 9. Final UI audit

## Structure

- [ ] Every P0 route is specified.
- [ ] Every major workflow is complete.
- [ ] Hierarchy matches user goals.
- [ ] No redundant sections exist.

## States

- [ ] Loading complete.
- [ ] Empty complete.
- [ ] Errors complete.
- [ ] Disabled states complete.
- [ ] Permission states complete where relevant.

## Responsive

- [ ] Mobile intentional.
- [ ] Tablet intentional.
- [ ] Desktop intentional.
- [ ] No accidental horizontal overflow.

## Accessibility

- [ ] Keyboard verified.
- [ ] Focus verified.
- [ ] Labels verified.
- [ ] Contrast verified.
- [ ] Motion verified.

## Product quality

- [ ] Data looks realistic.
- [ ] Copy looks intentional.
- [ ] Components feel consistent.
- [ ] No placeholder UI remains.
- [ ] No decorative feature exists without purpose.
