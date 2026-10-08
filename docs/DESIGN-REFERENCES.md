---
mode: evidence
status: active
---

# Design references

> Curated reference library for extracting principles, not copying interfaces.

## AI reading contract

Mode: **evidence** (Canonical contract: [apply-playbook](../.agents/skills/apply-playbook/SKILL.md#evidence-and-decisions)). Reference library for principle extraction, not direct copying.

Rules:
1. Extract design principles rather than cloning layouts or presentation mockups.
2. Respect `LIKE`, `DO NOT COPY`, `USE WHEN`, and `AVOID WHEN` annotations.
3. Never import external colors, typography, or component structures without product justification.

## 1. Reference priorities

Use this roster as a source of principles, not visual skins: Jordan Hughes / Untitled UI-like for administrative discipline, Apple for premium restraint and craft, Wise for confident color, PedidosYa for warmth, and Linear for operational speed.

| Priority | Reference | Main lesson | Relevant context |
|---|---|---|---|
| P0 | Jordan Hughes / Untitled UI-like | Administrative discipline without decorative dependence | SaaS/admin/global baseline |
| P0 | Logip | Balanced workspace density and spacing | Dashboards/workspaces |
| P0 | Europe Sector | Typography-led tables/lists; sections before cards | Operations/data |
| P0 | NexHealth | Friendly, modern, restrained healthcare UI | Healthcare/DMS |
| P0 | Apple | Premium restraint, cinematic art direction, physics-based motion | Marketing/portfolio/tactile |
| P0 | Linear | Operational velocity, keyboard ergonomics, tactile physics | Operations/high-speed tools |
| P0 | Wise | Controlled brand expression, courageous color, confident scale | Marketing/branded product |
| P1 | PedidosYa | Friendly typography, soft geometry, emotional warmth | Consumer/friendly/food |
| P1 | Tripadvisor | Organized dense discovery with imagery | Marketplace/discovery |
| P1 | Airbnb | Media-first cards and filtering | Marketplace/discovery |
| P1 | Financial Tracking | Serious professional marketing hero | SaaS/portfolio |
| P1 | Guiding You Through Tax | Bold professional landing with restrained accent | B2B/services/portfolio |
| P1 | Voice Aura | Product-context authentication | Auth |
| P1 | PineMin | Clean professional auth with product visual | Auth |
| P1 | Insight analytics | Controlled analytics language | Analytics/reporting |
| P2 | Swirlzy | Coherent expressive brand-world | Consumer/food/lifestyle |

## 2. Reference evaluation criteria

Before adding a reference, answer:

- Why is it relevant?
- Which problem does it solve well?
- Which principle is useful?
- Which product context does it fit?
- Which parts would be inappropriate to copy?
- Is it a real product or only a concept?
- Is the screenshot showing actual product UI or a presentation frame?
- Is it current enough to remain relevant?
- Does it add a new principle, or only duplicate an existing reference?
- If the source URL is unavailable, is the reference documented as visual evidence only?

## 3. Reference entries

### Jordan Hughes / Untitled UI-like family

**URL:** https://www.untitledui.com/ · **Type:** design system / application UI / concept family

#### Like

- White / near-white application composition.
- Strong black or charcoal headings and semibold navigation.
- Clear distinction between primary text, body text, and metadata.
- Subtle neutral borders with compound micro-shadows (crisp 1px border combined with 1px–2px micro-shadows on interactive controls).
- Low-shadow static containers, reserving visible floating elevation for menus and dialogs.
- Outline iconography.
- Clean forms, file-management views, command palettes, notifications, settings, onboarding, and empty states.
- Interfaces that remain coherent without strong brand color.

#### Do not copy

- Exact component library.
- Exact sidebar structure.
- Exact typography.
- Exact neutral palette.
- Exact radius scale.
- Exact page layout.

**Use when:** Establishing a high-quality neutral baseline for administrative or operational software.; Designing common application patterns without an existing project-specific visual identity.; Auditing whether a screen is overdesigned.. **Avoid when:** The product needs a deliberately expressive consumer or editorial brand world.; Copying the visual skin would erase a project's own identity..

#### Transferable principle

Use Untitled-like discipline in typography, alignment, spacing, complete states, and subtle geometry as a quality baseline, never as a product identity.

---

### Logip dashboard concept

**URL:** Not available — calibration screenshot / concept reference. · **Type:** dashboard / concept

#### Like

- White-first workspace.
- Strong but not aggressive typography.
- Comfortable spacing.
- Useful information density.
- Soft cards used selectively.
- Balanced central dashboard with supporting activity region.

#### Do not copy

- Exact dashboard modules.
- Placeholder people or metrics.
- Exact layout unless product workflow supports it.

**Use when:** Designing a dashboard that needs to feel spacious without becoming sparse.; Balancing primary work with secondary context.. **Avoid when:** The product is data-heavy enough that a dashboard composition would reduce efficiency.; The screen does not actually need a dashboard..

#### Transferable principle

Balance useful density and breathing room; keep supporting panels subordinate and avoid decorative surfaces or excessive whitespace.

---

### Europe Sector concept

**URL:** Not available — calibration screenshot / concept reference. · **Type:** dashboard / table-list / concept

#### Like

- Metrics integrated directly into the page.
- Large black values with quiet supporting labels.
- Table/list structure with minimal visual noise.
- White background and subtle divisions.
- Strong workspace hierarchy.
- Controlled semantic color.

#### Do not copy

- Exact information architecture.
- Exact data labels or metrics.

**Use when:** Repeated records and comparison are central.; Building operational or administrative pages.; Avoiding over-cardification.. **Avoid when:** The product is genuinely card/media-driven, such as travel or marketplace discovery..

#### Transferable principle

Use spacing, alignment, columns, and typography for dense data; prefer list-like tables over extra containers.

---

### NexHealth

**URL:** https://www.nexhealth.com/ · **Type:** real product / healthcare SaaS

#### Like

- Clean white application surfaces.
- Friendly professional visual tone.
- Clear scheduling/product presentation.
- Controlled brand expression.
- Modern healthcare without hospital-enterprise heaviness.

#### Do not copy

- Product-specific workflows.
- Brand color or exact component design.
- Any features that do not exist in the target healthcare product.

**Use when:** Designing DMS, appointment management, patient communication, or healthcare admin.; Evaluating whether healthcare UI feels trustworthy without becoming sterile.. **Avoid when:** The target is not healthcare and would inherit unnecessary domain conventions..

#### Transferable principle

Make healthcare calm, modern, and approachable while preserving operational trust; avoid pastel-heavy styling.

---

### Apple

**URL:** https://www.apple.com/ · **Type:** real product / marketing site

#### Like

- High-confidence typography.
- Clear hierarchy.
- Generous but deliberate whitespace.
- Cinematic photographic art direction: volumetric studio lighting, macro physical textures, and crisp contact drop-shadows.
- Physics-driven fluid micro-motion: natural spring curves, in-out inertia, and tactile compression on activation.
- Subtle physical affordance through micro-depth: segmented controls with elevated active state, buttons with tactile presence, and soft ambient occlusion.
- Dual lighting mastery: pristine daytime light mode paired with Obsidian Pro dark mode for power workflows.
- Premium perceived quality without decorative clutter.

#### Do not copy

- Extreme whitespace inside operational applications.
- Product-specific cinematic imagery.
- Exact typography, animation, or composition.

**Use when:** Marketing a polished product.; Designing a premium portfolio.; Evaluating whether a composition has enough restraint.. **Avoid when:** Dense operational software needs simultaneous information.; Copying marketing spacing would reduce productivity..

#### Transferable principle

Use calm, precise, product-focused restraint, supported by art direction and physics-driven motion instead of decorative effects.

---

### Wise

**URL:** https://wise.com/ · **Type:** real product / financial product / marketing site

#### Like

- Confident large typography.
- Friendly visual personality.
- Strong, courageous color temperature: full-bleed brand color backgrounds in key moments (onboarding, heroes) combined with high-contrast black typography.
- A memorable Signature Move: bespoke angular typography and distinctive scale that makes the product unforgettable.
- Large soft surfaces.
- Good spacing.
- Brand confidence without technological coldness.

#### Do not copy

- Wise green.
- Exact illustration/graphic language.
- Consumer-level color intensity inside unrelated admin products.

**Use when:** The product has a mature, expressive brand.; Marketing needs more personality than the neutral workspace baseline.; Demonstrating that controlled color can coexist with premium quality.. **Avoid when:** A serious backoffice or healthcare workspace needs low visual noise..

#### Transferable principle

Use expressive color and scale only when the brand system is intentional and hierarchy already works; do not borrow Wise brand colors or visual styling.

---

### PedidosYa

**URL:** https://www.pedidosya.com.ar/ · **Type:** real product / e-commerce / marketplace

#### Like

- Friendly typography.
- Soft organic geometry.
- Emotional warmth and appetite appeal: warm color palettes (warm reds/oranges) and mouth-watering photography that connect human desire directly to interaction.
- Clear consumer interaction and tactile card affordance with subtle ambient shadows and responsive hover lift.
- Strong visual confidence without a cold technical tone.

#### Do not copy

- Marketplace-specific product structure.
- Exact brand colors.
- Consumer density inside administrative software.

**Use when:** A product should feel approachable, warm, and non-technical.; Evaluating typography personality and emotional temperature.. **Avoid when:** The domain requires a more restrained enterprise or operational voice..

#### Transferable principle

Use friendly typography, soft geometry, and warm color to humanize a serious product without reducing clarity.

---

### Linear

**URL:** https://linear.app/ · **Type:** real product / operational tool / issue management

#### Like

- Keyboard-first operational velocity: every primary workflow and navigation step can be executed via intuitive keybindings without lifting hands from the keyboard.
- Physics-based micro-motion: snappy, elastic micro-interactions (100–150ms) that make panel transitions, selection states, and dropdowns feel immediate yet fluid.
- Obsidian Pro dark mode mastery: deep, rich dark canvas (`#0a0a0a`) paired with subtle 1px border illumination, high-contrast typography, and zero muddy grays.
- Tactile compound depth: crisp 1px borders paired with ultra-subtle 1px micro-shadows on buttons and active pills.
- Clean planar density: maximum data visibility without feeling congested or relying on bulky cards.

#### Do not copy

- Issue-tracking specific information architecture.
- Dark-only constraint for daytime clinical or healthcare workspaces.
- Monochromatic severity when domain context calls for warm consumer friendliness.

**Use when:** Building operational workflows where expert users spend hours daily and value speed above all.; Implementing keyboard navigation, command palettes, and fast state changes.; Designing high-contrast Obsidian Pro dark modes.. **Avoid when:** The product is consumer discovery or food marketplace where warm imagery and soft emotional temperature are required..

#### Transferable principle

Make operational tools feel crafted through fast keyboard interaction and precise tactile feedback.

---

### Tripadvisor

**URL:** https://www.tripadvisor.com/ · **Type:** real product / marketplace / discovery

#### Like

- Strong black typography.
- Clean white layouts.
- Large image-led cards.
- Soft geometry.
- High-contrast information hierarchy.
- Dense discovery without visual collapse.

#### Do not copy

- Travel-specific IA.
- Review-system mechanics.
- Exact card formats.

**Use when:** Product value depends on browsing and comparing visual entities.; Building marketplace or discovery surfaces.. **Avoid when:** Administrative repeated records are better represented as tables/lists..

#### Transferable principle

Organize dense discovery with strong hierarchy, imagery, predictable cards, and quiet visuals.

---

### Airbnb

**URL:** https://www.airbnb.com/ · **Type:** real product / marketplace / discovery

#### Like

- Image-first cards.
- Soft geometry.
- Clear price/metadata hierarchy.
- Simple search/filter interaction.
- Friendly premium tone.

#### Do not copy

- Exact property card.
- Exact search system.
- Brand red or visual identity.

**Use when:** Browsing entities where imagery is core information.. **Avoid when:** Data comparison and operational scanning matter more than media..

#### Transferable principle

Use cards where objects and media are the information; do not turn unrelated products into marketplaces.

---

### Financial tracking platform concept

**URL:** Not available — calibration screenshot / concept reference. · **Type:** marketing site / concept

#### Like

- Warm/neutral canvas.
- Very strong black headline.
- One restrained accent.
- Asymmetric split composition.
- Product/lifestyle visual as a clear secondary focus.
- Controlled geometry.

#### Do not copy

- Exact decorative graphics.
- Exact orange accent.
- Financial-specific claims.

**Use when:** Designing a professional landing without a large custom brand world.; Presenting a product in a confident, modern way.. **Avoid when:** The product requires a playful consumer identity or dense in-app workspace..

#### Transferable principle

Build professional heroes around one strong message and product visual instead of decorative sections.

---

### Guiding you through tax concept

**URL:** Not available — calibration screenshot / concept reference. · **Type:** marketing site / professional services / concept

#### Like

- Bold heading.
- White/neutral canvas.
- Controlled green accent.
- Strong visual object.
- Clear CTA.
- Professional tone without enterprise heaviness.

#### Do not copy

- Legal/tax-specific imagery.
- Exact green.
- Exact statue composition.

**Use when:** Designing professional services or serious product marketing.. **Avoid when:** The product needs operational UI rather than public marketing..

#### Transferable principle

Pair serious subject matter with approachable typography and restrained brand color.

---

### Voice Aura authentication concept

**URL:** Not available — calibration screenshot / concept reference. · **Type:** authentication / concept

#### Like

- Split composition.
- White clean form.
- Strong title.
- Black primary action.
- Product-related visual rather than generic decoration.
- Large soft outer geometry.

#### Do not copy

- Exact visual effect.
- Exact brand style.
- Split layout when screen size or product context does not support it.

**Use when:** Authentication should contribute to product identity.. **Avoid when:** A simple utilitarian login is more appropriate.; Mobile requires a single focused column..

#### Transferable principle

Use a secondary authentication region to express product identity while keeping the form clear and simple.

---

### PineMin authentication concept

**URL:** Not available — calibration screenshot / concept reference. · **Type:** authentication / concept

#### Like

- White composition.
- Strong dark heading.
- Simple input treatment.
- High-contrast primary CTA.
- Product/dashboard visualization as supporting context.

#### Do not copy

- Yellow accent.
- Exact dashboard graphic.
- Social providers or fields not supported by the product.

**Use when:** A branded but professional auth surface is required.. **Avoid when:** A highly consumer or editorial brand requires a different expression..

#### Transferable principle

Keep the form primary and use supporting visuals to add relevant product context.

---

### Swirlzy concept

**URL:** Not available — calibration screenshot / concept reference. · **Type:** e-commerce / marketing / concept

#### Like

- Strong brand world.
- Friendly custom typography.
- Large rounded geometry.
- Multiple colors used intentionally.
- Product imagery integrated into composition.

#### Do not copy

- Playful geometry and color inside serious administrative tools.
- Exact illustration or type style.

**Use when:** Brand expression is a primary product asset.; Consumer/lifestyle context supports playfulness.. **Avoid when:** Trust, scanning, and operational density require visual restraint..

#### Transferable principle

A broad palette works when its colors belong to a coherent brand world and fit the audience.

---

### Insight analytics concept

**URL:** Not available — final calibration screenshot / concept reference. · **Type:** analytics dashboard / concept

#### Like

- Light neutral canvas.
- Strong current metric.
- Controlled primary hue.
- Same-hue comparison treatment.
- Low-noise grid.
- Semantic positive/negative deltas.
- Monochromatic heatmap.

#### Do not copy

- Exact metrics.
- Exact purple hue.
- Exact analytics modules.

**Use when:** Designing analytical views that need multiple charts while maintaining visual discipline.. **Avoid when:** A table or simple metric would answer the question more directly..

#### Transferable principle

Give each chart a real question and one controlled visual language; preserve hierarchy across analytical questions.

---

## 4. Pattern library

Reusable patterns connect examples to the authoritative principles in `DESIGN-STANDARD.md`.

| Pattern | Observed in | Application |
|---|---|---|
| Neutral-first workspace | Untitled UI-like, Logip, Europe Sector, NexHealth | Build hierarchy with light surfaces, dark type, spacing, borders, and controlled accents. Use for SaaS, healthcare, operations, finance, and admin; avoid as a fixed skin for expressive consumer brands. |
| Typography-led hierarchy | PedidosYa, Apple, Europe Sector, Financial Tracking, Guiding You Through Tax, Untitled UI-like | Use strong headings and calm supporting text before color or containers. Fits nearly all products; adapt the type personality. |
| Sections before cards | Europe Sector and detail-view examples | Use spacing, alignment, dividers, and headings before containers. Prefer for admin, settings, details, tables, and operations; use cards for meaningful objects, media, pricing, choices, or analytics modules. |
| Soft contextual geometry | Wise, PedidosYa, Tripadvisor, Airbnb, Untitled UI-like, Voice Aura | Scale radius with surface size instead of making every element a pill. Fits most modern products; sharp editorial or technical identities may use sharper forms. |
| Context-preserving drawer | Invoice, CRM, candidate, work-order, and product details | Use a drawer for inspection or light editing when the parent list context matters; use a page for long workflows and a dialog for short blocking decisions. |
| Lightweight command/search surface | Financial, smart, and global search; Untitled-style command palettes | Group results in a floating search surface with subtle selection and optional keyboard hints. Use for complex desktop SaaS and expert workflows, not products with little searchable content. |
| Calm system state | Untitled-like empty/error states and table/search states | Explain absence, failure, permission, or action briefly and provide recovery with restrained color. Use across applications; critical safety or security events may need stronger severity. |
| Product-context authentication | Voice Aura, PineMin | Keep the form simple and use supporting space to communicate product context. Use for branded SaaS; utility login may need only a focused form. |
| Product-proof marketing hero | Apple, Financial Tracking, Guiding You Through Tax, responsive finance examples | Use one message, CTA hierarchy, and dominant product visual. Use on landing pages and portfolios, not dense workspaces. |
| Responsive substitution | Responsive landing, menu, and mobile examples | Preserve hierarchy and workflow by replacing components when desktop patterns do not fit mobile. |
| One-question-per-chart analytics | Insight analytics | Give each chart a question, clear comparison, and controlled palette. Use for analytics; prefer a number or table when it answers directly. |
