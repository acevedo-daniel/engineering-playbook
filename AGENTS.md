# Engineering Playbook rules

This repository owns reusable agent skills in `.agents/skills/` and their machine/project sync scripts in `scripts/`.

## Vocabulary

Vocabulary, used everywhere: **skill** = how a kind of work is done; **asset** = a template a skill fills for one project; **check** = automation that rejects a violation; **rule** = an always-on line in `AGENTS.md`. A new lesson goes to a check if it can be mechanical, else to its owning skill, else (only if it applies to every task) to an `AGENTS.md` rule. Standalone standard documents are not allowed.

## Skill authoring

- Keep each `SKILL.md` under 220 lines; its description says when to use it and includes trigger phrases.
- Put output templates in the owning skill's `assets/` and on-demand detail in `references/`.
- Keep reusable procedures and guidance inside skills; do not add standalone documents outside them.
- Every new rule names its owning skill. Route recurring lessons through `record-lesson`.
- Follow `skill-creator` when creating or updating a skill, and preserve the authorized scope.

## Planning and delivery boundary

Use `implement-task` for implementation and `git-delivery` for requested Git artifacts. Keep planning coordinates in execution plans; delivery artifacts describe the durable outcome.

Keep working files in git-ignored `local-docs/`: active plans in `execution/`, issue drafts in `issues/`, human-kept material in `keep/`, and every other agent-written file (scripts, PR text, screenshots, build output) in `tmp/`. Never link `local-docs/` from tracked files. Deleting `tmp/` contents, plans whose PRs merged, and posted issue drafts needs no confirmation; never delete `keep/`.

## Testing rules

Use `write-tests` for test authoring and repair. Run the task's verification; after the same check fails following two fix attempts, stop and report the failure without weakening the check.

## Text hygiene

- Write UTF-8 without BOM, with LF line endings; `*.ps1` may use CRLF as configured in `.gitattributes`.
- Strip trailing whitespace and end each text file with a single newline; use blank lines or `<br>` for Markdown breaks.
- Give tracked Markdown at most one H1 outside code fences (import-only files such as `CLAUDE.md` have none) and nest headings without skipping levels; `local-docs/` is exempt.
- Specify a language on every code fence. Keep code and configuration ASCII.
- Avoid curly quotation marks; em dashes are allowed in prose titles.
- Keep Markdown table pipes aligned and readable.

## Verify

Run the playbook CI structure, links, skill metadata, placeholder, and text hygiene validator from the repository root:

```bash
mkdir -p local-docs/tmp
sed -n '/python3 - <<.PY./,/^          PY$/p' .github/workflows/ci.yml | sed '1d;$d' | sed 's/^          //' > local-docs/tmp/validate.py && python3 local-docs/tmp/validate.py && echo ok
```

On Windows, use the installed `python` command if `python3` is unavailable. Validate YAML using the paths and command in `.github/workflows/ci.yml`. Install any validation tooling under `local-docs/tmp/`.
