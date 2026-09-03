---
document: DESIGN
type: project-design-direction
status: template
project: <FILL: project name>
authority: product-visual-direction
inherits_from: DESIGN-STANDARD.md
version: 1.0
last_reviewed: <FILL: YYYY-MM-DD>
---

# <FILL: Project Name> — Design Direction

> Product-specific visual, UX, and interaction direction.

# AI READING CONTRACT

This document defines how the global design standard is adapted to this product.

The AI must:

1. Prioritize product context over personal aesthetic preference.
2. Treat decisions marked `APPROVED` as authoritative.
3. Treat `<TBD>` as unresolved.
4. Do not borrow styles from other projects unless justified.
5. Do not add features, views, metrics, or workflows not required by the product.
6. Use `DESIGN-STANDARD.md` as a quality framework, not a visual template.
7. Use `DESIGN-DECISIONS.md` for specific decision rationale.
8. Use `UI-SPEC.md` for detailed view implementation.
9. Explain intentional deviations from the global standard.

# 1. Product context

## Product summary

<FILL>

## Primary users

<FILL>

## User environment

<FILL>

Consider device, public/private context, repeated daily use, pressure level, and working conditions.

## Core workflows

1. <FILL>
2. <FILL>
3. <FILL>

## Primary product value

<FILL>

## Trust requirements

<FILL>

## Information density

Choose and explain: low, medium-low, medium, medium-high, high.

Decision: <TBD>

Rationale: <FILL>

# 2. Product personality

Choose 3–6 primary traits.

- <FILL>
- <FILL>
- <FILL>

## Must feel

- <FILL>

## Must not feel

- <FILL>

## Voice and terminology

<FILL: define the product's voice, key terms, and content tone>

# 3. Visual direction

## Direction statement

> <FILL: concise product-specific visual direction>

## Visual keywords

- <FILL>
- <FILL>
- <FILL>

## Visual tension

```text
clean          ↔ expressive
soft           ↔ technical
friendly       ↔ precise
editorial      ↔ operational
spacious       ↔ dense
```

Decision: <FILL>

# 4. Relationship to global standard

## Standards adopted directly

- <FILL>

## Standards adapted

| Global principle | Product adaptation | Reason |
|---|---|---|
| <FILL> | <FILL> | <FILL> |

## Intentional deviations

| Standard | Deviation | Reason | Approved |
|---|---|---|---|
| <FILL> | <FILL> | <FILL> | <YES/NO> |

# 5. Brand and identity

## Product name treatment

<FILL>

## Logo

<TBD>

## Wordmark

<TBD>

## Tagline

<OPTIONAL>

# 6. Color system

## Palette strategy

<FILL>

## Core tokens

```text
canvas:
surface:
surface-raised:

foreground:
foreground-secondary:
foreground-muted:

border:
border-strong:

primary:
primary-foreground:

secondary:
secondary-foreground:

accent:
accent-foreground:

success:
warning:
danger:
info:
```

## Usage rules

<FILL>

## Brand vs semantic colors

<FILL>

## Forbidden combinations

<FILL>

# 7. Typography

## Type strategy

<FILL>

## Families

```text
primary:
display:
mono:
```

## Roles

| Role | Typeface | Weight | Usage |
|---|---|---|---|
| Hero | <TBD> | <TBD> | <FILL> |
| Page title | <TBD> | <TBD> | <FILL> |
| Section title | <TBD> | <TBD> | <FILL> |
| Body | <TBD> | <TBD> | <FILL> |
| Label | <TBD> | <TBD> | <FILL> |
| Data | <TBD> | <TBD> | <FILL> |

# 8. Geometry

## Direction

Choose: sharp, restrained, balanced, soft, highly rounded, mixed/contextual.

Decision: <TBD>

## Radius roles

```text
radius-xs:
radius-sm:
radius-md:
radius-lg:
radius-xl:
radius-pill:
```

## Application

| Element | Radius role | Rationale |
|---|---|---|
| Buttons | <TBD> | <FILL> |
| Inputs | <TBD> | <FILL> |
| Cards | <TBD> | <FILL> |
| Dialogs | <TBD> | <FILL> |
| Images | <TBD> | <FILL> |
| Tags | <TBD> | <FILL> |

# 9. Spacing and layout

## Content width

<TBD>

## Page gutter

<TBD>

## Vertical rhythm

<FILL>

## Grid

<TBD>

## Density rules

<FILL>

# 10. Surface language

## Cards

<FILL>

## Borders

<FILL>

## Shadows

<FILL>

## Section separation

<FILL>

## Backgrounds

<FILL>

# 11. Imagery

## Role

Choose: dominant, supporting, minimal, none.

Decision: <TBD>

## Image style

<FILL>

## Product screenshots

<FILL>

## Cropping

<FILL>

## Overlays

<FILL>

# 12. Iconography

## Library

<TBD>

## Stroke / fill style

<TBD>

## Standard sizes

<TBD>

## Rules

<FILL>

# 13. Motion

## Product motion character

<FILL>

## Allowed motion

<FILL>

## Avoid

<FILL>

## Duration

<TBD>

# 14. Responsive behavior

## Mobile philosophy

<FILL>

## Tablet

<FILL>

## Desktop

<FILL>

## Dense view adaptation

<FILL>

# 15. Explicit anti-patterns

- <FILL>
- <FILL>
- <FILL>

# 16. Design tokens

Only complete after visual direction approval.

```text
# Typography
font-sans:
font-display:
font-mono:

# Color
...

# Spacing
...

# Geometry
...

# Motion
...
```

# 17. Approval record

For detailed decision rationale, see `DESIGN-DECISIONS.md`.

| Area | Status | Date | Notes |
|---|---|---|---|
| Visual direction | <TBD> | | |
| Color strategy | <TBD> | | |
| Typography | <TBD> | | |
| Geometry | <TBD> | | |
| Responsive direction | <TBD> | | |

# 18. Audit checklist

- [ ] Product personality is visible.
- [ ] Global standard was adapted intentionally.
- [ ] Color roles are consistent.
- [ ] Geometry matches product density.
- [ ] Typography matches product tone.
- [ ] No irrelevant dashboard patterns were added.
- [ ] Responsive behavior is intentional.
- [ ] Accessibility is preserved.
