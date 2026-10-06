---
document: DESIGN-STANDARD
mode: decision
type: global-design-standard
status: active
scope: all-projects
authority: global-principles
---

# Design Standard

> Global design principles, quality expectations, and decision framework.

# AI READING CONTRACT

Mode: **decision** (Canonical contract: `USAGE.md`). Represents Layer 2 (Global Operational Standard).

Rules:
1. Apply principles and element hierarchies, not a fixed visual skin; adapt decisions to product context.
2. Project-specific `PROJECT-DESIGN.md` defines exact tokens and overrides global defaults when justified.
3. Never load Layer 1 (`docs/research/INFORME-MAESTRO-DIRECCION-VISUAL.md`) during code implementation.

# 1. Design philosophy

## Core statement

Design professional, friendly, refined products through **neutral-first composition, strong typographic hierarchy, soft contextual geometry, layered tactile micro-depth, atmospheric color temperature, physics-based motion, and product-specific information structure**.

For administrative and operational software, the preferred baseline is a light canvas, white or near-white surfaces, dark charcoal typography, confident semibold/bold hierarchy, subtle borders, tactile micro-shadows, and controlled accent color.

This baseline is not a mandatory monochrome skin, nor an excuse for sterile, lifeless software. Brand expression, imagery, color, editorial typography, and richer composition must elevate the product when the domain justifies it:
- **Jordan Hughes / Untitled UI-like:** Represents administrative discipline, component consistency, and structural rigor, not a mandatory visual skin.
- **Apple:** Represents the pinnacle of tactile restraint, cinematic product proof, volumetric lighting, and physics-driven micro-motion.
- **Wise:** Demonstrates bold brand confidence, courageous color temperature, and expressive scale that commands attention without compromising usability.
- **PedidosYa:** Demonstrates warm consumer intimacy, organic geometry, and tactile affordance that turns transactions into delightful, human interactions.
- **Linear:** Demonstrates keyboard-first operational velocity, instant tactile feedback, and fluid spring physics.

## Design goals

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

## Definition of professional quality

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

# 2. Global principles

## Principle: Hierarchy before decoration

**Intent**

The interface should communicate structure through type, spacing, position, grouping, and contrast before decorative treatments are added.

**Required behavior**

- Establish page, section, component, body, label, and metadata hierarchy explicitly.
- Make the primary decision or action visually dominant in its local region.
- Use whitespace and alignment to create grouping before adding containers.
- Ensure the interface remains understandable with accent colors temporarily removed.

**Avoid**

- Using gradients, large shadows, colored cards, or oversized icons to compensate for weak hierarchy.
- Giving every heading, label, and body element similar visual weight.

**Contextual exceptions**

- Marketing and brand-world surfaces may use expressive composition after information hierarchy is already clear.

## Principle: Neutral baseline, atmospheric brand expression

**Intent**

Administrative and operational interfaces should be structurally clear and legible in neutrals, while brand color creates emotional temperature and authentic atmosphere.

**Required behavior**

- Start core operational UI from a white or near-white canvas, neutral surfaces, and high-contrast dark foreground.
- Use brand color not merely as a 1px marker, but to define emotional temperature: vibrant energy in fintech (Wise), warm inviting appetite in food/marketplace (PedidosYa), or reassuring clinical precision in healthcare (NexHealth).
- Allow immersive brand moments: heroes, onboarding screens, and key milestone surfaces may use full-bleed brand color backgrounds and bold tonal contrast when the brand narrative calls for it.
- Keep semantic colors independent from brand color.

**Avoid**

- Treating neutral-first as a mandate for sterile, lifeless, or clinical grayscale interfaces.
- Arbitrary multi-colored clutter that dilutes brand recognition.

**Contextual exceptions**

- Consumer, marketplace, editorial, food, lifestyle, and marketing experiences should actively embrace richer brand palettes that evoke genuine emotional connection.

## Principle: Reserve emphasis

**Intent**

Premium perception depends partly on limiting the number of elements that compete for attention.

**Required behavior**

- Maintain one clear primary focus per major region.
- Maintain one dominant action per decision area.
- Use strong contrast surfaces sparingly.
- Use a dominant brand accent rather than multiple unrelated accent systems.

