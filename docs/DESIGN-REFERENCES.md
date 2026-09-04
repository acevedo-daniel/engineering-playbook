---
document: DESIGN-REFERENCES
mode: evidence
type: global-reference-library
status: active
scope: all-projects
authority: inspiration-only
---

# Design References

> Curated reference library for extracting principles, not copying interfaces.

# AI READING CONTRACT

Mode: **evidence** (Canonical contract: `USAGE.md`). Reference library for principle extraction, not direct copying.

Rules:
1. Extract design principles rather than cloning layouts or presentation mockups.
2. Respect `LIKE`, `DO NOT COPY`, `USE WHEN`, and `AVOID WHEN` annotations.
3. Never import external colors, typography, or component structures without product justification.

# 1. Reference evaluation criteria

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

# 2. Reference entries

## Jordan Hughes / Untitled UI-like family

**URL:** https://www.untitledui.com/  
**Type:** design system / application UI / concept family

**Relevant contexts:** SaaS workspaces, administration, forms, file management, search, onboarding, states, settings, notifications.

**Why this reference matters:** This is the strongest recurring baseline for administrative UI discipline across the calibration set. It repeatedly matches the preferred combination of white surfaces, dark confident hierarchy, restrained accent, subtle borders, low shadow, clean states, and high component consistency.

### LIKE

- White / near-white application composition.
- Strong black or charcoal headings and semibold navigation.
- Clear distinction between primary text, body text, and metadata.
- Subtle neutral borders with compound micro-shadows (crisp 1px border combined with 1px–2px micro-shadows on interactive controls).
- Low-shadow static containers, reserving visible floating elevation for menus and dialogs.
- Outline iconography.
- Clean forms, file-management views, command palettes, notifications, settings, onboarding, and empty states.
- Interfaces that remain coherent without strong brand color.

### DO NOT COPY

- Exact component library.
- Exact sidebar structure.
- Exact typography.
- Exact neutral palette.
- Exact radius scale.
- Exact page layout.
- Dribbble-style framing or browser mockups.

### USE WHEN

- Establishing a high-quality neutral baseline for administrative or operational software.
- Designing common application patterns without an existing project-specific visual identity.
- Auditing whether a screen is overdesigned.

### AVOID WHEN

- The product needs a deliberately expressive consumer or editorial brand world.
- Copying the visual skin would erase a project's own identity.

### Design lessons

The most important lesson is restraint. High perceived quality can come from typography, alignment, spacing, state completeness, and subtle geometry rather than decorative effects. Repeated objects should remain visually light. Floating layers may use clearer elevation than static cards.

### Transferable principle

> Use Untitled-like discipline as a quality baseline, never as a product identity.

### Screenshots / notes

High-weight calibration examples included file managers, command palettes, onboarding flows, notification menus, billing/settings views, breadcrumbs, empty/error states, and responsive patterns.

---

## Logip dashboard concept

**URL:** Not available — calibration screenshot / concept reference.  
**Type:** dashboard / concept

**Relevant contexts:** SaaS workspace, administrative dashboard, productivity products.

**Why this reference matters:** It was explicitly identified as one of the most balanced dashboard examples in the calibration.

### LIKE

- White-first workspace.
- Strong but not aggressive typography.
- Comfortable spacing.
- Useful information density.
- Soft cards used selectively.
- Balanced central dashboard with supporting activity region.

### DO NOT COPY

- Exact dashboard modules.
- Placeholder people or metrics.
- Exact layout unless product workflow supports it.

### USE WHEN

- Designing a dashboard that needs to feel spacious without becoming sparse.
- Balancing primary work with secondary context.

### AVOID WHEN

- The product is data-heavy enough that a dashboard composition would reduce efficiency.
- The screen does not actually need a dashboard.

### Design lessons

A dashboard can feel premium without enormous whitespace or decorative surfaces. Supporting panels should remain visually subordinate.

### Transferable principle

> Balance useful density and breathing room without turning the dashboard into a card wall.

---

