"""Materialize the shipped doc templates as five project archetypes and check each result.

Each archetype is a small project whose documents were filled from the templates under
.agents/skills/*/assets/. The checks are the ones a materialized project must pass: the
shipped CI placeholder guard, Markdown hygiene, relative links that resolve inside the
project, a SECURITY.md with a real private channel, and section headings that still match
the shipped templates.
"""

import os
import posixpath
import re
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

try:
    from .test_template_guard import find_bash
except ImportError:
    from test_template_guard import find_bash

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / ".agents" / "skills"
WORKFLOW = SKILLS / "setup-ci" / "assets" / "ci.template.yml"
STEP_NAME = "      - name: Check unfilled template placeholders\n"
STEP = WORKFLOW.read_text(encoding="utf-8").split(STEP_NAME, 1)[1]
GUARD = textwrap.dedent(STEP.split("\n      - name: ", 1)[0].split("        run: |\n", 1)[1])

DOCS = "apply-playbook/assets/docs"
GITHUB = "apply-playbook/assets/github"
TEMPLATES = {
    "README.md": f"{DOCS}/README.template.md",
    "AGENTS.md": "apply-playbook/assets/agents/AGENTS.template.md",
    "docs/PROJECT.md": f"{DOCS}/PROJECT.template.md",
    "docs/ARCHITECTURE.md": f"{DOCS}/ARCHITECTURE.template.md",
    "docs/DEVELOPMENT.md": f"{DOCS}/DEVELOPMENT.template.md",
    "docs/TESTING.md": f"{DOCS}/TESTING.template.md",
    "docs/DEPLOYMENT.md": f"{DOCS}/DEPLOYMENT.template.md",
    "CHANGELOG.md": f"{GITHUB}/CHANGELOG.md",
    "CONTRIBUTING.md": f"{GITHUB}/CONTRIBUTING.md",
    "SECURITY.md": f"{GITHUB}/SECURITY.md",
    ".github/ISSUE_TEMPLATE/bug_report.yml": f"{GITHUB}/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/config.yml": f"{GITHUB}/ISSUE_TEMPLATE/config.yml",
    ".github/pull_request_template.md": "git-delivery/assets/PULL_REQUEST_TEMPLATE.md",
    "design/DESIGN.md": "define-design/assets/DESIGN.template.md",
    "design/UI-SPEC.md": "define-design/assets/UI-SPEC.template.md",
}
ADR_TEMPLATE = f"{DOCS}/ADR.template.md"


def template_for(path):
    if path.startswith("docs/adr/") and path.endswith(".md"):
        return ADR_TEMPLATE
    return TEMPLATES.get(path)


# Template structure ---------------------------------------------------------

FILL = re.compile(r"<FILL: [^>]*>")


def heading_pattern(text):
    return re.compile(".+".join(re.escape(part) for part in FILL.split(text)))


def template_sections(template):
    """Return (pattern, required) for every H2 of a shipped Markdown template.

    An H2 is optional when an <OPTIONAL: ...> comment sits directly above it (and is not
    the only content of the previous section), or directly below it with an instruction
    to omit the section. A comment that says "title it X"
    adds X as an allowed alternative heading.
    """
    text = (SKILLS / template).read_text(encoding="utf-8")
    lines = text.splitlines()
    sections = []
    in_fence = False
    for index, line in enumerate(lines):
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not line.startswith("## "):
            continue
        above = [item for item in lines[:index] if item.strip()]
        before = above[-1] if above else ""
        after = next((item for item in lines[index + 1:] if item.strip()), "")
        # A marker directly under the previous heading belongs to that heading's section.
        owns_marker = len(above) < 2 or not above[-2].startswith("## ")
        optional = (before.startswith("<!-- <OPTIONAL") and owns_marker) or (
            after.startswith("<!-- <OPTIONAL") and "omit" in after
        )
        sections.append((heading_pattern(line[3:]), not optional))
    for alias in re.findall(r"title it ([A-Z][a-z]+(?: [a-z]+)*) when", text):
        sections.append((heading_pattern(alias), False))
    return sections


def yaml_shape(text):
    keys = set(re.findall(r"^([a-z_]+):", text, re.MULTILINE))
    ids = set(re.findall(r"^\s+id: (\S+)$", text, re.MULTILINE))
    return keys, ids


def coherence_problems(path, text):
    template = template_for(path)
    if template is None:
        return []
    if path.endswith(".yml"):
        template_keys, template_ids = yaml_shape((SKILLS / template).read_text(encoding="utf-8"))
        keys, ids = yaml_shape(text)
        return [f"{path}: {name} is not in {template}" for name in sorted((keys - template_keys) | (ids - template_ids))]
    sections = template_sections(template)
    headings = [line[3:] for line in outside_fences(text) if line.startswith("## ")]
    problems = []
    for pattern, required in sections:
        if required and not any(pattern.fullmatch(heading) for heading in headings):
            problems.append(f"{path}: missing required section {pattern.pattern!r} from {template}")
    for heading in headings:
        if not any(pattern.fullmatch(heading) for pattern, _ in sections):
            problems.append(f"{path}: section {heading!r} is not in {template}")
    return problems


# Markdown and file hygiene ---------------------------------------------------

TABLE_TOKENS = re.compile(r"\\.|(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)|`+|\|")
CURLY_QUOTES = ("\u201c", "\u201d", "\u2018", "\u2019")


def outside_fences(text):
    in_fence = False
    for line in text.splitlines():
        if re.match(r"^ {0,3}```", line):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield line


