# Playbook audit fixes implementation plan

- **Plan status:** ready
- **Source:** `local-docs/audit/playbook-audit.md` (finding IDs F01-F36, hypotheses H1-H8)
- **Base:** `main @ 64a95b0`, plus the commit that adds `.agents/skills/plan-implementation/PLAN.template.md` (prerequisite below)

## Outcome

Unfilled templates fail CI loudly, both in the playbook and in materialized projects. Every rule has one
owner. Materialized documents never point at playbook-only files. The skills work in Claude Code and
Codex, and they cover bootstrap and sync of a project. The playbook's own CI is green.

## Current state

- Playbook CI fails on `main`: the regex at `.github/workflows/ci.yml:39` rejects the bare `<FILL>` at
  `templates/agents/AGENTS.template.md:97-126` (runs 35060809720 and 35066477525).
- `templates/github/workflows/ci.template.yml` is not valid YAML. `run: echo "<FILL: ...>"` at
  `:54,57,60,63,93,96,100,151` is a plain scalar containing `: ` (`npx --yes --package yaml@2 -- yaml valid`
  fails at line 54). The setup steps at `:50,90,144` pass without configuring anything.
- `ci.yml:74-76` validates YAML only for `ci.yml` and `dependabot.yml`.
- Hygiene violations: three `SKILL.md` files lack a final newline; `docs/DESIGN-REFERENCES.md` has 16
  trailing-space hard breaks (e.g. `:42`); there are typographic quotes at `docs/DESIGN-STANDARD.md:799`,
  `docs/DESIGN-REFERENCES.md:918`, and `USAGE.md:288`.
- `local-docs/` is used by `plan-implementation`, `implement-task:146`, and `AGENTS.template.md:150`, but
  it is never defined. The repository has no `.gitignore`.
- The PR template drifts: `USAGE.md:182` lists five sections; the real `templates/github/PULL_REQUEST_TEMPLATE.md`
  and `git-delivery:156-158` have two.
- Decision templates point at playbook-only files: `PROJECT-DESIGN.template.md:8,17`, `UI-SPEC.template.md:9,19`,
  and `DEVELOPMENT-ROADMAP.template.md:16`.
- Skills live only in `.agents/skills/` (read by Codex). Claude Code reads only `.claude/skills/` and
  `~/.claude/skills/`.
- `main` has no Ruleset or branch protection, so a red CI does not block merges.

## Scope

- **In:** the file changes listed in Tasks 1-19.
- **Out:**
  - changing GitHub repository settings or Rulesets (a user decision; Task 5 only documents the
    requirement);
  - editing `docs/research/`;
  - creating "lite" template variants, template versioning, generator scripts, ADR folders, or one skill
    per document type;
  - packaging the playbook as a plugin.

## Decisions

- **Placeholder syntax:** `<FILL: instruction>` and `<OPTIONAL: condition>` only, owned by
  `README.md` § Fill the template.
- **Project placeholder guard:** a `Quality` step in `ci.template.yml` greps for `<(FILL|OPTIONAL)[:>]`
  and for `Remove this (header )?comment`, excluding `.agents/`, `.claude/`, and `*.template.*`. Every
  template header must keep a "Remove this comment" sentence so a forgotten header fails CI.
- **Unfilled CI steps** use `run: echo "::error::Unfilled CI placeholder" && exit 1  # <FILL: ...>`. YAML
  strips the comment, and the guard still sees it in the file.
- **Rule owners:**

  | Rule | Owner |
  | --- | --- |
  | Branch, commit, and PR format | `git-delivery` |
  | Planning-metadata ("phase") boundary | `AGENTS.template.md` |
  | Evidence/Decision contract | `USAGE.md` for chat consumers; `AGENTS.template.md` § Sources of truth for projects |
  | Design precedence and Layer 1 | `templates/design/README.md` |
  | WCAG baseline | `DESIGN-STANDARD.md` §10 for the playbook; `PROJECT-DESIGN` §7.5 for projects |
  | Plan structure and execution protocol | `.agents/skills/plan-implementation/PLAN.template.md` |

- **Decision mode:** decide choices, ask for missing facts, and treat a spec as approved only when the
  user accepts it.
- **Skills:** install at user scope (`~/.agents/skills` for Codex, `~/.claude/skills` for Claude Code).
  Copy them into a project only for collaborators or cloud agents. Refer to skills by name, not with
  `$name` or `/name`.
- **H7:** create one new skill, `apply-playbook` (bootstrap and sync/audit). Bug-fix discipline becomes
  a section of `implement-task`. No generic audit skill.
- **Roadmap:** a single "Current phase" line is the only status. Delete completed phases. Plans cite the
  roadmap; the roadmap never links to `local-docs/`.
- **Exemption:** `docs/research/` is closed and exempt from hygiene and heading checks.
- **Branching:** each delivery branches from `main` after the previous delivery merges.

## Open questions

- None

## Read first

1. `README.md` and `USAGE.md`. The playbook has no root `AGENTS.md`; these two govern it.
2. `local-docs/audit/playbook-audit.md`: read only the finding IDs the current task cites.
3. The files listed in the current task.

## Prerequisite (user)

Commit the working-tree change that adds `PLAN.template.md` and updates the `plan-implementation` and
`implement-task` skills, for example `feat: add implementation plan template for cross-agent handoff`.
Until then, preflight fails by design.

## Deliveries