**Avoid**

- Multiple equally strong CTAs.
- Many black cards, loud badges, colored icon boxes, or unrelated accent colors in the same view.

**Contextual exceptions**

- Analytics may contain multiple modules when each module represents a genuinely independent analytical question.

## Principle: Sections before cards

**Intent**

Containers should represent semantic objects or modules, not become the default solution for visual separation.

**Required behavior**

- Prefer spacing, alignment, headings, columns, dividers, and subtle surfaces first.
- Use cards for meaningful objects, options, plans, media items, or analytic modules.

**Avoid**

- Wrapping every section, metric, field group, and row in a card.
- Deep card nesting.

**Contextual exceptions**

- Marketplaces, media grids, pricing comparisons, and analytics dashboards naturally use more card-based structures.

## Principle: Soft, not bubbly

**Intent**

Rounded geometry should make products feel friendly and contemporary without becoming toy-like.

**Required behavior**

- Use larger radii for larger marketing or feature surfaces.
- Use moderate radii for cards, dialogs, inputs, and buttons.
- Keep tables and dense operational surfaces relatively planar.
- Use pills primarily for status, filters, compact choices, and specific marketing actions.

**Avoid**

- Applying a large pill radius to every control.
- Using the same exaggerated radius across all hierarchy levels.

**Contextual exceptions**

- Highly branded consumer products may intentionally adopt softer, more playful geometry.

## Principle: Border-first, layered micro-depth

**Intent**

Depth should communicate interaction layers and physical affordance rather than decorate static content with noisy blur.

**Required behavior**

- Structure static layout containers and sections primarily with spacing, subtle tonal differences, and crisp borders.
- Use layered micro-shadows (1px–3px ambient depth) on interactive controls (buttons, inputs in rest/focus, segmented pills, clickable cards) to provide tactile affordance and pressable physical presence without visual clutter.
- Provide subtle elevation lift (`translateY(-1px)` and expanded micro-shadow) on hover for interactive cards and clickable objects to signal interactivity.
- Reserve visible floating elevation (`shadow-raised`, `shadow-dialog`) for layers that physically float above the canvas: popovers, dropdowns, menus, command palettes, drawers, tooltips, and dialogs.

**Avoid**

- Large, saturated, colorful or blurry decorative shadows on every static card or layout section (Dribbble-style shadows).
- Deeply nested elevation levels where containers float on top of other floating containers.
- Flat, lifeless controls where buttons and inputs blend indistinguishably into the background plane without tactile affordance.

**Contextual exceptions**

- Marketing mockups and product-proof frames may use stronger presentation framing shadows when highlighting software outside the application canvas.
- Dense data tables and planar grids remain strictly planar (0px shadow) to maximize scanning speed.

## Principle: Color conveys meaning and emotional temperature

**Intent**

Color should carry functional meaning, identity, orientation, comparison, and domain emotion.

**Required behavior**

- Distinguish brand, functional orientation, and semantic color roles.
- Use color to set the authentic emotional temperature: warm human connection in food/hospitality, energetic confidence in fintech, calm precision in healthcare.
- Use success, warning, danger, and information consistently.
- Use chart color to encode real data relationships with controlled, harmonious palettes.

**Avoid**

- Rainbow status systems where colors have no hierarchical relationship.
- Random accent colors assigned arbitrarily to modules.
- Using color as the only status signal without text or shape support.

**Contextual exceptions**

- A coherent brand-world may intentionally use a rich, multi-hue palette when every color serves an intentional atmospheric system (Wise, Swirlzy, PedidosYa).

## Principle: Density follows workflow

**Intent**

Whitespace should support the task, not become a visual ideology.

**Required behavior**

- Use generous spacing in marketing.
- Use moderate density in standard SaaS workspaces.
- Increase information density in operational, financial, scheduling, inventory, and expert workflows when simultaneous visibility improves efficiency.

**Avoid**

- Forcing Apple-like whitespace into data-heavy operational tools.
- Making dense tools visually heavy through unnecessary borders and cards.

**Contextual exceptions**

- Expert tools may reach high density when users benefit from rapid scanning and comparison.

