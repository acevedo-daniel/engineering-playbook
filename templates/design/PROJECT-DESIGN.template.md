---
document: PROJECT-DESIGN
mode: decision
type: project-design-direction
status: template
project: <FILL: project name>
authority: product-visual-direction
inherits_from: DESIGN-STANDARD.md
---

# <FILL: Project Name> — Design Direction

> Product-specific visual, UX, and interaction direction.

# AI READING CONTRACT

Mode: **decision** (Canonical contract: `USAGE.md`). Authoritative source of truth for product visual identity and design tokens.

Rules:
1. Establish concrete visual identity and design tokens tailored to product purpose.
2. Section 13 is the single canonical token registry; never duplicate token values across multiple sections.
3. Update this document directly in place when refining product direction.

---

## 1. Product Context

### 1.1 Product Summary
<FILL: 1-2 sentences explaining what the product does, its core value, and target user outcome>

### 1.2 Target Users & Environment
<FILL: primary user personas, their mental model, physical workspace, lighting context, device constraints, and usage frequency>

### 1.3 Core Workflows
1. <FILL: primary end-to-end user workflow>
2. <FILL: secondary frequent workflow>
3. <FILL: critical operational or recovery task>

### 1.4 Primary Product Value & Trust
<FILL: the single most critical capability the UI must make obvious, and how the interface establishes credibility, data integrity, and security>

---

## 2. Visual Direction & Expression

### 2.1 Aesthetic Statement
> <FILL: concise, definitive visual direction statement capturing the personality, atmosphere, and visual character of the product>

### 2.2 Visual Expression & Density
Select exactly one expression tier and one density tier (do not leave multiple candidates):
- **Expression level:** <FILL: select one — E0 (Neutral Workspace) | E1 (Branded Product) | E2 (Product Marketing) | E3 (Brand World)>
- **Density level:** <FILL: select one — D0 (Marketing) | D1 (Light SaaS) | D2 (Standard Workspace) | D3 (Operational) | D4 (Expert Dense)>
- **Rationale:** <FILL: 1–2 sentences justifying why this operational volume and density match the user's daily workflow>

### 2.3 Visual Tension & Spectrum Positioning
Position the product across core design tensions and state the direct consequence on the interface:
- **Anchors:**
  - `clean ↔ expressive`
  - `soft ↔ precise`
  - `friendly ↔ technical`
  - `editorial ↔ operational`
  - `spacious ↔ dense`
- **Positioning statement:** <FILL: concise positioning summary, e.g. "Strongly friendly and operational, moderately soft, restrained expression, medium-high density">
- **Design consequence:** <FILL: 1–2 sentences stating what this positioning forces the interface to do and what it forbids>

### 2.4 Brand Personality Traits
Choose 3–5 defining traits:
- <FILL: trait 1, e.g. Utilitarian, precise, engineered>
- <FILL: trait 2, e.g. Focused, calm, uncluttered>
- <FILL: trait 3, e.g. Approachable, trustworthy, humane>

### 2.5 Tone, Voice & Terminology
- **Product language:** <FILL: language used in user-facing copy>
- **Product locale:** <FILL: BCP 47 locale used for formatting and localization behavior>
- **Writing register:** <FILL: neutral professional, institutional, conversational, friendly, technical, etc.>
- **Regional voice:** <FILL: neutral / allowed regionalisms / explicit dialect or pronoun policy>
- **Terminology conventions:** <FILL: domain terms, action labels, and user-facing vocabulary>

Locale defines formatting and regional behavior. It does not automatically define writing voice. Writing register and regional voice must be explicit product decisions.

<FILL: action-label, error, confirmation, and microcopy rules>

---

## 3. Must / Must-Not

### 3.1 Must Feel
- <FILL: positive experiential qualities users should immediately perceive>
- <FILL: structural clarity and ease of navigation>
- <FILL: responsive feedback and operational confidence>