| Delivery | Branch | PR title | Tasks |
| --- | --- | --- | --- |
| 1 | `ci/placeholder-guards` | `ci: fail loudly on unfilled template placeholders` | 1-3 |
| 2 | `feat/local-docs-boundary` | `feat: add local-docs boundary and gitignore template` | 4 |
| 3 | `docs/delivery-rule-owners` | `docs: consolidate delivery rules under git-delivery` | 5-6 |
| 4 | `docs/agent-safety-rules` | `docs: add verify, ask-first, and stop rules for agents` | 7-8 |
| 5 | `docs/roadmap-status` | `docs: simplify roadmap status tracking` | 9 |
| 6 | `feat/portable-skills` | `feat: make skills portable and add apply-playbook` | 10-12 |
| 7 | `docs/lean-design-specs` | `docs: make design specs self-contained and lean` | 13-15 |
| 8 | `docs/design-standards` | `docs: consolidate global design standards` | 16-17 |
| 9 | `docs/single-inventory` | `docs: unify inventory and enforce heading levels` | 18-19 |

## Progress

| Task | Effort | Status | Commit | Verification | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | mechanical | done | | passed | Progress row updated per execution protocol; commit not requested. |
| 2 | standard | done | `ci: fail loudly on unfilled CI template steps` | passed | Committed as `9aa7c29`; verification passed. |
| 3 | standard | blocked | `ci: validate templates, skills, and text hygiene` | local passed; remote pending | Local checks passed; GitHub CI verification requires a PR, and none is open. PR creation was not requested. |
| 4 | mechanical | todo | | | |
| 5 | standard | todo | | | |
| 6 | standard | todo | | | |
| 7 | mechanical | todo | | | |
| 8 | mechanical | todo | | | |
| 9 | standard | todo | | | |
| 10 | mechanical | todo | | | |
| 11 | judgment | todo | | | |
| 12 | mechanical | todo | | | |
| 13 | standard | todo | | | |
| 14 | judgment | todo | | | |
| 15 | judgment | todo | | | |
| 16 | standard | todo | | | |
| 17 | judgment | todo | | | |
| 18 | judgment | todo | | | |
| 19 | standard | todo | | | |

## Execution protocol

For each task, in order:

1. **Preflight.** Confirm you are on the task's delivery branch with no uncommitted changes outside
   `local-docs/`, that every predecessor row is `done`, and that the task's files and assumptions
   still match the repository.
2. **Implement** only the task's Changes. If a file outside its Files list must change, change it and
   say why in Notes.
3. **Verify** by running the task's Verification exactly as written.
4. **Commit** with the task's Commit subject when the user asked for commits. Adjust the subject only
   if the final diff differs.
5. **Record** the result in the task's Progress row.

Stop, mark the row `blocked`, explain in Notes, and report back when:

- an assumption, file, or acceptance criterion is wrong or ambiguous and fixing it needs a decision;
- the same verification fails after two fix attempts;
- the work would cross into Scope › Out or into a later task;
- two authoritative documents conflict.

Never weaken, skip, or delete a check to make it pass. Never mark a row `done` with failed verification.

Shared commands, used by several tasks (run from the repository root; on Windows use `python` instead
of `python3`):

```bash
# Run the playbook's CI validation script locally
awk '/python3 - <<.PY./{f=1;next} /^ *PY$/{f=0} f' .github/workflows/ci.yml | sed 's/^          //' | python3 -
# Validate one YAML file
npx --yes --package yaml@2 -- yaml valid < <file>
```

## Tasks

### Task 1 - Normalize placeholders to the canonical syntax

- **Depends on:** none
- **Effort:** mechanical
- **Files:** `templates/agents/AGENTS.template.md`, `templates/design/UI-SPEC.template.md`,
  `templates/design/PROJECT-DESIGN.template.md`, `templates/design/README.md`,
  `templates/github/SECURITY.md`, `templates/github/workflows/ci.template.yml`
- **Commit:** `docs: normalize template placeholders to canonical syntax`

#### Changes

- `AGENTS.template.md:97-126`:
  - each bare `<FILL>` becomes `<FILL: ...>` naming the value, e.g. `<FILL: language and runtime version>`,
    `<FILL: framework>`, `<FILL: package manager and build tool>`, `<FILL: source path>`,
    `<FILL: install command>`;
  - each `<FILL or delete>` becomes `<OPTIONAL: ...; delete the line if none>` (a row, for table cells).
- `UI-SPEC.template.md:246`: delete the `| **<OPTIONAL: Success / ...>** |` table row. Put this line
  directly above the table:
  `<!-- <OPTIONAL: add one row per situational state this view can enter: Success, Permission denied, Required action, Offline> -->`
- Remove the words "(if applicable)" from the headings at `UI-SPEC.template.md:192,206,218` and
  `PROJECT-DESIGN.template.md:206`. Put
  `<!-- <OPTIONAL: include only when the view has <forms / collections / dialogs / tables>> -->` on the
  line above each one (pick the matching noun).
- `templates/github/SECURITY.md:33`: replace `OPTIONAL — include the response timeline below only when`
  with `<OPTIONAL: include the response timeline below only when` and close the tag with `>` at the end of
  that sentence.
- `ci.template.yml:102`: replace the comment with
  `# <OPTIONAL: E2E gate - uncomment when the project has critical browser or full-system workflows>`.
- `templates/design/README.md:84`: use `<OPTIONAL: condition under which the section applies; delete it otherwise>`.

#### Acceptance criteria

- No non-canonical placeholder remains in any template file.
- No heading contains "(if applicable)".

#### Verification

