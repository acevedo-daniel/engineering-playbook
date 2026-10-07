---
mode: decision
status: template
---

<!--
TEMPLATE — PROJECT-DESIGN.md
Place: /design/PROJECT-DESIGN.md
When: the project needs product-specific visual direction, design tokens, and standards adaptations.
Rules:
- Define a concrete visual identity and design tokens tailored to the product.
- Keep the Canonical token registry section as the single source of design values; never duplicate them.
- Update this document in place when refining product direction.
- When materializing, set status: approved and remove this comment.
-->

# <FILL: Project Name> — Design direction

> Product-specific visual, UX, and interaction direction.

## Product context

- **Summary:** <FILL: product, core value, and target user outcome>
- **Users and environment:** <FILL: personas, context, devices, and usage frequency>
- **Core workflows:** <FILL: primary, frequent secondary, and critical or recovery workflows>
- **Value and trust:** <FILL: key capability and how the UI establishes credibility, data integrity, and security>

## Visual direction and expression

### Aesthetic statement

> <FILL: personality, atmosphere, and visual character>

- **Signature move:** <FILL: the one distinctive composition, interaction, or finish detail>

### Visual expression and density

Select exactly one expression tier and one density tier:
- **Expression level:** <FILL: E0 Neutral Workspace | E1 Branded Product | E2 Product Marketing | E3 Brand World>
- **Density level:** <FILL: D0 Marketing | D1 Light SaaS | D2 Standard Workspace | D3 Operational | D4 Expert Dense>
- **Rationale:** <FILL: why this visual expression and density fit the product and daily workflow>

### Visual tension and spectrum positioning

- **Anchors:** clean ↔ expressive; soft ↔ precise; friendly ↔ technical; editorial ↔ operational; spacious ↔ dense
- **Positioning:** <FILL: concise position across these tensions>
- **Design consequence:** <FILL: what the position requires and rules out>

### Tone, voice, and terminology

- **Product language and locale:** <FILL: language and BCP 47 locale>
- **Writing register:** <FILL: neutral professional, institutional, conversational, friendly, or technical>
- **Regional voice:** <FILL: neutral, allowed regionalisms, or explicit dialect and pronoun policy>
- **Terminology:** <FILL: domain terms, action labels, and user-facing vocabulary>
- **Microcopy:** <FILL: action, error, confirmation, and other copy rules>

Locale defines formatting behavior; writing register and regional voice are separate decisions.

## Must feel and must not feel

### Must feel

- **Traits:** <FILL: choose 3–5 defining traits, such as precise, calm, approachable, or trustworthy>
- **Experience:** <FILL: clarity, navigation, feedback, and operational confidence>

### Must not feel

- <FILL: generic, cluttered, over-decorated, cold, confusing, or other product-specific qualities to avoid>

## Relationship to the global standard

Defines how this product adopts, adapts, or intentionally deviates from the playbook's global design standard.

### Adopted directly

<FILL: global principles adopted without modification>

### Adapted principles

| Global principle | Product adaptation | Rationale |
|---|---|---|
| <FILL: principle> | <FILL: product adaptation> | <FILL: rationale> |

### Intentional deviations

<!-- Leave the table empty with "None" only when no deviations exist. -->
| Global principle | Deviation | Rationale |
|---|---|---|
| <FILL: principle> | <FILL: deviation> | <FILL: rationale> |

## Selected references and principles

<!-- Choose 2-4 references from the playbook's docs/DESIGN-REFERENCES.md or domain benchmarks. -->

| Reference product | Adopt | Reject | Product application rationale |
|---|---|---|---|
| <FILL: product> | <FILL: specific principle> | <FILL: unsuitable pattern> | <FILL: why it serves the workflow> |
| <FILL: product> | <FILL: specific principle> | <FILL: unsuitable pattern> | <FILL: why it serves the workflow> |

<!-- <OPTIONAL: delete this section if the product has no distinct brand or media direction to define.> -->
## Brand and media direction

<FILL: wordmark and logo rules, imagery role and style, screenshot treatment, and forbidden media; or delete if not applicable>

## Visual system

*Exact colors, type, sizes, and dimensions live only in the canonical token registry.*

### Color strategy

- **Color schemes:** <FILL: light only | dark only | light and dark; state the default and whether users can switch>
- **Surfaces and contrast:** <FILL: canvas and surface roles and how hierarchy is built: borders, tints, or elevation>
- **Brand and semantic colors:** <FILL: brand action roles versus status colors>
- **Prohibited combinations:** <FILL: pairings or accent uses this product forbids>

When the product supports dark, design its surface hierarchy deliberately; never invert the light values.

### Typography strategy

<FILL: UI and display typefaces, monospace use, and hierarchy; remove roles that are not needed>