## Principle: Friendly before technological

**Intent**

Professional software should feel approachable and trustworthy rather than visually technical for its own sake.

**Required behavior**

- Prefer clear, human typography and calm composition.
- Express technical sophistication through workflow quality and product depth.

**Avoid**

- Neon, terminal, sci-fi, hacker, cyber-grid, or developer-tool aesthetics by default.
- Dominant monospace typography without a functional reason.

**Contextual exceptions**

- Developer products or technical consoles may adopt a more technical tone when it is authentic to the audience.

## Principle: Photographic art direction & product proof

**Intent**

Visual assets must carry genuine product proof, emotional resonance, and cinematic art direction rather than generic layout filler.

**Required behavior**

- Treat imagery as the visual hero in marketing, consumer, and portfolio surfaces: invest in studio lighting, volumetric depth, crisp contact shadows, and macro physical textures (Apple, PedidosYa).
- In application UI, use high-resolution, pixel-perfect product captures of real, meaningful states with coherent domain data.
- Integrate imagery seamlessly with typography: let the visual carry emotional desire while confident typography anchors functionality and structure.

**Avoid**

- Generic, sterile corporate stock photography (handshakes, smiling models in call centers).
- Decorative browser mockups or abstract 3D floating shapes copied from design showcases that obscure real product UI.
- Flat placeholder boxes that signal an incomplete or unconsidered visual narrative.

**Contextual exceptions**

- Consumer lifestyle, food, and hospitality experiences should put appetizing, human-centric photography at the absolute center of the layout.

## Principle: Do not invent product to fill layout

**Intent**

Visual completeness must not come from fictional product features.

**Required behavior**

- Use only supported modules, metrics, workflows, users, roles, charts, and claims.
- Keep demo data internally coherent.

**Avoid**

- Generic KPI cards.
- Fake growth percentages.
- Invented recent activity.
- Unrequested AI assistants.
- Fake avatars, customers, testimonials, logos, or social proof.

**Contextual exceptions**

- Clearly labeled concept exploration may use synthetic sample data when the user explicitly requests conceptual design.

## Principle: Accessibility and usability take precedence

**Intent**

Reference fidelity never outranks usability.

**Required behavior**

- Maintain readable contrast.
- Use WCAG 2.2 AA as the accessibility baseline for product UI; this is a practical baseline, not a restatement of the full specification.
- Provide visible focus and keep focused controls from being obscured by author-created content.
- Support keyboard interaction where relevant.
- Maintain logical semantic structure, labels, and state communication.
- Support accessible forms and dialogs.
- Provide usable touch and pointer targets.
- Support reduced motion.

**Avoid**

- Copying low-contrast text, tiny type, hidden focus, or ambiguous controls from visual references.

**Contextual exceptions**

- None.

# 3. Visual hierarchy

## Hierarchy model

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

## Primary vs secondary information

Primary information should be:

- immediately identifiable;
- darker and/or larger;
- spatially prominent;
- located near the relevant action.

Secondary information should support the primary content without competing with it.

Metadata should remain legible but visually quiet.

Do not make all text medium gray or all text semibold. Strong contrast between information levels is a key preference.

## Progressive disclosure

Show information according to task relevance.

Prefer:

- table/list → drawer or detail;
- summary → expanded history;
- concise filters → advanced filter surface;
- selected day → appointment details;
- main settings → deeper settings page;
- primary analytics → diagnostic breakdown.

Do not expose every possible property and action simultaneously.

## Density

Use density contextually:

- **Marketing:** very spacious.
- **Light SaaS:** spacious but productive.
- **Standard workspace:** medium density.
- **Operational/data-heavy:** medium-high density.
- **Expert:** high density only when users benefit from simultaneous information.

Use the maximum whitespace compatible with the workflow.

# 4. Spacing

## Philosophy

Spacing should create rhythm, grouping, and hierarchy before borders or containers are added.

Use a consistent scale, but do not force identical spacing across marketing and operational contexts.

## Base spacing scale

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

## Layout boundaries and gutters

Page gutters and maximum container widths are explicitly defined per project in `PROJECT-DESIGN.md`.