def hygiene_problems(path, data):
    problems = []
    if data.startswith(b"\xef\xbb\xbf"):
        problems.append(f"{path}: starts with a UTF-8 BOM")
    if b"\r\n" in data:
        problems.append(f"{path}: contains CRLF")
    if not data.endswith(b"\n") or data.endswith(b"\n\n"):
        problems.append(f"{path}: must end with a single newline")
    text = data.decode("utf-8")
    for number, line in enumerate(text.splitlines(), 1):
        if line.endswith((" ", "\t")):
            problems.append(f"{path}:{number}: trailing whitespace")
        if any(quote in line for quote in CURLY_QUOTES):
            problems.append(f"{path}:{number}: curly quote")
    if path.endswith(".md"):
        problems.extend(markdown_problems(path, text))
    return problems


def markdown_problems(path, text):
    problems = []
    in_fence = False
    previous_level = 0
    titles = 0
    table_pipes = None
    for number, line in enumerate(text.splitlines(), 1):
        fence = re.match(r"^ {0,3}```(.*)$", line)
        if fence:
            if not in_fence and not fence.group(1).strip():
                problems.append(f"{path}:{number}: code fence must specify a language")
            in_fence = not in_fence
            table_pipes = None
            continue
        if in_fence:
            continue
        if line.lstrip().startswith("|"):
            pipes = tuple(token.start() for token in TABLE_TOKENS.finditer(line) if token.group() == "|")
            if table_pipes is None:
                table_pipes = pipes
            elif pipes != table_pipes:
                problems.append(f"{path}:{number}: table pipes not aligned")
            continue
        table_pipes = None
        heading = re.match(r"^(#{1,6}) ", line)
        if heading:
            level = len(heading.group(1))
            titles += level == 1
            if previous_level and level > previous_level + 1:
                problems.append(f"{path}:{number}: heading jumps from level {previous_level} to {level}")
            previous_level = level
    if titles > 1:
        problems.append(f"{path}: {titles} H1 headings")
    return problems


# Links and security channels --------------------------------------------------

LINK = re.compile(r"(?<!!)\[[^\]]*\]\((<[^>]+>|[^)\s]+)\)")


def link_problems(files):
    problems = []
    for path, text in files.items():
        if not path.endswith(".md"):
            continue
        for target in LINK.findall("\n".join(outside_fences(text))):
            target = target.strip("<>")
            if "local-docs/" in target:
                problems.append(f"{path}: links git-ignored {target}")
                continue
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0]
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), relative))
            if resolved not in files:
                problems.append(f"{path}: broken relative link {target}")
    return problems


ADVISORY = re.compile(r"https://github\.com/[A-Za-z0-9-]+/[A-Za-z0-9._-]+/security/advisories/new\b")
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")
PRIVATE_LINK = re.compile(r"^- \*\*Private contact:\*\* .*https://\S+")
PLACEHOLDER_HINTS = ("<", "example.", "/owner/", "/repo/")


def reporting_channels(text):
    """Return the concrete private reporting channels listed under Reporting a vulnerability."""
    parts = text.split("\n## Reporting a vulnerability\n", 1)
    if len(parts) != 2:
        return []
    section = re.split(r"\n#{2,3} ", parts[1], maxsplit=1)[0]
    channels = []
    for line in section.splitlines():
        if not line.startswith("- **") or any(hint in line for hint in PLACEHOLDER_HINTS):
            continue
        if ADVISORY.search(line) or EMAIL.search(line) or PRIVATE_LINK.match(line):
            channels.append(line)
    return channels


# Fixture builders -------------------------------------------------------------

def doc(*blocks):
    return "\n\n".join(block.strip("\n") for block in blocks) + "\n"


def table(header, *rows):
    widths = [max(len(row[column]) for row in (header, *rows)) for column in range(len(header))]

    def line(cells):
        return "| " + " | ".join(cell.ljust(width) for cell, width in zip(cells, widths)) + " |"

    return "\n".join([line(header), line(["-" * width for width in widths]), *map(line, rows)])


def fence(language, body):
    return f"```{language}\n{body}\n```"


def bullets(*items):
    return "\n".join(f"- {item}" for item in items)


def agents(name, summary, commands, key_paths, technology, voice=False):
    always = [
        "Run the Verify command before reporting work as done; never claim a check passed unless it ran.",
        "Engineering artifacts (code, docs, branches, commits, PRs) are in English."
        + (" User-facing copy follows design/DESIGN.md \u203a Voice." if voice else ""),
    ]
    return doc(
        f"# {name} - Agent Instructions",
        "## Project", summary,
        "## Commands", table(("Task", "Command"), *((task, f"`{command}`") for task, command in commands)),
        "## Key paths", key_paths,
        "## Technology", bullets(*(f"**{label}:** {value}" for label, value in technology)),
        "## Code rules", bullets(
            "Do not modify generated artifacts manually.",
            "Do not commit secrets, credentials, production data, or personal data.",
        ),
        "## Always", bullets(*always),
        "## Ask before", bullets("Adding, removing, or upgrading a dependency."),
        "## Skills", table(
            ("Work", "Skill"),
            ("Implement a planned task, fix, or feature", "`implement-task`"),
            ("Write or repair tests", "`write-tests`"),
        ),
    )


def security(*channels, supported="Only the latest version on main is supported."):
    return doc(
        "# Security Policy",
        "## Reporting a vulnerability",
        "**Do not** open a public issue for security vulnerabilities.",
        "Use one of the private reporting channels below.",
        "\n".join(channels),
        "### What to include",
        bullets("Affected component and version", "Impact assessment", "Steps to reproduce"),
        "## Response expectations", "Reports are reviewed on a best-effort basis.",
        "## Supported versions", supported,
        "## Scope", "This policy covers the source code in this repository.",
        "## Recognition", "Reporters may be acknowledged in the release notes unless they prefer anonymity.",
    )