### Geometry and radius hierarchy

- **Shape character:** <FILL: sharp, restrained, balanced, or soft>
- **Radius roles:** controls radius-sm; containers radius-md; overlays radius-lg; status tags radius-pill

### Iconography

<FILL: icon family, stroke or fill style, sizing, and accessible names>

### Accessibility baseline

Use WCAG 2.2 AA as the product UI baseline. Define product-specific presentation and interaction decisions here.

- **Contrast:** <FILL: token pairs and verification notes>; normal text 4.5:1, large text 3:1, and meaningful graphics or controls 3:1.
- **Keyboard and focus:** <FILL: focus treatment, order, skip links, and keyboard behavior>; keep focus visible and unobscured.
- **Semantics and labels:** <FILL: headings, landmarks, native controls, accessible names, and icon-only labels>; prefer native semantics to ARIA.
- **Status and feedback:** <FILL: text, icon, shape, or pattern treatments>; meaning must not depend on color alone.
- **Forms and dialogs:** <FILL: labels, instructions, errors, naming, focus entry, containment, Escape, and focus return>
- **Motion:** <FILL: non-essential transitions and the reduced-motion fallback>
- **Touch and pointer targets:** <FILL: preferred compact control size and spacing>; use 44-48 CSS px touch, 24 x 24 pointer minimum unless an exception applies.

## Layout

<FILL: composition, surface hierarchy, grid, container widths, and spacing between major areas>

<!-- <OPTIONAL: include only when the product needs project-specific surface or component direction.> -->
## Surfaces and key components

<FILL: card and table surfaces, control treatments, focus appearance, and overlay behavior>

<!-- <OPTIONAL: include only when motion needs product-specific rules.> -->
## Motion and transitions

<FILL: motion character, allowed and forbidden transitions, and reduced-motion behavior>

<!-- <OPTIONAL: include only when the product has specific UI patterns to prohibit.> -->
## Explicit anti-patterns

<FILL: product-specific UI patterns to avoid>

## Canonical token registry

This is the single source of definitive design values.

- **Implemented in:** `<FILL: path of the code file that defines these tokens, e.g. src/styles/tokens.css>`

Change this registry and that file in the same commit. When they disagree, this registry wins and the code is corrected.

### CSS custom properties

~~~css
:root {
  /* Color: surfaces */
  --canvas: <FILL: root background>;
  --surface: <FILL: container and card background>;
  --surface-raised: <FILL: dialogs, sheets, and popovers>;

  /* Color: text */
  --foreground: <FILL: primary text>;
  --foreground-secondary: <FILL: supporting text>;
  --foreground-muted: <FILL: tertiary, disabled, and placeholder text>;

  /* Color: borders and focus */
  --border-subtle: <FILL: internal dividers>;
  --border: <FILL: default structural borders>;
  --border-strong: <FILL: emphasized, active, and focused borders>;
  --focus-ring-color: <FILL: focus outline color meeting the Accessibility baseline contrast>;
  --focus-ring-width: <FILL: focus outline width, e.g. 2px>;

  /* Color: actions and status */
  --primary: <FILL: primary action color>;
  --primary-foreground: <FILL: text on primary>;
  --secondary: <FILL: secondary action background>;
  --secondary-foreground: <FILL: text on secondary>;
  --accent: <FILL: highlight color>;
  --accent-foreground: <FILL: text on accent>;
  --success: <FILL: positive state>;
  --warning: <FILL: caution or pending state>;
  --danger: <FILL: error or destructive state>;
  --info: <FILL: informational state>;

  /* Typography */
  --font-sans: <FILL: primary UI font stack>;
  --font-display: <FILL: display font or var(--font-sans)>;
  --font-mono: <FILL: monospace stack or remove if unused>;
  --text-xs: <FILL: metadata size>;
  --text-sm: <FILL: secondary UI size>;
  --text-base: <FILL: body size>;
  --text-lg: <FILL: subheading size>;
  --text-xl: <FILL: section title size>;
  --text-2xl: <FILL: view header size>;
  --text-3xl: <FILL: hero or display size>;
  --leading-tight: <FILL: heading line height>;
  --leading-normal: <FILL: body line height>;
  --leading-relaxed: <FILL: editorial line height>;
  --font-weight-normal: <FILL: regular weight>;
  --font-weight-medium: <FILL: medium weight>;
  --font-weight-semibold: <FILL: semibold weight>;
  --font-weight-bold: <FILL: bold weight>;

  /* Spacing */
  --spacing-xs: <FILL: compact gap>;
  --spacing-sm: <FILL: control padding and row gap>;
  --spacing-md: <FILL: component padding and container gap>;
  --spacing-lg: <FILL: card padding and section gap>;
  --spacing-xl: <FILL: large panel padding>;
  --spacing-2xl: <FILL: major section gap>;

  /* Geometry */
  --radius-sm: <FILL: controls>;
  --radius-md: <FILL: cards and panels>;
  --radius-lg: <FILL: modals and dialogs>;
  --radius-pill: <FILL: tags and badges>;

  /* Layout */
  --control-height-sm: <FILL: compact controls>;
  --control-height-md: <FILL: standard controls>;
  --control-height-lg: <FILL: prominent controls>;
  --max-width: <FILL: container width>;
  --gutter-desktop: <FILL: desktop margin>;
  --gutter-tablet: <FILL: tablet margin>;
  --gutter-mobile: <FILL: mobile margin>;

  /* Motion */
  --motion-fast: <FILL: micro-interaction timing>;
  --motion-normal: <FILL: container timing>;
  --motion-slow: <FILL: drawer timing and easing>;

  /* Elevation */
  --shadow-xs: <FILL: subtle control shadow>;
  --shadow-sm: <FILL: resting card elevation>;
  --shadow-hover: <FILL: interactive hover elevation>;
  --shadow-raised: <FILL: floating surfaces>;
  --shadow-dialog: <FILL: modal elevation>;
}
~~~