### 3.2 Must Not Feel
- <FILL: negative impression 1 to prevent (e.g. generic SaaS template, bloated enterprise software)>
- <FILL: negative impression 2 to prevent (e.g. cluttered dashboard, over-decorated landing page)>
- <FILL: negative impression 3 to prevent (e.g. cold developer tool, confusing terminology)>

---

## 4. Relationship to Global Standard

Defines how this product inherits, customizes, or intentionally breaks from `DESIGN-STANDARD.md`.

### 4.1 Adopted Directly
- <FILL: list global principles adopted without modification, e.g. Hierarchy before decoration, Border-first shadow-second, Reserve emphasis, Accessibility precedence>

### 4.2 Adapted Principles
| Global Principle | Product Adaptation | Rationale |
|---|---|---|
| <FILL: e.g. Soft, not bubbly> | <FILL: how adapted, e.g. crisp 4px control radius for dense tabular work> | <FILL: why this fits our specific operational efficiency> |
| <FILL: e.g. Neutral-first, not colorless> | <FILL: how adapted, e.g. warm sand tint on secondary panels> | <FILL: why this supports product brand feel> |

### 4.3 Intentional Deviations
<!-- Leave table empty with "None" only if no deviations exist -->
| Global Principle | Deviation | Rationale |
|---|---|---|
| <FILL: e.g. Light canvas baseline> | <FILL: e.g. deep dark workspace canvas> | <FILL: why this product domain requires breaking the global baseline> |

---

## 5. Selected References & Principles

Identify 2–4 relevant reference interfaces from `DESIGN-REFERENCES.md` (or domain benchmarks):

| Reference Product | Like (What to adopt) | Avoid (What to reject) | Product Application Rationale |
|---|---|---|---|
| <FILL: Product name> | <FILL: specific layout, typography, or interaction principle> | <FILL: presentation chrome or pattern that doesn't fit our domain> | <FILL: why this principle serves our core workflow> |
| <FILL: Product name> | <FILL: specific principle> | <FILL: specific pattern to reject> | <FILL: why this principle fits our product> |

---

## 6. Brand & Media Direction

<!-- <OPTIONAL: delete or mark N/A elements not applicable to this product> -->

### 6.1 Product Identity & Wordmark
- **Wordmark / logotype treatment:** <FILL: typography, weight, capitalization, and layout position in navigation shell>
- **Logo usage:** <FILL: icon mark, favicon, or application logo rules; or "N/A — pure wordmark">

### 6.2 Imagery & Media Strategy
- **Imagery role:** <FILL: select one — dominant (marketing/editorial) | supporting (consumer/marketplace) | minimal (SaaS) | none (pure utility)>
- **Media character:** <FILL: guidelines for product screenshots, real photography, or technical illustrations; no generic stock filler>
- **Screenshot presentation rules:** <FILL: presentation frame, browser chrome treatment, or raw border rules when showcasing product UI; or "N/A">
- **Forbidden media treatments:** <FILL: banned media styles, e.g. decorative isometric mockups, fake 3D clay illustrations, generic stock photos>

---

## 7. Visual System

*Note: All exact hex codes, font families, font sizes, weights, and dimensional values are defined exclusively in the Canonical Token Registry (Section 13).*

### 7.1 Color Strategy
- **Mood & canvas approach:** <FILL: light canvas baseline, deep dark workspace, or balanced dual-mode>
- **Surface & contrast strategy:** <FILL: subtle surface tiers, layered cards, and border-driven structural separation>
- **Brand vs semantic colors:** <FILL: primary brand action role vs strict status colors (success, warning, danger, info)>
- **Forbidden color combinations:** <FILL: low-contrast pairings or competing accent colors prohibited in this product>

### 7.2 Typography Strategy
- **Pairing rationale:** <FILL: primary UI typeface chosen for domain legibility and distinct brand personality>
- **Heading / Display role:** <FILL: display font if justified by brand character, or unified family>
- **Monospace role:** <FILL: monospace application for code, timestamps, financial figures, or tabular data, or delete if not needed>
- **Hierarchy rules:** <FILL: role relationships between display titles, page headers, section titles, body copy, and metadata captions>

