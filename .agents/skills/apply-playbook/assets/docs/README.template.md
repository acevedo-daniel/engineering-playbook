<!--
TEMPLATE — README.md
Place: /README.md
When: always — every project needs an entry point.

README rules:
- Write for the repository's real reader: a web or portfolio app, backend API or service, library or SDK, CLI or tool, or knowledge repository. Keep the sections that fit its purpose and delete the rest.
- In the upper half, answer what it is, who it serves, what it can do, where to see or get it, and what merits engineering review (60-second rule).
- Support claims with verified evidence, not adjectives. Do not invent badges, URLs, screenshots, features, metrics, or commands.
- Show at most 3–4 factual badges backed by real configuration (CI, published version, license); never a badge wall.
- Libraries, SDKs, CLIs, tools, and self-hosted packages lead with Installation (or Quick start) and a minimal runnable Usage example with its expected output. Applications lead with the live link and screenshots.
- Every documented command must exist in the project's manifests or scripts.
- Keep Architecture and Local development short; link to docs/ARCHITECTURE.md or docs/DEVELOPMENT.md when they exist instead of repeating them.
- Do not add a manual table of contents or a decorative HTML banner; GitHub renders an outline from the headings.

Portfolio and showcase rules (apply when the README presents a product interface or engineering work for review):
- Choose 3–5 verified engineering decisions for Engineering highlights; each names the trade-off evaluated and does not repeat docs/ARCHITECTURE.md.
- Use 1440 × 900 desktop screenshots at 100% zoom without browser chrome, coherent demo data, and no secrets.
- When design/UI-SPEC.md exists, its README screenshot column decides which views, states, and layout modes appear here. Regenerate them with the Screenshots command in AGENTS.md; never capture them by hand.
- Keep 2–4 WebP screenshots under docs/screenshots/ with descriptive filenames and alt text that states what each image proves.
- When the product supports light and dark schemes, show the default scheme; add the other with a <picture> element only when it changes the product's impression.

Delete optional sections that do not apply and the <OPTIONAL: ...> marker of every section you keep. Remove this comment before use.
-->

# <FILL: Project Name>

<!-- <OPTIONAL: include only badges backed by real configuration, at most 3-4; delete the lines that do not apply> -->
[![CI](<FILL: CI badge image URL>)](<FILL: CI workflow URL>)
[![<FILL: registry name, e.g. npm or PyPI>](<FILL: published version badge image URL>)](<FILL: package registry URL>)
[![License](<FILL: license badge image URL>)](LICENSE)

> <FILL: concise one-line project description>

<FILL: 1-2 sentence overview of who it serves and the outcome it delivers>

<!-- <OPTIONAL: include only when a verified live app, API, demo, or hosted documentation exists> -->
**[<FILL: Action label, e.g. Open Live Application or Read the API Reference>](<FILL: verified URL>)**

<!-- <OPTIONAL: include when visual proof materially demonstrates the interface or CLI output> -->
## Screenshots

### <FILL: Primary view or workflow name>

| <FILL: Left screen caption>                                                                    | <FILL: Right screen caption>                                                                   |
| ---------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| ![<FILL: alt text stating what the screenshot proves>](<FILL: docs/screenshots/screen-a.webp>) | ![<FILL: alt text stating what the screenshot proves>](<FILL: docs/screenshots/screen-b.webp>) |

<!-- <OPTIONAL: include when one key surface needs a full-width screenshot> -->
![<FILL: alt text stating what the screenshot proves>](<FILL: docs/screenshots/screen-main.webp>)

<!-- <OPTIONAL: include instead of a single image when the other color scheme changes the product's impression> -->
<picture>
  <source media="(prefers-color-scheme: <FILL: the non-default scheme, dark or light>)" srcset="<FILL: docs/screenshots/screen-main-dark.webp, named for that scheme>">
  <img alt="<FILL: alt text stating what the screenshot proves>" src="<FILL: docs/screenshots/screen-main.webp>">
</picture>

## Key capabilities

- **<FILL: capability name>:** <FILL: concise description of user-facing value>
- **<FILL: capability name>:** <FILL: concise description of user-facing value>
- **<FILL: capability name>:** <FILL: concise description of user-facing value>