## Europe Sector concept

**URL:** Not available — calibration screenshot / concept reference.  
**Type:** dashboard / table-list / concept

**Relevant contexts:** operations, locations, inventory-like data, workspaces, administrative lists.

**Why this reference matters:** It is the strongest reference for typography-led tables/lists and demonstrates that large metrics and structured data do not need heavy cards.

### LIKE

- Metrics integrated directly into the page.
- Large black values with quiet supporting labels.
- Table/list structure with minimal visual noise.
- White background and subtle divisions.
- Strong workspace hierarchy.
- Controlled semantic color.

### DO NOT COPY

- Exact information architecture.
- Exact data labels or metrics.

### USE WHEN

- Repeated records and comparison are central.
- Building operational or administrative pages.
- Avoiding over-cardification.

### AVOID WHEN

- The product is genuinely card/media-driven, such as travel or marketplace discovery.

### Design lessons

Spacing, alignment, columns, and typography can replace many containers. Repeated data can be dense without looking heavy.

### Transferable principle

> Use table structure with list-like visual lightness.

---

## NexHealth

**URL:** https://www.nexhealth.com/  
**Type:** real product / healthcare SaaS

**Relevant contexts:** healthcare, dental management, appointment products, patient operations.

**Why this reference matters:** It strongly matches the preferred healthcare direction: modern, white-first, friendly, professional, and calmer than highly colorful healthcare SaaS products.

### LIKE

- Clean white application surfaces.
- Friendly professional visual tone.
- Clear scheduling/product presentation.
- Controlled brand expression.
- Modern healthcare without hospital-enterprise heaviness.

### DO NOT COPY

- Product-specific workflows.
- Brand color or exact component design.
- Any features that do not exist in the target healthcare product.

### USE WHEN

- Designing DMS, appointment management, patient communication, or healthcare admin.
- Evaluating whether healthcare UI feels trustworthy without becoming sterile.

### AVOID WHEN

- The target is not healthcare and would inherit unnecessary domain conventions.

### Design lessons

Healthcare software can be visually contemporary and approachable while remaining operational and trustworthy.

### Transferable principle

> Healthcare should feel calm, trustworthy, and modern without relying on pastel-heavy styling.

---

## Apple

**URL:** https://www.apple.com/  
**Type:** real product / marketing site

**Relevant contexts:** premium marketing, portfolio, product presentation, visual hierarchy.

**Why this reference matters:** Apple most closely defines the preferred meaning of premium: calm, refinement, proportion, product focus, whitespace, and visual confidence.

### LIKE

- High-confidence typography.
- Clear hierarchy.
- Generous but deliberate whitespace.
- Cinematic photographic art direction: volumetric studio lighting, macro physical textures, and crisp contact drop-shadows.
- Physics-driven fluid micro-motion: natural spring curves, in-out inertia, and tactile scale press (`active:scale-[0.98]`).
- Subtle physical affordance through micro-depth: segmented controls with elevated active state, buttons with tactile presence, and soft ambient occlusion.
- Dual lighting mastery: pristine daytime light mode paired with Obsidian Pro dark mode for power workflows.
- Premium perceived quality without decorative clutter.

### DO NOT COPY

- Extreme whitespace inside operational applications.
- Product-specific cinematic imagery.
- Exact typography, animation, or composition.

### USE WHEN

- Marketing a polished product.
- Designing a premium portfolio.
- Evaluating whether a composition has enough restraint.

### AVOID WHEN

- Dense operational software needs simultaneous information.
- Copying marketing spacing would reduce productivity.

### Design lessons

Premium perception comes from discipline, photographic lighting, and physics-driven motion more than visual effects.

### Transferable principle

> Premium is calm, precise, tactile, product-focused, and deliberately restrained.

---

## Wise

**URL:** https://wise.com/  
**Type:** real product / financial product / marketing site

**Relevant contexts:** marketing, branded SaaS, fintech, consumer products, expressive brand systems.

