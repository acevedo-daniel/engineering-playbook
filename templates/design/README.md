# Design Documentation System

> Layered design documentation optimized for human decision-making and AI implementation.

## Documentation model

```text
DESIGN-STANDARD.md
        │
        ├── DESIGN-REFERENCES.md
        │
        └── <PROJECT>/
              ├── DESIGN.md
              ├── DESIGN-DECISIONS.md
              └── UI-SPEC.md
```

| Document | Responsibility | Scope | Change frequency |
|---|---|---|---|
| `DESIGN-STANDARD.md` | Global design principles and quality bar | All projects | Low |
| `DESIGN-REFERENCES.md` | Curated references and extracted lessons | All projects | Medium |
| `DESIGN.md` | Product-specific visual and UX direction | One product | Medium |
| `DESIGN-DECISIONS.md` | Concrete design decisions with rationale | One product | Medium-High |
| `UI-SPEC.md` | Views, states, responsive behavior, interactions | One product | High |

## Recommended naming

```text
DESIGN-STANDARD.template.md   -> DESIGN-STANDARD.md
DESIGN-REFERENCES.template.md -> DESIGN-REFERENCES.md
DESIGN-DECISIONS.template.md  -> DESIGN-DECISIONS.md
PROJECT-DESIGN.template.md    -> DESIGN.md
UI-SPEC.template.md           -> UI-SPEC.md
```

## Authority and precedence

When documents disagree, use this order:

1. Explicit current product requirements
2. `UI-SPEC.md`
3. `DESIGN-DECISIONS.md`
4. `DESIGN.md`
5. `DESIGN-STANDARD.md`
6. `DESIGN-REFERENCES.md`
7. External inspiration

The global standard defines quality and principles, not a mandatory visual skin. `DESIGN.md` may adapt global preferences when the product context requires it. `UI-SPEC.md` is the implementation-level source of truth. References are inspiration only.

## AI operating contract

The AI must:

- distinguish principles from product-specific decisions;
- preserve decisions marked as approved;
- treat unresolved placeholders as unresolved;
- separate requirements, recommendations, and examples;
- prefer product context over blind visual consistency;
- explain proposed deviations from approved rules;
- use references as inspiration rather than templates;
- audit implementation against both `DESIGN.md` and `UI-SPEC.md`.

The AI must not:

- infer a brand color from another project;
- reuse component styling only because it exists elsewhere;
- make every product visually identical;
- silently replace unresolved fields with assumptions;
- introduce decorative gradients, glassmorphism, heavy shadows, excessive motion, or trendy effects without authorization;
- invent features, dashboard metrics, charts, or flows;
- optimize for Dribbble screenshots over usability;
- treat mobile as scaled-down desktop;
- promote placeholder copy into final content.

## Placeholder convention

```text
<FILL: required decision>
<TBD: unresolved decision>
<OPTIONAL: optional information>
<NOT-APPLICABLE: explicitly irrelevant>
```

Do not delete unresolved placeholders silently. Do not invent values for `<FILL>` or `<TBD>` fields.

## Decision labels

- **REQUIRED** — must be implemented.
- **PREFERRED** — default unless context justifies another solution.
- **ALLOWED** — acceptable.
- **AVOID** — generally discouraged.
- **FORBIDDEN** — must not be used.
- **TBD** — unresolved.

## Recommended workflow

### Phase A — Global standard

Create `DESIGN-STANDARD.md`. Define philosophy, quality bar, hierarchy, typography, geometry, color, spacing, motion, accessibility, responsive principles, and anti-patterns. Do not define a specific product identity.

### Phase B — Reference library

Create `DESIGN-REFERENCES.md`. For each reference record: source, context, useful principles, what not to copy, relevant product types, and screenshots or notes.

### Phase C — Product direction

Create `DESIGN.md`. Start from product purpose, users, business context, workflows, emotional tone, information density, trust requirements, and device context. Then adapt the global standard.

### Phase D — Decisions

Create `DESIGN-DECISIONS.md`. Record concrete design decisions as they are made during Phases C and E. Each decision captures context, evaluated options, chosen solution, and rationale.

### Phase E — Interface specification

Create `UI-SPEC.md`. For each view define: purpose, user goal, hierarchy, layout, components, interactions, states (loading, empty, error), responsive behavior, accessibility, and acceptance criteria.

## Review checkpoints

Before implementation:

- [ ] Product context defined.
- [ ] Visual direction defined.
- [ ] Information density defined.
- [ ] Typography roles defined.
- [ ] Geometry logic defined.
- [ ] Color roles defined.
- [ ] Key design decisions recorded.
- [ ] Major views specified.
- [ ] Responsive behavior specified.
- [ ] Accessibility requirements explicit.
- [ ] References have rationale.

Before release:

- [ ] Implementation matches `DESIGN.md`.
- [ ] Implementation matches `UI-SPEC.md`.
- [ ] No unexplained visual drift.
- [ ] No unnecessary decorative UI.
- [ ] Empty/loading/error states complete.
- [ ] Keyboard navigation works.
- [ ] Responsive layouts preserve hierarchy.
- [ ] Repeated components remain consistent.
- [ ] Design decisions are up to date.