Standard defaults:
- **Application workspace:** 24–32px desktop gutters; 16px mobile gutters.
- **Spacious marketing surface:** 32–48px desktop gutters; 20px mobile gutters.
- **Card padding:** Contextual to density. Dense operational panels use 12–16px; marketing feature cards use 24–32px.
- Align repeated content to shared edges and columns.
- Avoid arbitrary spacing values without a layout reason.
- Do not use large whitespace merely to imitate premium marketing inside operational views.

# 5. Typography

## Philosophy

Typography is the primary visual hierarchy mechanism.

The preferred character is modern, legible, confident, and slightly friendly rather than cold or futuristic.

## Font roles

| Role | Requirement | Notes |
|---|---|---|
| Primary sans | Required | Highly legible UI sans with strong medium/semibold/bold weights and a friendly contemporary character. Exact family is project-specific. |
| Display | Optional | May be a more expressive sans or serif for marketing/editorial contexts. Must support the product identity rather than simulate luxury. |
| Mono | Optional | Use for code, identifiers, technical values, or operational data only when monospace improves comprehension. Never use as the default personality of non-technical products. |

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

## Anti-patterns

- Everything set to semibold or bold.
- Tiny gray body text.
- Excessive uppercase.
- Decorative fonts inside operational UI.
- Dominant monospace in non-technical products.
- Using font size alone without spacing and weight hierarchy.
- Mixing unrelated font personalities without a brand rationale.

# 6. Color

## Philosophy

Application UI should be visually coherent in neutrals before brand color is added.

Color is intentional, contextual, and meaningful rather than decorative by default.

## Conceptual roles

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

## Brand vs semantic color

Brand color communicates identity.

Semantic color communicates meaning.

Do not reuse brand color as a substitute for every state.

Status should not depend on color alone; pair it with text, icon, shape, or label.

A broader multi-color palette is acceptable when a consumer or editorial brand intentionally forms a coherent visual world.

## Contrast & Dual Lighting Mastery

- Primary content should meet the WCAG 2.2 AA contrast baseline.
- Use 4.5:1 for normal text, 3:1 for large text, and 3:1 for meaningful graphics and UI components.
- Muted content must remain readable and purposeful.
- Focus and selected states must be visible immediately.
- Charts should maintain distinguishable series without excessive saturation.
- **Light mode:** The primary baseline for clinical, administrative, operational, and daytime consumer workspaces. Prioritizes pure brightness, hygienic clarity, and black/charcoal high contrast.
- **Obsidian Pro dark mode:** A deliberate cinematic tool for power software, creative suites, developer platforms, and high-impact showcases (Apple Pro, Linear). Built on a deep obsidian canvas (`#0a0a0a` to `#121212`), layered charcoal surfaces (`#18181b`), subtle 1px border luminosity, and glowing micro-accents that maximize focus and eliminate eye strain during prolonged sessions.
- If dark mode is implemented, completely re-engineer the surface hierarchy, border luminosity, and shadow ambient occlusion rather than mechanically inverting hex codes.

## Anti-patterns

- Random accent colors.
- Rainbow status systems.
- Purple/blue gradients used by SaaS convention rather than brand rationale.
- Color used as the only state signal.
- Whole interfaces tinted toward one semantic color without purpose.
- Low-contrast gray-on-gray text.
- Using dark mode only to appear modern.

# 7. Geometry

## Philosophy

Use soft, contemporary geometry without making the product bubbly or childish.

Geometry should reflect hierarchy and product tone.

## Radius logic

| Surface category | Preferred geometry |
|---|---|
| Marketing / hero surfaces | Clearly soft; large contextual radius is acceptable. |
| Content cards | Moderate radius. |
| Dense operational panels | Subtle to moderate radius; prioritize scanability. |
| Interactive controls | Soft rectangular geometry; avoid universal pill treatment. |
| Overlays and dialogs | Moderate-to-large radius appropriate to floating containment. |
| Status indicators | Pills or compact rounded labels are appropriate. |

Map individual elements (buttons, inputs, tags, images) in `PROJECT-DESIGN.md` per project.

## Shape consistency and radius hierarchy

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

