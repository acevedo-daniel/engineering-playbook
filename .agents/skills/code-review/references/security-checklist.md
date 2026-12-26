# Security review checklist

Load this reference in Review mode only when the diff touches one of these: authentication or authorization, external input (HTTP, CLI, files, messages, webhooks), payments or money, persistence or queries, cryptography or secrets, subprocesses or shells, file paths, dependencies or lockfiles, workflow files, or critical business state transitions. It condenses the [OWASP Top 10:2025](https://top10.owasp.org/2025/) into stack-agnostic checks; re-check that page when a category here looks outdated.

## Trace sources to sinks

Pattern matching finds candidates; tracing proves findings.

1. **List the sources the diff adds or changes:** request parameters, headers, cookies, bodies, uploaded files, CLI arguments, environment, queue messages, webhook payloads, third-party API responses, and data read back from storage that a user originally wrote.
2. **Follow each source across files to its sinks:** query builders, shell or process execution, HTML or template rendering, filesystem paths, outbound URLs (SSRF), deserializers, redirects, response headers, and log lines.
3. **Find the control on that path:** validation, parameterization, encoding, allow-listing, or an authorization check. A control in a different branch, a caller that may be skipped, or a client-side check does not count.
4. **Verify before reporting.** Read the framework's default behavior (auto-escaping, parameterized ORM calls, CSRF middleware) and confirm that no upstream control already neutralizes the input. Drop the candidate when a control already blocks the input. Otherwise, report the concrete path from source to sink, with `path:line` at both ends.

## High-signal checks

### A01 Broken Access Control

- Every read and write boundary checks authentication and resource ownership on the server, not only in the UI or route guard.
- An identifier taken from the request (path, query, body) is never used to load another tenant's or user's record without an ownership check (IDOR).
- Request bodies bind to an explicit field allow-list; users cannot set roles, owners, prices, or status flags through mass assignment.
- Role or permission changes cannot be performed by the role they grant.

### A02 Security Misconfiguration and A04 Cryptographic Failures

- No credentials, tokens, or private keys in source, fixtures, examples, or committed configuration.
- Secrets, tokens, and full request bodies stay out of logs, error messages, and client responses.
- Defaults are safe: debug modes off, CORS limited to known origins (never a wildcard with credentials), security headers kept, sample admin accounts absent.
- Passwords use a slow, salted password hash; tokens, session IDs, and reset codes come from a cryptographically secure random generator; encryption uses vetted library primitives, not custom schemes.

### A03 Software Supply Chain Failures

- New dependencies are needed, maintained, and pinned through the lockfile; lockfile changes match manifest changes. Check applicable advisories for added or changed resolved versions, including transitive dependencies. Cite the package, version and advisory for confirmed matches. Report unavailable evidence under Cannot verify from diff / Not checked.
- Install-time lifecycle scripts from new or changed packages are expected.
- Workflow changes follow [GitHub Actions hardening](../../setup-ci/references/hardening.md): third-party actions locked by lockfile or full commit SHA, least-privileged triggers and tokens.

### A05 Injection

- Queries use parameters or the ORM's safe builders; no string concatenation of input into SQL, NoSQL filters, LDAP, or XPath.
- Processes run with argument arrays and no shell; input never reaches a shell string.
- Rendered output is context-encoded; raw HTML insertion of input is justified and sanitized.
- File paths built from input are normalized and confined to an allowed base directory (path traversal).
- Input never reaches template source, response headers, or log lines without encoding (template, header, and log injection).

### A06 Insecure Design

- Trust boundaries are explicit: the server re-validates everything the client, another service, or an earlier workflow step claims.
- Multi-step flows (checkout, signup, password reset, approval) enforce their order and state-transition invariants on the server; a step cannot be skipped, replayed, or reordered.
- Sensitive operations (login, reset, payment, invitation, export) have abuse controls: rate limits, quotas, or lockouts proportional to risk.
- Business-logic abuse cases are handled: negative or overflowing quantities, double spending, race-driven duplicate redemption, and idempotency on retried money or state changes.

### A07 Authentication Failures and A08 Software or Data Integrity Failures

- Sessions rotate on login and privilege change, expire, and are invalidated on logout and password change.
- Secret and signature comparisons use constant-time functions where the platform provides them.
- State that crosses a trust boundary (tokens, cookies, signed URLs, webhook payloads) is signed and verified before use; algorithm choices are not taken from the input.
- Untrusted data is never deserialized into executable or polymorphic types.

### A09 Security Logging and Alerting Failures and A10 Mishandling of Exceptional Conditions

- Error handlers fail closed: an exception in an auth, permission, or validation path denies access instead of continuing.
- `catch` blocks do not swallow authorization or validation failures or turn them into success.
- Responses never expose stack traces, internal paths, queries, or personal data; logs record security events without secrets or personal data.
- Partial failures in multi-step writes roll back or leave a recoverable, consistent state.

## Severity and reporting

Map each verified finding to the `code-review` report groups:

- **Blocking (Must fix):** a traced, exploitable path, such as missing authorization on a data boundary, injection reaching a sink, a leaked secret, fail-open error handling, or a bypassable state transition on money or permissions.
- **Important (Should fix):** a real weakness without a confirmed exploit path, such as missing abuse limits, weak randomness for a low-value token, an unpinned new dependency, or sensitive data in logs.
- Omit theoretical issues the code already prevents, and list unconfirmed paths under **Cannot verify from diff / Not checked**.

Review mode stays read-only: describe the simplest sound fix in each finding and never apply patches during the review.
