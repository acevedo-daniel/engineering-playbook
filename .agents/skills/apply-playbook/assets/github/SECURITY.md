<!--
TEMPLATE — SECURITY.md
Place: /SECURITY.md or /.github/SECURITY.md
When: the project needs a vulnerability disclosure policy and has a verified private reporting channel.
Rules:
- Before committing SECURITY.md, verify that at least one active private reporting channel remains. Keep the GitHub Private Vulnerability Reporting link only when that feature is confirmed enabled for the repository. Otherwise a maintained private email or security contact channel is required. If neither is available, do not materialize SECURITY.md.
- Do not invent email addresses, bug bounties, or compliance claims.
- Remove optional channels that do not apply and delete all template markers before use.
- Remove this comment before use.
-->

# Security Policy

## Reporting a vulnerability

**Do not** open a public issue for security vulnerabilities.

Use one of the private reporting channels below.

<!-- <OPTIONAL: keep only when GitHub Private Vulnerability Reporting is confirmed enabled on the repository> -->
- **GitHub:** [Report via GitHub Private Vulnerability Reporting](https://github.com/<FILL: owner>/<FILL: repo>/security/advisories/new)
<!-- <OPTIONAL: keep when a maintained security contact email or private channel exists; required if GitHub PVR is not enabled> -->
- **Private contact:** <FILL: maintained security email address or private reporting link>

### What to include

- Affected component and version
- Impact assessment
- Steps to reproduce or minimal proof of concept
- Known mitigations, if any

## Response expectations

Reports are reviewed on a best-effort basis.

<!-- <OPTIONAL: include only when maintainers can reliably commit to these targets> -->
### Response timeline

| Step               | Target                                    |
| ------------------ | ----------------------------------------- |
| Acknowledgment     | <FILL: e.g. 48 hours>                     |
| Initial assessment | <FILL: e.g. 5 business days>              |
| Fix or mitigation  | Best effort, communicated in the advisory |

## Supported versions

<FILL: "Only the latest version on main is supported." for continuously deployed projects, or a Version and Status table for released versions>

## Scope

This policy covers the source code in this repository. Third-party dependencies should be reported to their respective maintainers.

## Recognition

Contributors who responsibly disclose valid vulnerabilities may be acknowledged in the release notes unless they prefer to remain anonymous.