## When sharp geometry is appropriate

Sharper geometry may be appropriate for:

- editorial products;
- dense expert interfaces;
- products with a deliberate technical or industrial identity;
- data tables or layouts where excessive rounding reduces clarity.

Project-level design should define the exception explicitly.

# 8. Motion & Physics-Based Interaction

## Philosophy

Motion is not decorative eye-candy; it is the physical tangible response of the software (Apple, Linear). Motion communicates mass, layer relationships, and state transitions.

Static interfaces feel like dead documents; physics-driven interfaces feel like responsive, high-precision tools.

## Core interaction dynamics

- **Tactile press compression:** Interactive buttons and cards should compress subtly on active click (`active:scale-[0.98]` or 1px press) to signal physical contact.
- **Hover lift & tactile affordance:** Clickable cards and appointments elevate with `translateY(-1px)` and expand their micro-shadow on pointer hover.
- **Coordinated entrance:** Drawers, dialogs, and popovers combine smooth opacity with a subtle scale entrance (`scale: 0.98 → 1.0`) to avoid harsh popping.
- **Natural easing:** Prefer spring physics or rapid-deceleration curves (`cubic-bezier(0.16, 1, 0.3, 1)`) over mechanical linear or symmetrical ease-in-out timers.

## Duration and timing standards

- **Micro-interactions (buttons, toggles, hover, focus):** 120–180ms with rapid deceleration. Must feel instant, crisp, and elastic without perceptible lag.
- **Contextual surfaces & overlays (dropdowns, tooltips, segmented tabs):** 180–240ms with smooth spring curves.
- **Major structural panels (drawers, modal entrances, full-screen transitions):** 240–320ms with fluid easing. Never exceed 350ms in operational software.

`PROJECT-DESIGN.md` defines product-specific motion tokens (`--motion-fast`, `--motion-base`, `--motion-slow`) or simplifies transitions when the domain is strictly planar.

## Reduced motion

- Respect `prefers-reduced-motion` strictly across all platforms.
- Substitute positional translations with instantaneous or gentle cross-fades.
- Ensure that state comprehension and data access are never dependent on animation.
- Remove or simplify non-essential transformations.
- Ensure meaning and state remain understandable without animation.

## Discouraged motion

- Bounce or spring as a universal default.
- Continuous decorative animation.
- Parallax without a product or storytelling reason.
- Motion required to understand state.
- Excessive hover movement in dense interfaces.

# 9. Responsive design

## Philosophy

Preserve hierarchy and workflow, not desktop geometry.

Responsive design may replace component patterns rather than merely resize them.

## Breakpoint strategy

Use conceptual layout modes instead of treating specific device brands as design targets:

- **Compact:** mobile.
- **Medium:** tablet / narrow desktop.
- **Wide:** desktop.

Exact breakpoint values are implementation-level project tokens and should be derived from content and layout stress rather than copied globally.

## Mobile priorities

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

## Desktop priorities

- Use available width for comparison, simultaneous context, and efficient workflows.
- Preserve full tables when column comparison matters.
- Keep navigation persistent when information architecture benefits.
- Use contextual drawers where preserving the parent view improves workflow.
- Use multi-column layouts only when they create meaningful parallel context.

## Reflow rules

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

# 10. Accessibility

## Minimum standard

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

## Keyboard

- Interactive desktop product UI should be operable by keyboard where the underlying control supports it.
- Focus order should follow visual and logical order.
- Menus, dialogs, command palettes, drawers, tables with actions, and form controls must have predictable keyboard behavior.

## Focus

- Focus must be clearly visible.
- Do not remove focus outlines without an accessible replacement.
- Focus treatment may use brand accent or strong neutral contrast.
- Focused controls must not be entirely hidden by sticky, fixed, floating, or overlay content.

## Color

- Never encode status or meaning through color alone.
- Pair color with labels, text, icons, patterns, or position.
- Ensure muted text remains accessible.

## Touch targets

Touch interfaces should generally provide approximately 44–48 CSS pixels of comfortable interactive target size when practical.