```bash
git grep -nE '<(FILL|OPTIONAL)([^:]|:[^ ])' -- templates '*.template.*'  # expect: no output
git grep -nE '^#.*\(if applicable\)' -- templates                         # expect: no output
# run the CI validation script (shared commands)                          # expect: exit 0
```

### Task 2 - Make the CI template valid YAML and fail loudly when unfilled

- **Depends on:** Task 1
- **Effort:** standard
- **Files:** `templates/github/workflows/ci.template.yml`, `docs/CI-TESTING-STANDARD.md`
- **Commit:** `ci: fail loudly on unfilled CI template steps`

#### Changes

- Every `run: echo "<FILL: X>"`, including the lines inside the commented E2E job, becomes
  `run: echo "::error::Unfilled CI placeholder" && exit 1  # <FILL: X>`.
- The three `run: echo "Configured runtime environment"` steps (`:50,90,144`) become
  `run: echo "::error::Unfilled CI placeholder" && exit 1  # <FILL: replace this step with the project's setup action>`.
  Keep the existing Node.js and Python example comments on the first one.
- Add this step to the `quality` job right after "Check out repository":

  ```yaml
      - name: Check unfilled template placeholders
        run: |
          status=0
          git grep -nE '<(FILL|OPTIONAL)[:>]|Remove this (header )?comment' -- . ':!.agents/' ':!.claude/' ':!*.template.*' || status=$?
          if [ "$status" -ne 1 ]; then echo "::error::Unfilled template placeholders or template headers found"; exit 1; fi
  ```

- Replace the body of the `ci-gate` "Verify required upstream jobs" step with one line per job, in the
  form `test "${{ needs.<job>.result }}" = "success"` (quality, tests, production). Add
  `# test "${{ needs.e2e.result }}" = "success"  # uncomment with the E2E gate`, and add
  `timeout-minutes: 5` to the job.
- `docs/CI-TESTING-STANDARD.md` §3.1, typical responsibilities: add
  `- unfilled template placeholders or template headers;`.

#### Acceptance criteria

- The template is valid YAML.
- Every unfilled step exits 1.
- The guard pattern does not match its own line.

#### Verification

```bash
npx --yes --package yaml@2 -- yaml valid < templates/github/workflows/ci.template.yml  # expect: exit 0
grep -c 'echo "<FILL' templates/github/workflows/ci.template.yml                     # expect: 0
grep -c 'Configured runtime environment' templates/github/workflows/ci.template.yml  # expect: 0
grep -nE '<(FILL|OPTIONAL)[:>]|Remove this (header )?comment' templates/github/workflows/ci.template.yml | grep -c 'git grep'  # expect: 0
```

### Task 3 - Extend playbook CI checks and fix current violations

- **Depends on:** Task 2
- **Effort:** standard
- **Files:** `.github/workflows/ci.yml`, `.agents/skills/*/SKILL.md`, `docs/DESIGN-REFERENCES.md`,
  `docs/DESIGN-STANDARD.md`, `USAGE.md`
- **Commit:** `ci: validate templates, skills, and text hygiene`

#### Changes

- In the Python script in `ci.yml`, replace the placeholder loop with a check over every file under
  `templates/` and every `*.template.*` file outside `.git`. Each line must not match
  `<(?:FILL|OPTIONAL)(?!: )`; report `path:line`.
- Add a skill frontmatter check:
  - each `.agents/skills/*/SKILL.md` starts with `---`;
  - `name:` equals the directory name;
  - `description:` is non-empty.
- Add a hygiene check over `git ls-files -z`, skipping `docs/research/`. Each tracked file must have:
  - a final newline;
  - no CRLF (except `*.ps1`);
  - no line ending in spaces or tabs;
  - no U+201C, U+201D, U+2018, or U+2019.

  Report all problems, then exit 1 if any were found.
- Add `templates/github/workflows/ci.template.yml` to the Ruby YAML step.
- Fix the violations:
  - add a final newline to the three `SKILL.md` files;
  - replace each trailing double-space hard break in `DESIGN-REFERENCES.md` with a blank line;
  - use straight quotes at `DESIGN-STANDARD.md:799` and `DESIGN-REFERENCES.md:918`;
  - `USAGE.md:288`: describe the forbidden characters as "curly quotes (U+201C, U+201D)" instead of
    printing them, and append "Enforced by CI."

#### Acceptance criteria

- The script passes locally.
- A scratch edit adding a trailing space, a bare `<FILL>`, or a skill whose `name` does not match its
  directory makes it fail. Revert the scratch edit.

#### Verification

```bash
# run the CI validation script (shared commands)   # expect: exit 0
git push -u origin ci/placeholder-guards && gh run watch --exit-status   # expect: CI Gate success
```

### Task 4 - Define local-docs and ship a .gitignore template

- **Depends on:** Delivery 1 merged
- **Effort:** mechanical
- **Files:** `templates/github/.gitignore` (new), `.gitignore` (new),
  `templates/agents/AGENTS.template.md`, `.agents/skills/plan-implementation/SKILL.md`,
  `.agents/skills/implement-task/SKILL.md`, `README.md`
- **Commit:** `feat: add local-docs boundary and gitignore template`

#### Changes

- Create `templates/github/.gitignore` with exactly:

  ```gitignore
  # TEMPLATE - .gitignore
  # Place: /.gitignore
  # Rules:
  # - Keep these stack-agnostic entries; append the stack's entries from https://github.com/github/gitignore.
  # - Remove this header comment after adapting the file.

  # Local working space: plans, audits, review screenshots (never linked from tracked docs)
  local-docs/

  # Secrets and local environment
  .env
  .env.*
  !.env.example

  # Personal agent configuration
  CLAUDE.local.md
  .claude/settings.local.json

  # OS files
  .DS_Store
  Thumbs.db
  ```