### 7.3 Geometry & Radius Hierarchy
- **Shape character:** <FILL: sharp / restrained / balanced / soft>
- **Structural relationship:**
  - Compact controls (inputs, buttons): `radius-sm` (crisp, tool-like precision)
  - Content containers (cards, panels): `radius-md` (balanced containment)
  - Elevated overlays (modals, sheets): `radius-lg` (prominent surface)
  - Discrete status elements (tags, badges): `radius-pill` (reserved for state identification)

### 7.4 Iconography
- **Icon family:** <FILL: chosen icon library or custom SVG icon set matching product aesthetic>
- **Stroke & fill style:** <FILL: outline vs solid, consistent stroke weight, bounding box rules>
- **Accessibility:** <FILL: icons accompanying text labels or explicit aria-label/tooltip requirements>

### 7.5 Accessibility baseline

Use **WCAG 2.2 AA** as the product UI baseline. Define product-specific presentation and interaction decisions here without copying the full WCAG specification.

- **Contrast:** <FILL: token pairs and verification notes>; normal text must meet 4.5:1, large text 3:1, and meaningful graphics and UI components 3:1.
- **Keyboard and focus:** <FILL: focus ring, focus order, skip links, and keyboard interaction conventions>; focus must be visible and not entirely obscured by sticky or floating content.
- **Semantic HTML and labels:** <FILL: heading, landmark, native control, accessible-name, and icon-only control conventions>; use native semantics before ARIA.
- **Status and feedback:** <FILL: text, icon, shape, pattern, or label treatments for status, selection, and errors>; meaning must not depend on color alone.
- **Forms and dialogs:** <FILL: labels, instructions, validation/error treatment, dialog naming, focus entry, focus containment, Escape, and focus return>
- **Motion:** <FILL: non-essential transition behavior and the `prefers-reduced-motion` fallback>
- **Touch and pointer targets:** <FILL: preferred compact control size and spacing>; target approximately 44–48 CSS pixels for touch when practical and at least 24 × 24 CSS pixels for pointer input unless a WCAG exception applies.

---

## 8. Layout and Density

### 8.1 Information Density
- **Density level:** <FILL: compact (data-heavy operations), balanced (standard SaaS), or spacious (editorial/marketing)>
- **Rationale:** <FILL: why this density level matches user workflows and mental model>

### 8.2 Workspace Layout Principles
<FILL: composition guidelines for workspace surfaces, view containment, grid logic, and vertical separation between major sections>

---

## 9. Surfaces and Key Components

### 9.1 Surfaces & Cards
<FILL: card background role, border definition, subtle elevation/shadow rules, and internal padding principles>

<!-- <OPTIONAL: include only when the view has tables> -->
### 9.2 Tables & Data Lists
<FILL: planar structure, row density, divider lines, hover cues, and numeric data alignment>

### 9.3 Interactive Controls
<FILL: primary button styling, secondary quiet buttons, input field borders, and high-visibility focus ring standards>

### 9.4 Overlays & Popovers
<FILL: modal dialog backdrops, slide-over panels, and dropdown menu styling>

---

## 10. Responsive Architecture

### 10.1 Mobile Workspace
<FILL: single-column stacking, full-width content cards, bottom navigation or sheet reveals, touch-target ergonomics>

### 10.2 Tablet Workspace
<FILL: multi-column card reflow, collapsible navigation, hybrid touch/pointer layout adaptations>

### 10.3 Desktop Workspace
<FILL: persistent navigation shell, side-by-side inspectors, high-density data tables, multi-pane workspaces>

---

## 11. Motion and Transitions

### 11.1 Motion Character
<FILL: functional, snappy, and orienting vs smooth and deliberate; reduced motion support>

