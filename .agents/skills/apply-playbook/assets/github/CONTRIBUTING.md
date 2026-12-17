<!--
TEMPLATE — CONTRIBUTING.md
Place: /CONTRIBUTING.md or /.github/CONTRIBUTING.md
When: the repository accepts external contributions or is public/open-source.
Rules:
- Keep it welcoming and concise.
- Match the project's actual workflow. Use a Verify command from the project's manifests or scripts and keep it consistent across the docs.
- Resolve relative links from this file's destination. Use the actual paths of the README, development guide, and community files.
- Delete optional content that does not apply and remove the markers from content you keep.
- Remove this comment before use.
-->

# Contributing to <FILL: Project Name>

Thank you for considering a contribution. This guide helps you get started.

## Getting started

1. Fork the repository and clone your fork.
2. Create a branch from `main` for your change.
3. Follow the local setup instructions in the [README](README.md).

<!-- <OPTIONAL: include when docs/DEVELOPMENT.md exists> -->
See the [Development guide](docs/DEVELOPMENT.md) for detailed setup and local workflows.

## Before opening a pull request

After completing [local setup](#getting-started), run the project checks from the repository root. Confirm they pass before requesting review.

```bash
<FILL: Verify command from the project's manifests or scripts>
```

## Pull request guidelines

- **Keep PRs focused.** One concern per pull request.
- **Write clear commit messages.** Use Conventional Commits with an imperative, lowercase summary (`feat: add export button`).
- **Include tests** for new behavior when applicable.
- **Update documentation** if your change affects usage or setup.

## Code style

Follow the repository's code style. Run the project's formatting and linting checks before committing when it provides them.

## Reporting issues

- **Bugs and features:** [open an issue](https://github.com/<FILL: owner>/<FILL: repo>/issues/new/choose) and pick the matching form.

<!-- <OPTIONAL: include when the repository has a SECURITY.md file> -->
- **Security:** See [SECURITY.md](SECURITY.md) for responsible disclosure.

<!-- <OPTIONAL: include when the repository has a CODE_OF_CONDUCT.md file> -->
## Code of conduct

Follow the project's conduct policy in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.
