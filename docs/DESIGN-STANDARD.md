---
mode: decision
status: active
---

# Design standard

> Global design principles, quality expectations, and decision framework.

## AI reading contract

Mode: **decision** (Canonical contract: [apply-playbook](../.agents/skills/apply-playbook/SKILL.md#evidence-and-decisions)). Represents Layer 2 (Global Operational Standard).

Rules:
1. Apply principles and element hierarchies, not a fixed visual skin; adapt decisions to product context.
2. Project-specific `PROJECT-DESIGN.md` defines exact tokens and overrides global defaults when justified.

## 1. Design philosophy

### Core statement

Design professional, friendly, refined products through **neutral-first composition, strong typographic hierarchy, soft contextual geometry, layered tactile micro-depth, atmospheric color temperature, physics-based motion, and product-specific information structure**.

For administrative and operational software, the preferred baseline is a light canvas, white or near-white surfaces, dark charcoal typography, confident semibold/bold hierarchy, subtle borders, tactile micro-shadows, and controlled accent color.

This baseline is not a mandatory monochrome skin or an excuse for sterile software. Adapt brand expression, imagery, color, typography, and composition to the product's audience and domain; see the prioritized examples in [`DESIGN-REFERENCES.md`](DESIGN-REFERENCES.md).

### Design goals

- Make purpose, hierarchy, and primary actions understandable immediately.
- Produce interfaces that feel complete, trustworthy, tactile, and production-ready rather than template-generated or flatly clinical.
- Use typography, spacing, alignment, and information structure before decorative styling.
- Adapt density to the real workflow instead of applying marketing-level whitespace to operational software.
- Preserve a friendly, human tone rather than defaulting to cold developer-tool or futuristic aesthetics.
- Use brand expression and color temperature deliberately to evoke authentic emotional resonance without sacrificing usability.
- Employ physics-based micro-motion so interactions feel responsive, elastic, and tangible.
- Complete all meaningful interaction, responsive, loading, empty, error, permission, and success states.
- Maintain accessibility, consistency, and realistic content throughout the product.
- Keep systems maintainable by using clear roles and repeatable principles instead of arbitrary one-off styling.

### Definition of professional quality

An interface is professionally finished only when all of the following are true:

- The page purpose and primary action are obvious.
- Information hierarchy remains clear without relying on decorative color, yet brand temperature evokes authentic emotional trust.
- Spacing, typography, geometry, borders, states, and repeated components are consistent.
- Interactive elements possess physical tactile affordance (compound depth, crisp 1px borders, subtle 1–2px micro-shadows, and responsive hover lift).
- Motion behaves according to physics (natural spring curves, fluid in-out inertia) rather than stiff linear timers or distracting gratuitous animation.
- Imagery and product visual assets exhibit photographic art direction (volumetric lighting, contact shadows, macro depth) rather than flat placeholder boxes.
- The visual treatment fits the product domain and does not look like a generic dashboard template or a sterile 2013 flat wireframe.
- Main workflows are complete, not merely visually represented.
- Hover, focus, active, disabled, loading, empty, error, success, and permission states exist where relevant.
- Responsive behavior is intentionally designed rather than obtained by simply shrinking desktop geometry.
- Keyboard, focus, contrast, touch targets, semantic structure, and reduced-motion behavior meet the WCAG 2.2 AA baseline.
- Data, names, dates, statuses, metrics, charts, and examples are coherent and believable.
- The product possesses a memorable **Signature Move**—a deliberate, distinctive feature of composition, interaction, or brand finish that makes it unforgettable.
- Decorative depth, color, motion, imagery, or illustration never compensate for weak structure.
- The product can be maintained and extended without introducing visual drift.

## 2. Global principles

### Hierarchy before decoration

Build structure with typography, spacing, position, grouping, and contrast before adding decoration.

- Define roles for page, section, component, body, label, and metadata; make the primary action dominant in its region.
- Group with whitespace and alignment before adding containers. Check that the interface remains clear without accent color.
- Avoid using effects to compensate for weak hierarchy or giving every element equal weight.
- Marketing and brand surfaces may use expressive composition after hierarchy is clear.

### Neutral baseline, atmospheric brand expression

Start operational software from a clear neutral structure, then adapt the brand expression to the product.

- Use a light canvas, neutral surfaces, and high-contrast dark text as the operational baseline.
- Use brand color to set emotional temperature; keep semantic colors independent.
- Full-bleed brand color is appropriate for heroes, onboarding, and milestones when the brand narrative supports it.
- Avoid sterile grayscale or unrelated accents. Consumer, marketplace, editorial, food, and lifestyle products may need richer palettes.

### Reserve emphasis

Limit the number of elements competing for attention.

- Keep one primary focus per major region and one dominant action per decision area.
- Use strong surfaces and brand accents sparingly.
- Avoid multiple equal CTAs, loud badges, or unrelated accent colors in one view.
- Analytics may show multiple modules when each answers an independent question.

### Sections before cards

Separate content with spacing, alignment, headings, columns, dividers, and subtle surfaces before adding containers.

- Use cards for meaningful objects, options, plans, media, or analytics modules.
- Avoid wrapping every section, metric, field group, or row in nested cards.
- Marketplaces, media grids, pricing comparisons, and analytics dashboards may need more cards.

### Soft, not bubbly

Use contextual rounded geometry to feel friendly without weakening hierarchy.

- Increase radius with surface size; keep tables and dense operational views relatively planar.
- Reserve pills for status, filters, compact choices, and specific marketing actions.
- Avoid universal pill shapes and identical exaggerated radii.
- A strongly branded consumer product may use softer geometry when it fits the identity.

### Border-first, layered micro-depth

Use depth to signal interaction and physical affordance, not to decorate static content.

- Structure static areas with spacing, subtle tone, and crisp borders.
- Give interactive controls restrained micro-shadows and a subtle hover lift.
- Reserve floating elevation for menus, popovers, drawers, tooltips, and dialogs.
- Avoid blurry shadows on static cards, nested floating layers, and controls that disappear into the background.
- Dense tables stay planar; marketing mockups may use stronger framing outside the application canvas.

### Color conveys meaning and emotional temperature

Separate brand, functional, and semantic color roles.

- Use semantic colors consistently and charts to encode real relationships with controlled palettes.
- Let coherent brand systems use multiple hues when each color has a clear role.
- Avoid arbitrary accents, rainbow statuses, or color as the only status signal.

### Density follows workflow

Set whitespace by task frequency and information needs, not by an aesthetic rule.

- Use generous spacing for marketing, moderate density for SaaS workspaces, and higher density when operational users benefit from seeing more at once.
- Keep dense tools light through alignment and restrained borders.
- Expert workflows may use maximum density when it speeds comparison or action.
- Do not force marketing whitespace into data-heavy tools.

### Friendly before technological

Make professional software approachable and trustworthy rather than technical for its own sake.

- Prefer human typography and calm composition; express sophistication through workflow quality and product depth.
- Avoid neon, terminal, sci-fi, cyber-grid, and dominant monospace styling without a functional reason.
- Technical products and consoles may use a more technical tone when it fits the audience.

### Photographic art direction and product proof

Use imagery to show real product value and create relevant emotional context.

- Give marketing and consumer imagery deliberate lighting, depth, and physical detail.
- Use high-resolution captures of real application states with coherent domain data.
- Pair expressive imagery with typography that keeps the message and function clear.
- Avoid generic stock, decorative mockups that hide real UI, and empty placeholder boxes.
- Food, hospitality, and lifestyle products may put human-centered photography at the center.

### Do not invent product to fill layout

Visual completeness must come from supported product capabilities.

- Use only supported modules, metrics, workflows, roles, users, charts, and claims; keep demo data coherent.
- Do not add vanity metrics, fake growth, activity, assistants, avatars, customers, testimonials, or integrations.
- Clearly labeled concept work may use synthetic examples when requested.

### Accessibility and usability take precedence

Reference fidelity never outranks usability. Use WCAG 2.2 AA as the product UI baseline.

- Maintain readable contrast, visible unobscured focus, keyboard access, semantic structure, labels, clear state communication, usable targets, and reduced-motion support.
- Do not copy low-contrast text, tiny type, hidden focus, or ambiguous controls from a reference.
## 3. Visual hierarchy

### Hierarchy model

Use hierarchy in this order:

1. Page or product purpose.
2. Primary action or current task.
3. Major sections or work regions.
4. Important objects or metrics.
5. Supporting information.
6. Metadata, helper text, history, or secondary context.

Build hierarchy through:

- scale;
- font weight;
- spacing;
- position;
- alignment;
- foreground contrast;
- grouping;
- surface hierarchy;
- controlled color.

Do not depend on one mechanism alone.

### Primary vs secondary information

Primary information should be:

- immediately identifiable;
- darker and/or larger;
- spatially prominent;
- located near the relevant action.

Secondary information should support the primary content without competing with it.

Metadata should remain legible but visually quiet.

Do not make all text medium gray or all text semibold. Strong contrast between information levels is a key preference.

### Progressive disclosure

Show information according to task relevance.

Prefer:

- table/list → drawer or detail;
- summary → expanded history;
- concise filters → advanced filter surface;
- selected day → appointment details;
- main settings → deeper settings page;
- primary analytics → diagnostic breakdown.

Do not expose every possible property and action simultaneously.

### Density

Use density contextually:

- **Marketing:** very spacious.
- **Light SaaS:** spacious but productive.
- **Standard workspace:** medium density.
- **Operational/data-heavy:** medium-high density.
- **Expert:** high density only when users benefit from simultaneous information.

Use the maximum whitespace compatible with the workflow.

## 4. Spacing

### Philosophy

Spacing should create rhythm, grouping, and hierarchy before borders or containers are added.

Use a consistent scale, but do not force identical spacing across marketing and operational contexts.

### Base spacing scale

The preferred default foundation is an 8px grid with 4px half-steps for micro-alignment. This scale serves as a global fallback and starting point for initial generation, adaptable by `PROJECT-DESIGN.md` when the product justifies another density or layout scale:

```text
space-1:   4px  /* micro-alignment, icon padding, inline gaps */
space-2:   8px  /* compact element spacing, dense item gaps */
space-3:  12px  /* form field internal padding, card item gaps */
space-4:  16px  /* standard container padding, default card padding */
space-6:  24px  /* standard section separation, grid gutters */
space-8:  32px  /* major section division, modal padding */
space-12: 48px  /* generous whitespace, desktop page section headers */
space-16: 64px  /* marketing hero vertical rhythm */
```

This scale provides a proven starting baseline, not a rigid aesthetic skin. `PROJECT-DESIGN.md` adapts and defines the definitive spacing scale and density stops based on the specific product workflow (e.g. compact operational density vs. spacious marketing rhythm).

### Layout boundaries and gutters

Page gutters and maximum container widths are explicitly defined per project in `PROJECT-DESIGN.md`.

Standard defaults:
- **Application workspace:** 24–32px desktop gutters; 16px mobile gutters.
- **Spacious marketing surface:** 32–48px desktop gutters; 20px mobile gutters.
- **Card padding:** Contextual to density. Dense operational panels use 12–16px; marketing feature cards use 24–32px.
- Align repeated content to shared edges and columns.
- Avoid arbitrary spacing values without a layout reason.
- Do not use large whitespace merely to imitate premium marketing inside operational views.

## 5. Typography

### Philosophy

Typography is the primary visual hierarchy mechanism.

The preferred character is modern, legible, confident, and slightly friendly rather than cold or futuristic.

### Font roles

| Role | Requirement | Notes |
|---|---|---|
| Primary sans | Required | Highly legible UI sans with strong medium/semibold/bold weights and a friendly contemporary character. Exact family is project-specific. |
| Display | Optional | May be a more expressive sans or serif for marketing/editorial contexts. Must support the product identity rather than simulate luxury. |
| Mono | Optional | Use for code, identifiers, technical values, or operational data only when monospace improves comprehension. Never use as the default personality of non-technical products. |

### Type roles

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

### Rules

- Use clear weight contrast: important headings may be bold, while body and metadata remain calmer.
- Do not use bold everywhere.
- **Scale hierarchy:** The structural relationship between typographic roles is global (`data/labels < body < section headings < page titles < display/hero`), while exact pixel or rem values are project-specific. The ranges below represent candidate defaults and starting points for first-pass generation, not a rigid universal identity:
  - **Data / labels / captions:** 12–13px (compact operational data) to 14px (standard form labels) [candidate default].
  - **Body text:** 14px (dense operational interfaces) or 15–16px (standard reading and SaaS workspaces) [candidate default].
  - **Section titles / card headers:** 18–20px with semibold weight [candidate default].
  - **Application page titles:** 24–32px with strong semibold/bold weight [candidate default].
  - **Marketing hero / display:** 36–56px scaled deliberately to the surface [candidate default].
- `PROJECT-DESIGN.md` selects the exact font families (sans, display, mono) and specifies the definitive type scale tokens for the product.
- Marketing hero typography may scale substantially larger when the composition supports it.
- Keep body line length readable on long-form content.
- Keep operational data compact and scannable.
- Use sentence case by default.
- Avoid excessive all-caps. Use uppercase only for small categorical or system labels when justified.
- Use tabular or aligned numerals where numeric comparison benefits.
- Right-align numeric table columns when comparison is important.
- Use monospace only where character width or technical semantics are useful.
- Maintain comfortable line height; do not compress body copy to achieve density.

### Anti-patterns

- Everything set to semibold or bold.
- Tiny gray body text.
- Excessive uppercase.
- Decorative fonts inside operational UI.
- Dominant monospace in non-technical products.
- Using font size alone without spacing and weight hierarchy.
- Mixing unrelated font personalities without a brand rationale.

## 6. Color

### Philosophy

Application UI should be visually coherent in neutrals before brand color is added.

Color is intentional, contextual, and meaningful rather than decorative by default.

### Conceptual roles

| Role | Purpose |
|---|---|
| Canvas | Base page background; white, off-white, or very light neutral. |
| Surface | Main contained surface, typically white or near-white. |
| Raised surface | Floating layer such as popover, menu, command palette, tooltip, or dialog. |
| Primary foreground | Main text and icons; usually black or charcoal in light mode. |
| Secondary foreground | Supporting text that remains comfortably readable. |
| Muted foreground | Metadata/helper text; quieter but never inaccessible. |
| Border | Low-contrast structural separation. |
| Strong border | Focus, selected state, active control, or stronger hierarchy. |
| Brand/accent | Identity, focus, selected state, important action, or orientation. |
| Success | Positive/completed/successful semantic state. |
| Warning | Pending/caution state. |
| Danger | Error, destructive, failed, or critical state. |
| Information | Informational or neutral-notice state when a distinct semantic role is useful. |

### Brand vs semantic color

Brand color communicates identity.

Semantic color communicates meaning.

Do not reuse brand color as a substitute for every state.

Status should not depend on color alone; pair it with text, icon, shape, or label.

A broader multi-color palette is acceptable when a consumer or editorial brand intentionally forms a coherent visual world.

### Contrast and dual lighting

- Primary content should meet the WCAG 2.2 AA contrast baseline.
- Use 4.5:1 for normal text, 3:1 for large text, and 3:1 for meaningful graphics and UI components.
- Muted content must remain readable and purposeful.
- Focus and selected states must be visible immediately.
- Charts should maintain distinguishable series without excessive saturation.
- **Light mode:** The primary baseline for clinical, administrative, operational, and daytime consumer workspaces. Prioritizes pure brightness, hygienic clarity, and black/charcoal high contrast.
- **Obsidian Pro dark mode:** A deliberate cinematic tool for power software, creative suites, developer platforms, and high-impact showcases (Apple Pro, Linear). Built on a deep obsidian canvas (`#0a0a0a` to `#121212`), layered charcoal surfaces (`#18181b`), subtle 1px border luminosity, and glowing micro-accents that maximize focus and eliminate eye strain during prolonged sessions.
- If dark mode is implemented, completely re-engineer the surface hierarchy, border luminosity, and shadow ambient occlusion rather than mechanically inverting hex codes.

### Anti-patterns

- Random accent colors.
- Rainbow status systems.
- Purple/blue gradients used by SaaS convention rather than brand rationale.
- Color used as the only state signal.
- Whole interfaces tinted toward one semantic color without purpose.
- Low-contrast gray-on-gray text.
- Using dark mode only to appear modern.

## 7. Geometry

### Philosophy

Use soft, contemporary geometry without making the product bubbly or childish.

Geometry should reflect hierarchy and product tone.

### Radius logic

| Surface category | Preferred geometry |
|---|---|
| Marketing / hero surfaces | Clearly soft; large contextual radius is acceptable. |
| Content cards | Moderate radius. |
| Dense operational panels | Subtle to moderate radius; prioritize scanability. |
| Interactive controls | Soft rectangular geometry; avoid universal pill treatment. |
| Overlays and dialogs | Moderate-to-large radius appropriate to floating containment. |
| Status indicators | Pills or compact rounded labels are appropriate. |

Map individual elements (buttons, inputs, tags, images) in `PROJECT-DESIGN.md` per project.

### Shape consistency and radius hierarchy

There is no universal border-radius across all products. Exact token values are project-specific and defined exclusively in `PROJECT-DESIGN.md`.

This standard defines the structural hierarchical relationship across surfaces:

```text
tables / dense surfaces < controls <= cards < dialogs / large surfaces
```

Recommended fallback ranges and candidate defaults for first-pass generation:
- **Tables and dense data grids:** Planar (0px) or minimal radius (candidate default: 2–4px). Never rounded into bubbly cards.
- **Interactive controls (inputs, buttons):** Small to moderate radius (preferred fallback range: 6–10px). Must feel like a precise tool, avoiding universal pill treatment.
- **Content cards and panels:** Moderate radius (preferred fallback range: 8–14px). Must be visually equal to or greater than the controls inside them (`controls <= cards`).
- **Floating dialogs and modals:** Larger radius (preferred fallback range: 12–18px) matching their elevated presence (`cards < dialogs`).
- **Badges and status indicators:** Pills (`radius-pill`) are reserved for discrete status pills, filters, or tags to communicate state.
- **Large marketing surfaces:** Soft rounded geometry (candidate default: 16–28px) when brand expression calls for it.

### When sharp geometry is appropriate

Sharper geometry may be appropriate for:

- editorial products;
- dense expert interfaces;
- products with a deliberate technical or industrial identity;
- data tables or layouts where excessive rounding reduces clarity.

Project-level design should define the exception explicitly.

## 8. Motion and physics-based interaction

### Philosophy

Motion is not decorative eye-candy; it is the physical tangible response of the software (Apple, Linear). Motion communicates mass, layer relationships, and state transitions.

Static interfaces feel like dead documents; physics-driven interfaces feel like responsive, high-precision tools.

### Core interaction dynamics

- **Tactile press compression:** Interactive buttons and cards should compress subtly on activation, using a brief scale change or a 1px press to signal physical contact.
- **Hover lift & tactile affordance:** Clickable cards and appointments elevate with `translateY(-1px)` and expand their micro-shadow on pointer hover.
- **Coordinated entrance:** Drawers, dialogs, and popovers combine smooth opacity with a subtle scale entrance (`scale: 0.98 → 1.0`) to avoid harsh popping.
- **Natural easing:** Prefer spring physics or rapid-deceleration curves (`cubic-bezier(0.16, 1, 0.3, 1)`) over mechanical linear or symmetrical ease-in-out timers.

### Duration and timing standards

- **Micro-interactions (buttons, toggles, hover, focus):** 120–180ms with rapid deceleration. Must feel instant, crisp, and elastic without perceptible lag.
- **Contextual surfaces & overlays (dropdowns, tooltips, segmented tabs):** 180–240ms with smooth spring curves.
- **Major structural panels (drawers, modal entrances, full-screen transitions):** 240–320ms with fluid easing. Never exceed 350ms in operational software.

`PROJECT-DESIGN.md` defines product-specific motion tokens (`--motion-fast`, `--motion-base`, `--motion-slow`) or simplifies transitions when the domain is strictly planar.

### Reduced motion

- Respect `prefers-reduced-motion` strictly across all platforms.
- Substitute positional translations with instantaneous or gentle cross-fades.
- Ensure that state comprehension and data access are never dependent on animation.
- Remove or simplify non-essential transformations.
- Ensure meaning and state remain understandable without animation.

### Discouraged motion

- Bounce or spring as a universal default.
- Continuous decorative animation.
- Parallax without a product or storytelling reason.
- Motion required to understand state.
- Excessive hover movement in dense interfaces.

## 9. Responsive design

### Philosophy

Preserve hierarchy and workflow, not desktop geometry.

Responsive design may replace component patterns rather than merely resize them.

### Breakpoint strategy

Use conceptual layout modes instead of treating specific device brands as design targets:

- **Compact:** mobile.
- **Medium:** tablet / narrow desktop.
- **Wide:** desktop.

Exact breakpoint values are implementation-level project tokens and should be derived from content and layout stress rather than copied globally.

### Mobile priorities

- Preserve the page purpose and primary action.
- Reflow content rather than shrinking typography excessively.
- Use one primary content column by default.
- Use appropriate touch targets.
- Replace wide tables with priority lists, expandable records, controlled horizontal scroll, or list → detail flows depending on the task.
- Convert desktop drawers into full-height sheets, full-screen pages, or short bottom sheets.
- Move complex filter toolbars into focused filter surfaces.
- Prefer day/agenda/date-strip calendar patterns over squeezed seven-column desktop calendars.
- Present one chart per row in analytics.
- Keep critical actions visible.

### Desktop priorities

- Use available width for comparison, simultaneous context, and efficient workflows.
- Preserve full tables when column comparison matters.
- Keep navigation persistent when information architecture benefits.
- Use contextual drawers where preserving the parent view improves workflow.
- Use multi-column layouts only when they create meaningful parallel context.

### Reflow rules

For every important view define:

- **Preserve:** information and actions that cannot disappear.
- **Reflow:** content that changes order.
- **Collapse:** secondary content grouped behind interaction.
- **Replace:** desktop component changed to a better mobile pattern.
- **Hide:** only genuinely non-essential information.

Marketing split layouts commonly become:

```text
copy
CTA / proof
media
next content
```

Do not reduce important product imagery to a tiny thumbnail.

## 10. Accessibility

### Minimum standard

Accessibility overrides aesthetic reference fidelity.

The product UI baseline is **WCAG 2.2 AA**. This standard translates that baseline into practical design decisions; it does not reproduce every WCAG success criterion.

Interfaces must maintain:

- readable text and AA contrast: 4.5:1 for normal text, 3:1 for large text, and 3:1 for meaningful graphics and UI components;
- keyboard operability and a logical focus order;
- a visible focus indicator that is not entirely obscured by sticky headers, footers, dialogs, or other author-created content;
- semantic HTML and accessible names for controls;
- status, errors, and selection states that do not depend on color alone;
- form labels, instructions, validation messages, and recovery paths;
- accessible dialogs with a name, predictable focus entry, focus containment where modal, Escape or an equivalent dismiss action, and focus return;
- touch-friendly targets around 44–48 CSS pixels when practical, and pointer targets of at least 24 × 24 CSS pixels unless a WCAG exception applies;
- reduced-motion behavior that respects `prefers-reduced-motion`.

### Keyboard

- Interactive desktop product UI should be operable by keyboard where the underlying control supports it.
- Focus order should follow visual and logical order.
- Menus, dialogs, command palettes, drawers, tables with actions, and form controls must have predictable keyboard behavior.

### Focus

- Focus must be clearly visible.
- Do not remove focus outlines without an accessible replacement.
- Focus treatment may use brand accent or strong neutral contrast.
- Focused controls must not be entirely hidden by sticky, fixed, floating, or overlay content.

### Color

- Never encode status or meaning through color alone.
- Pair color with labels, text, icons, patterns, or position.
- Ensure muted text remains accessible.

### Touch targets

Touch interfaces should generally provide approximately 44–48 CSS pixels of comfortable interactive target size when practical.

All pointer targets should meet the WCAG 2.2 AA minimum of 24 × 24 CSS pixels, or use a documented WCAG exception. Dense desktop controls may be smaller than the preferred touch size when spacing and the pointer context support accurate use.

### Motion

- Respect reduced-motion preferences.
- Do not rely on animation for state comprehension.

### Semantic structure

- Use real headings, labels, buttons, links, tables, lists, dialogs, and form semantics.
- Keep labels associated with controls.
- Use ARIA only where native semantics are insufficient.
- Maintain logical reading order after responsive reflow.

### Forms and dialogs

- Associate every form control with a visible label or an accessible name; provide instructions when format, required state, or constraints are not obvious.
- Identify validation errors in text, associate them with the affected control, and provide a recovery path.
- Give dialogs an accessible name and appropriate native semantics where available.
- Move focus into modal dialogs, keep it within the modal while open, return it to the trigger on close, and provide Escape or an equivalent visible dismiss action.

## 11. Product realism

A portfolio-quality application should feel like a real product.

Requirements:

- Use a coherent demo scenario.
- Use plausible names, dates, identifiers, prices, statuses, time ranges, and relationships.
- Keep data consistent across views.
- Do not use lorem ipsum in showcase-quality screens.
- Do not add vanity metrics because a dashboard looks empty.
- Do not fabricate growth percentages unless the scenario explicitly defines them.
- Do not invent customers, testimonials, social proof, integrations, or logos.
- Charts must represent meaningful data and answer a defined question.
- Operational UI should reflect the actual domain vocabulary.
- Empty, loading, error, permission, required-action, success, and unavailable states should reflect plausible product behavior.
- A screenshot used for portfolio product proof should show a meaningful state rather than an arbitrary visually attractive screen.

## 12. Global anti-patterns

| Anti-pattern | Why rejected | Allowed exceptions |
|---|---|---|
| Generic KPI dashboards, vanity metrics, and invented modules | They imply capabilities or decisions that do not exist and make unrelated products look alike. | Use real metrics and modules only when they support actual workflows and decisions. |
| Decorative or misleading charts | A chart without a real question adds noise or suggests fabricated data. | None in production UI; use a number or table when it answers the question more directly. |
| Card walls, unnecessary containers, or deep card nesting | They fragment hierarchy and replace information structure with visual boxes. | Use cards for meaningful objects, media, pricing choices, and independent analytics modules. |
| Arbitrary gradients or conventional purple/blue SaaS styling | They create a generic identity when they are not grounded in the product brand. | Use colors and gradients that belong to an intentional brand system. |
| Dark developer-tool styling by default | It makes unrelated products feel cold or developer-centric. | Use it for authentic developer products and technical consoles. |
| Glassmorphism and decorative blur | They weaken clarity and contrast while substituting effects for structure. | Use restrained treatments in branded marketing when readability remains strong. |
| Oversized decorative shadows and unnecessary elevation | They make static surfaces look like floating layers and add visual weight. | Reserve elevation for real overlays or presentation framing outside product UI. |
| Pill-shaped everything or inconsistent geometry | It erases hierarchy and can make serious products feel toy-like. | Use pills for status, chips, filters, compact choices, or a justified brand treatment. |
| Rainbow statuses, arbitrary color, or decorative icon boxes | They add noise without communicating a consistent hierarchy or meaning. | Use controlled semantic or categorical palettes when color encodes real distinctions. |
| Meaningless animation | Motion without feedback or purpose distracts and slows interaction. | Use motion that communicates state or tactility and respects reduced-motion preferences. |
| Tiny, low-contrast text | It makes content difficult to scan and inaccessible. | None. |
| Duplicated navigation or actions | Repeating controls across a header, card, or top bar adds clutter and ambiguity. | Repeat an action only when its local context materially improves access. |
| Unnecessary modal usage | Interrupting a workflow breaks context and makes simple tasks feel heavier. | Use dialogs for focused decisions, destructive confirmation, or workflows that need temporary focus. |
| Bold typography applied everywhere | It removes typographic hierarchy and makes key information harder to find. | Emphasize only information that deserves higher priority. |
| Generic stock imagery used as filler | It adds no product proof and can weaken trust or identity. | Use relevant, art-directed imagery when it supports the product story. |
| Sterile grayscale that removes brand warmth | It turns neutral-first structure into a lifeless visual identity. | Use monochrome when the product has a clear reason for it and remains approachable. |
| Flat controls without tactile affordance | They make interactive elements blend into static surfaces. | Keep dense data tables and planar grids flat for scanability. |
| Fake social proof or invented customers, activity, avatars, and integrations | Fabrication undermines product realism and credibility. | Use clearly labeled hypothetical examples in concept exercises. |
| Presentation framing copied into product UI | Browser frames, mockup backgrounds, and showcase shadows belong to the presentation, not the interface. | Use them in portfolio or mockup material outside the real application UI. |

## 13. Contextual adaptation framework

The standard adapts to different product domains through two orthogonal dimensions: **Expression Level** (brand volume) and **Density Level** (information compactness).

### Expression levels (E0–E3)

Expression controls the visual volume, brand presence, and stylistic individuality of the interface:

- **E0 — Neutral Workspace:** For administrative, financial, and backoffice operational software (e.g. DMS, ERP, internal consoles). Dominant neutrals, white/near-white canvas, tactile micro-depth, strong typographic hierarchy, restrained accent. Functionality and workflow clarity are paramount.
- **E1 — Branded Product:** For standard B2B SaaS products and client portals. Features a visible brand accent, branded focus/selection states, subtle surface personality, and distinctive UI typography while maintaining functional discipline.
- **E2 — Product Marketing:** For public product landing pages, portfolios, and promotional surfaces. Features large display typography, generous product imagery and media, soft large-radius containers, and expressive editorial or asymmetric layouts.
- **E3 — Brand World:** For consumer applications, food, lifestyle, entertainment, and rich editorial products. Features richer multi-color palettes, bespoke expressive typography, atmospheric visuals, and immersion while strictly preserving usability and accessibility.

### Density levels (D0–D4)

Density follows user workflow, task frequency, and information needs—it is never an arbitrary aesthetic skin:

- **D0 — Marketing:** Very spacious, large vertical rhythm, strong reading breath, generous margins. Maximizes emotional impact and scannability.
- **D1 — Light SaaS:** Open, relaxed padding, spacious readability without data congestion. Best for onboarding, settings, and low-frequency consumer SaaS.
- **D2 — Standard Workspace:** The default administrative baseline. Balanced padding, structured scannability, clear card and section rhythm.
- **D3 — Operational:** Tables, schedules, inventory, logistics, and analytics. Tight vertical rhythm, high simultaneous data visibility, compact planar layout without decorative containers.
- **D4 — Expert Dense:** Specialized expert workflows (e.g. trading terminals, flight dispatch, complex audio/code editors). Maximum information density and compact grids; used only when high data density directly accelerates expert decision-making.

### Contextual adaptation matrix

| Product context | Expression | Density | Geometry | Imagery | Motion | Visual tone |
|---|:---:|:---:|---|---|---|---|
| Marketing | E2 | D0 | Soft large surfaces allowed | Photographic hero art direction | Fluid spring curves & cinematic reveal | Premium, confident, expressive |
| SaaS workspace | E1 | D2 | Soft, restrained | Contextual screenshots & real states | Physics-based micro-motion & spring feedback | Clear, friendly, refined |
| Operational tool | E0 | D3 | Restrained, planar | Minimal unless operationally relevant | Instant elastic feedback (100–150ms), keyboard-first | Precise, calm, trustworthy |
| Editorial | E2–E3 | D1–D2 | May be sharper or art-directed | Strong editorial imagery | Contextual reading choreography | Distinctive, composed |
| E-commerce / marketplace | E1–E2 | D2 | Soft cards and filters | Appetizing, human product photography | Tactile hover lift & fluid cart interaction | Friendly, discoverable |
| Healthcare / clinical | E0–E1 | D2–D3 | Soft, calm, restrained | Minimal/clinical context | Calm, subtle spring transitions | Trustworthy, approachable |

## 14. Review checklist

### Visual

- [ ] Emphasis is reserved, with one dominant focus per major region.
- [ ] Semantic colors communicate meaning independently from brand color.
- [ ] Containers represent meaningful content rather than decoration.
- [ ] Product UI is not confused with portfolio or mockup presentation framing.

### UX

- [ ] Progressive disclosure is appropriate.
- [ ] Keyboard shortcuts accelerate high-frequency actions where appropriate.
- [ ] No-results states are distinct from empty states.
- [ ] Feedback is shown at the appropriate level: inline, toast, or banner.
- [ ] Drawers, modals, and pages are used according to workflow complexity.
- [ ] Charts answer explicit questions.

### Product realism

- [ ] No placeholder content remains.
- [ ] No fake metrics, testimonials, logos, activity, users, or integrations were invented.
- [ ] Screenshots used as product proof show meaningful states.