All pointer targets should meet the WCAG 2.2 AA minimum of 24 × 24 CSS pixels, or use a documented WCAG exception. Dense desktop controls may be smaller than the preferred touch size when spacing and the pointer context support accurate use.

## Motion

- Respect reduced-motion preferences.
- Do not rely on animation for state comprehension.

## Semantic structure

- Use real headings, labels, buttons, links, tables, lists, dialogs, and form semantics.
- Keep labels associated with controls.
- Use ARIA only where native semantics are insufficient.
- Maintain logical reading order after responsive reflow.

## Forms and dialogs

- Associate every form control with a visible label or an accessible name; provide instructions when format, required state, or constraints are not obvious.
- Identify validation errors in text, associate them with the affected control, and provide a recovery path.
- Give dialogs an accessible name and appropriate native semantics where available.
- Move focus into modal dialogs, keep it within the modal while open, return it to the trigger on close, and provide Escape or an equivalent visible dismiss action.

# 11. Product realism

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

# 12. Global anti-patterns

- Generic "4 KPI cards + chart + recent activity" dashboard templates.
- Decorative metrics without product decisions behind them.
- Excessive cards or card nesting.
- Excessive shadows and unnecessary elevation levels.
- Glassmorphism as a default visual language.
- Gratuitous gradients.
- Purple/blue SaaS aesthetics chosen by convention instead of brand rationale.
- Inconsistent radii.
- Arbitrary colors.
- Rainbow semantic/status systems.
- Meaningless animation.
- Oversized decorative icon boxes.
- Crowded interfaces caused by unnecessary containers.
- Tiny low-contrast text.
- Fake charts or meaningless chart variety.
- Duplicated navigation or duplicated actions across topbar/header/card.
- Unnecessary modal usage.
- Pill-shaped everything.
- Bold typography applied to everything.
- Generic stock imagery used to fill space.
- Dark developer-tool aesthetics applied to non-technical products.
- Lifeless 2013-style flat interfaces lacking tactile physical affordance.
- Sterile clinical grayscale design that eliminates brand warmth and emotional temperature.
- Dribbble/Behance presentation framing copied into actual product UI.
- Invented AI assistants, activity feeds, avatars, customers, integrations, social proof, or modules.

# 13. Contextual adaptation framework

The standard adapts to different product domains through two orthogonal dimensions: **Expression Level** (brand volume) and **Density Level** (information compactness).

## Expression levels (E0–E3)

Expression controls the visual volume, brand presence, and stylistic individuality of the interface:

- **E0 — Neutral Workspace:** For administrative, financial, and backoffice operational software (e.g. DMS, ERP, internal consoles). Dominant neutrals, white/near-white canvas, tactile micro-depth, strong typographic hierarchy, restrained accent. Functionality and workflow clarity are paramount.
- **E1 — Branded Product:** For standard B2B SaaS products and client portals. Features a visible brand accent, branded focus/selection states, subtle surface personality, and distinctive UI typography while maintaining functional discipline.
- **E2 — Product Marketing:** For public product landing pages, portfolios, and promotional surfaces. Features large display typography, generous product imagery and media, soft large-radius containers, and expressive editorial or asymmetric layouts.
- **E3 — Brand World:** For consumer applications, food, lifestyle, entertainment, and rich editorial products. Features richer multi-color palettes, bespoke expressive typography, atmospheric visuals, and immersion while strictly preserving usability and accessibility.

## Density levels (D0–D4)

Density follows user workflow, task frequency, and information needs—it is never an arbitrary aesthetic skin:

- **D0 — Marketing:** Very spacious, large vertical rhythm, strong reading breath, generous margins. Maximizes emotional impact and scannability.
- **D1 — Light SaaS:** Open, relaxed padding, spacious readability without data congestion. Best for onboarding, settings, and low-frequency consumer SaaS.
- **D2 — Standard Workspace:** The default administrative baseline. Balanced padding, structured scannability, clear card and section rhythm.
- **D3 — Operational:** Tables, schedules, inventory, logistics, and analytics. Tight vertical rhythm, high simultaneous data visibility, compact planar layout without decorative containers.
- **D4 — Expert Dense:** Specialized expert workflows (e.g. trading terminals, flight dispatch, complex audio/code editors). Maximum information density and compact grids; used only when high data density directly accelerates expert decision-making.