def contributing(name, repo, verify, *, development=False, security_policy=False):
    getting_started = "\n".join([
        "1. Fork the repository and clone your fork.",
        "2. Create a branch from `main` for your change.",
        "3. Follow the local setup instructions in the [README](README.md).",
    ])
    reporting = [f"**Bugs and features:** [open an issue](https://github.com/{repo}/issues/new/choose)."]
    if security_policy:
        reporting.append("**Security:** See [SECURITY.md](SECURITY.md) for responsible disclosure.")
    return doc(
        f"# Contributing to {name}",
        "## Getting started", getting_started,
        *(["See the [Development guide](docs/DEVELOPMENT.md) for detailed setup."] if development else []),
        "## Before opening a pull request",
        "After completing [local setup](#getting-started), run the project checks from the repository root.",
        fence("bash", verify),
        "## Pull request guidelines", bullets("**Keep PRs focused.** One concern per pull request."),
        "## Code style", "Run the formatting and linting checks before committing.",
        "## Reporting issues", bullets(*reporting),
        "## License", "Contributions are licensed under the same license as the project.",
    )


def development(name, requirements, setup, verify_setup, run, verify, extra=()):
    return doc(
        f"# {name} - Development",
        "> Local setup, environment, and developer workflow.",
        "## Requirements", table(("Tool", "Version", "Source"), *requirements),
        "## Setup", fence("bash", setup),
        "### Verify setup", verify_setup,
        "## Run locally", fence("bash", run),
        "## Commands", "Run the project checks before opening a pull request.", fence("bash", verify),
        "See the full command reference in [AGENTS.md \u203a Commands](../AGENTS.md#commands).",
        *extra,
    )


def testing(name, strategy, layers, run):
    return doc(
        f"# {name} - Testing",
        "> Test strategy, layers, data, and how to run them.",
        "## Strategy", strategy,
        "## Test layers", table(("Layer", "Purpose", "Tool / location"), *layers),
        "## Run tests", run,
    )


def deployment(name, topology, components, release, rollback, configuration, extra=()):
    return doc(
        f"# {name} - Deployment",
        "> Production topology, configuration, release flow, and rollback.",
        "## Production topology", fence("text", topology),
        table(("Component", "Platform", "Responsibility"), *components),
        "## Release flow", fence("text", release),
        "## Rollback", rollback,
        "## Production configuration", configuration,
        *extra,
    )


PULL_REQUEST_TEMPLATE = (SKILLS / TEMPLATES[".github/pull_request_template.md"]).read_text(encoding="utf-8")
MIT = "MIT License\n\nCopyright (c) 2026 The authors\n"


