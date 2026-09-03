# Design Documentation System

> Lean, decisive design documentation optimized for human craftsmanship and AI implementation.

## Documentation model

```text
DESIGN-STANDARD.md
        │
        ├── DESIGN-REFERENCES.md
        │
        └── <PROJECT>/
              ├── DESIGN.md
              └── UI-SPEC.md
```

| Document | Responsibility | Scope | Change frequency |
|---|---|---|---|
| `DESIGN-STANDARD.md` | Global design principles, quality bar, anti-patterns | All projects | Low |
| `DESIGN-REFERENCES.md` | Curated references and extracted principles | All projects | Medium |
| `DESIGN.md` | Product-specific visual direction, identity, design tokens | One product | Medium |
| `UI-SPEC.md` | Views, layout, states, interactions, responsive behavior | One product | High |

## Recommended naming

```text
DESIGN-STANDARD.template.md   -> DESIGN-STANDARD.md
DESIGN-REFERENCES.template.md -> DESIGN-REFERENCES.md
PROJECT-DESIGN.template.md    -> DESIGN.md
UI-SPEC.template.md           -> UI-SPEC.md
```

## Authority and precedence

When documents disagree, use this order:

1. Explicit current product requirements
2. `UI-SPEC.md` (authoritative for views, states, and interactions)
3. `DESIGN.md` (authoritative for visual direction and tokens)
4. `DESIGN-STANDARD.md` (global quality benchmark)
5. `DESIGN-REFERENCES.md` (inspiration only)

The global standard defines quality and principles, not a mandatory visual skin. `DESIGN.md` adapts global standards to the specific product context. When a design decision needs to change, update `DESIGN.md` or `UI-SPEC.md` directly.

## AI operating contract

Core principle:
> **Generation IS decision and approval.** When generating design documentation from these templates, be fully decisive, cohesive, and complete. All choices are approved and actionable upon creation. Do not leave placeholder decisions or pending approval states.

The AI must:

- Make concrete, confident design choices (colors, typography, geometry, spacing, components) based on the product context.
- Treat generated documents as approved and ready for immediate implementation.
- Provide production-ready design tokens and fully specified view states (default, loading, empty, error).
- Prefer usability, clarity, and product context over generic templates or unnecessary decorative trends.
- Update `DESIGN.md` or `UI-SPEC.md` directly in place when refining designs.

The AI must not:

- Leave `<TBD>` or unresolved placeholders when generating documents.
- Invent unneeded features, vanity metrics, or fake charts outside the product scope.
- Introduce decorative complexity (excessive shadows, gratuitous gradients, unprompted glassmorphism) that hurts usability.
- Treat mobile as a scaled-down desktop; specify deliberate responsive reflow.

## Placeholder convention

```text
<FILL: required information to provide>
<OPTIONAL: optional information, delete if not applicable>
```

Replace every `<FILL>` placeholder with concrete, production-ready specifications.

## Recommended workflow

### 1. Global standard (`DESIGN-STANDARD.md`)
Define shared quality expectations, typography hierarchy, geometry logic, spacing scales, and accessibility rules across projects.

### 2. Product direction (`DESIGN.md`)
Adapt the standard to the specific product: brand identity, color tokens (hex/hsl), typography pairings, geometry, density, and CSS variables.

### 3. Interface specification (`UI-SPEC.md`)
Specify every view in detail: routes, wireframe layout, responsive behavior, component inventory, interactions, and all four states (default, loading, empty, error).

## Quality checklist

Before implementation:

- [ ] Product context and personality defined in `DESIGN.md`.
- [ ] Color tokens and typography roles finalized with exact values.
- [ ] Layout grid, container max-width, and padding defined.
- [ ] Major routes and views specified in `UI-SPEC.md`.
- [ ] Default, loading, empty, and error states defined for every view.
- [ ] Responsive rules specified for mobile, tablet, and desktop.
- [ ] Accessibility standards (contrast, keyboard navigation, touch targets) verified.
