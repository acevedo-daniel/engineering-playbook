# External source policy

Load this reference from `record-lesson` when evaluating, adopting, updating, or retiring a practice from an external repository, skill catalog, prompt collection, or tool. The playbook distills what it adopts into its own primitives; it does not mirror external collections.

## 1. Evaluate

Read the upstream material at a fixed revision, then give a one-line verdict for each criterion:

1. **Differential value and frequency:** it closes a gap the playbook's users actually hit, often enough to pay for its lines. Restating what current models already do by default is not value.
2. **Primitive fit:** it can become a check, else a line or reference in an existing owning skill, else (only when it applies to every task) an `AGENTS.md` rule, in that order of preference.
3. **Cross-agent portability:** it works for Codex, Claude Code, Copilot, and Antigravity without agent-specific formats, hooks, tool names, or install paths.
4. **Security, trust, provenance, and license:** the maintainer and revision are identifiable, the content is inspectable, nothing fetches or executes remote code at use time, and the license is compatible with redistribution under the playbook's MIT license.
5. **Maintenance cost:** the lines, dependencies, and upstream churn it adds stay proportional to its value.
6. **Verifiability:** a check, an evaluation scenario in `scripts/evals/`, or an observable agent behavior can show the benefit.

## 2. Decide the disposition

| Disposition           | Use when                                                                                               | Result                                                                           |
| --------------------- | ------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------- |
| Native integration    | It passes the criteria and an existing check, skill, or reference owns the responsibility.             | Distill it into that owner; never vendor the upstream file wholesale.            |
| Optional external use | It is valuable for occasional, ad-hoc work but too narrow, heavy, or agent-specific to carry natively. | Mention it as optional; never require, install, or vendor it.                    |
| Deferred              | It may help, but no concrete need has appeared yet.                                                    | Change nothing; revisit only when that need appears.                             |
| Discarded             | It is redundant, agent-locked, costly to maintain, unverifiable, or unsafe.                            | Change nothing; record the reason in the pull request or plan that evaluated it. |

## 3. Choose the adoption mode and license handling

| Mode                      | What is taken                                                              | License handling                                                                        |
| ------------------------- | -------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Conceptual inspiration    | An idea or technique, rewritten in the playbook's own words and structure. | Credit the source; ideas alone carry no copyright notice obligation.                    |
| Adaptation                | Upstream text or templates, restructured or substantially adapted.         | Preserve the upstream copyright and license notice as its license requires.             |
| Direct reuse              | Upstream text, templates, or code copied as is or nearly so.               | Preserve the notice and keep the material under its license terms.                      |
| External tool integration | An optional tool that agents use when it is already available.             | Detect and use it only when present; never make it a mandatory dependency or vendor it. |

- Evaluate license obligations case by case against the material actually reused, after reading the upstream license at the revision used. Do not write blanket legal statements.
- When copied or substantially adapted material ships inside `.agents/skills/`, keep its copyright and license notice next to it and update the installer's notices so every synced copy carries it.
- When the license is missing, unclear, or incompatible, stop before copying anything; at most take the idea as conceptual inspiration.
- Record provenance in the pull request that adopts the material: upstream URL, license, revision (an exact commit SHA or tag when known; say the revision is unrecorded rather than guessing one), adoption mode, and affected playbook files.

## 4. Update and retire

- Re-evaluate only on a real trigger: a concrete need, an upstream security fix or breaking API change, or maintenance that already touches the adopted guidance. Keep no periodic schedule or review dates; Git owns the revision history.
- When updating, re-read the upstream at the new revision, recheck its license, and update the recorded revision.
- Retire or prune adopted guidance when a model's default behavior, a mechanical check, or another skill line supersedes it, or when an optional tool becomes unsafe or unmaintained. Delete it rather than archiving it, and drop its attribution once no adopted material remains.
- Never create a new skill for an external source unless no existing skill owns the responsibility; then propose the new skill or owner as `record-lesson` step 3 requires.
