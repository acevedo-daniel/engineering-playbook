<!--
TEMPLATE — ADR
Place: /docs/adr/NNNN-<slug>.md
When: a decision is architecturally significant, durable, and costly or risky to reverse (never based on a rigid count). Keep minor or easily reversible trade-offs inline in docs/ARCHITECTURE.md.
Rules:
- Number ADRs sequentially with four digits and never reuse a number.
- An accepted ADR is immutable: record a new ADR that supersedes it instead of rewriting history, and change only the older ADR's Status line.
- Describe concrete context, the options actually considered, and real consequences.
- Delete inapplicable optional sections and remove this comment before use.
-->

# <FILL: NNNN. Short decision title>

- **Status:** <FILL: accepted | deprecated | superseded by [ADR-NNNN](NNNN-slug.md)>

## Context

<FILL: the problem, constraints, and requirements that force a decision, stated as facts>

## Decision

<FILL: the chosen option in active voice, for example "We store sessions in PostgreSQL.">

## Alternatives considered

- **<FILL: option>:** <FILL: why it was not chosen>

## Consequences

- **Positive:** <FILL: what becomes easier or safer>
- **Negative:** <FILL: what becomes harder, slower, or riskier>
- **Operational:** <FILL: migration, maintenance, monitoring, or cost impact>

<!-- <OPTIONAL: include links to related ADRs, issues, or tracked docs> -->
## References

- [<FILL: title>](<FILL: relative path or URL>)
