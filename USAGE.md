# Usage Guide

> How to apply these templates — decision criteria, responsibility boundaries, and guardrails.

## Core rule

> Create only documentation that has a clear and distinct responsibility in the current project. If the information fits cleanly in an existing document, do not create another file.

Templates are starting structures, not checklists to fully materialize.

## When to create each document

| Document | Create when… |
| --- | --- |
| **README** | Always — every project needs an entry point |
| **PROJECT** | Product/domain scope needs a durable source of truth beyond the README |
| **ARCHITECTURE** | The system has meaningful components, boundaries, data flow, or invariants |
| **DEVELOPMENT** | Local setup or workflow is too detailed for the README |
| **TESTING** | Testing has multiple layers, special data, or release gates |
| **DEPLOYMENT** | Real deployment with non-trivial configuration or sequencing |
| **DEVELOPMENT-ROADMAP** | The project needs phase sequencing, scope boundaries, and exit criteria |
| **.gitattributes** | Always — normalizes LF line endings and protects binary files across OSs |
| **.editorconfig** | Always — enforces consistent UTF-8, indentation, and whitespace rules across editors |
| **LICENSE** | Always for public/open-source repositories |
| **SECURITY** | The project needs a vulnerability disclosure policy |
| **CONTRIBUTING** | The repository accepts external contributions |
| **CODE_OF_CONDUCT** | The project is public or community-driven |
| **CHANGELOG** | The project tracks public versions or releases |
| **Issue templates** | The project accepts external bug reports or feature requests |
| **PR template** | The project has a PR-based workflow |
| **AGENTS.md** | The project uses AI coding agents |
| **CLAUDE.md** | The project specifically uses Claude Code |
| **GEMINI.md** | The project specifically uses Gemini / Antigravity |
| **DESIGN-STANDARD** | The team needs shared design principles across multiple projects |
| **DESIGN-REFERENCES** | Visual references need structured evaluation and extraction |
| **DESIGN.md** | The project has a visual identity that adapts global standards |
| **UI-SPEC** | The project has views that need detailed state, layout, and interaction specs |

## Responsibility boundaries

| Document | Owns | Must not own |
| --- | --- | --- |
| **README** | Identity, proof, capabilities, engineering signals, quick start, navigation | Deep domain rules, full architecture, exhaustive setup |
| **PROJECT** | Product purpose, scope, workflows, business rules | Technical implementation, setup, deployment |
| **ARCHITECTURE** | Components, boundaries, data flow, invariants, trade-offs | Product marketing, setup commands, ops procedures |
| **DEVELOPMENT** | Local setup, environment, commands, database workflow | Production config, release runbooks |
| **TESTING** | Strategy, layers, data/dependencies, commands | Product scope, testing theory |
| **DEPLOYMENT** | Topology, configuration, release flow, migrations | Generic cloud advice, hypothetical hosting |
| **DEVELOPMENT-ROADMAP** | Direction, phase sequencing, scope boundaries, exit criteria | Implementation details, issue tracking, changelog |
| **.gitattributes** | Git line-ending normalization, diff filters, binary protections | Editor-level formatting |
| **.editorconfig** | Editor indentation, UTF-8 charset, whitespace trimming | Git commit policies, git hooks |
| **DESIGN-STANDARD** | Global design principles, quality bar, anti-patterns | Product-specific visual identity, component specs |
| **DESIGN.md** | Product visual direction, color/type/geometry tokens | View-level specs, component implementation |
| **UI-SPEC** | View specs, states, responsive rules, component behavior | Visual direction, global principles |

## Source of truth

When documentation and implementation disagree, verify the implementation before writing. Evidence order:

1. Current source code and runtime configuration
2. Manifests, lockfiles, schema, environment examples
3. Tests and CI workflows
4. Verified deployed behavior
5. Current documentation
6. Template defaults

## README standard for portfolio projects

The README is the first screen a recruiter, client, or developer sees. Optimize for scanning and credibility.

### 60-second rule

The upper half should answer:

- What is this?
- Who is it for?
- What can it do?
- Can I see it working?
- What makes the engineering worth inspecting?

### Engineering highlights

Choose 3–5 verified decisions that show engineering judgment. Let tests, deployment, structure, and decisions demonstrate quality — not adjectives.

**Prefer:**
- "Integration tests run against PostgreSQL" over "production-grade testing"
- "Serializable transaction protects this invariant" over "eliminates race conditions"
- "Generated client keeps schemas synchronized" over "enterprise contract architecture"

### Screenshot standard

- Desktop viewport: `1440 × 900`, zoom 100%, no browser chrome
- Use coherent demo data, never expose secrets
- Store under `docs/screenshots/`, use descriptive filenames
- Compress as WebP, provide useful alt text
- Typical: 2–4 primary screenshots

