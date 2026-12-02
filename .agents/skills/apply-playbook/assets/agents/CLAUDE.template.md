<!--
TEMPLATE — CLAUDE.md
Place: /CLAUDE.md (root)
When: the project uses Claude Code as a coding agent.
Purpose: load the canonical AGENTS.md in every Claude Code session.
Rules:
- Keep the literal `@AGENTS.md` import. Claude Code reads AGENTS.md on its own only while no CLAUDE.md or CLAUDE.local.md exists; the import keeps it loaded when someone adds CLAUDE.local.md and on runtimes without native AGENTS.md support.
- AGENTS.md is the canonical source of project knowledge; do not duplicate it here.
- Add a `## Claude Code-specific behavior` section only for instructions this project needs and other agents must not follow.
- Remove this comment before use.
-->

@AGENTS.md