<!-- <OPTIONAL: include only when Color schemes includes dark> -->
### Dark scheme overrides

Apply with `data-theme="dark"` on the root element; set it from the system preference when users cannot switch. Redefine only color, focus, and shadow tokens; typography, spacing, geometry, layout, and motion never change by scheme.

```css
:root[data-theme="dark"] {
  /* Color: surfaces */
  --canvas: <FILL: dark root background>;
  --surface: <FILL: dark container and card background>;
  --surface-raised: <FILL: dark dialogs, sheets, and popovers>;

  /* Color: text */
  --foreground: <FILL: dark primary text>;
  --foreground-secondary: <FILL: dark supporting text>;
  --foreground-muted: <FILL: dark tertiary, disabled, and placeholder text>;

  /* Color: borders and focus */
  --border-subtle: <FILL: dark internal dividers>;
  --border: <FILL: dark default structural borders>;
  --border-strong: <FILL: dark emphasized, active, and focused borders>;
  --focus-ring-color: <FILL: dark focus outline color meeting the Accessibility baseline contrast>;
  --focus-ring-width: <FILL: dark focus outline width, e.g. 2px>;

  /* Color: actions and status */
  --primary: <FILL: dark primary action color>;
  --primary-foreground: <FILL: dark text on primary>;
  --secondary: <FILL: dark secondary action background>;
  --secondary-foreground: <FILL: dark text on secondary>;
  --accent: <FILL: dark highlight color>;
  --accent-foreground: <FILL: dark text on accent>;
  --success: <FILL: dark positive state>;
  --warning: <FILL: dark caution or pending state>;
  --danger: <FILL: dark error or destructive state>;
  --info: <FILL: dark informational state>;

  /* Elevation */
  --shadow-xs: <FILL: dark subtle control shadow>;
  --shadow-sm: <FILL: dark resting card elevation>;
  --shadow-hover: <FILL: dark interactive hover elevation>;
  --shadow-raised: <FILL: dark floating surfaces>;
  --shadow-dialog: <FILL: dark modal elevation>;
}
```

### Breakpoints and layout modes

*Media queries cannot read CSS custom properties; define breakpoints as build constants or literal media query values.*

| Token | Min width | Primary layout change |
|---|---|---|
| sm | <FILL: e.g. 640px> | <FILL: layout change at this width> |
| md | <FILL: e.g. 768px> | <FILL: layout change at this width> |
| lg | <FILL: e.g. 1024px> | <FILL: layout change at this width> |
| xl | <FILL: e.g. 1280px> | <FILL: layout change at this width> |

UI-SPEC describes every view in these layout modes:

| Layout mode | Range |
|---|---|
| Compact | below `md` |
| Medium | from `md` up to `lg` |
| Wide | `lg` and above |

## Design audit checklist

- [ ] Product personality and brand intent are clear and specific.
- [ ] Expression and density are chosen with a rationale.
- [ ] The token registry is complete, canonical, and not duplicated elsewhere.
- [ ] Every supported color scheme meets the Accessibility baseline contrast, including focus indicators.
- [ ] Controls have intentional tactile affordance, hierarchy, and role-appropriate radius.
- [ ] Typography has a deliberate role and weight hierarchy.
- [ ] View-level responsive behavior is specified in UI-SPEC.
- [ ] The signature move distinguishes the product from generic templates.
- [ ] No required placeholders or unresolved decisions remain.
