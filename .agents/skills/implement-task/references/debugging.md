# Systematic Debugging Reference

Load this reference from `implement-task` when a bug is non-obvious, crosses multiple components, or resists a first fix attempt. Skip heavyweight steps for trivial, immediately localized defects; for flaky or timing-out tests, follow the `write-tests` flake protocol.

## 1. Gather evidence before proposing fixes

- Read full error messages, exit codes, and stack traces without skimming.
- Reproduce reliably at the smallest boundary; inspect recent diffs, dependency changes, configuration, and environment differences.
- When a check passes locally but fails in CI, triage it with the [CI failure triage reference](../../setup-ci/references/ci-triage.md) before changing code or re-running it.
- **Instrument multi-component boundaries:** when failures span layers or processes (for example CI -> build -> runtime, or API -> service -> database), inspect or log inputs, outputs, and configuration at each boundary once to identify *which* boundary fails before changing logic.
- **Trace bad values backward:** when an error surfaces deep in the call stack, trace invalid values or unexpected state up the call chain to their origin instead of patching only at the failure site.

## 2. Compare and test one hypothesis

- Compare the broken path against a working counterpart in the same repository and list concrete differences rather than assuming a small difference does not matter.
- State one specific hypothesis ("X causes Y because Z") and test the smallest single-variable change. Do not stack speculative edits or opportunistic refactors onto an unconfirmed hypothesis.

## 3. Fix once and guard proportionally

- Reproduce the defect with a failing test at the lowest reliable boundary (`write-tests`), confirm it fails for the reported reason, inspect affected callers, and fix the root cause once in shared code.
- Add secondary-layer (defense-in-depth) validation only where a real bypass risk exists (such as shared write paths, trust boundaries, or destructive operations); avoid duplicating trivial checks across layers without a concrete risk.
- Remove temporary diagnostic instrumentation before finalizing the change.

## 4. Escalate structural failures

- Honor the project's repeated-failure stop rule (stop after two failed fix attempts on the same check).
- When consecutive attempts expose new symptoms elsewhere or demand sprawling workarounds, treat the pattern as a potential architectural or coupling defect: stop, present the evidence and hypothesis, and align with the user before making structural changes.
