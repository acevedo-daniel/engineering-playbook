<!--
TEMPLATE — GEMINI.md
Place: /GEMINI.md (root)
When: the project uses Gemini or Google Antigravity as a coding agent.
Purpose: Gemini-specific instructions pointing to canonical AGENTS.md.
Rules:
- AGENTS.md is the canonical source of truth for context, architecture, commands, and conventions.
- Only include behaviors strictly unique to Gemini / Antigravity in this file.
- Remove this comment before use.
-->

# Gemini / Antigravity Instructions

> **First step:** Read `AGENTS.md` for project overview, architecture, commands, conventions, testing, and operating rules. `AGENTS.md` is the canonical source of truth.

## Gemini-specific guidelines

- **Session start:** Read `AGENTS.md` at the beginning of each session to load project context, conventions, and verify active commands.
- **Context efficiency:** Keep responses concise and focused on execution. Use tools to verify code facts rather than guessing.
- **Operating modes:** Adhere strictly to the Evidence Mode vs Decision Mode rules defined in `AGENTS.md` (and canonical `USAGE.md`).
- **Customizations:** Respect workspace-level `.agents/` rules, skills, and MCP configurations if present.
