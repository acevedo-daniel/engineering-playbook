<!--
TEMPLATE — GEMINI.md
Place: /GEMINI.md (root)
When: the project uses Gemini CLI or Google Antigravity as a coding agent.
Purpose: load the canonical AGENTS.md in every Gemini session.
Rules:
- Keep the literal `@AGENTS.md` import. Gemini CLI reads GEMINI.md by default; the import brings in AGENTS.md without changing each user's `context.fileName` setting.
- AGENTS.md is the canonical source of project knowledge; do not duplicate it here.
- Add a `## Gemini-specific behavior` section only for instructions this project needs and other agents must not follow.
- Remove this comment before use.
-->

@AGENTS.md
