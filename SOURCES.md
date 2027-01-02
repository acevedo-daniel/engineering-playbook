# Sources and attribution

| Source                                                                      | Upstream license                     | Adoption mode                                      | Upstream revision                                     |
| --------------------------------------------------------------------------- | ------------------------------------ | -------------------------------------------------- | ----------------------------------------------------- |
| [Context7](#context7)                                                       | MIT                                  | External tool integration + Conceptual inspiration | Unrecorded at initial integration                     |
| [Ponytail](#ponytail)                                                       | MIT                                  | Conceptual inspiration                             | Unrecorded at initial integration                     |
| [Superpowers](#superpowers)                                                 | MIT                                  | Conceptual inspiration + Adaptation                | `v7.1.0` / `522986dabe61efd8bee711a6ffe30df679cf6195` |
| [GitHub Awesome Copilot](#github-awesome-copilot)                           | MIT                                  | Conceptual inspiration + Optional references       | `main@09282f29d6d8c7d54a4b503fb9aa02b606f49cf4`       |
| [Contributor Covenant 3.0](#contributor-covenant-30)                        | CC BY-SA 4.0                         | Adaptation                                         | `3.0`                                                 |
| [Keep a Changelog](#keep-a-changelog)                                       | MIT                                  | Conceptual inspiration + Adaptation                | `v1.1.0`                                              |
| [Diataxis](#diataxis)                                                       | CC BY-SA 4.0                         | Conceptual inspiration                             | Unrecorded                                            |
| [Google Technical Writing](#google-technical-writing)                       | CC BY 4.0                            | Conceptual inspiration                             | Unrecorded                                            |
| [C4 Model](#c4-model)                                                       | CC BY 4.0                            | Conceptual inspiration                             | Unrecorded                                            |
| [Architecture Decision Records (MADR)](#architecture-decision-records-madr) | MIT OR CC0-1.0                       | Conceptual inspiration                             | `4.0.0`                                               |
| [GitHub Docs](#github-docs)                                                 | CC BY 4.0 / MIT                      | Conceptual inspiration                             | Unrecorded                                            |
| [awesome-readme](#awesome-readme)                                           | CC0-1.0                              | Conceptual inspiration                             | `e7c642ba46cbce49f8fe40a508b2da25082bd9f0`            |
| [Google Stitch](#google-stitch)                                             | Hosted service / Apache-2.0 (format) | External tool integration                          | Unrecorded (service) / `0.5.0` (format)               |
| [W3C Design Tokens Community Group](#w3c-design-tokens-community-group)     | W3C Software and Document License    | Conceptual inspiration                             | `2025.10` (Format report)                             |
| [Vercel frontend and React guidance](#vercel-frontend-and-react-guidance)   | MIT (declared)                       | Conceptual inspiration                             | `18e8440f8e9eebe072fe1617bf19af957e942a97`            |
| [axe-core and @axe-core/playwright](#axe-core-and-axe-coreplaywright)       | MPL-2.0                              | External tool integration                          | `v4.14.1` (both)                                      |
| [Playwright](#playwright)                                                   | Apache-2.0                           | External tool integration                          | `v1.66.0`                                             |
| [Chrome DevTools MCP](#chrome-devtools-mcp)                                 | Apache-2.0                           | External tool integration                          | `chrome-devtools-mcp-v1.16.0`                         |
| [Storybook @storybook/addon-mcp](#storybook-storybookaddon-mcp)             | MIT                                  | External tool integration                          | `v11.0.7`                                             |
| [Lighthouse CI](#lighthouse-ci)                                             | Apache-2.0                           | External tool integration                          | `v0.17.0`                                             |
| [Figma MCP](#figma-mcp)                                                     | Figma Developer Terms                | External tool integration                          | Unrecorded (server)                                   |
| [nattergabriel/unslop](#nattergabrielunslop)                                | MIT                                  | Conceptual inspiration                             | `d3af98136e7d48dbaf0e14b69bd966f06c8f07c1`            |
| [heydamir/unslop](#heydamirunslop)                                          | CC BY 4.0                            | Conceptual inspiration + Optional references       | `896748a3220f50b16070b065941d9abba9e9b4f3`            |
| [GitLab migration guidance](#gitlab-migration-guidance)                     | CC BY-SA 4.0 (documentation)         | Conceptual inspiration                             | `v18.0.0`                                             |
| [Google AIP-180](#google-aip-180)                                           | CC BY 4.0 (prose)                    | Conceptual inspiration                             | `b78e92a9bfdaa03013e32325ba84068ebc570cd8`            |
| [NIST SP 800-218](#nist-sp-800-218)                                         | Not subject to copyright in the U.S. | Conceptual inspiration                             | SSDF Version 1.1 (February 2022)                      |
| [uv and uv_build](#uv-and-uv_build)                                         | Apache-2.0 OR MIT                    | External tool integration                          | `0.12.5` (uv) / `0.14.0` (uv_build)                   |
| [pytest](#pytest)                                                           | MIT                                  | External tool integration                          | `9.2.0`                                               |
| [pytest-xdist](#pytest-xdist)                                               | MIT                                  | External tool integration                          | `v3.9.0`                                              |
| [PyYAML](#pyyaml)                                                           | MIT                                  | External tool integration                          | `6.0.5`                                               |
| [Ruff](#ruff)                                                               | MIT                                  | External tool integration                          | `0.17.8`                                              |
| [astral-sh/setup-uv](#astral-shsetup-uv)                                    | MIT                                  | External tool integration                          | `v10.4.2`                                             |
| [prek](#prek)                                                               | MIT                                  | External tool integration                          | `v0.6.2`                                              |
| [ty](#ty)                                                                   | MIT                                  | External tool integration                          | `1.5.0`                                               |

## Context7

Context7 is an optional source of version-specific documentation. It informed the playbook's guidance for verifying external APIs during planning and implementation. [Upstream repository](https://github.com/upstash/context7) [MIT license](https://github.com/upstash/context7/blob/master/LICENSE)

- [External documentation protocol](.agents/skills/implement-task/references/external-docs.md)
- [Implementation skill](.agents/skills/implement-task/SKILL.md)
- [Planning skill](.agents/skills/plan-implementation/SKILL.md)
- [Project agent instructions template](.agents/skills/apply-playbook/assets/agents/AGENTS.template.md)

## Ponytail

Ponytail inspired the guidance on reusing existing behavior and choosing the simplest implementation that meets the requirements. [Upstream repository](https://github.com/DietrichGebert/ponytail) [MIT license](https://github.com/DietrichGebert/ponytail/blob/main/LICENSE)

- [Planning skill](.agents/skills/plan-implementation/SKILL.md)
- [Implementation skill](.agents/skills/implement-task/SKILL.md)

## Superpowers

Superpowers informed read-only review, evidence-based handling of review feedback, systematic debugging, and verification before claiming completion. It also informed how the playbook records lessons and writes testable instructions. [Upstream repository](https://github.com/obra/superpowers) [MIT license at the recorded revision](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE)

- [Code review skill](.agents/skills/code-review/SKILL.md) and [reviewer prompt](.agents/skills/code-review/references/subagent-reviewer.md)
- [Debugging reference](.agents/skills/implement-task/references/debugging.md)
- [Lesson recording skill](.agents/skills/record-lesson/SKILL.md) and [repository rules](AGENTS.md)
- [Test writing skill](.agents/skills/write-tests/SKILL.md) and [execution plan template](.agents/skills/plan-implementation/assets/PLAN.template.md)
- [Read-only review scenario](scripts/evals/review-readonly.json) and [review feedback verification scenario](scripts/evals/review-feedback-verify.json)

## GitHub Awesome Copilot

The catalog inspired the playbook's GitHub Actions hardening review, CI failure triage, evidence-based CI efficiency guidance, mechanical skill risk checks, on-demand security review, untrusted-text boundary for reviews and audits, risk-proportional mistake-proofing, code-to-docs drift audits, per-hunk scope checks, behavior-based test-gap audits, safe refactor sequencing, and time-boxed spikes, rewritten in the playbook's own words and grounded in GitHub's documentation. It also serves as an optional reference for threat modeling, incident review, and documentation modernization. [Upstream repository](https://github.com/github/awesome-copilot) [MIT license at the recorded revision](https://github.com/github/awesome-copilot/blob/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/LICENSE)

- [`github-actions-hardening`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/github-actions-hardening): [hardening reference](.agents/skills/setup-ci/references/hardening.md), [setup-ci skill](.agents/skills/setup-ci/SKILL.md), and [code review skill](.agents/skills/code-review/SKILL.md)
- [`diagnose-ci-gate`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/diagnose-ci-gate): [CI failure triage reference](.agents/skills/setup-ci/references/ci-triage.md) and [debugging reference](.agents/skills/implement-task/references/debugging.md)
- [`github-actions-efficiency`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/github-actions-efficiency): [setup-ci skill](.agents/skills/setup-ci/SKILL.md#efficiency)
- [`pr-risk-scan.mjs`](https://github.com/github/awesome-copilot/blob/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/.github/scripts/review/pr-risk-scan.mjs) and [`trojan-skill-hunter`](https://github.com/github/awesome-copilot/blob/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/agents/trojan-skill-hunter.agent.md): [playbook validator](scripts/validate_playbook.py) and [skill risk check tests](scripts/tests/test_skill_risk_checks.py)
- [`security-review`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/security-review) and [`security-and-owasp`](https://github.com/github/awesome-copilot/blob/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/instructions/security-and-owasp.instructions.md): [security review checklist](.agents/skills/code-review/references/security-checklist.md) and [code review skill](.agents/skills/code-review/SKILL.md)
- Untrusted-text rule from [`docs-sync-audit`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/docs-sync-audit) and [`test-gap-audit`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/test-gap-audit): [code review skill](.agents/skills/code-review/SKILL.md), [reviewer prompt](.agents/skills/code-review/references/subagent-reviewer.md), and [apply-playbook skill](.agents/skills/apply-playbook/SKILL.md)
- [`poka-yoke`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/poka-yoke): [lesson recording skill](.agents/skills/record-lesson/SKILL.md), [planning skill](.agents/skills/plan-implementation/SKILL.md), and [code review skill](.agents/skills/code-review/SKILL.md)
- Code-to-docs drift procedure from [`docs-sync-audit`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/docs-sync-audit): [apply-playbook skill](.agents/skills/apply-playbook/SKILL.md#code-to-docs-drift)
- [`intent-drift`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/intent-drift): [implementation skill](.agents/skills/implement-task/SKILL.md#diff-review)
- Coverage criteria from [`test-gap-audit`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/test-gap-audit): [test writing skill](.agents/skills/write-tests/SKILL.md#coverage-audit)
- [`refactor-plan`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/refactor-plan), [`create-technical-spike`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/create-technical-spike), and [`research-technical-spike`](https://github.com/github/awesome-copilot/blob/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/agents/research-technical-spike.agent.md): [planning skill](.agents/skills/plan-implementation/SKILL.md)

Optional external references:

- [`threat-model-analyst`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/threat-model-analyst)
- [`incident-postmortem`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/incident-postmortem)
- [`doc-and-modernize`](https://github.com/github/awesome-copilot/tree/09282f29d6d8c7d54a4b503fb9aa02b606f49cf4/skills/doc-and-modernize)

## Contributor Covenant 3.0

The Code of Conduct template adapts Contributor Covenant 3.0 under CC BY-SA 4.0. [Upstream text](https://www.contributor-covenant.org/version/3/0/code_of_conduct/) [Template attribution](.agents/skills/apply-playbook/assets/github/CODE_OF_CONDUCT.md#attribution)

## Keep a Changelog

Olivier Lacan's guide informed the version ordering and change categories. The playbook adapts the example format with project-specific release labels and optional categories. [Upstream guide](https://keepachangelog.com/en/1.1.0/) [MIT license at v1.1.0](https://github.com/olivierlacan/keep-a-changelog/blob/v1.1.0/LICENSE)

- [Changelog template](.agents/skills/apply-playbook/assets/github/CHANGELOG.md)

## Diataxis

Daniele Procida's framework inspired the guidance on choosing content and structure based on what the reader needs to do. The playbook expresses these ideas entirely in its own words. [Upstream guide](https://diataxis.fr/) [CC BY-SA 4.0 license](https://github.com/evildmp/diataxis-documentation-framework/blob/main/LICENSE.rst)

- [Documentation standards](.agents/skills/apply-playbook/references/doc-standards.md)
- [Apply Playbook skill](.agents/skills/apply-playbook/SKILL.md)

## Google Technical Writing

Google's courses inspired the guidance on stating the audience and prerequisites, putting the working path first, and organizing instructions around the reader's goal. [Upstream courses](https://developers.google.com/tech-writing) [CC BY 4.0 notice](https://developers.google.com/tech-writing/one)

- [Documentation standards](.agents/skills/apply-playbook/references/doc-standards.md)
- [Development guide template](.agents/skills/apply-playbook/assets/docs/DEVELOPMENT.template.md)
- [Project documentation template](.agents/skills/apply-playbook/assets/docs/PROJECT.template.md)

## C4 Model

Simon Brown's model inspired the context, container, and component views. The playbook selects the views that help readers understand the system and uses diagrams where they clarify relationships. [Upstream model and CC BY 4.0 notice](https://c4model.com/)

- [Architecture template](.agents/skills/apply-playbook/assets/docs/ARCHITECTURE.template.md)
- [Documentation standards](.agents/skills/apply-playbook/references/doc-standards.md)

## Architecture Decision Records (MADR)

Markdown Architectural Decision Records inspired the template's treatment of context, alternatives, rationale, and consequences. [Upstream template at 4.0.0](https://github.com/adr/madr/blob/4.0.0/template/adr-template.md) [MIT or CC0-1.0 license at 4.0.0](https://github.com/adr/madr/blob/4.0.0/LICENSE)

- [ADR template](.agents/skills/apply-playbook/assets/docs/ADR.template.md)
- [Architecture template](.agents/skills/apply-playbook/assets/docs/ARCHITECTURE.template.md)

## GitHub Docs

GitHub's guidance informed README discoverability, architecture content that renders on GitHub, and the placement and use of community files and issue forms. The upstream documentation uses CC BY 4.0 and the code uses MIT. [Upstream documentation](https://docs.github.com/) [Upstream licenses](https://github.com/github/docs/blob/main/LICENSE)

- [README template](.agents/skills/apply-playbook/assets/docs/README.template.md)
- [Architecture template](.agents/skills/apply-playbook/assets/docs/ARCHITECTURE.template.md)
- [GitHub community and issue templates](.agents/skills/apply-playbook/assets/github/)

## awesome-readme

Matias Singers's collection inspired the guidance on clear project introductions, visual examples, and short paths to installation and usage. [Upstream collection at the recorded revision](https://github.com/matiassingers/awesome-readme/blob/e7c642ba46cbce49f8fe40a508b2da25082bd9f0/readme.md) [CC0-1.0 notice](https://github.com/matiassingers/awesome-readme/blob/e7c642ba46cbce49f8fe40a508b2da25082bd9f0/readme.md#license)

- [README template](.agents/skills/apply-playbook/assets/docs/README.template.md)
- [Documentation standards](.agents/skills/apply-playbook/references/doc-standards.md)

## Google Stitch

External tool integration for exploring visual direction. The user runs Stitch with a playbook prompt and supplies the export. Stitch is a hosted service with an unrecorded product revision. The open `DESIGN.md` format is Apache-2.0 at `0.5.0` (`326ec860e51fce0241ce4d750df0fe880a374759`). [Stitch](https://stitch.google.com/) [Format at 0.5.0](https://github.com/google-labs-code/design.md/tree/0.5.0)

- [Design direction and Stitch imports](.agents/skills/define-design/SKILL.md#direction)
- [Stitch prompt template](.agents/skills/define-design/assets/STITCH-PROMPT.template.md)
- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)

## W3C Design Tokens Community Group

Conceptual inspiration for sharing tokens across platforms or repositories. The Format module of the `2025.10` Final Community Group Report uses the W3C Software and Document License. The verified source revision is `882ebd6716abef9a46d8ef5fb12e82009d6cee2e`. [Format report](https://www.designtokens.org/TR/2025.10/format/) [License at the recorded revision](https://github.com/design-tokens/community-group/blob/882ebd6716abef9a46d8ef5fb12e82009d6cee2e/LICENSE.md)

- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)
- [UI token adapter guidance](.agents/skills/build-ui/SKILL.md#adapter-ports)
- [Design template](.agents/skills/define-design/assets/DESIGN.template.md)

## Vercel frontend and React guidance

Conceptual inspiration for component composition, server and bundle boundaries, avoiding data-fetching waterfalls, and web interface ergonomics. Vercel Agent Skills declares MIT at `18e8440f8e9eebe072fe1617bf19af957e942a97`. [React best practices](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices) [Composition patterns](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/composition-patterns) [Web design guidelines](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines)

The web design guidelines skill bundles Web Interface Guidelines at `434b7f91364665f2f733b310ec54809bf8f37937`. The guidelines repository declares MIT. [Web Interface Guidelines at the recorded revision](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/command.md) [MIT license](https://github.com/vercel-labs/web-interface-guidelines/blob/434b7f91364665f2f733b310ec54809bf8f37937/LICENSE)

- [Frontend architecture guidance](.agents/skills/build-ui/references/architecture.md)
- [UI patterns](.agents/skills/build-ui/references/patterns.md)
- [Web and CSS stack reference](.agents/skills/build-ui/references/stacks/web-css.md)
- [React, Tailwind, and shadcn/ui stack reference](.agents/skills/build-ui/references/stacks/react-tailwind-shadcn.md)

## axe-core and @axe-core/playwright

External tool integration for accessibility scans through the capture helper's `runA11y` hook. Both packages use MPL-2.0. The verified `v4.14.1` revisions are `c3f48c6357ceafa6677492091adbf89a72cad527` for `axe-core` and `722c21c130c574ad0aa52b27dc8eef12f03c89cd` for `@axe-core/playwright`. [axe-core at the recorded revision](https://github.com/dequelabs/axe-core/tree/c3f48c6357ceafa6677492091adbf89a72cad527) [Playwright adapter at the recorded revision](https://github.com/dequelabs/axe-core-npm/tree/722c21c130c574ad0aa52b27dc8eef12f03c89cd/packages/playwright)

- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)
- [UI review evidence contract](.agents/skills/build-ui/references/review.md#automated-evidence)
- [UI review capture helper](.agents/skills/build-ui/scripts/capture_ui_review.mjs)
- [UI review checker](.agents/skills/build-ui/scripts/check_ui_review.py)

## Playwright

External tool integration for browser testing, UI review captures, and the playbook's browser smoke check. The verified release is `v1.66.0` (`3c14ce782706e0a5c474a7034e5eafbd4fe0b7a4`) under Apache-2.0. [Playwright at v1.66.0](https://github.com/microsoft/playwright/tree/v1.66.0)

- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)
- [Playwright test guidance](.agents/skills/write-tests/references/playwright.md)
- [UI build verification guidance](.agents/skills/build-ui/SKILL.md#verify)
- [UI review evidence contract](.agents/skills/build-ui/references/review.md#automated-evidence)
- [UI review capture helper](.agents/skills/build-ui/scripts/capture_ui_review.mjs)
- [UI review evidence and smoke tests](scripts/tests/test_ui_review.py)
- [Browser smoke CI workflow](.github/workflows/ci.yml)

## Chrome DevTools MCP

External tool integration for inspecting the running app when Chrome DevTools MCP is available in the session. The verified release `chrome-devtools-mcp-v1.16.0` (`8c6159ed34145b0010343e89996c508dbfbdabec`) uses Apache-2.0. [Chrome DevTools MCP at the recorded revision](https://github.com/ChromeDevTools/chrome-devtools-mcp/tree/8c6159ed34145b0010343e89996c508dbfbdabec)

- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)
- [UI build adapter guidance](.agents/skills/build-ui/SKILL.md#adapter-ports)

## Storybook @storybook/addon-mcp

External tool integration for documenting and inspecting UI components in isolation. The verified release `v11.0.7` (`d8b372ae20f34043f4aebb174244af3333f38243`) uses MIT. [Storybook MCP add-on at v11.0.7](https://github.com/storybookjs/storybook/tree/v11.0.7/code/addons/mcp)

- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)
- [UI build adapter guidance](.agents/skills/build-ui/SKILL.md#adapter-ports)

## Lighthouse CI

External tool integration for public routes with SEO or Core Web Vitals requirements. The verified release `v0.17.0` (`13c132defd4109f1c226154b94467f9fb0db6eca`) uses Apache-2.0. [Lighthouse CI at v0.17.0](https://github.com/GoogleChrome/lighthouse-ci/tree/v0.17.0)

- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)
- [UI build adapter guidance](.agents/skills/build-ui/SKILL.md#adapter-ports)

## Figma MCP

External tool integration for reading user-provided Figma designs when the session provides the server. The hosted server revision is unrecorded. The proprietary service is governed by Figma's Developer Terms effective 2026-05-05. The guide was verified at `e148867014aba9505c83f8f44c6567a729f77ef6`. [Figma Developer Terms](https://www.figma.com/legal/developer-terms/) [Guide at the recorded revision](https://github.com/figma/mcp-server-guide/tree/e148867014aba9505c83f8f44c6567a729f77ef6)

- [Frontend adapter triggers](.agents/skills/define-design/references/adapters.md)
- [UI build adapter guidance](.agents/skills/build-ui/SKILL.md#adapter-ports)

## nattergabriel/unslop

Gabriel Natter's anti-slop skill informed the playbook's guidance on durable comments, not adding redundant internal guards while preserving trust-boundary checks, naming quality criteria, avoiding unrequested root session summaries, spec-derived test expectations, canonical single-definition documentation, current-state prose, behavior-beyond-signature reference docs, sourced stats and plans, objective UI microcopy, and overlays that escape clipping ancestors, rewritten in the playbook's own words. [Upstream repository](https://github.com/nattergabriel/unslop) [MIT license at the recorded revision](https://github.com/nattergabriel/unslop/blob/d3af98136e7d48dbaf0e14b69bd966f06c8f07c1/LICENSE)

- [Implementation skill](.agents/skills/implement-task/SKILL.md#implementation-rules), [diff review](.agents/skills/implement-task/SKILL.md#diff-review), and [documentation sync](.agents/skills/implement-task/SKILL.md#documentation-sync)
- [Test writing skill](.agents/skills/write-tests/SKILL.md#core-contract)
- [Documentation standards](.agents/skills/apply-playbook/references/doc-standards.md#5-writing-quality)
- [UI copy defaults](.agents/skills/build-ui/references/craft.md#ui-copy) and [Web and CSS stack reference](.agents/skills/build-ui/references/stacks/web-css.md#mappings)

## heydamir/unslop

Damir Sokolovsky's (`@heydamir`) UI unslop skill informed the playbook's guidance on proportional polish restraint, objective UI copy defaults, nested-radius and small-text tracking defaults, decorative looping-motion and hover-scale restraint, chart and KPI hierarchy defaults, additional generic-output tells, and the specificity review test, rewritten entirely in the playbook's own words without copying upstream text, images, or scripts. It also serves as an optional external reference for RTL and CJK interface typography and layout. [Upstream repository](https://github.com/heydamir/unslop) [CC BY 4.0 license at the recorded revision](https://github.com/heydamir/unslop/blob/896748a3220f50b16070b065941d9abba9e9b4f3/LICENSE)

- [UI build skill](.agents/skills/build-ui/SKILL.md#core-contract)
- UI craft defaults: [typography](.agents/skills/build-ui/references/craft.md#typography), [geometry and depth](.agents/skills/build-ui/references/craft.md#geometry-and-depth), [motion](.agents/skills/build-ui/references/craft.md#motion), [UI copy](.agents/skills/build-ui/references/craft.md#ui-copy), and [generic-output tells](.agents/skills/build-ui/references/craft.md#generic-output-tells)
- [UI patterns](.agents/skills/build-ui/references/patterns.md#eight-point-chart-test)
- [UI visual review](.agents/skills/build-ui/references/review.md#review-tests)

Optional external references:

- [`rtl.md`](https://github.com/heydamir/unslop/blob/896748a3220f50b16070b065941d9abba9e9b4f3/skills/unslop/references/rtl.md) (Arabic, Persian, Urdu, and Hebrew UI rules)
- [`cjk.md`](https://github.com/heydamir/unslop/blob/896748a3220f50b16070b065941d9abba9e9b4f3/skills/unslop/references/cjk.md) (Korean, Japanese, and Chinese UI rules)

## GitLab migration guidance

GitLab's guidance on avoiding downtime informed the staged removal of old schema paths while application versions coexist, rewritten in the playbook's own words. The recorded release `v18.0.0` is commit `c481e1bd1b8aefcdc640be356befd5d40f1ca348`. [Migration guidance at v18.0.0](https://github.com/gitlabhq/gitlabhq/blob/v18.0.0/doc/development/database/avoiding_downtime_in_migrations.md) [Documentation license, CC BY-SA 4.0](https://github.com/gitlabhq/gitlabhq/blob/v18.0.0/LICENSE)

- [Planning skill](.agents/skills/plan-implementation/SKILL.md#task-sizing)

## Google AIP-180

Google's API improvement proposal on backwards compatibility informed the guidance on protecting existing API consumers, including behavior that a schema does not express, rewritten in the playbook's own words. [AIP-180 at the recorded revision](https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/aip/general/0180.md) [CC BY 4.0 license for prose at the recorded revision](https://github.com/aip-dev/google.aip.dev/blob/b78e92a9bfdaa03013e32325ba84068ebc570cd8/LICENSE.md)

- [CI setup skill](.agents/skills/setup-ci/SKILL.md#steps)
- [Test writing skill](.agents/skills/write-tests/SKILL.md#core-contract)

## NIST SP 800-218

Task PW.4.4 of NIST's Secure Software Development Framework informed the guidance on automated detection of known vulnerabilities in software components, rewritten in the playbook's own words. [SP 800-218, SSDF Version 1.1, PW.4.4](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=22) [U.S. copyright notice](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf#page=3)

- [CI setup skill](.agents/skills/setup-ci/SKILL.md#steps)
- [Security review checklist](.agents/skills/code-review/references/security-checklist.md#a03-software-supply-chain-failures)

## uv and uv_build

External tool integration for Python packaging, locked development environments, and clone-free CLI execution. Both are dual-licensed under Apache-2.0 OR MIT. The verified releases are `0.12.5` (`210d1f6785e95a8c8c0d53e284408c9be1134700`) for `uv` and `0.14.0` (`5fa93ac02c84eea0a6dd6eb672562b94d79a75a6`) for `uv_build`. [uv at 0.12.5](https://github.com/astral-sh/uv/tree/0.12.5) [uv_build at 0.14.0](https://github.com/astral-sh/uv/tree/0.14.0)

- [Package configuration](pyproject.toml)

## pytest

External tool integration for running the repository's Python test suite. The verified release is `9.2.0` (`ae1d0ff57b8bd4252da9ade7353523ac0ac73281`) under MIT. [pytest at 9.2.0](https://github.com/pytest-dev/pytest/tree/9.2.0)

- [Package configuration](pyproject.toml)

## pytest-xdist

External tool integration for parallel pytest execution. The verified release is `v3.9.0` (`eae98fc024afc71960898c68f69fd5f39d6662e1`) under MIT. [pytest-xdist at v3.9.0](https://github.com/pytest-dev/pytest-xdist/tree/v3.9.0)

- [Package configuration](pyproject.toml)

## PyYAML

External tool integration for YAML syntax and frontmatter parsing in repository validation. The verified release is `6.0.5` (`49e3d3a50246d84656b8670c10a5256119be9de8`) under MIT. [PyYAML at 6.0.5](https://github.com/yaml/pyyaml/tree/6.0.5)

- [Package configuration](pyproject.toml)

## Ruff

External tool integration for linting and formatting Python code in `src/` and `tests/`. The verified release is `0.17.8` (`9c57bfb5156c57d704518ceee4fbbc39545a5ace`) under MIT. [Ruff at 0.17.8](https://github.com/astral-sh/ruff/tree/0.17.8)

- [Package configuration](pyproject.toml)

## astral-sh/setup-uv

External tool integration for installing a pinned `uv` binary in GitHub Actions workflows. The verified release is `v10.4.2` (`36300bab3f61b84e19f32b6bd26b7897f3c7e951`) under MIT. [setup-uv at v10.4.2](https://github.com/astral-sh/setup-uv/tree/v10.4.2)

- [CI workflow](.github/workflows/ci.yml)

## prek

External tool integration for optional, read-only local Git hooks configured in `pyproject.toml`. The verified release is `v0.6.2` (`8b60ba11d50f6c73a33886d70a78876893a6b925`) under MIT. [prek at v0.6.2](https://github.com/j178/prek/tree/v0.6.2)

- [Package configuration](pyproject.toml)

## ty

External tool integration for static type checking `src/` in CI and optional local pre-push hooks. The verified release is `1.5.0` (`0942e1bcb2317ba81e6d109671fc8c5b3927ecea`) under MIT. [ty at 1.5.0](https://github.com/astral-sh/ty/tree/1.5.0)

- [Package configuration](pyproject.toml)
- [CI workflow](.github/workflows/ci.yml)

## Third-party notices

The playbook evaluates license obligations for the material actually reused. When it copies or substantially adapts third-party text, templates, or code, it preserves the upstream copyright and license notices.