def web_portfolio():
    name = "Harbor"
    readme = doc(
        f"# {name}",
        "> Reading tracker that keeps working offline.",
        "Harbor helps readers log books across devices and see their reading pace at a glance.",
        "**[Open Live Application](https://harbor-reader.app)**",
        "## Screenshots",
        "### Library and reading stats",
        table(
            ("Library", "Reading stats"),
            ("![Library grid with reading progress](docs/screenshots/library.webp)",
             "![Weekly pages read chart](docs/screenshots/stats.webp)"),
        ),
        "<picture>\n"
        '  <source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/library-dark.webp">\n'
        '  <img alt="Library grid in the light scheme" src="docs/screenshots/library.webp">\n'
        "</picture>",
        "## Key capabilities",
        bullets(
            "**Offline logging:** sessions save locally and sync when the network returns.",
            "**Reading pace:** weekly charts show pages read and streaks.",
            "**Shelves:** books group into shelves that sync across devices.",
        ),
        "## Engineering highlights",
        bullets(
            "**Last-writer-wins sync per field.** Simpler than CRDTs for single-user data; conflicts are rare.",
            "**Server-rendered first paint.** The library is readable before JavaScript loads.",
        ),
        "## Architecture",
        fence("text", "Browser -> Web app -> API -> Postgres"),
        "See the [architecture guide](docs/ARCHITECTURE.md) for boundaries and sync flow.",
        "## Local development",
        "Prerequisites: Node 24+, pnpm 10, Docker.",
        fence("bash", "pnpm install\npnpm dev"),
        "See the [development guide](docs/DEVELOPMENT.md) for environment variables and seed data.",
        "## Quality", fence("bash", "pnpm verify"), "Runs lint, type check, unit tests, and E2E; CI Gate enforces it.",
        "## Documentation",
        bullets(
            "[Project](docs/PROJECT.md) - product scope.",
            "[Testing](docs/TESTING.md) - test layers.",
            "[Deployment](docs/DEPLOYMENT.md) - production topology.",
            "[Design](design/DESIGN.md) - visual direction.",
            "[UI specification](design/UI-SPEC.md) - views and states.",
        ),
        "## Contributing", "External contributions are closed; report vulnerabilities through [SECURITY.md](SECURITY.md).",
        "## License", "[MIT](LICENSE)",
    )
    files = {
        "README.md": readme,
        "LICENSE": MIT,
        "AGENTS.md": agents(
            name, "Harbor is a reading tracker web app in public beta.",
            [("Verify (mirrors CI Gate)", "pnpm verify"), ("Install", "pnpm install"), ("Dev", "pnpm dev"),
             ("Lint", "pnpm lint"), ("Type check", "pnpm typecheck"), ("Test", "pnpm test"),
             ("E2E", "pnpm e2e"), ("Screenshots", "pnpm screenshots")],
            "Source: `src/`; tests: `tests/`; configuration: `package.json`; documentation: `docs/`.",
            [("Language / Runtime", "TypeScript on Node 24"), ("Framework", "Next.js"),
             ("Persistence", "Postgres"), ("Package / Build tooling", "pnpm")],
            voice=True,
        ),
        "docs/PROJECT.md": doc(
            f"# {name} - Project",
            "## Product", "A reading tracker for people who read across several devices.",
            "## Problem", "Reading logs scattered across apps lose sessions recorded offline.",
            "## Scope",
            "### In scope", bullets("Logging reading sessions", "Shelves and weekly stats"),
            "### Out of scope", bullets("Social feeds", "Book purchasing"),
            "## Related documentation", bullets("[Architecture](ARCHITECTURE.md)"),
        ),
        "docs/ARCHITECTURE.md": doc(
            f"# {name} - Architecture",
            "> How the system is structured, how it behaves at runtime, and why.",
            "## Summary", "A Next.js web app talks to a JSON API that owns all writes to Postgres.",
            "## System context", table(("Actor or system", "Interaction"), ("Reader", "Logs sessions in the browser")),
            "## Containers", table(("Container", "Responsibility"), ("Web app", "Rendering and offline queue"),
                                   ("API", "Validation and persistence")),
            "## Components", bullets("**Sync queue:** replays offline writes in order."),
            "## Key flows", "### Sync an offline session",
            "1. The browser stores the session locally.\n2. The sync queue posts it when online.",
            "## Decisions and trade-offs", "### Field-level last-writer-wins",
            bullets("**Chosen:** per-field timestamps.", "**Rejected:** CRDTs.", "**Cost:** rare lost edits."),
            "## Related documentation", bullets("[Deployment](DEPLOYMENT.md)"),
        ),
        "docs/DEVELOPMENT.md": development(
            name, [("Node", "24", "`.nvmrc`"), ("pnpm", "10", "`package.json`")],
            "pnpm install\ncp .env.example .env", "`pnpm --version` prints 10.x.", "pnpm dev",
            "pnpm verify",
            extra=["## Local services and state", fence("bash", "docker compose up -d db\npnpm db:seed"),
                   "Seeding resets the local database."],
        ),
        "docs/TESTING.md": testing(
            name, "Unit tests cover sync rules; E2E covers the logging workflow.",
            [("Unit", "Sync and stats logic", "`vitest`, `tests/unit`"),
             ("E2E", "Logging a session end to end", "`playwright`, `tests/e2e`")],
            "Use the test commands in [AGENTS.md \u203a Commands](../AGENTS.md#commands).",
        ),
        "docs/DEPLOYMENT.md": deployment(
            name, "Browser -> Vercel (web) -> Fly.io (api) -> Neon (Postgres)",
            [("`web`", "Vercel", "Rendering"), ("`api`", "Fly.io", "Writes and validation")],
            "merge to main -> CI Gate -> deploy", "Promote the previous deployment in each platform.",
            "Secrets live in each platform's environment settings.",
        ),
        "design/DESIGN.md": doc(
            "---\nstatus: approved\n---",
            "# Design",
            "## Brief",
            bullets("Product: reading tracker", "Expression tier: E1, a daily logging tool",
                    "Density tier: D2, shelves of book covers",
                    "Signature move: `--accent` progress ring on each cover", "Color schemes: light and dark"),
            "## Voice", bullets("Language and BCP 47 locale: English, en-US", "Register: friendly, second person"),
            "## Visual rules", bullets("Accent limits: `--accent` on primary actions and progress rings only"),
            "## Token registry", "Implemented in: `src/styles/tokens.css`",
        ),
        "design/UI-SPEC.md": doc(
            "---\nstatus: approved\n---",
            "# UI Specification",
            "## Global interface rules", table(("Concern", "Rule"), ("Navigation", "Top bar with three sections")),
            "## System states",
            table(("State", "Default presentation and behavior"), ("Empty", "Prompt to add a first book")),
            "## Route inventory",
            table(("Route", "View", "Access", "Primary purpose", "README screenshot"),
                  ("`/`", "Library", "Signed in", "Browse shelves", "docs/screenshots/library.webp"),
                  ("`/stats`", "Stats", "Signed in", "See reading pace", "docs/screenshots/stats.webp")),
            "## Critical flows",
            table(("Flow", "Entry route", "Steps (view -> action)", "Success signal", "Failure and recovery"),
                  ("Log a session", "`/`", "Library -> open book -> save pages read", "Progress ring advances",
                   "Save fails; the form keeps the pages and offers Retry")),
            "## Views", "### View: Library", bullets("Route: `/`", "Primary action: log a session"),
            "#### Content order", "Shelf tabs, then the book grid.",
            "#### States",
            table(("State ID", "Setup or fixture", "Ready when", "Differs from System states", "Recovery"),
                  ("populated", "Seeded shelf of six books", "Book grid visible", "None", "None"),
                  ("empty", "Account with no books", "Add-book prompt visible", "Shows a sample cover", "Add a book")),
        ),
        ".github/pull_request_template.md": PULL_REQUEST_TEMPLATE,
        "SECURITY.md": security(
            "- **GitHub:** [Report via GitHub Private Vulnerability Reporting]"
            "(https://github.com/harbor-reader/harbor/security/advisories/new)",
        ),
    }
    expectations = {
        "required": {
            "README.md": [".webp", "<picture>", "## Engineering highlights"],
            "design/UI-SPEC.md": ["status: approved", "docs/screenshots/library.webp"],
            "design/DESIGN.md": ["status: approved"],
        },
        "forbidden": {"README.md": [".png"], "design/UI-SPEC.md": [".png"]},
        "absent": [],
    }
    return files, expectations