## Apply checklist

When applying templates to an existing project:

### 1. Inventory

List existing docs, manifests, source structure, tests, CI, and deployment config. Do not modify yet.

### 2. Select documents

Use the "When to create" table above. Do not create a document when it's not justified.

### 3. Map existing docs

Classify each existing document:

- **RETAIN** — already has a clear unique role
- **UPDATE** — role is correct but content is stale
- **MERGE** — useful content belongs in another document
- **REMOVE** — obsolete, duplicate, or temporary

### 4. Materialize

Replace `{{PLACEHOLDERS}}` and `<FILL>` markers with concrete, verified project facts or decisive design specifications. Delete template comments, optional sections that don't apply, and placeholder text.

### 5. Verify

- [ ] Commands match manifests and scripts
- [ ] Internal links point to real files
- [ ] URLs and screenshots are current
- [ ] Versions and environment keys are accurate
- [ ] No invented features, badges, or metrics
- [ ] No duplicate source of truth

### 6. Polish

- [ ] README explains the project in under 60 seconds
- [ ] Consistent titles (`Project Name — Document`)
- [ ] Factual, concise prose
- [ ] No temporary plans or internal notes in the final set

## AI documentation workflow

When an AI agent updates or creates documentation for a project using these templates:

### Creating new docs

1. Read the target template from this playbook.
2. Inspect the project's source code, manifests, tests, CI, and deployment config.
3. Replace `{{PLACEHOLDERS}}` with verified facts from the codebase.
4. Delete the template contract comment at the top.
5. Delete every optional section that does not apply.
6. Delete every placeholder line that was not filled.
7. Verify all commands, paths, and links against the real project.

### Updating existing docs

1. Read the corresponding template to understand the intended structure and responsibility boundaries.
2. Compare the existing document against the template's section order and scope.
3. Update in place — do not create parallel versions.
4. Preserve project-specific content, terminology, and knowledge that is accurate.
5. Remove content that is stale, duplicated, or outside the document's responsibility.
6. Add missing sections only when the project has real information to fill them.
7. Verify all commands and links still work.

### Cross-project consistency

When running a documentation pass across multiple projects, use the template section order and heading conventions to maintain visual consistency, but let each project's unique content and scope determine which sections appear.

## AI agent guardrails

When an AI or coding agent uses these templates:

### 1. Documenting existing code (README, ARCHITECTURE, DEVELOPMENT, TESTING, DEPLOYMENT)
- Strictly document what exists: verify against code, manifests, tests, and runtime config.
- Do not invent features, architecture, endpoints, or capabilities.
- Do not add badges, metrics, or compliance claims without verification.
- Do not replace project-specific terminology with generic language.
- Follow existing codebase patterns.

### 2. Generating design and planning artifacts (DESIGN.md, UI-SPEC.md, DEVELOPMENT-ROADMAP.md)
- **Generation IS decision and approval:** be 100% decisive, concrete, and complete.
- Never output `<TBD>`, pending statuses, or approval blockers. Every specification is approved and actionable upon creation.
- Define exact values (hex/hsl colors, typography scales, container widths, responsive reflow, exit criteria).
- If the user desires adjustments, they will edit or audit the document directly in place.

## Documentation presentation

- Use sentence-case section headings.
- Keep paragraphs short.
- Use tables when structure benefits from them.
- Use code blocks for real commands and schemas.
- Use relative links between documents.
- List only related docs that actually exist.
- Keep public documentation in clear professional English.

## Text quality and hygiene standards

Every document and source file in the repository must adhere to strict text hygiene:

- **Encoding:** Always UTF-8 without BOM.
- **Line endings:** Strictly LF (`\n`). Windows environments must rely on `.gitattributes` (`* text=auto eol=lf`) to prevent CRLF pollution.
- **Trailing whitespace:** Prohibited. Stripped automatically via `.editorconfig`. Do not rely on invisible trailing spaces for markdown line breaks; use explicit blank lines or `<br>`.
- **Final newline:** Every text file must terminate with a single trailing newline (`\n`).
- **Markdown hierarchy:** Maintain a strict heading sequence (`#` title, `##` section, `###` subsection). Never skip levels (e.g. jumping from `#` directly to `###`).
- **Code fences:** Always specify a language identifier for syntax highlighting (e.g. ````bash`, ````json`, ````css`, ````text`).
- **Typography & punctuation:** Use clean standard ASCII quotes and punctuation in code, config, and technical documentation (avoid smart/curly quotes `“”` or unexpected unicode characters).
- **Table formatting:** Keep markdown table pipes aligned and clean for easy human inspection in raw diffs.
