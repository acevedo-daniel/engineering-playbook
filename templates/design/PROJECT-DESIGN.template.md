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
2. Section 11 is the single canonical token registry; never duplicate token values across multiple sections.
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

## 2. Visual Direction

### 2.1 Aesthetic Statement
> <FILL: concise, definitive visual direction statement capturing the personality, atmosphere, and visual character of the product>

### 2.2 Brand Personality Traits
Choose 3–5 defining traits:
- <FILL: trait 1, e.g. Utilitarian, precise, engineered>
- <FILL: trait 2, e.g. Focused, calm, uncluttered>
- <FILL: trait 3, e.g. Approachable, trustworthy, humane>

### 2.3 Tone, Voice & Terminology
<FILL: guidelines for interface copy, action labels, empty/error messaging, and domain-specific terminology conventions>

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

## 4. Selected References & Principles

Identify 2–4 relevant reference interfaces from `DESIGN-REFERENCES.md` (or domain benchmarks):

| Reference Product | Like (What to adopt) | Avoid (What to reject) | Product Application Rationale |
|---|---|---|---|
| <FILL: Product name> | <FILL: specific layout, typography, or interaction principle> | <FILL: presentation chrome or pattern that doesn't fit our domain> | <FILL: why this principle serves our core workflow> |
| <FILL: Product name> | <FILL: specific principle> | <FILL: specific pattern to reject> | <FILL: why this principle fits our product> |

---

## 5. Visual System

*Note: All exact hex codes, font families, font sizes, weights, and dimensional values are defined exclusively in the Canonical Token Registry (Section 11).*

### 5.1 Color Strategy
- **Mood & canvas approach:** <FILL: light canvas baseline, deep dark workspace, or balanced dual-mode>
- **Surface & contrast strategy:** <FILL: subtle surface tiers, layered cards, and border-driven structural separation>
- **Brand vs semantic colors:** <FILL: primary brand action role vs strict status colors (success, warning, danger, info)>
- **Forbidden color combinations:** <FILL: low-contrast pairings or competing accent colors prohibited in this product>

### 5.2 Typography Strategy
- **Pairing rationale:** <FILL: primary UI typeface chosen for domain legibility and distinct brand personality>
- **Heading / Display role:** <FILL: display font if justified by brand character, or unified family>
- **Monospace role:** <FILL: monospace application for code, timestamps, financial figures, or tabular data, or delete if not needed>
- **Hierarchy rules:** <FILL: role relationships between display titles, page headers, section titles, body copy, and metadata captions>

### 5.3 Geometry & Radius Hierarchy
- **Shape character:** <FILL: sharp / restrained / balanced / soft>
- **Structural relationship:**
  - Compact controls (inputs, buttons): `radius-sm` (crisp, tool-like precision)
  - Content containers (cards, panels): `radius-md` (balanced containment)
  - Elevated overlays (modals, sheets): `radius-lg` (prominent surface)
  - Discrete status elements (tags, badges): `radius-pill` (reserved for state identification)

### 5.4 Iconography
- **Icon family:** <FILL: chosen icon library or custom SVG icon set matching product aesthetic>
- **Stroke & fill style:** <FILL: outline vs solid, consistent stroke weight, bounding box rules>
- **Accessibility:** <FILL: icons accompanying text labels or explicit aria-label/tooltip requirements>

---

## 6. Layout and Density

### 6.1 Information Density
- **Density level:** <FILL: compact (data-heavy operations), balanced (standard SaaS), or spacious (editorial/marketing)>
- **Rationale:** <FILL: why this density level matches user workflows and mental model>

### 6.2 Workspace Layout Principles
<FILL: composition guidelines for workspace surfaces, view containment, grid logic, and vertical separation between major sections>

---

## 7. Surfaces and Key Components

### 7.1 Surfaces & Cards
<FILL: card background role, border definition, subtle elevation/shadow rules, and internal padding principles>

### 7.2 Tables & Data Lists (if applicable)
<FILL: planar structure, row density, divider lines, hover cues, and numeric data alignment>

### 7.3 Interactive Controls
<FILL: primary button styling, secondary quiet buttons, input field borders, and high-visibility focus ring standards>

### 7.4 Overlays & Popovers
<FILL: modal dialog backdrops, slide-over panels, and dropdown menu styling>

---

## 8. Responsive Architecture

### 8.1 Mobile Workspace
<FILL: single-column stacking, full-width content cards, bottom navigation or sheet reveals, touch-target ergonomics>

### 8.2 Tablet Workspace
<FILL: multi-column card reflow, collapsible navigation, hybrid touch/pointer layout adaptations>

### 8.3 Desktop Workspace
<FILL: persistent navigation shell, side-by-side inspectors, high-density data tables, multi-pane workspaces>

---

## 9. Motion and Transitions

### 9.1 Motion Character
<FILL: functional, snappy, and orienting vs smooth and deliberate; reduced motion support>

### 9.2 Allowed Transitions
- <FILL: dialog entry and backdrop fade>
- <FILL: dropdown and popover reveal>
- <FILL: tab and view state transitions>

### 9.3 Forbidden Motion
- <FILL: bouncy springs, slow parallax, gratuitous loading loops, or layout-shifting transitions>

---

## 10. Explicit Anti-Patterns

- <FILL: banned UI trend 1, e.g. gratuitous glassmorphism or unprompted dark neon glows>
- <FILL: banned UI trend 2, e.g. low-contrast gray text on dark gray backgrounds>
- <FILL: banned UI trend 3, e.g. burying primary actions inside hidden overflow menus>
- <FILL: banned UI trend 4, e.g. fake dashboard metrics or unneeded chart widgets merely to fill space>

---

## 11. Canonical Token Registry

This CSS block is the **single canonical registry** of tokens for this product. All values here are definitive and ready for code consumption.

```css
:root {
  /* Colors - Base Canvas & Surfaces */
  --canvas: <FILL: background color for root view>;
  --surface: <FILL: container and card background>;
  --surface-raised: <FILL: elevated dialog, sheet, and popover background>;

  /* Colors - Typography & Foreground */
  --foreground: <FILL: primary text / high-contrast elements (WCAG AA)>;
  --foreground-secondary: <FILL: supporting text and secondary metadata>;
  --foreground-muted: <FILL: tertiary, disabled, and placeholder text>;

  /* Colors - Borders */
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

  /* Breakpoints */
  --breakpoint-sm: <FILL: mobile breakpoint boundary>;
  --breakpoint-md: <FILL: tablet breakpoint boundary>;
  --breakpoint-lg: <FILL: desktop breakpoint boundary>;
  --breakpoint-xl: <FILL: wide desktop boundary>;

  /* Motion Durations & Easing */
  --motion-fast: <FILL: micro-interaction timing and easing>;
  --motion-normal: <FILL: container / modal timing and easing>;
  --motion-slow: <FILL: expanded view / drawer timing and easing>;
}
```

---

## 12. Design Audit Checklist

- [ ] Product personality and brand intent are clearly expressed without generic SaaS tropes.
- [ ] Section 11 contains the single complete token registry; no numerical or token decisions are duplicated in earlier sections.
- [ ] Color contrast ratios strictly meet WCAG AA (minimum 4.5:1 text, 3:1 graphical elements).
- [ ] Radius hierarchy respects element role (controls <= cards <= dialogs).
- [ ] Typography scale has deliberate weight hierarchy and scannability.
- [ ] Responsive reflow is defined for mobile, tablet, and desktop viewports.
- [ ] No placeholder decisions or unresolved `<TBD>` markers remain.