### 11.2 Allowed Transitions
- <FILL: dialog entry and backdrop fade>
- <FILL: dropdown and popover reveal>
- <FILL: tab and view state transitions>

### 11.3 Forbidden Motion
- <FILL: bouncy springs, slow parallax, gratuitous loading loops, or layout-shifting transitions>

---

## 12. Explicit Anti-Patterns

- <FILL: banned UI trend 1, e.g. gratuitous glassmorphism or unprompted dark neon glows>
- <FILL: banned UI trend 2, e.g. low-contrast gray text on dark gray backgrounds>
- <FILL: banned UI trend 3, e.g. burying primary actions inside hidden overflow menus>
- <FILL: banned UI trend 4, e.g. fake dashboard metrics or unneeded chart widgets merely to fill space>

---

## 13. Canonical Token Registry

This section is the **single canonical registry** of design decisions for this product. All values here are definitive and ready for code consumption.

### 13.1 CSS Custom Properties (Runtime Tokens)

```css
:root {
  /* Colors - Base Canvas & Surfaces */
  --canvas: <FILL: background color for root view>;
  --surface: <FILL: container and card background>;
  --surface-raised: <FILL: elevated dialog, sheet, and popover background>;

  /* Colors - Typography & Foreground */
  --foreground: <FILL: primary text / high-contrast elements (WCAG 2.2 AA)>;
  --foreground-secondary: <FILL: supporting text and secondary metadata>;
  --foreground-muted: <FILL: tertiary, disabled, and placeholder text>;

  /* Colors - Borders */
  --border-subtle: <FILL: internal grid lines, row dividers, quiet separation>;
  --border: <FILL: default structural dividing lines>;
  --border-strong: <FILL: emphasized, active, or focused borders>;

  /* Colors - Brand Actions */
  --primary: <FILL: primary brand action color>;
  --primary-foreground: <FILL: text/icon color on primary background>;
  --secondary: <FILL: quiet action or secondary button background>;
  --secondary-foreground: <FILL: text/icon color on secondary background>;
  --accent: <FILL: distinctive orientation or highlight accent>;
  --accent-foreground: <FILL: text/icon color on accent background>;

  /* Colors - Feedback & Semantics */
  --success: <FILL: positive confirmation or valid state>;
  --warning: <FILL: caution or pending state>;
  --danger: <FILL: error state or destructive action>;
  --info: <FILL: informational status>;

  /* Typography - Families */
  --font-sans: <FILL: primary UI font stack>;
  --font-display: <FILL: heading/display font stack, or var(--font-sans)>;
  --font-mono: <FILL: monospace font stack if applicable, or delete>;

  /* Typography - Type Scale */
  --text-xs: <FILL: font size for metadata / badges>;
  --text-sm: <FILL: font size for secondary UI / table cells>;
  --text-base: <FILL: font size for standard body reading text>;
  --text-lg: <FILL: font size for subheadings / prominent controls>;
  --text-xl: <FILL: font size for section titles>;
  --text-2xl: <FILL: font size for view headers>;
  --text-3xl: <FILL: font size for hero / display numbers>;

  /* Typography - Line Heights */
  --leading-tight: <FILL: line-height for headings>;
  --leading-normal: <FILL: line-height for body reading text>;
  --leading-relaxed: <FILL: line-height for spacious editorial text>;

  /* Typography - Font Weights */
  --font-weight-normal: <FILL: regular weight, e.g. 400>;
  --font-weight-medium: <FILL: medium emphasis, e.g. 500>;
  --font-weight-semibold: <FILL: subheadings / bold labels, e.g. 600>;
  --font-weight-bold: <FILL: prominent titles, e.g. 700>;

  /* Spacing Scale */
  --spacing-xs: <FILL: compact item gap>;
  --spacing-sm: <FILL: control internal padding / row gap>;
  --spacing-md: <FILL: standard component padding / container gap>;
  --spacing-lg: <FILL: card padding / section gap>;
  --spacing-xl: <FILL: large panel padding>;
  --spacing-2xl: <FILL: major layout section separation>;

  /* Geometry & Radii */
  --radius-sm: <FILL: controls, buttons, inputs>;
  --radius-md: <FILL: cards, panels, content containers>;
  --radius-lg: <FILL: modals, sheets, dialogs>;
  --radius-pill: <FILL: pill / badge radius, e.g. 9999px>;

  /* Control Heights */
  --control-height-sm: <FILL: compact inputs and buttons>;
  --control-height-md: <FILL: standard inputs and buttons>;
  --control-height-lg: <FILL: prominent / hero inputs and buttons>;

  /* Layout Widths & Gutters */
  --max-width: <FILL: container max width>;
  --gutter-desktop: <FILL: desktop page horizontal margin>;
  --gutter-tablet: <FILL: tablet page horizontal margin>;
  --gutter-mobile: <FILL: mobile page horizontal margin>;

  /* Motion Durations & Easing */
  --motion-fast: <FILL: micro-interaction timing and easing>;
  --motion-normal: <FILL: container / modal timing and easing>;
  --motion-slow: <FILL: expanded view / drawer timing and easing>;

  /* Elevation & Shadows */
  --shadow-xs: <FILL: subtle micro-shadow for tactile controls and inputs>;
  --shadow-sm: <FILL: compact card and panel resting elevation>;
  --shadow-hover: <FILL: interactive hover lift elevation>;
  --shadow-raised: <FILL: floating dropdowns, popovers, and drawers>;
  --shadow-dialog: <FILL: modal dialog elevation>;
}
```

