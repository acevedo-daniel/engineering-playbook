# Design documentation system

> Lean, decisive design documentation optimized for human craftsmanship and AI implementation.

## Architectural layers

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

Layer 1 is closed research and is never loaded during implementation. Implementation reads Layer 3 (`PROJECT-DESIGN.md` and `UI-SPEC.md`) and consults Layer 2 only to audit global quality rules.

## Design precedence

When design documents disagree, use this strict precedence order:

1. Explicit current product requirements
2. `UI-SPEC.md` (authoritative for views, layout, states, and interactions)
3. `PROJECT-DESIGN.md` (authoritative for visual direction, brand identity, and tokens)
4. `DESIGN-STANDARD.md` (global quality benchmark and operational principles)
5. `DESIGN-REFERENCES.md` (inspiration and extracted patterns only)
6. External inspiration

The global standard defines quality and principles, not a mandatory visual skin. `PROJECT-DESIGN.md` adapts global standards to the specific product context. When a design decision needs to change, update `PROJECT-DESIGN.md` or `UI-SPEC.md` directly.

Follow [apply-playbook](../../.agents/skills/apply-playbook/SKILL.md#evidence-and-decisions) for decision rules and its [bootstrap procedure](../../.agents/skills/apply-playbook/SKILL.md#bootstrap-a-new-project) for placeholders.

## Recommended workflow

### 1. Choose from the global standard
Read `DESIGN-STANDARD.md` (centralized in the playbook) and choose the product's expression and density levels; do not copy the standard into the project.

### 2. Product direction (`PROJECT-DESIGN.md`)
Adapt the standard to the specific product: brand identity, color tokens in `oklch()`, typography pairings, geometry, density, and CSS variables.

### 3. Interface specification (`UI-SPEC.md`)
Specify every view in detail: routes, wireframe layout, responsive behavior, component inventory, interactions, and every reachable and meaningful state. Loading, empty, error, permission, success, offline, etc. are required only when the product can actually enter those states.

Keep accessibility in `UI-SPEC.md` practical and view-specific. It should describe how the product meets the baseline, not reproduce the full WCAG specification.