- Create a root `.gitignore` with the same entries, without the header comment.
- `AGENTS.template.md:150`: replace the line with
  `- \`local-docs/\` is git-ignored working space for plans, audits, review screenshots, and scratch notes. Tracked documents never link to it.`
- `plan-implementation` § Write the plan: after the path block, add
  "`local-docs/` is the git-ignored working space defined in `AGENTS.md`."
- `implement-task:146` (Documentation sync): replace the line with
  "Keep temporary plans, review screenshots, audits, and scratch evidence in `local-docs/` (see `AGENTS.md`)."
- `README.md`:
  - add `cp templates/github/.gitignore my-project/.gitignore` to Quick start;
  - add `.gitignore` to the tree under `github/`, to "Always copy", and to the Destination map
    (`/.gitignore`, "Local working space, secrets, personal agent config").

#### Acceptance criteria

- `local-docs/` is ignored.
- `local-docs/` is defined exactly once.

#### Verification

```bash
git check-ignore local-docs/audit/playbook-audit.md          # expect: the path is printed
git grep -c 'is git-ignored working space' -- templates      # expect: templates/agents/AGENTS.template.md:1
# run the CI validation script                                # expect: exit 0
```

### Task 5 - Make git-delivery the single owner of branch, commit, and PR format

- **Depends on:** Delivery 2 merged
- **Effort:** standard
- **Files:** `USAGE.md`, `README.md`, `docs/GITHUB-RULESET-STANDARD.md`, `templates/github/CONTRIBUTING.md`
- **Commit:** `docs: make git-delivery the owner of delivery conventions`

#### Changes

- Replace `USAGE.md` § "Git workflow and delivery standard" (lines 169-205) with:

  ~~~markdown
  ## Git workflow

  `branch → verify → PR → CI Gate → squash merge → delete branch`

  Branch names, commit subjects, PR titles and bodies, and squash messages follow the `git-delivery` skill (`.agents/skills/git-delivery/SKILL.md`). Merge governance follows `docs/GITHUB-RULESET-STANDARD.md`.
  ~~~

- `README.md:53`: "PR template (Summary and Changes)". `README.md:110`: "Summary and Changes PR description".
- `GITHUB-RULESET-STANDARD.md` §7: replace the branch list block (`:182-190`) with
  "This applies to every short-lived branch named according to the `git-delivery` skill."
- `GITHUB-RULESET-STANDARD.md` §3: after the line "The Ruleset must be **Active**...", add:
  "Rulesets are enforced on private repositories only on GitHub plans that support them; on a plan
  without enforcement, the Ruleset is advisory and a failing `CI Gate` does not block merges. Check the
  plan before relying on this baseline."
- `CONTRIBUTING.md:37`: "**Write clear commit messages.** Use Conventional Commits with an imperative,
  lowercase summary (`feat: add export button`)."

#### Acceptance criteria

- No document other than git-delivery lists branch prefixes or PR sections.
- "Rebase and squash" is gone.

#### Verification

```bash
git grep -nE 'Risk or notes|pre-merge checklist|with checklist|Rebase and squash' -- . ':!local-docs'  # expect: no output
git grep -n 'refactor/' -- USAGE.md docs                                                               # expect: no output
# run the CI validation script                                                                         # expect: exit 0
```

### Task 6 - Make AGENTS.template the single owner of the planning-metadata rule

- **Depends on:** Task 5
- **Effort:** standard
- **Files:** `.agents/skills/git-delivery/SKILL.md`, `.agents/skills/plan-implementation/SKILL.md`,
  `.agents/skills/implement-task/SKILL.md`
- **Commit:** `docs: reference one owner for the planning-metadata rule`

#### Changes

- `git-delivery` § Core contract: replace the two bullets about planning metadata and the word `phase`
  (lines 14-16) with:
  "- Planning metadata (roadmap labels, phase, task, and milestone numbers) never appears in delivery
  text; see `AGENTS.md` › Planning and delivery boundary."
  Keep the "Derive the delivery outcome" section and the final-check bullet.
- `plan-implementation` § Core contract, last bullet: replace it with
  "- Planning labels stay out of filenames and delivery artifacts (see `AGENTS.md` › Planning and
  delivery boundary)."
- `implement-task`:
  - keep "Plan addressing" steps 1-3;
  - replace step 4 with "4. keep the coordinates out of repository-facing artifacts (see `AGENTS.md`
    › Planning and delivery boundary).";
  - delete the duplicate bullet at Implementation rules (line 109 at Base).

#### Acceptance criteria

- The full rule text exists only in `AGENTS.template.md`.
- Each skill still reads as a complete procedure on its own.

#### Verification

```bash
git grep -c 'never generate the word `phase`' -- templates .agents   # expect: templates/agents/AGENTS.template.md:1
# run the CI validation script                                        # expect: exit 0
```

### Task 7 - Add Verify, Ask before, and stop rules to AGENTS.template

- **Depends on:** Delivery 3 merged
- **Effort:** mechanical
- **Files:** `templates/agents/AGENTS.template.md`, `.agents/skills/implement-task/SKILL.md`
- **Commit:** `docs: add verify, ask-first, and stop rules to agent template`

#### Changes

- § Commands, insert this as the first table row:
  ``| Verify (mirrors CI Gate) | `<FILL: one command that runs every CI Gate check locally>` |``