**Why this reference matters:** Wise was one of the strongest overall preferences and demonstrates how bold typography, friendly geometry, strong color, and high-quality spacing can coexist without feeling chaotic.

### LIKE

- Confident large typography.
- Friendly visual personality.
- Strong, courageous color temperature: full-bleed brand color backgrounds in key moments (onboarding, heroes) combined with high-contrast black typography.
- A memorable Signature Move: bespoke angular typography and distinctive scale that makes the product unforgettable.
- Large soft surfaces.
- Good spacing.
- Brand confidence without technological coldness.

### DO NOT COPY

- Wise green.
- Exact illustration/graphic language.
- Consumer-level color intensity inside unrelated admin products.

### USE WHEN

- The product has a mature, expressive brand.
- Marketing needs more personality than the neutral workspace baseline.
- Demonstrating that controlled color can coexist with premium quality.

### AVOID WHEN

- A serious backoffice or healthcare workspace needs low visual noise.

### Design lessons

The preferred design philosophy is not anti-color. Strong color works when the whole visual system is intentional.

### Transferable principle

> Increase brand expression only after hierarchy and structure already work.

---

## PedidosYa

**URL:** https://www.pedidosya.com.ar/  
**Type:** real product / e-commerce / marketplace

**Relevant contexts:** consumer products, marketplaces, friendly typography, product discovery.

**Why this reference matters:** It was specifically highlighted for its rounded, friendly typographic character, accessible consumer feel, and appetizing emotional warmth.

### LIKE

- Friendly typography.
- Soft organic geometry.
- Emotional warmth and appetite appeal: warm color palettes (warm reds/oranges) and mouth-watering photography that connect human desire directly to interaction.
- Clear consumer interaction and tactile card affordance with subtle ambient shadows and responsive hover lift.
- Strong visual confidence without a cold technical tone.

### DO NOT COPY

- Marketplace-specific product structure.
- Exact brand colors.
- Consumer density inside administrative software.

### USE WHEN

- A product should feel approachable, warm, and non-technical.
- Evaluating typography personality and emotional temperature.

### AVOID WHEN

- The domain requires a more restrained enterprise or operational voice.

### Design lessons

A professional product can feel friendly, warm, and human without becoming childish.

### Transferable principle

> Friendly typography and warm color temperature can soften a serious product without reducing clarity.

---

## Linear

**URL:** https://linear.app/  
**Type:** real product / operational tool / issue management

**Relevant contexts:** high-velocity workspaces, keyboard-first operations, micro-motion, Obsidian Pro dark mode, tactile precision.

**Why this reference matters:** Linear defines the modern standard for operational velocity and tactile software feedback. It proves that an administrative and operational tool can feel addictive, fast, and physically satisfying to use.

### LIKE

- Keyboard-first operational velocity: every primary workflow and navigation step can be executed via intuitive keybindings without lifting hands from the keyboard.
- Physics-based micro-motion: snappy, elastic micro-interactions (100–150ms) that make panel transitions, selection states, and dropdowns feel immediate yet fluid.
- Obsidian Pro dark mode mastery: deep, rich dark canvas (`#0a0a0a`) paired with subtle 1px border illumination, high-contrast typography, and zero muddy grays.
- Tactile compound depth: crisp 1px borders paired with ultra-subtle 1px micro-shadows on buttons and active pills.
- Clean planar density: maximum data visibility without feeling congested or relying on bulky cards.

### DO NOT COPY

- Issue-tracking specific information architecture.
- Dark-only constraint for daytime clinical or healthcare workspaces.
- Monochromatic severity when domain context calls for warm consumer friendliness.

### USE WHEN

- Building operational workflows where expert users spend hours daily and value speed above all.
- Implementing keyboard navigation, command palettes, and fast state changes.
- Designing high-contrast Obsidian Pro dark modes.

### AVOID WHEN

- The product is consumer discovery or food marketplace where warm imagery and soft emotional temperature are required.

### Design lessons

Speed, physical tactile feedback, and keyboard ergonomics transform a utilitarian tool into an addictive daily instrument.

