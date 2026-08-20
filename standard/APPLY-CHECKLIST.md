# Apply Checklist

> Deterministic workflow for applying the documentation standard to an existing repository.

## 1. Inventory

List:

- root README and markdown files;
- `docs/`;
- environment examples;
- manifests and lockfiles;
- source top-level directories;
- schema/migrations;
- tests;
- CI;
- deployment manifests;
- current live/demo links.

Do not modify files yet.

## 2. Select documents

For each potential document, answer `YES` or `NO`:

| Document | Create/keep when |
| --- | --- |
| README | Always |
| PROJECT | Product/domain scope needs a durable source of truth |
| ARCHITECTURE | Meaningful components/boundaries/data/integrations exist |
| DEVELOPMENT | Local workflow is non-trivial |
| TESTING | Test strategy has meaningful layers/setup/gates |
| DEPLOYMENT | Real deployment knowledge is non-trivial |
| OPERATIONS | Recurring runbooks/recovery knowledge exists |
| SECURITY | Real disclosure/support/security procedure exists |
| ADR | One significant durable decision warrants a record |
| PLAN | One temporary complex implementation effort needs execution detail |

Do not create a document when the answer is `NO`.

## 3. Map existing docs

Classify each existing document:

- `RETAIN`
- `UPDATE`
- `MERGE`
- `REMOVE`

Record where unique content moves before deleting anything.

## 4. Materialize

Use the relevant template only as a structure.

Replace placeholders with verified project facts.

Delete:

- template contract comments;
- optional sections that do not apply;
- placeholder text;
- related-doc links to files that do not exist.

## 5. Verify responsibilities

Check:

- README = presentation/entry point;
- PROJECT = what/why/rules;
- ARCHITECTURE = how components/boundaries work;
- DEVELOPMENT = local workflow;
- TESTING = verification strategy;
- DEPLOYMENT = running hosted system.

Move duplicated or misplaced facts.

## 6. Verify facts

Check against code/configuration:

- versions;
- commands;
- environment keys;
- endpoints;
- database;
- auth model;
- integrations;
- test layers;
- coverage;
- CI jobs;
- deployment platforms;
- migrations;
- screenshots;
- URLs.

## 7. Portfolio presentation

For portfolio repositories:

- factual one-line description;
- verified homepage;
- 5–8 topics;
- concise README opening;
- useful screenshots when applicable;
- 3–5 meaningful engineering highlights;
- honest project provenance.

## 8. Final cleanup

Remove from the public project if they are not intentionally part of contributor workflow:

- copied template library;
- temporary plans;
- internal agent instructions;
- obsolete specifications;
- duplicate docs;
- generated note files.

Then run the repository's formatting/link/check commands where available.
