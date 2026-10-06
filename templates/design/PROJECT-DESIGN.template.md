---
mode: decision
status: template
---

# <FILL: Project Name> — Design direction

> Product-specific visual, UX, and interaction direction.

<!--
TEMPLATE — PROJECT-DESIGN.md
Place: /design/PROJECT-DESIGN.md
When: the project needs product-specific visual direction, design tokens, and standards adaptations.
Rules:
- Define a concrete visual identity and design tokens tailored to the product.
- Keep Section 13 as the single canonical token registry; never duplicate values.
- Update this document in place when refining product direction.
- When materializing, set status: approved and remove this comment.
-->

## 1. Product context

- **Summary:** <FILL: product, core value, and target user outcome>
- **Users and environment:** <FILL: personas, context, devices, and usage frequency>
- **Core workflows:** <FILL: primary, frequent secondary, and critical or recovery workflows>
- **Value and trust:** <FILL: key capability and how the UI establishes credibility, data integrity, and security>

## 2. Visual direction and expression

### 2.1 Aesthetic statement

> <FILL: personality, atmosphere, and visual character>

- **Signature move:** <FILL: the one distinctive composition, interaction, or finish detail>

### 2.2 Visual expression and density

Select exactly one expression tier and one density tier:
- **Expression level:** <FILL: E0 Neutral Workspace | E1 Branded Product | E2 Product Marketing | E3 Brand World>
- **Density level:** <FILL: D0 Marketing | D1 Light SaaS | D2 Standard Workspace | D3 Operational | D4 Expert Dense>
- **Rationale:** <FILL: why this visual expression and density fit the product and daily workflow>

### 2.3 Visual tension and spectrum positioning

- **Anchors:** clean ↔ expressive; soft ↔ precise; friendly ↔ technical; editorial ↔ operational; spacious ↔ dense
- **Positioning:** <FILL: concise position across these tensions>
- **Design consequence:** <FILL: what the position requires and rules out>

### 2.4 Tone, voice, and terminology

- **Product language and locale:** <FILL: language and BCP 47 locale>
- **Writing register:** <FILL: neutral professional, institutional, conversational, friendly, or technical>
- **Regional voice:** <FILL: neutral, allowed regionalisms, or explicit dialect and pronoun policy>
- **Terminology:** <FILL: domain terms, action labels, and user-facing vocabulary>
- **Microcopy:** <FILL: action, error, confirmation, and other copy rules>

Locale defines formatting behavior; writing register and regional voice are separate decisions.

## 3. Must feel and must not feel

### 3.1 Must feel

- **Traits:** <FILL: choose 3–5 defining traits, such as precise, calm, approachable, or trustworthy>
- **Experience:** <FILL: clarity, navigation, feedback, and operational confidence>

### 3.2 Must not feel

- <FILL: generic, cluttered, over-decorated, cold, confusing, or other product-specific qualities to avoid>

## 4. Relationship to the global standard

Defines how this product adopts, adapts, or intentionally deviates from the playbook's global design standard.

### 4.1 Adopted directly

<FILL: global principles adopted without modification>

### 4.2 Adapted principles

| Global principle | Product adaptation | Rationale |
|---|---|---|
| <FILL: principle> | <FILL: product adaptation> | <FILL: rationale> |

### 4.3 Intentional deviations

<!-- Leave the table empty with "None" only when no deviations exist. -->
| Global principle | Deviation | Rationale |
|---|---|---|
| <FILL: principle> | <FILL: deviation> | <FILL: rationale> |

## 5. Selected references and principles

<!-- Choose 2-4 references from the playbook's docs/DESIGN-REFERENCES.md or domain benchmarks. -->

| Reference product | Adopt | Reject | Product application rationale |
|---|---|---|---|
| <FILL: product> | <FILL: specific principle> | <FILL: unsuitable pattern> | <FILL: why it serves the workflow> |
| <FILL: product> | <FILL: specific principle> | <FILL: unsuitable pattern> | <FILL: why it serves the workflow> |

<!-- <OPTIONAL: delete this section if the product has no distinct brand or media direction to define.> -->
## 6. Brand and media direction

<FILL: wordmark and logo rules, imagery role and style, screenshot treatment, and forbidden media; or delete if not applicable>

## 7. Visual system

*Exact colors, type, sizes, and dimensions live only in the canonical token registry.*

### 7.1 Color strategy

<FILL: canvas and surface roles, contrast approach, brand and semantic colors, and prohibited combinations>

### 7.2 Typography strategy

<FILL: UI and display typefaces, monospace use, and hierarchy; remove roles that are not needed>

### 7.3 Geometry and radius hierarchy

- **Shape character:** <FILL: sharp, restrained, balanced, or soft>
- **Radius roles:** controls radius-sm; containers radius-md; overlays radius-lg; status tags radius-pill

### 7.4 Iconography

<FILL: icon family, stroke or fill style, sizing, and accessible names>

### 7.5 Accessibility baseline

Use WCAG 2.2 AA as the product UI baseline. Define product-specific presentation and interaction decisions here.

- **Contrast:** <FILL: token pairs and verification notes>; normal text 4.5:1, large text 3:1, and meaningful graphics or controls 3:1.
- **Keyboard and focus:** <FILL: focus treatment, order, skip links, and keyboard behavior>; keep focus visible and unobscured.
- **Semantics and labels:** <FILL: headings, landmarks, native controls, accessible names, and icon-only labels>; prefer native semantics to ARIA.
- **Status and feedback:** <FILL: text, icon, shape, or pattern treatments>; meaning must not depend on color alone.
- **Forms and dialogs:** <FILL: labels, instructions, errors, naming, focus entry, containment, Escape, and focus return>
- **Motion:** <FILL: non-essential transitions and the reduced-motion fallback>
- **Touch and pointer targets:** <FILL: preferred compact control size and spacing>; use 44-48 CSS px touch, 24 x 24 pointer minimum unless an exception applies.