### Transferable principle

> Operational software feels premium when it responds with the tactile precision, speed, and physics of a finely crafted instrument.

---

## Tripadvisor

**URL:** https://www.tripadvisor.com/  
**Type:** real product / marketplace / discovery

**Relevant contexts:** travel, discovery, listings, media cards, filters, browsing.

**Why this reference matters:** It reinforces the preferred combination of strong typography, white layouts, large imagery, soft cards, and organized discovery density.

### LIKE

- Strong black typography.
- Clean white layouts.
- Large image-led cards.
- Soft geometry.
- High-contrast information hierarchy.
- Dense discovery without visual collapse.

### DO NOT COPY

- Travel-specific IA.
- Review-system mechanics.
- Exact card formats.

### USE WHEN

- Product value depends on browsing and comparing visual entities.
- Building marketplace or discovery surfaces.

### AVOID WHEN

- Administrative repeated records are better represented as tables/lists.

### Design lessons

Clean design does not mean low information density. Media-heavy discovery can remain structured and calm.

### Transferable principle

> Organize dense discovery around strong hierarchy, imagery, and predictable card structure.

---

## Airbnb

**URL:** https://www.airbnb.com/  
**Type:** real product / marketplace / discovery

**Relevant contexts:** media-first discovery, property/travel cards, search and filters.

**Why this reference matters:** It complements Tripadvisor as a reference for soft, image-led product discovery with strong filtering and simple hierarchy.

### LIKE

- Image-first cards.
- Soft geometry.
- Clear price/metadata hierarchy.
- Simple search/filter interaction.
- Friendly premium tone.

### DO NOT COPY

- Exact property card.
- Exact search system.
- Brand red or visual identity.

### USE WHEN

- Browsing entities where imagery is core information.

### AVOID WHEN

- Data comparison and operational scanning matter more than media.

### Design lessons

Cards are appropriate when each card is genuinely a visual object rather than a generic container.

### Transferable principle

> Use cards aggressively only when the product itself is object/media-driven.

---

## Financial Tracking Platform concept

**URL:** Not available — calibration screenshot / concept reference.  
**Type:** marketing site / concept

**Relevant contexts:** serious SaaS marketing, finance, portfolio, B2B landing pages.

**Why this reference matters:** It is one of the strongest references for the desired serious/professional marketing direction.

### LIKE

- Warm/neutral canvas.
- Very strong black headline.
- One restrained accent.
- Asymmetric split composition.
- Product/lifestyle visual as a clear secondary focus.
- Controlled geometry.

### DO NOT COPY

- Exact decorative graphics.
- Exact orange accent.
- Financial-specific claims.

### USE WHEN

- Designing a professional landing without a large custom brand world.
- Presenting a product in a confident, modern way.

### AVOID WHEN

- The product requires a playful consumer identity or dense in-app workspace.

### Design lessons

A high-quality landing can feel distinctive with one strong composition rather than many decorative sections.

### Transferable principle

> One strong message and one strong visual can carry a professional hero.

---

## Guiding You Through Tax concept

**URL:** Not available — calibration screenshot / concept reference.  
**Type:** marketing site / professional services / concept

**Relevant contexts:** serious services, B2B landing, legal/finance, professional portfolio composition.

**Why this reference matters:** It strongly matches the preference for white, bold black type, a restrained accent, large visual framing, and professional credibility.

### LIKE

- Bold heading.
- White/neutral canvas.
- Controlled green accent.
- Strong visual object.
- Clear CTA.
- Professional tone without enterprise heaviness.

### DO NOT COPY

- Legal/tax-specific imagery.
- Exact green.
- Exact statue composition.

### USE WHEN

- Designing professional services or serious product marketing.

### AVOID WHEN

- The product needs operational UI rather than public marketing.

### Design lessons

Professional seriousness does not require cold corporate styling.

### Transferable principle

> Serious products can feel modern and approachable through typography-led composition and restrained brand color.

---

## Voice Aura authentication concept