## Contextual adaptation matrix

| Product context | Expression | Density | Geometry | Imagery | Motion | Visual tone |
|---|:---:|:---:|---|---|---|---|
| Marketing | E2 | D0 | Soft large surfaces allowed | Photographic hero art direction | Fluid spring curves & cinematic reveal | Premium, confident, expressive |
| SaaS workspace | E1 | D2 | Soft, restrained | Contextual screenshots & real states | Physics-based micro-motion & spring feedback | Clear, friendly, refined |
| Operational tool | E0 | D3 | Restrained, planar | Minimal unless operationally relevant | Instant elastic feedback (100–150ms), keyboard-first | Precise, calm, trustworthy |
| Editorial | E2–E3 | D1–D2 | May be sharper or art-directed | Strong editorial imagery | Contextual reading choreography | Distinctive, composed |
| E-commerce / marketplace | E1–E2 | D2 | Soft cards and filters | Appetizing, human product photography | Tactile hover lift & fluid cart interaction | Friendly, discoverable |
| Healthcare / clinical | E0–E1 | D2–D3 | Soft, calm, restrained | Minimal/clinical context | Calm, subtle spring transitions | Trustworthy, approachable |

# 14. Review checklist

## Visual

- [ ] Hierarchy is intentional.
- [ ] Page purpose is visible immediately.
- [ ] Primary action is visually dominant in its decision region.
- [ ] Emphasis is reserved; one dominant focus per region.
- [ ] Spacing is consistent.
- [ ] Typography roles are clear.
- [ ] Supporting text does not compete with primary information.
- [ ] Geometry is contextual.
- [ ] Interactive controls exhibit physical tactile affordance (compound depth, crisp 1px border, 1–2px micro-shadow, responsive hover lift).
- [ ] Accent color is controlled and establishes appropriate emotional temperature.
- [ ] Semantic colors are meaningful and independent of brand accent.
- [ ] Surfaces do not rely on flat 2013-style dead planes or blurry decorative Dribbble shadows.
- [ ] Density matches the workflow context.
- [ ] Visual tone is friendly and professional, not cold or technological.
- [ ] Imagery serves product value with photographic art direction, not layout balance.
- [ ] Repeated components are consistent.
- [ ] Containers are semantically justified rather than decorative.
- [ ] The product includes a memorable **Signature Move** elevating it above generic corporate competence.
- [ ] Product UI is not confused with presentation/mockup framing.

## UX

- [ ] Primary actions are obvious.
- [ ] Secondary actions do not compete.
- [ ] Progressive disclosure is appropriate.
- [ ] Motion obeys physics (rapid spring deceleration, tactile click compression `active:scale-[0.98]`) rather than mechanical linear timers.
- [ ] Keyboard shortcuts accelerate high-frequency actions where appropriate.
- [ ] Empty states exist where relevant.
- [ ] No-results states are distinct from empty states.
- [ ] Errors are recoverable.
- [ ] Loading states exist.
- [ ] Permission and required-action states exist where relevant.
- [ ] Feedback is shown at the appropriate level: inline, toast, or banner.
- [ ] Responsive behavior is intentional.
- [ ] Drawers, modals, and pages are used according to workflow complexity.
- [ ] Charts answer explicit questions.

## Accessibility

- [ ] Keyboard works.
- [ ] Focus is visible and not entirely obscured.
- [ ] Contrast meets WCAG 2.2 AA.
- [ ] Status is not color-only.
- [ ] Targets are usable.
- [ ] Reduced motion is respected.
- [ ] Semantic structure is correct.
- [ ] Forms expose labels, instructions, errors, and recovery paths.
- [ ] Dialogs expose an accessible name and predictable focus behavior.
- [ ] Responsive reflow preserves logical reading and focus order.

## Product realism

- [ ] Product does not look like a generic template.
- [ ] Data is credible.
- [ ] Main workflows are complete.
- [ ] No placeholder content remains.
- [ ] No fake metrics, testimonials, logos, activity, users, or integrations were invented.
- [ ] Screenshots used as product proof show meaningful states.