<!-- <OPTIONAL: include instead of the list above when the repository is a catalog of reusable items, such as a knowledge or playbook repository> -->
| <FILL: Item type, e.g. Skill>     | Use it when                       |
| --------------------------------- | --------------------------------- |
| [<FILL: name>](<FILL: item path>) | <FILL: trigger or reader purpose> |

<!-- <OPTIONAL: include with 3-5 verified decisions for portfolio or showcase repositories and complex systems; do not repeat docs/ARCHITECTURE.md> -->
## Engineering highlights

- **<FILL: architectural decision>.** <FILL: why it matters and what trade-off was evaluated>
- **<FILL: engineering decision>.** <FILL: why it matters and what trade-off was evaluated>

<!-- <OPTIONAL: include for libraries, SDKs, CLIs, tools, or self-hosted packages that users install or run directly; title it Quick start when installing and first use fit in one short block> -->
## Installation

Requires <FILL: runtime and minimum version, e.g. Python 3.12+>.

```bash
<FILL: copy-pasteable install command for the published package or release>
```

<FILL: observable success signal, e.g. the command that prints the installed version>

<!-- <OPTIONAL: include for libraries, SDKs, CLIs, or APIs where a minimal runnable example proves usage> -->
## Usage

```text
<FILL: minimal runnable example; change this fence's language to match>
```

<FILL: expected output or result>

<!-- <OPTIONAL: include when essential flags or environment variables are needed and no separate reference document exists> -->
## Configuration

| Setting                   | Default                          | Effect                  |
| ------------------------- | -------------------------------- | ----------------------- |
| `<FILL: flag or ENV_VAR>` | `<FILL: default value>`, or none | <FILL: what it changes> |

<!-- <OPTIONAL: include when a short topology summary helps the reader; when docs/ARCHITECTURE.md exists, keep only the summary and link to it> -->
## Architecture

```text
<FILL: high-level component flow>
```

<FILL: 1-2 sentences clarifying boundaries and runtime isolation, with a link to docs/ARCHITECTURE.md when it exists>

<!-- <OPTIONAL: include when the stack has meaningful components to surface and no other document already lists them> -->
## Technology stack

- **<FILL: Category>:** <FILL: key technologies and libraries>
- **<FILL: Category>:** <FILL: key technologies and libraries>

<!-- <OPTIONAL: include when the top-level layout is informative and docs/ARCHITECTURE.md does not already map it> -->
## Repository structure

| Path            | Responsibility         |
| --------------- | ---------------------- |
| `<FILL: path/>` | <FILL: responsibility> |

<!-- <OPTIONAL: include when contributors build or run the project locally; keep it brief and link to docs/DEVELOPMENT.md when detailed setup exists> -->
## Local development

Prerequisites: <FILL: runtime requirements, e.g. Node 24+, Docker>.

```bash
<FILL: setup and run commands that exist in the project's manifests or scripts>
```

<!-- <OPTIONAL: include only for networked services that listen locally> -->
<FILL: local URLs or ports>

<!-- <OPTIONAL: include when docs/DEVELOPMENT.md exists> -->
See the [development guide](docs/DEVELOPMENT.md) for <FILL: what it covers beyond this summary>.

<!-- <OPTIONAL: include when the project has automated verification commands> -->
## Quality

```bash
<FILL: the Verify command from AGENTS.md or the project's scripts>
```

<FILL: one sentence on what the command checks and which CI check enforces it, if any>

<!-- <OPTIONAL: include when other documents exist; list only those> -->
## Documentation

- [<FILL: Document Name>](<FILL: relative path>) — <FILL: one-line purpose>.

<!-- <OPTIONAL: include to link CONTRIBUTING.md and SECURITY.md when they exist, or to state in one line that external contributions are closed> -->
## Contributing

<FILL: one line linking CONTRIBUTING.md and SECURITY.md, or stating that external contributions are closed>

<!-- <OPTIONAL: include when the repository has a LICENSE file> -->
## License

[<FILL: license name, e.g. MIT>](LICENSE)
