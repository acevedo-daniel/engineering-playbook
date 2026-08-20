<!--
TEMPLATE CONTRACT
Target: /SECURITY.md or /docs/SECURITY.md
Activation: create only when a real vulnerability disclosure/support policy or project-specific security procedure exists.
Mode: create-or-update
Responsibility: how vulnerabilities/security issues should be reported and handled, plus only the security procedures maintainers/users must know.
Sources: verified contact channels, maintained versions, implemented procedures.
Rules:
- Do not invent email addresses, bug bounties, compliance, supported versions, encryption, HSTS, CSP, password hashing, rate limiting, or any other control.
- Architecture-level security decisions generally belong in ARCHITECTURE.md.
- Remove this comment before materializing.
-->

# {{PROJECT_NAME}} — Security

> {{ONE_LINE_SECURITY_POLICY_PURPOSE}}

<!-- OPTIONAL: Include only when the project has an explicit supported-version policy. -->
## Supported versions

| Version | Supported |
| --- | :---: |
| {{VERSION}} | {{YES_NO}} |

## Reporting a vulnerability

Do not disclose security vulnerabilities in public issues or discussions.

Use this verified private channel:

{{VERIFIED_PRIVATE_REPORTING_CHANNEL}}

Please include enough information to reproduce and assess the issue:

- affected component/version;
- impact;
- reproduction steps or minimal proof of concept;
- known mitigations, if any.

<!-- OPTIONAL: Include only procedures/controls that are both verified and useful for maintainers/reporters. -->
## Project-specific security notes

- **{{VERIFIED_SECURITY_BEHAVIOR}}:** {{DESCRIPTION}}

## Related documentation

<!-- List only documents that actually exist. -->
- [{{DOC_NAME}}]({{RELATIVE_PATH}})