def backend_api():
    name = "Relay"
    adr = "docs/adr/0001-use-idempotent-webhook-keys.md"
    files = {
        "README.md": doc(
            f"# {name}",
            "> Payment webhook relay with exactly-once delivery to internal services.",
            "Relay receives provider webhooks, deduplicates them, and forwards each event once.",
            "## Key capabilities",
            bullets(
                "**Idempotent intake:** duplicate provider deliveries are acknowledged and dropped.",
                "**Ordered fan-out:** events reach subscribers in provider order per account.",
                "**Replay:** operators can replay a time window after an outage.",
            ),
            "## Architecture", "See the [architecture guide](docs/ARCHITECTURE.md).",
            "## Local development", "Prerequisites: Go 1.24, Docker.", fence("bash", "make setup\nmake run"),
            "See the [development guide](docs/DEVELOPMENT.md) for local Postgres and test data.",
            "## Quality", fence("bash", "make verify"), "Runs vet, lint, and tests; CI Gate enforces it.",
            "## Documentation",
            bullets("[Testing](docs/TESTING.md) - test layers.", "[Deployment](docs/DEPLOYMENT.md) - release flow."),
            "## Contributing", "External contributions are closed; see [SECURITY.md](SECURITY.md) to report issues.",
        ),
        "AGENTS.md": agents(
            name, "Relay is a production webhook relay service.",
            [("Verify (mirrors CI Gate)", "make verify"), ("Install", "make setup"), ("Dev", "make run"),
             ("Lint", "make lint"), ("Test", "make test"), ("Build", "make build")],
            "Source: `internal/`; tests: `internal/**/*_test.go`; configuration: `config/`; documentation: `docs/`.",
            [("Language / Runtime", "Go 1.24"), ("Persistence", "Postgres 17"), ("Package / Build tooling", "Go modules, make")],
        ),
        "docs/ARCHITECTURE.md": doc(
            f"# {name} - Architecture",
            "## Summary", "One HTTP service writes events to Postgres; a worker forwards them to subscribers.",
            "## Containers", table(("Container", "Responsibility"), ("`api`", "Webhook intake"),
                                   ("`worker`", "Ordered delivery")),
            "## Security and trust boundaries",
            bullets("**Provider to api:** signatures are verified before any write."),
            "## Invariants", bullets("**Exactly-once forward:** an event key is forwarded at most once."),
            "## Decisions and trade-offs", "### Idempotency keys in Postgres",
            bullets("**Chosen:** unique index on provider event id.", "**Rejected:** Redis set.",
                    "**Cost:** one extra write per event."),
            "### Architecture decision records",
            bullets("[0001. Use idempotent webhook keys](adr/0001-use-idempotent-webhook-keys.md)"),
        ),
        adr: doc(
            "# 0001. Use idempotent webhook keys",
            "- **Status:** accepted",
            "## Context", "Providers retry webhooks, so the same event can arrive several times.",
            "## Decision", "Store the provider event id under a unique index before forwarding.",
            "## Alternatives considered", bullets("**Redis set:** loses keys on eviction."),
            "## Consequences",
            bullets("**Positive:** duplicates are dropped atomically.", "**Negative:** one extra write per event.",
                    "**Operational:** the key table is pruned after 30 days."),
        ),
        "docs/DEVELOPMENT.md": development(
            name, [("Go", "1.24", "`go.mod`"), ("Docker", "27", "`compose.yaml`")],
            "make setup", "`go version` prints go1.24.", "make run", "make verify",
            extra=["## Local services and state", fence("bash", "docker compose up -d postgres\nmake migrate"),
                   "Migrations run against the local database only."],
        ),
        "docs/TESTING.md": testing(
            name, "Unit tests cover deduplication; integration tests use a real Postgres container.",
            [("Unit", "Deduplication and ordering", "`go test`, `internal/`"),
             ("Integration", "Postgres writes and locks", "`go test -tags integration`, `internal/store`")],
            "Use the test commands in [AGENTS.md \u203a Commands](../AGENTS.md#commands).",
        ),
        "docs/DEPLOYMENT.md": deployment(
            name, "Provider -> Load balancer -> api -> Postgres <- worker -> Subscribers",
            [("`api`", "Kubernetes", "Webhook intake"), ("`worker`", "Kubernetes", "Delivery")],
            "tag -> CI Gate -> image push -> rollout", "Roll back the deployment to the previous image tag.",
            "Secrets come from the cluster secret store.",
            extra=["## Database migrations", "Migrations run as a pre-rollout job and are backward compatible."],
        ),
        "SECURITY.md": security("- **Private contact:** security@relay-payments.dev"),
    }
    expectations = {
        "required": {"docs/ARCHITECTURE.md": ["adr/0001-use-idempotent-webhook-keys.md"]},
        "forbidden": {"AGENTS.md": ["| Screenshots", "Voice", "| E2E "], "README.md": ["## Screenshots"]},
        "absent": ["design/DESIGN.md", "design/UI-SPEC.md"],
    }
    return files, expectations