**URL:** Not available — calibration screenshot / concept reference.  
**Type:** authentication / concept

**Relevant contexts:** login, register, onboarding entry, branded SaaS auth.

**Why this reference matters:** It was one of the preferred auth references because the visual half communicates product/brand context while the form remains clean and dominant.

### LIKE

- Split composition.
- White clean form.
- Strong title.
- Black primary action.
- Product-related visual rather than generic decoration.
- Large soft outer geometry.

### DO NOT COPY

- Exact visual effect.
- Exact brand style.
- Split layout when screen size or product context does not support it.

### USE WHEN

- Authentication should contribute to product identity.

### AVOID WHEN

- A simple utilitarian login is more appropriate.
- Mobile requires a single focused column.

### Design lessons

Authentication can feel like a product surface rather than a generic form without becoming visually busy.

### Transferable principle

> Use the secondary auth region to communicate product identity, not to decorate empty space.

---

## PineMin authentication concept

**URL:** Not available — calibration screenshot / concept reference.  
**Type:** authentication / concept

**Relevant contexts:** B2B SaaS auth, dashboards, product entry.

**Why this reference matters:** It reinforces the preferred auth combination of strong dark typography, simple form hierarchy, black CTA, and contextual product visualization.

### LIKE

- White composition.
- Strong dark heading.
- Simple input treatment.
- High-contrast primary CTA.
- Product/dashboard visualization as supporting context.

### DO NOT COPY

- Yellow accent.
- Exact dashboard graphic.
- Social providers or fields not supported by the product.

### USE WHEN

- A branded but professional auth surface is required.

### AVOID WHEN

- A highly consumer or editorial brand requires a different expression.

### Design lessons

The form should remain the interaction focus while the visual region adds context.

### Transferable principle

> Brand the auth experience around the product while keeping the form operationally simple.

---

## Swirlzy concept

**URL:** Not available — calibration screenshot / concept reference.  
**Type:** e-commerce / marketing / concept

**Relevant contexts:** food, consumer, lifestyle, brand-world.

**Why this reference matters:** It demonstrates that the preferred system is not inherently neutral or minimal; a rich palette can work when the entire visual language is coherent.

### LIKE

- Strong brand world.
- Friendly custom typography.
- Large rounded geometry.
- Multiple colors used intentionally.
- Product imagery integrated into composition.

### DO NOT COPY

- Playful geometry and color inside serious administrative tools.
- Exact illustration or type style.

### USE WHEN

- Brand expression is a primary product asset.
- Consumer/lifestyle context supports playfulness.

### AVOID WHEN

- Trust, scanning, and operational density require visual restraint.

### Design lessons

Expressiveness is contextual. Quality comes from coherence, not low color count.

### Transferable principle

> A broad palette is valid when every color belongs to one intentional visual system.

---

## Insight analytics concept

**URL:** Not available — final calibration screenshot / concept reference.  
**Type:** analytics dashboard / concept

**Relevant contexts:** analytics, reporting, data visualization, SaaS dashboards.

**Why this reference matters:** It became the strongest baseline for the preferred analytics language in the final resource set.

### LIKE

- Light neutral canvas.
- Strong current metric.
- Controlled primary hue.
- Same-hue comparison treatment.
- Low-noise grid.
- Semantic positive/negative deltas.
- Monochromatic heatmap.

### DO NOT COPY

- Exact metrics.
- Exact purple hue.
- Exact analytics modules.

### USE WHEN

- Designing analytical views that need multiple charts while maintaining visual discipline.

### AVOID WHEN

- A table or simple metric would answer the question more directly.

### Design lessons

Multiple analytics modules can coexist if each one answers a real question and the page preserves primary/secondary/diagnostic hierarchy.

### Transferable principle

> One question per chart; one controlled visual language per analytical view.

---

# 3. Pattern library

Reusable patterns observed across multiple references. Patterns often correspond to principles defined in `DESIGN-STANDARD.md`. When a pattern maps to a global principle, the principle is authoritative.

