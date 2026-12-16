# Sources and attribution

| Source                                               | Upstream license | Adoption mode                                      | Upstream revision                                     |
| ---------------------------------------------------- | ---------------- | -------------------------------------------------- | ----------------------------------------------------- |
| [Context7](#context7)                                | MIT              | External tool integration + Conceptual inspiration | Unrecorded at initial integration                     |
| [Ponytail](#ponytail)                                | MIT              | Conceptual inspiration                             | Unrecorded at initial integration                     |
| [Superpowers](#superpowers)                          | MIT              | Conceptual inspiration + Adaptation                | `v7.1.0` / `522986dabe61efd8bee711a6ffe30df679cf6195` |
| [GitHub Awesome Copilot](#github-awesome-copilot)    | MIT              | Conceptual inspiration + Optional references       | `main@09282f29d6d8c7d54a4b503fb9aa02b606f49cf4`       |
| [Contributor Covenant 3.0](#contributor-covenant-30) | CC BY-SA 4.0     | Adaptation                                         | `3.0`                                                 |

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

## Third-party notices

The playbook evaluates license obligations for the material actually reused. When it copies or substantially adapts third-party text, templates, or code, it preserves the upstream copyright and license notices.