def library_sdk():
    name = "tidyconf"
    repo = "tidyconf/tidyconf"
    files = {
        "README.md": doc(
            f"# {name}",
            "> Typed configuration loading for Python applications.",
            "tidyconf reads environment variables and TOML files into validated dataclasses.",
            "## Key capabilities",
            bullets(
                "**Typed loading:** values are converted to the dataclass field types.",
                "**Layered sources:** environment variables override TOML files.",
                "**Clear errors:** every invalid field is reported at once.",
            ),
            "## Installation", "Requires Python 3.12+.", fence("bash", "pip install tidyconf"),
            "`python -c \"import tidyconf; print(tidyconf.__version__)\"` prints the installed version.",
            "## Usage",
            fence("python", "from dataclasses import dataclass\n\nimport tidyconf\n\n\n@dataclass\nclass Settings:\n"
                            "    port: int = 8000\n\n\nprint(tidyconf.load(Settings))"),
            "Prints `Settings(port=8000)` when `PORT` is unset.",
            "## Quality", fence("bash", "nox -s verify"), "Runs lint, type check, and tests on every supported Python.",
            "## Documentation",
            bullets("[Architecture](docs/ARCHITECTURE.md) - public surface.", "[Changelog](CHANGELOG.md) - releases."),
            "## Contributing", "See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).",
            "## License", "[MIT](LICENSE)",
        ),
        "LICENSE": MIT,
        "AGENTS.md": agents(
            name, "tidyconf is a published Python library at version 1.x.",
            [("Verify (mirrors CI Gate)", "nox -s verify"), ("Install", "pip install -e .[dev]"),
             ("Lint", "ruff check ."), ("Type check", "mypy src"), ("Test", "pytest"), ("Build", "python -m build")],
            "Source: `src/tidyconf/`; tests: `tests/`; configuration: `pyproject.toml`; documentation: `docs/`.",
            [("Language / Runtime", "Python 3.12+"), ("Package / Build tooling", "hatchling, nox")],
        ),
        "docs/ARCHITECTURE.md": doc(
            f"# {name} - Architecture",
            "## Summary", "A pure-Python library with one public entry point and no runtime dependencies.",
            "## Components",
            table(("Module", "Public surface", "Depends on"),
                  ("`tidyconf`", "`load`, `ConfigError`", "`tidyconf.sources`"),
                  ("`tidyconf.sources`", "none (internal)", "standard library")),
            "## Invariants", bullets("**No import side effects:** importing tidyconf never reads the environment."),
        ),
        "CHANGELOG.md": doc(
            "# Changelog",
            "All notable changes to this project will be documented in this file.",
            "The format is based on [Keep a Changelog](https://keepachangelog.com).",
            "This project follows [Semantic Versioning](https://semver.org).",
            "## [Unreleased]", "### Added", "- `load` accepts a `prefix` argument.",
            "## [1.2.0] - 2026-11-03",
            "### Added", "- TOML array support.",
            "### Changed", "- Error messages list every invalid field.",
            "### Deprecated", "- `load_env` is deprecated; use `load` instead. Removal is planned for 2.0.",
            "### Fixed", "- Boolean parsing accepts `0` and `1`.",
            "### Removed", "- Python 3.11 support.",
            "### Security", "- TOML includes can no longer escape the config directory.",
            f"[Unreleased]: https://github.com/{repo}/compare/v1.2.0...HEAD\n"
            f"[1.2.0]: https://github.com/{repo}/releases/tag/v1.2.0",
        ),
        "CONTRIBUTING.md": contributing(name, repo, "nox -s verify", security_policy=True),
        "SECURITY.md": security(
            f"- **GitHub:** [Report via GitHub Private Vulnerability Reporting](https://github.com/{repo}/security/advisories/new)",
            "- **Private contact:** security@tidyconf.dev",
            supported=table(("Version", "Status"), ("1.2.x", "Supported"), ("< 1.2", "Not supported")),
        ),
    }
    expectations = {
        "required": {
            "README.md": ["## Installation", "## Usage", "## Quality"],
            "CHANGELOG.md": ["### Deprecated", "### Security"],
        },
        "forbidden": {
            "AGENTS.md": ["| Dev ", "| E2E ", "| Screenshots", "Framework"],
            "CONTRIBUTING.md": ["DEVELOPMENT.md"],
        },
        "absent": ["docs/PROJECT.md", "docs/DEPLOYMENT.md", "docs/DEVELOPMENT.md",
                   "design/DESIGN.md", "design/UI-SPEC.md"],
    }
    return files, expectations