## Pattern: Neutral-first administrative workspace

**Observed in:** Jordan Hughes / Untitled UI-like, Logip, Europe Sector, NexHealth, Good morning Sophie.

**Problem solved:** Creates a professional baseline that remains clear before brand decoration is added.

**Principle:** Build hierarchy through white/near-white surfaces, dark type, spacing, borders, and controlled accent.

**Appropriate for:** SaaS, healthcare, operations, finance, admin.

**Not appropriate for:** Brand-world consumer experiences that intentionally require expressive color and media.

---

## Pattern: Typography-led hierarchy

**Observed in:** PedidosYa, Apple, Europe Sector, Financial Tracking, Guiding You Through Tax, Untitled UI-like.

**Problem solved:** Makes important information obvious without relying on color or containers.

**Principle:** Strong headings + calmer supporting text create hierarchy before decoration.

**Appropriate for:** Nearly all products.

**Not appropriate for:** None; the exact typography personality remains contextual.

---

## Pattern: Sections before cards

**Observed in:** Europe Sector, settings references, Brydge-style detail views, invoice detail views.

**Problem solved:** Prevents card walls and excessive surface fragmentation.

**Principle:** Use spacing, alignment, dividers, and headings before introducing containers.

**Appropriate for:** Admin, settings, detail pages, tables, operational work.

**Not appropriate for:** Object/media grids, pricing plans, selectable options, independent analytics modules.

---

## Pattern: Soft contextual geometry

**Observed in:** Wise, PedidosYa, Tripadvisor, Airbnb, Untitled UI-like, Voice Aura.

**Problem solved:** Adds friendliness and modernity without sacrificing clarity.

**Principle:** Increase radius with surface scale; do not make every element a pill.

**Appropriate for:** Most modern products.

**Not appropriate for:** Deliberately sharp editorial or technical identities.

---

## Pattern: Context-preserving drawer

**Observed in:** invoice detail, CRM detail panels, candidate/work-order/product side panels.

**Problem solved:** Allows inspection or lightweight editing without losing the parent list/table context.

**Principle:** Use a drawer when preserving parent context matters more than giving the task a full page.

**Appropriate for:** records, patients, products, orders, sessions, workflow status.

**Not appropriate for:** long primary workflows or short blocking confirmation.

---

## Pattern: Lightweight command/search surface

**Observed in:** financial search, smart search, global search, Untitled-style command palettes.

**Problem solved:** Gives fast access to people, files, pages, actions, or records without building a second navigation system.

**Principle:** Use a floating white search surface with grouped rows, subtle selection, and optional keyboard hints.

**Appropriate for:** complex desktop SaaS and expert workflows.

**Not appropriate for:** simple products with little searchable content.

---

## Pattern: Calm system state

**Observed in:** Untitled-like empty/error state packs and final empty table/search state.

**Problem solved:** Communicates absence, failure, permission, or required action without visual alarmism.

**Principle:** Short title, concise explanation, clear recovery, restrained semantic color, optional small neutral illustration.

**Appropriate for:** all applications.

**Not appropriate for:** Critical safety/security events that legitimately require stronger severity.

---

## Pattern: Product-context authentication

**Observed in:** Voice Aura, PineMin.

**Problem solved:** Makes login/register feel like part of the product rather than a generic form.

**Principle:** Keep the form simple and use the secondary region to communicate product identity or context.

**Appropriate for:** branded SaaS and portfolio-quality products.

**Not appropriate for:** simple utility auth where speed and minimalism are more important.

---

## Pattern: Product-proof marketing hero

**Observed in:** Apple, Financial Tracking, Guiding You Through Tax, FitMe, responsive finance references.

**Problem solved:** Communicates value quickly and makes the product itself the visual evidence.

**Principle:** One strong message, one clear CTA hierarchy, one dominant product/media idea.

**Appropriate for:** landing pages and portfolio.

**Not appropriate for:** dense application workspaces.

---

## Pattern: Responsive substitution

