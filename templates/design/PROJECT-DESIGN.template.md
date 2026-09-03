---
document: DESIGN
type: project-design-direction
status: approved
project: <FILL: project name>
authority: product-visual-direction
inherits_from: DESIGN-STANDARD.md
version: 1.0
last_reviewed: <FILL: YYYY-MM-DD>
---

# <FILL: Project Name> — Design Direction

> Product-specific visual, UX, and interaction direction.

# AI READING CONTRACT

This document defines the product-specific design direction and visual identity.

Core principle:
> **Generation IS decision and approval.** When generating this document, be fully decisive, cohesive, and complete. Every specification in this document is **APPROVED and AUTHORITATIVE** upon creation. Do not leave placeholder decisions, `<TBD>` markers, or pending approval states. If adjustments are needed, they will be edited directly in this file.

The AI must:

1. Make concrete, confident design choices (colors, typography, geometry, spacing, tokens) tailored to the product purpose.
2. Never output `<TBD>`, pending statuses, or approval gates. Every choice must be finalized and actionable.
3. Treat this document as the definitive visual source of truth for `UI-SPEC.md` and frontend implementation.
4. Provide production-ready design tokens ready to be consumed immediately in CSS or code.
5. Prioritize product context, information hierarchy, and usability over generic templates or decorative trends.
6. Use `DESIGN-STANDARD.md` as a global quality benchmark.

# 1. Product context

## Product summary

<FILL: 1-2 sentences explaining what the product does and its core value>

## Primary users

<FILL: target users and their primary mental model>

## User environment

<FILL: device types, lighting/workplace conditions, frequency of use, pressure level>

## Core workflows

1. <FILL: primary workflow>
2. <FILL: secondary workflow>
3. <FILL: key operational task>

## Primary product value

<FILL: the single most critical outcome the UI must deliver>

## Trust requirements

<FILL: how the interface establishes credibility, data integrity, and security>

## Information density

Choose and explain: `low`, `medium-low`, `medium`, `medium-high`, `high`.

Decision: <FILL: chosen density level>

Rationale: <FILL: why this density fits the user environment and workflows>

# 2. Product personality

Choose 3–6 primary traits.

- <FILL: e.g. Utilitarian, reliable, precise>
- <FILL: e.g. Calm, focused, uncluttered>
- <FILL: e.g. Modern, engineered, efficient>

## Must feel

- <FILL: positive qualities the user experiences>

## Must not feel

- <FILL: negative qualities or anti-patterns to actively prevent>

## Voice and terminology

<FILL: define product tone, action labels, system messages, and terminology conventions>

# 3. Visual direction

## Direction statement

> <FILL: concise, definitive visual direction statement>

## Visual keywords

- <FILL: keyword 1>
- <FILL: keyword 2>
- <FILL: keyword 3>

## Visual tension

```text
clean          ↔ expressive
soft           ↔ technical
friendly       ↔ precise
editorial      ↔ operational
spacious       ↔ dense
```

Decision: <FILL: position on these spectrums with concrete rationale>

# 4. Relationship to global standard

## Standards adopted directly

- <FILL: global rules from DESIGN-STANDARD.md applied verbatim>

## Standards adapted

| Global principle | Product adaptation | Reason |
|---|---|---|
| <FILL> | <FILL> | <FILL> |

## Intentional deviations

| Standard | Deviation | Reason |
|---|---|---|
| <FILL> | <FILL> | <FILL> |

# 5. Brand and identity

## Product name treatment

<FILL: capitalization, tracking, font weight, and lockup rules>

## Logo

<FILL: logo mark description, SVG reference, or icon glyph>

## Wordmark

<FILL: typography, case, and visual weight for the wordmark>

## Tagline

<FILL or delete if not applicable>

# 6. Color system

## Palette strategy

<FILL: dominant mood, contrast strategy, light/dark mode approach, accent color purpose>

## Core tokens

