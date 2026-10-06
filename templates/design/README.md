# Design Documentation System

> Lean, decisive design documentation optimized for human craftsmanship and AI implementation.

## Architectural Layers

The design system is structured into three distinct layers with clear authority, scope, and lifecycles:

```text
CAPA 1: Research & Evidence (Fundacional / Descubrimiento)
INFORME-MAESTRO-DIRECCION-VISUAL.md  [docs/research/]
        │
        │ (destilado en)
        ▼
CAPA 2: Global Operational Standard (Estándar Operativo Global)
DESIGN-STANDARD.md  ◄─── apoyado por ───►  DESIGN-REFERENCES.md
        │
        │ (adaptado por producto)
        ▼
CAPA 3: Product Adaptation & Specification (Especificación Ejecutable)
<PROJECT>/
      ├── PROJECT-DESIGN.md  (dirección visual, tokens, identidad)
      └── UI-SPEC.md         (especificación de vistas, wireframes, estados)
```

| Layer | Document | Responsibility | Scope | Implementation input? |
|---|---|---|---|:---:|
| **Layer 1: Research / Evidence** | `INFORME-MAESTRO-DIRECCION-VISUAL.md` | Benchmark analysis, aesthetic taste discovery, design rationale | Global / Foundation | **Never** (closed evidence) |
| **Layer 2: Operational Standard** | `DESIGN-STANDARD.md` | Universal design principles, quality bar, hierarchy rules | All projects | Reference only |
| **Layer 2: Reference Library** | `DESIGN-REFERENCES.md` | Curated reference library, extracted patterns (`LIKE`/`AVOID`) | All projects | Reference only |
| **Layer 3: Product Adaptation** | `PROJECT-DESIGN.md` | Product visual identity, color tokens, typography scales, geometry | One product | **Primary** |
| **Layer 3: Interface Spec** | `UI-SPEC.md` | View wireframes, component hierarchy, reachable states, responsive reflow | One product | **Primary** |

> [!IMPORTANT]
> **CRITICAL OPERATING RULE: Layer 1 is NEVER loaded during implementation.**
> `INFORME-MAESTRO-DIRECCION-VISUAL.md` is historical foundational research and calibration evidence. It is closed.
> During daily feature implementation, screen development, and coding tasks, developers and AI agents must **ONLY consume Layer 3 (`PROJECT-DESIGN.md` and `UI-SPEC.md`)**, referring back to Layer 2 (`DESIGN-STANDARD.md`) only when auditing global quality rules. Loading Layer 1 during coding floods context and re-opens solved discovery debates.

## Recommended naming and distribution

```text
Playbook maintenance (Layer 2 — isolated in templates/design/maintenance/):
maintenance/DESIGN-STANDARD.template.md   -> docs/DESIGN-STANDARD.md
maintenance/DESIGN-REFERENCES.template.md -> docs/DESIGN-REFERENCES.md

Materialized per product (Layer 3 — copied into project repository):
PROJECT-DESIGN.template.md    -> <project>/design/PROJECT-DESIGN.md
UI-SPEC.template.md           -> <project>/design/UI-SPEC.md
```

## Authority and precedence: Decision Mode vs Evidence Mode

To prevent hesitation during reworks or redesigns:
- **Evidence Mode (Current State):** When describing existing technical architecture (`README`, `ARCHITECTURE`), source code and runtime config are the supreme authority.
- **Decision Mode (Target State):** When executing redesigns or new features, **the approved target specification (`PROJECT-DESIGN.md`, `UI-SPEC.md`) commands the change**. The existing codebase is what must be transformed to match the specification, never a justification to preserve legacy patterns or doubt the spec.

When design documents disagree, use this strict precedence order:

1. Explicit current product requirements
2. `UI-SPEC.md` (authoritative for views, layout, states, and interactions)
3. `PROJECT-DESIGN.md` (authoritative for visual direction, brand identity, and tokens)
4. `DESIGN-STANDARD.md` (global quality benchmark and operational principles)
5. `DESIGN-REFERENCES.md` (inspiration and extracted patterns only)
6. External inspiration

*(Note: Layer 1 research `INFORME-MAESTRO-DIRECCION-VISUAL.md` is closed historical evidence and never participates directly in implementation).*

The global standard defines quality and principles, not a mandatory visual skin. `PROJECT-DESIGN.md` adapts global standards to the specific product context. When a design decision needs to change, update `PROJECT-DESIGN.md` or `UI-SPEC.md` directly.

## AI operating contract

Mode: **decision** (Canonical contract: `USAGE.md`).

Rules:
1. Make concrete, confident design choices (colors, typography, geometry, spacing) tailored to product purpose.
2. Provide production-ready design tokens and specify every reachable and meaningful state for each view (loading, empty, error, permission, success, offline, etc. are required only when the product can actually enter those states).
3. Update `PROJECT-DESIGN.md` or `UI-SPEC.md` directly in place when refining designs.
4. **Never load `INFORME-MAESTRO-DIRECCION-VISUAL.md` into context for implementation tasks.**

## Placeholder convention

```text
<FILL: required information to provide>
<OPTIONAL: condition under which the section applies; delete it otherwise>
```

Replace every `<FILL: instruction>` placeholder with concrete, production-ready specifications.

## Recommended workflow

### 1. Global standard (`DESIGN-STANDARD.md`)
Define shared quality expectations, typography hierarchy, geometry logic, spacing scales, and the WCAG 2.2 AA accessibility baseline across projects.

### 2. Product direction (`PROJECT-DESIGN.md`)
Adapt the standard to the specific product: brand identity, color tokens (hex/hsl), typography pairings, geometry, density, and CSS variables.

### 3. Interface specification (`UI-SPEC.md`)
Specify every view in detail: routes, wireframe layout, responsive behavior, component inventory, interactions, and every reachable and meaningful state. Loading, empty, error, permission, success, offline, etc. are required only when the product can actually enter those states.

Keep accessibility in `UI-SPEC.md` practical and view-specific. It should describe how the product meets the baseline, not reproduce the full WCAG specification.

## Quality checklist

Before implementation:

- [ ] Product context and personality defined in `PROJECT-DESIGN.md`.
- [ ] Color tokens and typography roles finalized with exact values.
- [ ] Layout grid, container max-width, and padding defined.
- [ ] Major routes and views specified in `UI-SPEC.md`.
- [ ] Every reachable and meaningful state defined for each view; no impossible or artificial states invented.
- [ ] Responsive rules specified for mobile, tablet, and desktop.
- [ ] WCAG 2.2 AA baseline verified: contrast, keyboard navigation, visible and non-obscured focus, semantic HTML, labels, forms, dialogs, touch/pointer targets, status beyond color, and reduced motion.
