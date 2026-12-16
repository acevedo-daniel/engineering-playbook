# External documentation verification

Use this protocol only when work depends on version-sensitive or fast-moving third-party libraries, frameworks, or tooling APIs.

## When to skip

Do not query external documentation for stable standard-library syntax, pure internal domain logic, trivial edits, or patterns already verified in the repository.

## Verification order

1. **Identify the installed version** from lockfiles first, then manifests and runtime/CI configuration. For authorized upgrades or new dependencies, verify against the target version and its breaking changes.
2. **Check local sources first:** inspect existing repository usage and locally installed type definitions, docstrings, or package docs (exact patch version, offline, no data leaves the machine).
3. **Use Context7 when available:** if the active agent session already exposes Context7 (through MCP tools or the `ctx7` CLI), resolve the library for the installed version and query only the specific API or behavior needed. Do not install Context7, add it as a project dependency, or invoke it if unavailable or offline.
4. **Fall back to official documentation:** consult primary vendor docs, official release notes, or specifications matching that version rather than generic or outdated summaries.
5. **Handle unavailable docs explicitly:** if offline, rate-limited, or dealing with a private or unindexed package, verify against local types and tests and state any unverified assumption instead of guessing.

## Privacy and boundaries

- Include only the library name, version, and generic technical concept in external queries.
- Never send proprietary code, internal schemas, routes, domains, stack traces with local paths or tokens, secrets, or personal data.
- Keep Context7 configuration and any API keys in user-level agent settings or environment variables, never in tracked project files.