- Insert after § Code rules:

  ~~~markdown
  ## Ask before

  Stop and ask the user before:

  - adding, removing, or upgrading a dependency;
  - changing a database schema, migration, or persisted data;
  - deleting files, data, or public API surface;
  - changing CI workflows, repository settings, or branch protection;
  - editing an approved decision document (`DEVELOPMENT-ROADMAP.md`, `PROJECT-DESIGN.md`, `UI-SPEC.md`);
  - creating branches, commits, pushes, or pull requests that were not requested.
  ~~~

- Delete "- Do not add dependencies without a real implementation need." from § Code rules (now covered
  by Ask before).
- Append to § Testing rules:

  ~~~markdown
  - Run the Verify command before reporting work as done.
  - If the same check still fails after two fix attempts, stop and report the command, the failure output, and your hypothesis. Never weaken, skip, or retry a check to make it pass.
  ~~~

- `implement-task` § Verification: append "Apply the repeated-failure rule in `AGENTS.md` › Testing rules."

#### Acceptance criteria

- The Verify row, § Ask before, and the two-attempt rule each appear exactly once.

#### Verification

```bash
grep -c 'Verify (mirrors CI Gate)' templates/agents/AGENTS.template.md   # expect: 1
grep -c '^## Ask before' templates/agents/AGENTS.template.md             # expect: 1
grep -c 'two fix attempts' templates/agents/AGENTS.template.md           # expect: 1
# run the CI validation script                                            # expect: exit 0
```

### Task 8 - Give Decision mode an ask path and remove the duplicate contract

- **Depends on:** Task 7
- **Effort:** mechanical
- **Files:** `USAGE.md`, `README.md`
- **Commit:** `docs: ask for missing facts in decision mode`

#### Changes

- `USAGE.md:71` (Decision Mode table row): delete the sentence `**Generation IS decision and approval.**`.
- `USAGE.md:85`: replace rule 1 with:

  ~~~markdown
  1. **Decide choices, ask for facts:** Make every design and planning choice (colors, typography, geometry, wireframes, states, phases) concrete and complete. When a required fact is missing (product scope, business rule, audience, data, legal constraint), ask the user before generating; never write `<TBD>`, pending statuses, or candidate lists into the document. A specification becomes approved when the user accepts it.
  ~~~

- `USAGE.md` § "AI agent operating modes and guardrails":
  - rename the section to `## Agent guardrails`;
  - delete the intro line and subsections "1. Evidence Mode" and "2. Decision Mode" (lines 237-249 at
    Base);
  - rename "### 3. Execution Scope and Design Precedence" to `### Design precedence` and
    "### 4. CI & Automated Testing Guardrails" to `### CI and testing`.
- `README.md:124`: replace the sentence starting "When filling templates, be decisive" with
  "Decide design and planning choices concretely; ask for missing facts instead of inventing them
  (see `USAGE.md`, Decision mode)."

#### Acceptance criteria

- "Generation IS" is gone.
- The ask rule appears once.

#### Verification

```bash
git grep -n 'Generation IS\|approved and authoritative upon creation' -- . ':!local-docs'  # expect: no output
grep -c 'ask the user before generating' USAGE.md                                          # expect: 1
# run the CI validation script                                                              # expect: exit 0
```

### Task 9 - Rewrite the roadmap template with a single status

- **Depends on:** Delivery 4 merged
- **Effort:** standard
- **Files:** `templates/project/DEVELOPMENT-ROADMAP.template.md`
- **Commit:** `docs: simplify roadmap status tracking`

#### Changes

Replace the whole file with:

~~~markdown
---
mode: decision
status: template
---

<!--
TEMPLATE — DEVELOPMENT-ROADMAP.md
Place: /docs/DEVELOPMENT-ROADMAP.md
When: the project needs phase sequencing, scope boundaries, and exit criteria.
Rules:
- Derive the number, names, and order of phases from the current and target state; never force a generic lifecycle.
- Give every phase observable deliverables and testable exit criteria.
- The Current phase line is the only phase status. Delete completed phases; Git history keeps them.
- Phase names and numbers are planning metadata (see AGENTS.md, Planning and delivery boundary).
- Plan a phase with the plan-implementation skill; the plan cites this roadmap, never the reverse.
- When materializing, set `status: active` and remove this comment.
-->

# <FILL: Project Name> — Development roadmap

> <FILL: one-line purpose of this roadmap>

## Objective

<FILL: 1-2 sentences: the goal, the problem it solves, and the nature of the initiative, e.g. greenfield build, redesign, refactor, hardening, migration>

**Current phase:** <FILL: phase name>

## Phases

| Phase | Outcome | Depends on |
| --- | --- | --- |
| <FILL: phase name> | <FILL: milestone outcome> | <FILL: none or phase name> |

## <FILL: Phase name>

### Objective

<FILL: capability or verified state that exists when this phase is done>

### In scope

- <FILL: concrete deliverable: code, module, migration, view, or behavior>

### Out of scope

- <FILL: work intentionally deferred to a later phase>

### Exit criteria

- [ ] <FILL: automated check that must pass>
- [ ] <FILL: observable runtime behavior>
- [ ] <FILL: documentation or configuration that reflects the new state>

<!-- Repeat the phase section for each row in the Phases table. -->

## Maintenance

When a phase completes, move **Current phase** to the next phase and delete the completed phase's section and table row.
~~~

#### Acceptance criteria

- The template has no Status column, no Priority, and only one H1.
- No `$skill` syntax remains.

#### Verification

