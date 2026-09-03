---
document: DESIGN-STANDARD
mode: decision
type: global-design-standard
status: template
scope: playbook-maintenance
authority: global-principles
---

# Design Standard

> Global design principles, quality expectations, and decision framework.
> Maintenance template: used exclusively to maintain or evolve the centralized Layer 2 standard (docs/DESIGN-STANDARD.md). Never copied to individual project repositories.

# AI READING CONTRACT

Mode: **decision** (Canonical contract: `USAGE.md`). Represents Layer 2 (Global Operational Standard Maintenance).

Rules:
1. This template is exclusively for playbook maintenance. Do not copy into project repositories (use `docs/DESIGN-STANDARD.md` directly as a centralized reference).
2. Apply principles and element hierarchies, not a fixed visual skin; adapt decisions to product context.
3. Project-specific `PROJECT-DESIGN.md` defines exact tokens and overrides global defaults when justified.

# 1. Design philosophy

## Core statement

<FILL: concise statement describing the overall design philosophy>

## Design goals

- <FILL>
- <FILL>
- <FILL>

Consider: clarity, usability, refinement, hierarchy, trust, accessibility, responsiveness, consistency, perceived quality, maintainability.

## Definition of professional quality

<FILL: what must be true before an interface is considered professionally finished>

Cover: visual consistency, interaction completeness, edge states, responsiveness, accessibility, content quality, production realism, and polish.

# 2. Global principles

Repeat this structure for each principle.

## Principle: <FILL: name>

**Intent**

<FILL>

**Required behavior**

- <FILL>

**Avoid**

- <FILL>

**Contextual exceptions**

- <FILL>

# 3. Visual hierarchy

## Hierarchy model

<FILL>

Consider scale, spacing, weight, contrast, position, grouping, and surface hierarchy.

## Primary vs secondary information

<FILL>

## Progressive disclosure

<FILL>

## Density

<FILL: explain how density should adapt between marketing, browsing, operational, and data-heavy surfaces>

# 4. Spacing

## Philosophy

<FILL>

## Base scale

<FILL: define preferred default foundation / global fallback scale, e.g. 8px grid with 4px half-steps>

```text
space-1:
space-2:
space-3:
space-4:
space-6:
space-8:
space-12:
space-16:
```

## Rules

<FILL>

# 5. Typography

## Philosophy

<FILL>

## Font roles

| Role | Requirement | Notes |
|---|---|---|
| Primary sans | <FILL> | <FILL> |
| Display | <OPTIONAL> | <FILL> |
| Mono | <OPTIONAL> | <FILL> |

## Type roles

- display;
- hero;
- page title;
- section title;
- subsection;
- body large;
- body;
- small;
- label;
- caption;
- metric;
- operational data.

## Rules

<FILL: cover scale hierarchy (data < body < section < title < hero) as candidate defaults, line length, line height, tracking, weight, uppercase usage, numerical data, and monospace usage>

## Anti-patterns

<FILL>

# 6. Color

## Philosophy

<FILL>

## Conceptual roles

| Role | Purpose |
|---|---|
| Canvas | <FILL> |
| Surface | <FILL> |
| Raised surface | <FILL> |
| Primary foreground | <FILL> |
| Secondary foreground | <FILL> |
| Muted foreground | <FILL> |
| Border | <FILL> |
| Strong border | <FILL> |
| Brand/accent | <FILL> |
| Success | <FILL> |
| Warning | <FILL> |
| Danger | <FILL> |
| Information | <OPTIONAL> |

## Brand vs semantic color

<FILL>

## Contrast

<FILL>

## Anti-patterns

<FILL>

# 7. Geometry

## Philosophy

<FILL>

## Radius logic

| Surface category | Preferred geometry |
|---|---|
| Marketing / hero surfaces | <FILL> |
| Content cards | <FILL> |
| Dense operational panels | <FILL> |
| Interactive controls | <FILL> |
| Overlays and dialogs | <FILL> |
| Status indicators | <FILL> |

Map individual elements (buttons, inputs, tags, images) in `PROJECT-DESIGN.md` per project.

## Shape consistency and radius hierarchy

<FILL: structural hierarchy (tables / dense surfaces < controls <= cards < dialogs / large surfaces) with candidate default ranges>

## When sharp geometry is appropriate

<FILL>

# 8. Motion

## Philosophy

<FILL>

## Allowed motion

<FILL>

## Duration and timing fallbacks

<FILL: default technical fallback durations, e.g. 150ms micro-interactions, 200-250ms surfaces, 250-300ms modals>

## Reduced motion

<FILL>

## Discouraged motion

<FILL>

# 9. Responsive design

## Philosophy

<FILL>

## Breakpoint strategy

<FILL: e.g. mobile <768px, tablet 768-1023px, desktop >=1024px, wide >=1440px>

## Mobile priorities

<FILL>

## Desktop priorities

<FILL>

## Reflow rules

<FILL>

# 10. Accessibility

## Minimum standard

<FILL>

## Keyboard

<FILL>

## Focus

<FILL>

## Color

<FILL>

## Touch targets

<FILL>

## Motion

<FILL>

## Semantic structure

<FILL>

# 11. Product realism

A portfolio-quality application should feel like a real product.

<FILL>

Consider realistic data, plausible dates, coherent names, believable statuses, no lorem ipsum, no fake vanity metrics, and consistent demo scenarios.

# 12. Global anti-patterns

- <FILL>
- <FILL>
- <FILL>

Evaluate:

- generic dashboard templates;
- decorative metrics;
- excessive cards;
- excessive shadows;
- glassmorphism;
- gratuitous gradients;
- inconsistent radii;
- arbitrary colors;
- meaningless animation;
- oversized icons;
- crowded interfaces;
- tiny text;
- fake charts;
- duplicated navigation;
- unnecessary modal usage.

# 13. Contextual adaptation framework

## Expression levels (E0–E3)

<FILL: define project expression level from E0 (Neutral Workspace), E1 (Branded Product), E2 (Product Marketing), or E3 (Brand World)>

## Density levels (D0–D4)

<FILL: define project density level from D0 (Marketing), D1 (Light SaaS), D2 (Standard Workspace), D3 (Operational), or D4 (Expert Dense)>

## Contextual adaptation matrix

| Product context | Expression | Density | Geometry | Imagery | Motion | Visual tone |
|---|:---:|:---:|---|---|---|---|
| Marketing | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> |
| SaaS workspace | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> |
| Operational tool | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> |
| Editorial | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> |
| E-commerce | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> |
| Healthcare | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> | <FILL> |

# 14. Review checklist

## Visual

- [ ] Hierarchy is intentional.
- [ ] Spacing is consistent.
- [ ] Typography roles are clear.
- [ ] Geometry is contextual.
- [ ] Accent color is controlled.
- [ ] Semantic colors are meaningful.
- [ ] Surfaces do not rely on decorative depth.
- [ ] Repeated components are consistent.

## UX

- [ ] Primary actions are obvious.
- [ ] Secondary actions do not compete.
- [ ] Empty states exist.
- [ ] Errors exist.
- [ ] Loading states exist.
- [ ] Responsive behavior is intentional.

## Accessibility

- [ ] Keyboard works.
- [ ] Focus is visible.
- [ ] Contrast is acceptable.
- [ ] Status is not color-only.
- [ ] Targets are usable.
- [ ] Reduced motion is respected.

## Product realism

- [ ] Product does not look like a generic template.
- [ ] Data is credible.
- [ ] Main workflows are complete.
- [ ] No placeholder content remains.