## 8. Layout

<FILL: composition, surface hierarchy, grid, container widths, and spacing between major areas>

<!-- <OPTIONAL: include only when the product needs project-specific surface or component direction.> -->
## 9. Surfaces and key components

<FILL: card and table surfaces, control treatments, focus appearance, and overlay behavior>

<!-- <OPTIONAL: include only when motion needs product-specific rules.> -->
## 11. Motion and transitions

<FILL: motion character, allowed and forbidden transitions, and reduced-motion behavior>

<!-- <OPTIONAL: include only when the product has specific UI patterns to prohibit.> -->
## 12. Explicit anti-patterns

<FILL: product-specific UI patterns to avoid>

## 13. Canonical token registry

This is the single source of definitive design values used by the code.

### 13.1 CSS custom properties

~~~css
:root {
  /* Colors */
  --canvas: <FILL: root background>; --surface: <FILL: container and card background>;
  --surface-raised: <FILL: dialogs, sheets, and popovers>;
  --foreground: <FILL: primary text>; --foreground-secondary: <FILL: supporting text>;
  --foreground-muted: <FILL: tertiary, disabled, and placeholder text>;
  --border-subtle: <FILL: internal dividers>; --border: <FILL: default structural borders>;
  --border-strong: <FILL: emphasized, active, and focused borders>;
  --primary: <FILL: primary action color>; --primary-foreground: <FILL: text on primary>;
  --secondary: <FILL: secondary action background>; --secondary-foreground: <FILL: text on secondary>;
  --accent: <FILL: highlight color>; --accent-foreground: <FILL: text on accent>;
  --success: <FILL: positive state>; --warning: <FILL: caution or pending state>;
  --danger: <FILL: error or destructive state>; --info: <FILL: informational state>;

  /* Typography */
  --font-sans: <FILL: primary UI font stack>; --font-display: <FILL: display font or var(--font-sans)>;
  --font-mono: <FILL: monospace stack or remove if unused>;
  --text-xs: <FILL: metadata size>; --text-sm: <FILL: secondary UI size>;
  --text-base: <FILL: body size>; --text-lg: <FILL: subheading size>;
  --text-xl: <FILL: section title size>; --text-2xl: <FILL: view header size>;
  --text-3xl: <FILL: hero or display size>;
  --leading-tight: <FILL: heading line height>; --leading-normal: <FILL: body line height>;
  --leading-relaxed: <FILL: editorial line height>;
  --font-weight-normal: <FILL: regular weight>; --font-weight-medium: <FILL: medium weight>;
  --font-weight-semibold: <FILL: semibold weight>; --font-weight-bold: <FILL: bold weight>;

  /* Spacing and geometry */
  --spacing-xs: <FILL: compact gap>; --spacing-sm: <FILL: control padding and row gap>;
  --spacing-md: <FILL: component padding and container gap>; --spacing-lg: <FILL: card padding and section gap>;
  --spacing-xl: <FILL: large panel padding>; --spacing-2xl: <FILL: major section gap>;
  --radius-sm: <FILL: controls>; --radius-md: <FILL: cards and panels>;
  --radius-lg: <FILL: modals and dialogs>; --radius-pill: <FILL: tags and badges>;

  /* Layout and motion */
  --control-height-sm: <FILL: compact controls>; --control-height-md: <FILL: standard controls>;
  --control-height-lg: <FILL: prominent controls>;
  --max-width: <FILL: container width>; --gutter-desktop: <FILL: desktop margin>;
  --gutter-tablet: <FILL: tablet margin>; --gutter-mobile: <FILL: mobile margin>;
  --motion-fast: <FILL: micro-interaction timing>; --motion-normal: <FILL: container timing>;
  --motion-slow: <FILL: drawer timing and easing>;
  --shadow-xs: <FILL: subtle control shadow>; --shadow-sm: <FILL: resting card elevation>;
  --shadow-hover: <FILL: interactive hover elevation>; --shadow-raised: <FILL: floating surfaces>;
  --shadow-dialog: <FILL: modal elevation>;
}
~~~

### 13.2 Breakpoint constants

*Media queries cannot use CSS custom properties; define breakpoints as build constants or direct media query values.*

| Token | Min-width boundary | Primary layout change |
|---|---|---|
| sm | <FILL: e.g. 640px> | <FILL: single-column stack, full-width cards, or navigation change> |
| md | <FILL: e.g. 768px> | <FILL: reflow to two columns or collapse secondary navigation> |
| lg | <FILL: e.g. 1024px> | <FILL: add persistent navigation or multi-pane content> |
| xl | <FILL: e.g. 1280px or 1440px> | <FILL: widen gutters or center a max-width container> |

## 14. Design audit checklist

- [ ] Product personality and brand intent are clear and specific.
- [ ] Expression and density are chosen with a rationale.
- [ ] The token registry is complete, canonical, and not duplicated elsewhere.
- [ ] Controls have intentional tactile affordance, hierarchy, and role-appropriate radius.
- [ ] Typography has a deliberate role and weight hierarchy.
- [ ] View-level responsive behavior is specified in UI-SPEC.
- [ ] The signature move distinguishes the product from generic templates.
- [ ] No required placeholders or unresolved decisions remain.