```bash
grep -ciE 'priority|\| status' templates/project/DEVELOPMENT-ROADMAP.template.md   # expect: 0
grep -c '^# ' templates/project/DEVELOPMENT-ROADMAP.template.md                     # expect: 1
# run the CI validation script                                                       # expect: exit 0
```

### Task 10 - Use tool-neutral skill references and document skill installation

- **Depends on:** Delivery 5 merged
- **Effort:** mechanical
- **Files:** `templates/agents/AGENTS.template.md`, `templates/agents/CLAUDE.template.md`,
  `.agents/skills/*/SKILL.md`, `README.md`
- **Commit:** `docs: make skill references tool-neutral and document installation`

#### Changes

- Replace each `$git-delivery`, `$plan-implementation`, and `$implement-task` with "the `git-delivery`
  skill" (and likewise for the others), adjusting grammar.
- `AGENTS.template.md:8`: "Repeated task procedures belong in skills, not in AGENTS.md."
- `AGENTS.template.md:28`: "3. invoked skill;".
- `CLAUDE.template.md`, Claude Code-specific behavior: add
  "- Claude Code loads skills from `.claude/skills/` and `~/.claude/skills/`; it does not read `.agents/skills/`."
- `README.md`: add after Quick start:

  ~~~markdown
  ### Install the agent skills

  The workflow skills in `.agents/skills/` are generic. Install them once per machine so every project can use them:

  ```bash
  mkdir -p ~/.agents/skills ~/.claude/skills
  cp -R .agents/skills/. ~/.agents/skills/   # Codex
  cp -R .agents/skills/. ~/.claude/skills/   # Claude Code
  ```

  Re-run after pulling playbook updates. Copy them into a project's `.agents/skills/` and `.claude/skills/` only when collaborators or cloud agents need them inside the repository.
  ~~~

#### Acceptance criteria

- No `$skill` syntax remains.
- README documents both install paths.

#### Verification

```bash
git grep -nE '\$(git-delivery|plan-implementation|implement-task)' -- . ':!local-docs'  # expect: no output
grep -c '~/.claude/skills' README.md                                                     # expect: >= 1
# run the CI validation script                                                            # expect: exit 0
```

### Task 11 - Create the apply-playbook skill

- **Depends on:** Task 10
- **Effort:** judgment
- **Files:** `.agents/skills/apply-playbook/SKILL.md` (new), `USAGE.md`
- **Commit:** `feat: add apply-playbook skill for bootstrap and sync`

#### Changes

- Create `.agents/skills/apply-playbook/SKILL.md`, at most about 150 lines, matching the voice and
  structure of the existing skills. Frontmatter: `name: apply-playbook` and a description that triggers
  on "apply the playbook", "bootstrap docs", "sync with the playbook", or "audit playbook conformance".
- Required content:
  - **Locate the playbook:** use the path or URL the user gives; ask if neither is available. Never
    guess.
  - **Mode bootstrap** (new project): select documents with the playbook README table; materialize
    them; verify. Absorb the steps from `USAGE.md` § "Creating new docs".
  - **Mode sync/audit** (existing project), read-only:
    - inventory and classify the docs as RETAIN, UPDATE, MERGE, or REMOVE;
    - check the placeholder guard, that `ci.yml` exposes `CI Gate`, and the Ruleset
      (`gh api repos/{owner}/{repo}/rulesets`);
    - check that the installed skills match the playbook (`diff -r`);
    - check AGENTS.md against the template sections.

    Absorb `USAGE.md` § Apply checklist and § "Updating existing docs".
  - **Output:** a findings table (ID, file, evidence `path:line`, severity, action), plus a plan written
    from `../plan-implementation/PLAN.template.md` into `local-docs/execution/<slug>.md`. Do not edit
    until the user asks for `Implement Task N`.
- `USAGE.md`: delete § Apply checklist and § AI documentation workflow and put this in their place:
  "Applying the templates to a project, new or existing, is the `apply-playbook` skill's procedure."

#### Acceptance criteria

- The skill passes the frontmatter check.
- USAGE shrinks by at least 70 lines.
- The skill defines no new plan format.

#### Verification

```bash
# run the CI validation script                                   # expect: exit 0
git diff --stat main -- USAGE.md                                 # expect: >= 70 deletions
grep -c 'PLAN.template.md' .agents/skills/apply-playbook/SKILL.md # expect: >= 1
```

### Task 12 - Add reproduce-first bug fixing to implement-task

- **Depends on:** Task 11
- **Effort:** mechanical
- **Files:** `.agents/skills/implement-task/SKILL.md`
- **Commit:** `docs: require reproduce-first bug fixes`

#### Changes

Insert before § Verification:

~~~markdown
## Fixes

For a bug fix:

1. Reproduce the bug with a test at the lowest boundary that shows it, and confirm the test fails for the reported reason.
2. Fix the cause, not the symptom.
3. Confirm the test passes and keep it.

If the bug cannot be reproduced, stop and report what you tried instead of guessing a fix.
~~~

#### Acceptance criteria

- The section exists once.
- No `fix-bug` skill exists.

#### Verification

```bash
grep -c '^## Fixes' .agents/skills/implement-task/SKILL.md   # expect: 1
test ! -e .agents/skills/fix-bug && echo ok                  # expect: ok
```

### Task 13 - Make design template headers safe to materialize

- **Depends on:** Delivery 6 merged
- **Effort:** standard
- **Files:** `templates/design/PROJECT-DESIGN.template.md`, `templates/design/UI-SPEC.template.md`
- **Commit:** `docs: make design templates self-contained when materialized`

#### Changes