### 13.2 Breakpoint Constants (Build / Media Query Constants)

*Note: In CSS, media queries cannot evaluate CSS custom properties (`var(--...)`). Breakpoints are defined as static constants for build tools (Tailwind, PostCSS) or direct media query statements:*

| Token | Min-Width Boundary | Target Workspace | Primary Layout Adaptation |
|---|---|---|---|
| `sm` | `<FILL: e.g. 640px>` | Mobile Workspace | Reflow to single column, full-width cards, drawer/bottom navigation |
| `md` | `<FILL: e.g. 768px>` | Tablet Workspace | 2-column card reflow, collapsible sidebar navigation |
| `lg` | `<FILL: e.g. 1024px>` | Desktop Workspace | Persistent navigation shell, multi-pane inspector, planar tables |
| `xl` | `<FILL: e.g. 1280px or 1440px>` | Wide Workspace | Centered max-width container, expanded workspace gutters |

---

## 14. Design Audit Checklist

- [ ] Product personality and brand intent are clearly expressed without generic SaaS tropes.
- [ ] Visual expression (E0–E3) and density (D0–D4) are decisively chosen with clear rationale.
- [ ] Section 13 contains the single complete token registry; no numerical or token decisions are duplicated in earlier sections.
- [ ] Interactive controls exhibit physical tactile affordance (compound depth, micro-shadows, responsive hover lift).
- [ ] Color contrast meets WCAG 2.2 AA: 4.5:1 normal text, 3:1 large text, and 3:1 meaningful graphics and UI components.
- [ ] Keyboard interaction and logical focus order are defined.
- [ ] Focus is visible and not entirely obscured by author-created content.
- [ ] Semantic HTML, labels, and accessible names are defined for interactive elements.
- [ ] Status and feedback do not rely on color alone.
- [ ] Forms and dialogs define labels, errors, accessible names, and focus behavior.
- [ ] Reduced-motion behavior is defined.
- [ ] Touch and pointer target sizing and spacing are usable.
- [ ] Radius hierarchy respects element role (controls <= cards < dialogs).
- [ ] Typography scale has deliberate weight hierarchy and scannability.
- [ ] Responsive reflow is defined for mobile, tablet, and desktop viewports.
- [ ] The product includes a memorable Signature Move distinguishing it from generic corporate templates.
- [ ] No placeholder decisions or unresolved `<TBD>` markers remain.