**Observed in:** final responsive landing/menu/mobile references.

**Problem solved:** Prevents desktop layouts from becoming compressed mobile interfaces.

**Principle:** Preserve hierarchy and workflow; replace component patterns when necessary.

**Appropriate for:** all responsive products.

**Not appropriate for:** None.

---

## Pattern: One-question-per-chart analytics

**Observed in:** Insight, MoonRow, Shoopers, NeuChart.

**Problem solved:** Prevents decorative or confusing dashboards.

**Principle:** Every chart must answer a specific question with a controlled hue system and clear comparison.

**Appropriate for:** analytics and reporting.

**Not appropriate for:** cases where a number or table is more direct.

# 4. Rejected patterns

## Generic KPI dashboard template

**Why it looks attractive:** Quickly creates a visually complete dashboard.

**Why it is rejected or restricted:** It encourages invented metrics, equal-weight modules, decorative charts, and generic product identity.

**Allowed exceptions:** Only when the product genuinely has those KPIs and the dashboard supports real decisions.

---

## Card wall

**Why it looks attractive:** Produces clean modular boxes and easy layout composition.

**Why it is rejected or restricted:** It fragments hierarchy, adds visual weight, and often substitutes containers for actual information structure.

**Allowed exceptions:** Media/object grids, pricing, selectable options, and genuine analytics modules.

---

## Purple/blue gradient SaaS aesthetic

**Why it looks attractive:** Commonly signals “modern software”.

**Why it is rejected or restricted:** It is generic, often unrelated to product identity, and conflicts with the preference for controlled neutral application UI.

**Allowed exceptions:** A real brand may intentionally use those colors.

---

## Dark developer-tool styling by default

**Why it looks attractive:** Feels technical, sophisticated, and current.

**Why it is rejected or restricted:** It makes unrelated products feel cold or developer-centric and does not match the preferred friendly professional tone.

**Allowed exceptions:** Authentic developer products or technical consoles.

---

## Glassmorphism and decorative blur

**Why it looks attractive:** Adds depth and visual novelty.

**Why it is rejected or restricted:** It weakens clarity, often creates contrast issues, and substitutes effects for structure.

**Allowed exceptions:** Limited marketing/brand treatments where readability remains strong.

---

## Oversized decorative shadows

**Why it looks attractive:** Creates obvious separation and polished mockup depth.

**Why it is rejected or restricted:** It makes static application surfaces feel unnecessarily floating and visually heavy.

**Allowed exceptions:** Product screenshot framing, popovers, dialogs, or deliberately elevated marketing media.

---

## Pill-shaped everything

**Why it looks attractive:** Feels soft and contemporary.

**Why it is rejected or restricted:** It removes geometric hierarchy and can make serious products feel bubbly.

**Allowed exceptions:** Status, chips, filters, segmented compact choices, and selected marketing actions.

---

## Rainbow statuses and charts

**Why it looks attractive:** Creates immediate variety and differentiation.

**Why it is rejected or restricted:** It increases cognitive load and often encodes no meaningful relationship.

**Allowed exceptions:** Controlled categorical palettes where category identity is important.

---

## Decorative charts

**Why it looks attractive:** Makes dashboards look sophisticated.

**Why it is rejected or restricted:** A chart without a specific analytical question is visual noise and often implies fake product data.

**Allowed exceptions:** None in production-quality UI.

---

## Fake social proof

**Why it looks attractive:** Makes a product appear credible and complete.

**Why it is rejected or restricted:** Invented clients, testimonials, logos, users, or metrics undermine realism and portfolio credibility.

**Allowed exceptions:** Explicitly labeled hypothetical concept exercises.

---

## Dribbble presentation framing as actual UI

**Why it looks attractive:** Gray backgrounds, browser frames, Mac controls, and large shadows make screenshots visually polished.

**Why it is rejected or restricted:** Those elements often belong to the presentation of the design rather than the product.

**Allowed exceptions:** Portfolio/mockup presentation outside the real application UI.

# 5. Current reference priorities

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