- Frontmatter: keep only `mode: decision` and `status: template`.
- Replace each `# AI READING CONTRACT` block (heading, Mode line, rules, and the `---` rule after it)
  with an HTML comment in the format of `DEVELOPMENT-ROADMAP.template.md` (Task 9):
  - `TEMPLATE — <NAME>.md`;
  - `Place: /design/<NAME>.md`;
  - the existing rules, condensed;
  - `When materializing, set status: approved and remove this comment.`
- Do not mention `USAGE.md` anywhere.
- `PROJECT-DESIGN` §4: reword `DESIGN-STANDARD.md` references as "the playbook's global design
  standard".
- `PROJECT-DESIGN` §5: replace the intro line with
  `<!-- Choose 2-4 references from the playbook's docs/DESIGN-REFERENCES.md or domain benchmarks. -->`.

#### Acceptance criteria

- No materializable text references `USAGE.md`, `inherits_from`, or an unqualified playbook-only filename.

#### Verification

```bash
grep -nE 'USAGE\.md|inherits_from|AI READING CONTRACT' templates/design/*.template.md   # expect: no output
grep -c 'Remove this comment\|remove this comment' templates/design/PROJECT-DESIGN.template.md templates/design/UI-SPEC.template.md  # expect: 1 each
# run the CI validation script                                                            # expect: exit 0
```

### Task 14 - Slim PROJECT-DESIGN

- **Depends on:** Task 13
- **Effort:** judgment
- **Files:** `templates/design/PROJECT-DESIGN.template.md`
- **Commit:** `docs: remove duplication from project design template`

#### Changes

- Delete §8.1 (it duplicates density from §2.2) and §10 (responsive behavior lives in UI-SPEC). Keep
  §8.2 as "Layout".
- Merge §2.4 (traits) into §3 (Must feel). Add `- **Signature move:** <FILL: the one distinctive
  composition, interaction, or finish detail>` to §2.1.
- Wrap §6, §9, §11, and §12 in `<!-- <OPTIONAL: ...> -->` markers.
- Make §7.5 the only WCAG statement; touch targets use "44-48 CSS px touch, 24 x 24 pointer minimum".
  Reduce §14 to items not already stated in §7.5.
- Breakpoint table (§13.2): drop the "Mobile/Tablet/Desktop Workspace" labels and describe each
  breakpoint by layout change only.
- Use sentence-case headings and a single H1.

#### Acceptance criteria

- Under 250 lines.
- Density is defined once.
- The touch-target value appears once.
- The audit checklist does not repeat §7.5.

#### Verification

```bash
wc -l < templates/design/PROJECT-DESIGN.template.md                         # expect: < 250
grep -c 'compact (data-heavy' templates/design/PROJECT-DESIGN.template.md   # expect: 0
grep -cE '44-48|44–48|44x44' templates/design/PROJECT-DESIGN.template.md   # expect: 1
grep -c '^# ' templates/design/PROJECT-DESIGN.template.md                   # expect: 1
# run the CI validation script                                               # expect: exit 0
```

### Task 15 - Slim UI-SPEC

- **Depends on:** Task 14
- **Effort:** judgment
- **Files:** `templates/design/UI-SPEC.template.md`
- **Commit:** `docs: remove duplication from UI specification template`

#### Changes

- Delete §5 (Global state matrix), §6 (Responsive matrix), and §7 (Accessibility checklist).
- Delete the Priority line from the per-view Overview block (the route inventory keeps it).
- Keep "System states" in §1 as the only state glossary. The per-view States table references it.
- Per-view Accessibility: replace the field list with one line, "Baseline: PROJECT-DESIGN §7.5", plus
  `<FILL: view-specific exceptions or additions only>`. Trim the per-view acceptance criteria to
  view-specific checks.
- Name the responsive tiers Wide/Medium/Compact and map each to a PROJECT-DESIGN breakpoint token.
- Add under the comment header: "On conflict, UI-SPEC wins over PROJECT-DESIGN for layout, states, and
  interactions."
- Demote every H1 except the title by one level.

#### Acceptance criteria

- Under 230 lines.
- One H1.
- WCAG numbers do not appear.

#### Verification

```bash
wc -l < templates/design/UI-SPEC.template.md            # expect: < 230
grep -c '^# ' templates/design/UI-SPEC.template.md      # expect: 1
grep -cE '4\.5:1|44x44|24x24' templates/design/UI-SPEC.template.md   # expect: 0
# run the CI validation script                           # expect: exit 0
```

### Task 16 - Remove maintenance templates and make the design README the precedence owner

- **Depends on:** Delivery 7 merged
- **Effort:** standard
- **Files:** `templates/design/maintenance/` (delete), `templates/design/README.md`, `USAGE.md`,
  `docs/DESIGN-STANDARD.md`, `README.md`
- **Commit:** `docs: make design README the single owner of precedence`

#### Changes

- `git rm -r templates/design/maintenance`.
- `templates/design/README.md`:
  - translate the layer diagram (`:10-20`) to English;
  - delete "Authority and precedence" lines 53-55 (the contract copy), keeping the precedence list;
  - delete "Recommended naming and distribution" lines 42-44 (maintenance) and § Quality checklist;
  - collapse § AI operating contract into one line pointing to `USAGE.md` and to the precedence above.
- `USAGE.md` § Design precedence (renamed in Task 8): replace the body with one line linking to
  `templates/design/README.md`.
- `DESIGN-STANDARD.md:21`: delete rule 3.
- `README.md`: remove the `maintenance/` rows.

#### Acceptance criteria

