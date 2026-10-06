# Design Documentation System

> Lean, decisive design documentation optimized for human craftsmanship and AI implementation.

## Architectural Layers

The design system is structured into three distinct layers with clear authority, scope, and lifecycles:

```text
Layer 1: Research & Evidence (Foundation / Discovery)
INFORME-MAESTRO-DIRECCION-VISUAL.md  [docs/research/]
        │
        │ (distilled into)
        ▼
Layer 2: Global Operational Standard
DESIGN-STANDARD.md  ◄─── supported by ───►  DESIGN-REFERENCES.md
        │
        │ (adapted by each product)
        ▼
Layer 3: Product Adaptation & Specification
<PROJECT>/
      ├── PROJECT-DESIGN.md  (visual direction, tokens, identity)
      └── UI-SPEC.md         (view specifications, wireframes, states)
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

## Design precedence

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

Follow [USAGE.md](../../USAGE.md) and the design precedence order above.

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