def cli_tool():
    name = "logslice"
    repo = "logslice/logslice"
    files = {
        "README.md": doc(
            f"# {name}",
            "> Slice large log files by time range without loading them into memory.",
            "logslice prints the lines of a log file that fall between two timestamps.",
            "## Key capabilities",
            bullets(
                "**Binary search by time:** finds the start line without a full scan.",
                "**Format detection:** reads ISO 8601, RFC 3339, and syslog timestamps.",
                "**Streaming output:** pipes cleanly into grep and jq.",
            ),
            "## Installation", "Requires Python 3.12+.", fence("bash", "pipx install logslice"),
            "`logslice --version` prints the installed version.",
            "## Usage", fence("bash", "logslice --since 10:00 --until 10:05 app.log"),
            "Prints only the lines logged between 10:00 and 10:05.",
            "## Configuration",
            table(("Setting", "Default", "Effect"),
                  ("`--format`", "`auto`", "Forces one timestamp format"),
                  ("`LOGSLICE_TZ`", "none", "Timezone for timestamps without an offset")),
            "## Local development", "Prerequisites: Python 3.12+.", fence("bash", "uv sync\nuv run logslice --help"),
            "See the [development guide](docs/DEVELOPMENT.md) for test data and release steps.",
            "## Quality", fence("bash", "uv run nox -s verify"), "Runs lint, type check, and CLI tests.",
            "## Documentation", bullets("[Changelog](CHANGELOG.md) - releases."),
            "## License", "[MIT](LICENSE)",
        ),
        "LICENSE": MIT,
        "AGENTS.md": agents(
            name, "logslice is a released command-line tool.",
            [("Verify (mirrors CI Gate)", "uv run nox -s verify"), ("Install", "uv sync"),
             ("Lint", "uv run ruff check ."), ("Test", "uv run pytest")],
            "Source: `src/logslice/`; tests: `tests/`; configuration: `pyproject.toml`; documentation: `docs/`.",
            [("Language / Runtime", "Python 3.12+"), ("Package / Build tooling", "uv")],
        ),
        "docs/DEVELOPMENT.md": development(
            name, [("Python", "3.12", "`.python-version`"), ("uv", "0.9", "`pyproject.toml`")],
            "uv sync", "`uv run logslice --version` prints the package version.",
            "uv run logslice --since 10:00 tests/data/sample.log", "uv run nox -s verify",
        ),
        "CHANGELOG.md": doc(
            "# Changelog",
            "All notable changes to this project will be documented in this file.",
            "The format is based on [Keep a Changelog](https://keepachangelog.com).",
            "## [Unreleased]", "### Added", "- `--until` accepts relative times.",
            "## [0.4.0] - 2026-10-12",
            "### Added", "- Syslog timestamp detection.",
            "### Changed", "- Output keeps the original line endings.",
            "### Fixed", "- Files without a trailing newline print their last line.",
            "### Removed", "- The `--legacy-format` flag.",
            f"[Unreleased]: https://github.com/{repo}/compare/v0.4.0...HEAD\n"
            f"[0.4.0]: https://github.com/{repo}/releases/tag/v0.4.0",
        ),
        ".github/ISSUE_TEMPLATE/bug_report.yml": "\n".join([
            "name: Bug report",
            "description: Report behavior that is wrong or broken",
            "labels:",
            "  - bug",
            "body:",
            "  - type: textarea",
            "    id: what-happened",
            "    attributes:",
            "      label: What happened",
            "      description: The command you ran, what you expected, and what happened instead.",
            "    validations:",
            "      required: true",
            "  - type: textarea",
            "    id: environment",
            "    attributes:",
            "      label: Environment",
            "      placeholder: |",
            "        logslice --version: 0.4.0",
            "        OS: Ubuntu 24.04",
            "    validations:",
            "      required: false",
        ]) + "\n",
        ".github/ISSUE_TEMPLATE/config.yml": "\n".join([
            "blank_issues_enabled: false",
            "contact_links:",
            "  - name: Ask a question",
            f"    url: \"https://github.com/{repo}/discussions\"",
            "    about: Usage questions belong in Discussions.",
        ]) + "\n",
    }
    expectations = {
        "required": {"README.md": ["## Installation", "## Usage", "## Configuration"]},
        "forbidden": {
            "AGENTS.md": ["| Dev ", "| Screenshots"],
            "docs/DEVELOPMENT.md": ["localhost", "## Local services and state", "database"],
        },
        "absent": ["docs/DEPLOYMENT.md", "design/DESIGN.md", "design/UI-SPEC.md"],
    }
    return files, expectations


def knowledge_repository():
    name = "Field Guide"
    files = {
        "README.md": doc(
            f"# {name}",
            "> Operational playbooks for a small platform team.",
            "Field Guide collects the checklists the team follows for releases and incidents.",
            "## Quick start", fence("bash", "git clone https://github.com/field-guide/field-guide.git"),
            "Open the guide that matches your task from the catalog below.",
            "## Key capabilities",
            table(("Guide", "Use it when"),
                  ("[Release checklist](guides/release-checklist.md)", "Shipping a tagged release"),
                  ("[Incident review](guides/incident-review.md)", "Writing up a production incident")),
            "## Contributing",
            "External contributions are closed; team members follow [CONTRIBUTING.md](CONTRIBUTING.md).",
        ),
        "guides/release-checklist.md": doc(
            "# Release checklist", "## Before tagging", bullets("CI Gate is green on main."),
        ),
        "guides/incident-review.md": doc(
            "# Incident review", "## Timeline", "Record what happened in UTC, newest last.",
        ),
        "AGENTS.md": agents(
            name, "Field Guide is a Markdown knowledge repository.",
            [("Verify (mirrors CI Gate)", "python scripts/check_links.py")],
            "Source: `guides/`; tests: none; configuration: `.github/`; documentation: `guides/`.",
            [("Language / Runtime", "Markdown, Python 3.12 for checks"), ("Package / Build tooling", "none")],
        ),
        "CONTRIBUTING.md": contributing(name, "field-guide/field-guide", "python scripts/check_links.py"),
    }
    expectations = {
        "required": {"README.md": ["## Quick start", "](guides/release-checklist.md)"]},
        "forbidden": {"AGENTS.md": ["Framework", "| Build ", "| Type check "]},
        "absent": ["docs/PROJECT.md", "docs/ARCHITECTURE.md", "docs/DEPLOYMENT.md",
                   "design/DESIGN.md", "design/UI-SPEC.md"],
    }
    return files, expectations


ARCHETYPES = {
    "web-portfolio": web_portfolio,
    "backend-api": backend_api,
    "library-sdk": library_sdk,
    "cli-tool": cli_tool,
    "knowledge-repository": knowledge_repository,
}


# Tests ------------------------------------------------------------------------

