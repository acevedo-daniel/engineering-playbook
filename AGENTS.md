# Engineering Playbook rules

This repository owns reusable agent skills in `.agents/skills/`, and their sync scripts and repository checks in `scripts/`.

## Vocabulary

Vocabulary, used everywhere: **skill** = how a kind of work is done; **asset** = a template a skill fills for one project; **check** = automation that rejects a violation; **rule** = an always-on line in `AGENTS.md`. A new lesson goes to a check if it can be mechanical, else to its owning skill, else (only if it applies to every task) to an `AGENTS.md` rule. Standalone standard documents are not allowed.

## Skill authoring

- Keep each `SKILL.md` at most 220 lines; write its description for discovery only (when to use it and trigger phrases) without summarizing its internal workflow, so agents read the full skill.
- Match rule form to the failure mode: use an ordered positive contract for output shapes, imperative rules with explicit counters for discipline slips, and required template fields for omissions; express real exceptions as observable conditions rather than vague nuance clauses.
- Invoke bundled scripts through their interpreter (`python`, `bash`, `node`), never by bare executable path, so skills stay portable across packagers and operating systems.
- Put output templates in the owning skill's `assets/` and on-demand detail in `references/`.
- Keep reusable procedures and guidance inside skills; do not add standalone documents outside them.
- Every new rule names its owning skill. Route recurring lessons through `record-lesson`.
- Evaluate, adopt, update, or retire practices from external repositories, catalogs, or tools through `record-lesson` and its external-source policy. Record provenance and attribution in [SOURCES.md](SOURCES.md).
- When creating or updating a skill, follow the `skill-creator` skill if your agent provides one, and preserve the authorized scope.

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

Before delivering a change, run the checks that `CI Gate` aggregates, from the repository root. They are independent and can run at the same time:

```bash
python3 scripts/validate_playbook.py
python3 -m unittest discover -s scripts/tests
python3 scripts/evaluate_skills.py --self-test
bash scripts/tests/test_local_docs_cli.sh
bash scripts/tests/test_sync_skills.sh
```

On Windows, use the installed `python` command if `python3` is unavailable, and run the Bash tests from Git Bash. The Bash tests call `python`, and the sync test also needs `pwsh`. When a change touches the build-ui review scripts or their smoke test, also run `python3 scripts/tests/test_ui_review.py --browser-smoke` with Playwright's Chromium installed. Validate YAML using the paths and command in `.github/workflows/ci.yml`. Install any validation tooling under `local-docs/tmp/`.
