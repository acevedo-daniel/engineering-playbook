<!--
TEMPLATE — DEVELOPMENT.md
Place: /docs/DEVELOPMENT.md
When: local setup or developer workflow is too detailed for the README.
Rules:
- Write for contributors setting up the project for the first time.
- Use commands that match executable manifests or scripts in the repository.
- Make Setup, Run locally, and Verify self-contained. Keep AGENTS.md as the command reference for coding agents and keep shared commands identical.
- When AGENTS.md is absent, list every project command directly in Commands.
- Include only the tools and services the project uses, such as a web server, database, container runtime, or package manager.
- Document production configuration and release steps in docs/DEPLOYMENT.md.
- Delete optional content that does not apply and remove the markers from content you keep.
- Remove this comment before use.
-->

# <FILL: Project Name> — Development

> Local setup, environment, and developer workflow.

## Requirements

| Tool                 | Version         | Source                           |
| -------------------- | --------------- | -------------------------------- |
| <FILL: tool/runtime> | <FILL: version> | `<FILL: source file / manifest>` |

## Setup

```bash
<FILL: setup and dependency installation commands>
```

<!-- <OPTIONAL: include when a supported operating system needs different setup steps> -->
<FILL: OS-specific setup instructions>

### Verify setup

<FILL: how to confirm setup succeeded and what result to expect, such as a required tool printing its version>

<!-- <OPTIONAL: include when environment variables or local config files matter> -->
## Local environment

<!-- <OPTIONAL: include when local configuration files need setup> -->
<FILL: how to prepare local configuration files, using .env.example when present>

<!-- <OPTIONAL: include when contributors configure environment variables> -->
| Variable                | Required         | Default                       | Purpose                          |
| ----------------------- | :--------------: | ----------------------------- | -------------------------------- |
| `<FILL: VARIABLE_NAME>` | <FILL: Yes / No> | <FILL: default value or none> | <FILL: purpose and valid format> |

Never include real secrets.

## Run locally

```bash
<FILL: commands to start the app or service, run the CLI from source, or build and test the library locally>
```

<FILL: expected result, such as startup output, CLI output, or a passing library test>

<!-- <OPTIONAL: include when a networked service exposes a local URL or endpoint> -->
<FILL: local URLs or verification endpoints and what each serves>

## Commands

Run the project checks before opening a pull request.

```bash
<FILL: Verify command from the project's manifests or scripts>
```

<FILL: what Verify checks and how to recognize a successful run>

<!-- <OPTIONAL: include when AGENTS.md has a Commands section> -->
See the full command reference in [AGENTS.md › Commands](../AGENTS.md#commands).

<!-- <OPTIONAL: include when a command needs more than its name, such as arguments, side effects, or ordering> -->
| Command           | Notes                                  |
| ----------------- | -------------------------------------- |
| `<FILL: command>` | <FILL: what to know before running it> |

<!-- <OPTIONAL: include when local databases, containers, emulators, seeds, or code generation require workflow commands> -->
## Local services and state

```bash
<FILL: commands for the local services or generated state this project uses>
```

<FILL: prerequisites, execution order, and side effects such as resetting local data>

<!-- <OPTIONAL: include only for real setup or workflow failures observed in this project> -->
## Troubleshooting

| Symptom                  | Cause                   | Fix                         |
| ------------------------ | ----------------------- | --------------------------- |
| <FILL: observed failure> | <FILL: confirmed cause> | <FILL: steps to resolve it> |

<!-- <OPTIONAL: include when related documents exist; list only those> -->
## Related documentation

- [<FILL: Document Name>](<FILL: relative path>)