class ProjectRepo:
    """A throwaway Git repository holding one materialized project."""

    def __init__(self, test, files):
        self.path = Path(test.enterContext(tempfile.TemporaryDirectory()))
        config = self.path / "gitconfig"
        config.write_text("", encoding="utf-8")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM="1")
        self.run("git", "init", "-q").check_returncode()
        for relative, text in files.items():
            target = self.path / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8", newline="\n")
            self.run("git", "add", "--", relative).check_returncode()

    def run(self, *args):
        return subprocess.run(args, cwd=self.path, env=self.env, capture_output=True, encoding="utf-8")

    def guard(self):
        return self.run(find_bash(), "-e", "-c", GUARD)


class ArchetypeTests(unittest.TestCase):
    def test_every_archetype_passes_the_shipped_placeholder_guard(self):
        for archetype, build in ARCHETYPES.items():
            with self.subTest(archetype=archetype):
                result = ProjectRepo(self, build()[0]).guard()
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_every_file_meets_text_and_markdown_hygiene(self):
        for archetype, build in ARCHETYPES.items():
            files = build()[0]
            with self.subTest(archetype=archetype):
                problems = [p for path, text in files.items() for p in hygiene_problems(path, text.encode("utf-8"))]
                self.assertEqual(problems, [])

    def test_relative_links_resolve_inside_each_project(self):
        for archetype, build in ARCHETYPES.items():
            with self.subTest(archetype=archetype):
                self.assertEqual(link_problems(build()[0]), [])

    def test_every_security_policy_lists_a_private_channel(self):
        policies = 0
        for archetype, build in ARCHETYPES.items():
            files = build()[0]
            if "SECURITY.md" in files:
                policies += 1
                with self.subTest(archetype=archetype):
                    self.assertTrue(reporting_channels(files["SECURITY.md"]))
        self.assertEqual(policies, 3)

    def test_sections_match_the_shipped_templates(self):
        covered = set()
        for archetype, build in ARCHETYPES.items():
            files = build()[0]
            covered.update(template_for(path) for path in files)
            with self.subTest(archetype=archetype):
                problems = [p for path, text in files.items() for p in coherence_problems(path, text)]
                self.assertEqual(problems, [])
        self.assertEqual(covered - {None}, set(TEMPLATES.values()) | {ADR_TEMPLATE})

    def test_archetypes_keep_only_the_documents_their_purpose_needs(self):
        for archetype, build in ARCHETYPES.items():
            files, expectations = build()
            with self.subTest(archetype=archetype):
                for path in expectations["absent"]:
                    self.assertNotIn(path, files)
                for path, needles in expectations["required"].items():
                    for needle in needles:
                        self.assertIn(needle, files[path], f"{path} lacks {needle!r}")
                for path, needles in expectations["forbidden"].items():
                    for needle in needles:
                        self.assertNotIn(needle, files[path], f"{path} contains {needle!r}")


class NegativeTests(unittest.TestCase):
    def test_unfilled_placeholder_fails_the_guard(self):
        files = web_portfolio()[0]
        files["docs/PROJECT.md"] += "\n- Owner: <FILL: owning team>\n"
        result = ProjectRepo(self, files).guard()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("docs/PROJECT.md:", result.stdout)

    def test_link_to_an_omitted_document_is_reported(self):
        files = library_sdk()[0]
        files["CONTRIBUTING.md"] += "\nSee the [Development guide](docs/DEVELOPMENT.md).\n"
        self.assertEqual(link_problems(files), ["CONTRIBUTING.md: broken relative link docs/DEVELOPMENT.md"])

    def test_link_into_local_docs_is_reported(self):
        files = knowledge_repository()[0]
        files["local-docs/execution/plan.md"] = "# Plan\n"
        files["README.md"] += "\nSee the [plan](local-docs/execution/plan.md).\n"
        self.assertEqual(link_problems(files), ["README.md: links git-ignored local-docs/execution/plan.md"])

    def test_security_policy_without_a_real_channel_is_rejected(self):
        for channels in (
            (),
            ("- **Private contact:** <FILL: maintained security email address or private reporting link>",),
            ("- **GitHub:** [Report](https://github.com/<FILL: owner>/<FILL: repo>/security/advisories/new)",),
            ("- **Private contact:** security@example.com",),
        ):
            with self.subTest(channels=channels):
                self.assertEqual(reporting_channels(security(*channels)), [])

    def test_missing_or_foreign_section_is_reported(self):
        files = backend_api()[0]
        text = files["docs/DEPLOYMENT.md"].replace("## Rollback", "## Rollback plan")
        problems = coherence_problems("docs/DEPLOYMENT.md", text)
        self.assertEqual(len(problems), 2, problems)
        self.assertIn("missing required section 'Rollback'", problems[0])
        self.assertIn("section 'Rollback plan' is not in", problems[1])

    def test_hygiene_violations_are_reported(self):
        cases = {
            "# A\n\n### Skipped\n": "heading jumps from level 1 to 3",
            "# A\n\n```\ncode\n```\n": "code fence must specify a language",
            "| a | b |\n| - | - |\n| long | b |\n": "table pipes not aligned",
            "# A\n\n# B\n": "2 H1 headings",
            "# A\n\nSay \u201chi\u201d.\n": "curly quote",
            "# A \n": "trailing whitespace",
            "# A\n\n": "single newline",
        }
        for text, message in cases.items():
            with self.subTest(message=message):
                problems = hygiene_problems("doc.md", text.encode("utf-8"))
                self.assertTrue(any(message in problem for problem in problems), problems)


if __name__ == "__main__":
    unittest.main()