- The precedence list appears once.
- No Spanish remains outside `docs/research/`.
- No link is broken.

#### Verification

```bash
git grep -c 'Explicit current product requirements' -- . ':!local-docs'     # expect: one file, count 1
git grep -nE 'CAPA |destilado|Estándar Operativo' -- . ':!docs/research' ':!local-docs'  # expect: no output
# run the CI validation script                                                # expect: exit 0
```

### Task 17 - Merge rejected patterns and trim the global design standards

- **Depends on:** Task 16
- **Effort:** judgment
- **Files:** `docs/DESIGN-STANDARD.md`, `docs/DESIGN-REFERENCES.md`
- **Commit:** `docs: consolidate design anti-patterns and trim standards`

#### Changes

- Move `DESIGN-REFERENCES.md` §4 (Rejected patterns) into `DESIGN-STANDARD.md` §12 as one table:
  Anti-pattern | Why rejected | Allowed exceptions. Fold in the existing §12 bullets and remove
  duplicates.
- Move the brand roster from `DESIGN-STANDARD.md:32-36` into `DESIGN-REFERENCES.md`, as the intro of
  the priorities table.
- `DESIGN-STANDARD.md` §14: keep only items not already stated in §1 or §10. Replace
  `active:scale-[0.98]` with stack-neutral wording.
- `DESIGN-REFERENCES.md`:
  - move §5 (priorities) to the top as the index;
  - merge "Design lessons" with "Transferable principle" in each entry;
  - drop the lone "Screenshots / notes";
  - remove names in "Observed in" that have no entry (Good morning Sophie, Brydge, FitMe, MoonRow,
    Shoopers, NeuChart), or replace them with entries that exist.

#### Acceptance criteria

- The two files together are under 60 KB.
- Each rejected pattern appears in one file only.
- The Signature move remains defined in `DESIGN-STANDARD.md` §1.

#### Verification

```bash
cat docs/DESIGN-STANDARD.md docs/DESIGN-REFERENCES.md | wc -c   # expect: < 61440
grep -c 'Glassmorphism' docs/DESIGN-REFERENCES.md               # expect: 0
# run the CI validation script                                   # expect: exit 0
```

### Task 18 - Use one inventory table in README and slim USAGE

- **Depends on:** Delivery 8 merged
- **Effort:** judgment
- **Files:** `README.md`, `USAGE.md`, `templates/project/README.template.md`
- **Commit:** `docs: list each template once and slim the usage guide`

#### Changes

- `README.md`: replace the tree, "How to use", and the destination map with one table:
  Source | Destination | Create when. Include the skills row (`.agents/skills/*`, user scope) and the
  `.gitignore` row. Keep Quick start, Install the agent skills, Fill the template, and Philosophy.
- `USAGE.md`:
  - delete § When to create each document (moved into the README table);
  - move § README standard into the header comment of `templates/project/README.template.md`, keeping
    the 60-second rule, highlights, and screenshot standard as short rules;
  - move rule 5 (template naming) from Decision Mode Core Rules to `README.md` § Fill the template;
  - in § Text quality, allow the em dash in prose titles, keep ASCII for code and config, and document
    the `*.ps1` CRLF exception and the Spanish exception for `docs/research/`.
- Remove frontmatter fields other than `mode` and `status` from the four `docs/*.md` standards.

#### Acceptance criteria

- Each template appears in exactly one README table.
- USAGE is under 10 KB.
- No link is broken.

#### Verification

```bash
wc -c < USAGE.md                                                      # expect: < 10240
grep -c 'PROJECT-DESIGN.template.md' README.md                        # expect: 1
grep -nE '^(document|type|scope|authority):' docs/*.md                # expect: no output
# run the CI validation script                                         # expect: exit 0
```

### Task 19 - Enforce heading levels and fix the CI standard's modal verbs

- **Depends on:** Task 18
- **Effort:** standard
- **Files:** `docs/CI-TESTING-STANDARD.md`, `docs/GITHUB-RULESET-STANDARD.md`, `docs/DESIGN-STANDARD.md`,
  `docs/DESIGN-REFERENCES.md`, `.github/workflows/ci.yml`
- **Commit:** `docs: enforce one title heading per document`

#### Changes

- In the four `docs/*.md` standards, demote every heading after the title by one level (`#`→`##`,
  `##`→`###`, …) outside code fences. Use sentence case ("CI and testing standard", "Contrast and dual
  lighting").
- `CI-TESTING-STANDARD.md`:
  - §6 says "MUST expose";
  - add to §6.1: "Optional jobs are not listed in `needs`; every listed job is required.";
  - reduce §20 to one table (Project type | Recommended gates).
- `ci.yml`: add a check that every tracked `*.md` outside `docs/research/` and `local-docs/` has exactly
  one line starting with `# ` outside fenced code blocks.

#### Acceptance criteria

- The heading check passes.
- A scratch file with two H1 headings fails it; revert the scratch file.

#### Verification

```bash
# run the CI validation script                                   # expect: exit 0
grep -c 'SHOULD expose' docs/CI-TESTING-STANDARD.md              # expect: 0
git push -u origin docs/single-inventory && gh run watch --exit-status   # expect: CI Gate success
```

## Completion criteria

- Every Progress row is `done` with verification `passed`.
- CI Gate is green on `main` after Delivery 9 merges.
- `git grep -nE '<(FILL|OPTIONAL)([^:]|:[^ ])' -- templates '*.template.*'` prints nothing.
- The audit findings F01-F36 are resolved or explicitly superseded in Notes.