```text
canvas:               <FILL: hex/hsl, e.g. #090a0f>
surface:              <FILL: hex/hsl, e.g. #12141c>
surface-raised:       <FILL: hex/hsl, e.g. #1b1e2b>

foreground:           <FILL: hex/hsl, e.g. #f3f4f6>
foreground-secondary: <FILL: hex/hsl, e.g. #9ca3af>
foreground-muted:     <FILL: hex/hsl, e.g. #6b7280>

border:               <FILL: hex/hsl, e.g. #1f2438>
border-strong:        <FILL: hex/hsl, e.g. #374151>

primary:              <FILL: hex/hsl, e.g. #2563eb>
primary-foreground:   <FILL: hex/hsl, e.g. #ffffff>

secondary:            <FILL: hex/hsl, e.g. #374151>
secondary-foreground: <FILL: hex/hsl, e.g. #f9fafb>

accent:               <FILL: hex/hsl, e.g. #3b82f6>
accent-foreground:    <FILL: hex/hsl, e.g. #ffffff>

success:              <FILL: hex/hsl, e.g. #10b981>
warning:              <FILL: hex/hsl, e.g. #f59e0b>
danger:               <FILL: hex/hsl, e.g. #ef4444>
info:                 <FILL: hex/hsl, e.g. #06b6d4>
```

## Usage rules

<FILL: guidelines on when to use primary vs secondary vs neutral surfaces>

## Brand vs semantic colors

<FILL: strict rules separating brand accent from status/functional indicators>

## Forbidden combinations

<FILL: color pairs that must never be combined (e.g. low-contrast pairings, competing accents)>

# 7. Typography

## Type strategy

<FILL: pairing rationale, legibility requirements, scale approach>

## Families

```text
primary: <FILL: e.g. Inter, system-ui, sans-serif>
display: <FILL: e.g. Outfit, sans-serif / same as primary>
mono:    <FILL: e.g. JetBrains Mono, monospace>
```

## Roles

| Role | Typeface | Size / Line Height | Weight | Usage |
|---|---|---|---|---|
| Hero | <FILL: family> | <FILL: e.g. 40px / 48px> | <FILL: e.g. 700> | <FILL: landing / key screen headers> |
| Page title | <FILL: family> | <FILL: e.g. 28px / 36px> | <FILL: e.g. 600> | <FILL: view titles> |
| Section title | <FILL: family> | <FILL: e.g. 20px / 28px> | <FILL: e.g. 600> | <FILL: card & panel headings> |
| Body | <FILL: family> | <FILL: e.g. 15px / 24px> | <FILL: e.g. 400> | <FILL: standard reading content> |
| Label | <FILL: family> | <FILL: e.g. 13px / 18px> | <FILL: e.g. 500> | <FILL: form labels, table headers> |
| Data | <FILL: family> | <FILL: e.g. 14px / 20px> | <FILL: e.g. 400> | <FILL: tabular and numerical figures> |

# 8. Geometry

## Direction

Choose: `sharp`, `restrained`, `balanced`, `soft`, `highly rounded`, `mixed/contextual`.

Decision: <FILL: chosen direction>

Rationale: <FILL: why this fits the product personality>

## Radius roles

```text
radius-xs:   <FILL: e.g. 2px>
radius-sm:   <FILL: e.g. 4px>
radius-md:   <FILL: e.g. 8px>
radius-lg:   <FILL: e.g. 12px>
radius-xl:   <FILL: e.g. 16px>
radius-pill: <FILL: e.g. 9999px>
```

## Application

| Element | Radius role | Rationale |
|---|---|---|
| Buttons | <FILL: e.g. radius-md> | <FILL> |
| Inputs | <FILL: e.g. radius-md> | <FILL> |
| Cards | <FILL: e.g. radius-lg> | <FILL> |
| Dialogs | <FILL: e.g. radius-xl> | <FILL> |
| Images | <FILL: e.g. radius-md> | <FILL> |
| Tags / Badges | <FILL: e.g. radius-pill> | <FILL> |

# 9. Spacing and layout

## Content width

<FILL: e.g. 1280px max-width container for dashboards, 768px for reading surfaces>

## Page gutter

<FILL: e.g. 16px on mobile, 32px on tablet, 48px on desktop>

## Vertical rhythm

<FILL: spacing between sections, e.g. 48px desktop / 32px mobile>

## Grid

<FILL: e.g. 12-column fluid grid with 24px gutter>

## Density rules

<FILL: compact table padding vs spacious content areas>

# 10. Surface language

## Cards

<FILL: background, border treatment, padding rules>

## Borders

<FILL: 1px solid subtle borders vs strong dividers>

## Shadows

<FILL: subtle elevation or flat border-driven depth>

## Section separation

<FILL: borders, background alternation, or whitespace rhythm>

## Backgrounds

<FILL: canvas color, gradient accents (if any), pattern usage>

# 11. Imagery

## Role

Choose: `dominant`, `supporting`, `minimal`, `none`.

Decision: <FILL: chosen role>

## Image style

<FILL: photographic tone, illustrations, diagrams, or UI mockups>

## Product screenshots

<FILL: desktop resolution, shadow treatment, bezel/chrome rules>

## Cropping & Overlays

<FILL: aspect ratios and overlay gradients for legibility>

# 12. Iconography

## Library

<FILL: e.g. Lucide Icons / Heroicons / Tabler Icons>

## Stroke / fill style

<FILL: e.g. 1.75px stroke, outline style, consistent 24px bounding box>

## Standard sizes

<FILL: e.g. 14px (badge), 16px (inline button), 20px (action bar), 24px (nav)>

## Rules

<FILL: icons must accompany text labels or have explicit tooltips and aria-labels>

# 13. Motion

## Product motion character

<FILL: snappy and functional vs smooth and cinematic>

## Allowed motion

<FILL: dropdown entry, modal backdrop fade, tab transitions>

## Avoid

<FILL: bouncy springs, slow parallax, distracting decorative loops>

## Duration

<FILL: e.g. 150ms for micro-actions, 250ms for modals/drawers>

# 14. Responsive behavior

## Mobile philosophy

<FILL: mobile-first vs desktop-first with clean adaptation>

## Tablet

<FILL: collapsible sidebars, 2-column card reflow>

## Desktop

<FILL: persistent navigation, multi-column density, optimized workspace>

## Dense view adaptation

<FILL: horizontal table scroll, card view fallback, hidden secondary columns>

# 15. Explicit anti-patterns

- <FILL: anti-pattern 1 to avoid in this project>
- <FILL: anti-pattern 2 to avoid in this project>
- <FILL: anti-pattern 3 to avoid in this project>

# 16. Design tokens

Production-ready tokens ready for implementation in CSS variables or Tailwind config.

```css
:root {
  /* Colors */
  --canvas: <FILL>;
  --surface: <FILL>;
  --surface-raised: <FILL>;
  --foreground: <FILL>;
  --foreground-secondary: <FILL>;
  --foreground-muted: <FILL>;
  --border: <FILL>;
  --border-strong: <FILL>;
  --primary: <FILL>;
  --primary-foreground: <FILL>;
  --secondary: <FILL>;
  --secondary-foreground: <FILL>;
  --accent: <FILL>;
  --accent-foreground: <FILL>;
  --success: <FILL>;
  --warning: <FILL>;
  --danger: <FILL>;

  /* Typography */
  --font-sans: <FILL>;
  --font-display: <FILL>;
  --font-mono: <FILL>;

  /* Geometry */
  --radius-xs: <FILL>;
  --radius-sm: <FILL>;
  --radius-md: <FILL>;
  --radius-lg: <FILL>;
  --radius-xl: <FILL>;

  /* Layout */
  --max-width: <FILL>;
  --gutter: <FILL>;
}
```

# 17. Design audit checklist

- [ ] Product personality and brand intent are clearly expressed.
- [ ] Global standard was intentionally adapted, not copied generically.
- [ ] Color roles and contrast ratios meet accessibility standards (WCAG AA).
- [ ] Geometry matches the intended information density.
- [ ] Typography scale has clear hierarchy and purpose.
- [ ] Responsive behavior is fully specified for mobile, tablet, and desktop.
- [ ] Design tokens are concrete, complete, and ready for code consumption.
- [ ] No placeholder decisions or `<TBD>` markers remain.
