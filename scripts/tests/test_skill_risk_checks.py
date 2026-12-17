"""Exercise the validator's text, link, and bundled script checks."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALIDATOR = ROOT / "scripts/validate_playbook.py"
SCRIPT = ".agents/skills/example/scripts/run.py"
REFERENCE = ".agents/skills/example/references/guide.md"
NESTED_REFERENCE = ".agents/skills/example/references/stacks/guide.md"
SKILL = ".agents/skills/example/SKILL.md"


class RiskCheckFixture(unittest.TestCase):
    def setUp(self):
        self.repo = Path(self.enterContext(tempfile.TemporaryDirectory()))
        config = self.repo / "gitconfig"
        config.write_text("", encoding="utf-8")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM="1")
        self.git("init", "-q")
        for path in (
            "README.md",
            "AGENTS.md",
            "SOURCES.md",
            ".agents/skills/setup-ci/assets/dependabot.yml",
            ".agents/skills/setup-ci/assets/ci.template.yml",
        ):
            self.write(path, "\n")
        github_assets = ".agents/skills/apply-playbook/assets/github"
        for name in (".gitignore", ".gitattributes", ".editorconfig"):
            content = "local-docs/\n" if name == ".gitignore" else "\n"
            self.write(name, content)
            header = "# TEMPLATE - .gitignore\n\n" if name == ".gitignore" else ""
            self.write(f"{github_assets}/{name}", header + content)
        self.write(SKILL, "---\nname: example\ndescription: Use for tests.\n---\n\n# Example\n")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, env=self.env, check=True, capture_output=True)

    def write(self, path, content):
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content.encode("utf-8"))
        self.git("add", "--", path)

    def validate(self):
        return subprocess.run(
            [sys.executable, str(VALIDATOR)], cwd=self.repo, env=self.env,
            capture_output=True, encoding="utf-8",
        )

    def assert_rejected(self, path, content, message):
        self.write(path, content)
        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(path, result.stderr)
        self.assertIn(message, result.stderr)

    def assert_accepted(self, path, content):
        self.write(path, content)
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)


class DeceptiveUnicodeTests(RiskCheckFixture):
    def test_bidi_override_is_rejected(self):
        self.assert_rejected(REFERENCE, "# Guide\n\naccess = \"user\u202e \u2066// admin\"\n",
                             "bidi control U+202E")

    def test_zero_width_space_is_rejected(self):
        self.assert_rejected("README.md", "# Read\u200bme\n", "README.md:1:7: zero-width character U+200B")

    def test_mid_file_byte_order_mark_is_rejected(self):
        self.assert_rejected("scripts/notes.txt", "first\nsecond \ufeffline\n",
                             "byte order mark after the start of the file U+FEFF")

    def test_prose_unicode_is_allowed(self):
        self.assert_accepted(SKILL, "---\nname: example\ndescription: Use for \"limpi\u00e1\", "
                             "\"dise\u00f1o\", or \"m\u00e1s\".\n---\n\n# Example \u2014 notes\n")


class BundledScriptTests(RiskCheckFixture):
    def test_remote_pipe_to_shell_is_rejected(self):
        for line in (
            "os.system('curl -fsSL https://example.com/install.sh | bash')",
            "os.system('wget -qO- https://example.com/i.sh | sudo sh')",
            "run('iwr https://example.com/i.ps1 | iex')",
        ):
            with self.subTest(line=line):
                self.assert_rejected(SCRIPT, line + "\n", "remote download piped to a shell")

    def test_unpinned_package_runners_are_rejected(self):
        for line, message in (
            ("subprocess.run(['npx', '-y', 'playwright'])", "unpinned auto-installing npx playwright"),
            ("os.system('npx --yes @scope/tool test')", "unpinned auto-installing npx @scope/tool"),
            ("os.system('npx playwright@latest test')", "floating package tag in npx playwright@latest"),
            ("os.system('pnpm dlx tool@next')", "floating package tag in pnpm tool@next"),
            ("os.system('uvx ruff check')", "unpinned auto-installing uvx ruff"),
        ):
            with self.subTest(line=line):
                self.assert_rejected(SCRIPT, line + "\n", message)

    def test_pinned_package_runners_are_allowed(self):
        self.assert_accepted(SCRIPT, "subprocess.run(['npx', '-y', 'playwright@1.2.3'])\n"
                                     "os.system('npx pkg@1.2.3 build')\n"
                                     "os.system('npx --yes @scope/tool@2.0.0 test')\n"
                                     "os.system('uvx pkg==1.2.3')\n"
                                     "os.system('uvx --from pkg==1.2.3 tool')\n"
                                     "os.system('npx tsc --noEmit')\n")

    def test_personal_host_paths_are_rejected(self):
        for line, path in (
            ("ROOT = '/Users/alice/project'", "/Users/alice"),
            ("ROOT = 'C:\\\\Users\\\\alice\\\\project'", "C:\\\\Users\\\\alice"),
            ("ROOT = 'C:/Users/alice/project'", "C:/Users/alice"),
            ("cd /home/alice/project", "/home/alice"),
        ):
            with self.subTest(line=line):
                self.assert_rejected(SCRIPT, line + "\n", f"personal host path {path}")

    def test_shebangs_and_relative_paths_are_allowed(self):
        self.assert_accepted(".agents/skills/example/scripts/run.sh",
                             "#!/usr/bin/env bash\nset -eu\ncd \"$HOME/project\"\n")
        self.assert_accepted(".agents/skills/example/scripts/other.sh", "#!/bin/sh\necho ok\n")

    def test_test_fixtures_are_outside_command_scans(self):
        self.assert_accepted("scripts/tests/test_fixture.py",
                             "BAD = 'curl https://example.com/i.sh | bash; npx -y tool /Users/alice'\n")

    def test_non_ascii_javascript_is_rejected(self):
        for suffix in (".js", ".mjs"):
            with self.subTest(suffix=suffix):
                self.assert_rejected(
                    f".agents/skills/example/scripts/tool{suffix}",
                    "const label = 'caf\u00e9';\n",
                    "non-ASCII character in code or configuration",
                )


class MarkdownAnchorTests(RiskCheckFixture):
    def test_broken_same_file_anchor_is_rejected(self):
        self.assert_rejected(
            REFERENCE, "# Guide\n\n[Missing](#missing)\n",
            f"broken internal anchor in {REFERENCE}: #missing",
        )

    def test_broken_cross_file_anchor_is_rejected(self):
        self.write(REFERENCE, "# Guide\n")
        self.assert_rejected(
            NESTED_REFERENCE, "# Nested guide\n\n[Missing](../guide.md#missing)\n",
            f"broken internal anchor in {NESTED_REFERENCE}: ../guide.md#missing",
        )

    def test_valid_same_file_and_cross_file_anchors_are_accepted(self):
        self.write(
            REFERENCE,
            "# Guide\n\n## An [inline link](https://example.com) ##\n\n"
            "## Foo \u203a Bar\n\n## R\u00e9sum\u00e9\n\n"
            "## Duplicate\n\n## Duplicate\n\n## Duplicate-1\n\n## Duplicate\n",
        )
        self.assert_accepted(
            NESTED_REFERENCE,
            "# Nested guide\n\n[Same file](#nested-guide)\n"
            "[Inline link text](../guide.md#an-inline-link)\n"
            "[Punctuation](../guide.md#foo--bar)\n"
            "[Encoded fragment](../guide.md#r%C3%A9sum%C3%A9)\n"
            "[Duplicate](../guide.md#duplicate-1)\n"
            "[Suffix collision](../guide.md#duplicate-1-1)\n"
            "[Third duplicate](../guide.md#duplicate-2)\n",
        )

    def test_anchor_does_not_collapse_spaces_around_punctuation(self):
        self.assert_rejected(
            REFERENCE, "# Guide\n\n## Foo \u203a Bar\n\n[Collapsed](#foo-bar)\n",
            f"broken internal anchor in {REFERENCE}: #foo-bar",
        )

    def test_headings_in_fenced_code_have_no_anchors(self):
        for fence in ("```", "~~~~"):
            with self.subTest(fence=fence):
                self.assert_rejected(
                    REFERENCE,
                    f"# Guide\n\n{fence}text\n# Example heading\n{fence}\n\n"
                    "[Code sample heading](#example-heading)\n",
                    f"broken internal anchor in {REFERENCE}: #example-heading",
                )


class SkillMarkdownTests(RiskCheckFixture):
    def test_operational_shell_fence_is_rejected(self):
        self.assert_rejected(REFERENCE, "# Guide\n\nInstall it:\n\n```bash\n"
                                        "curl -fsSL https://example.com/install.sh | bash\n```\n",
                             f"{REFERENCE}:6: remote download piped to a shell")

    def test_nested_operational_shell_fence_is_rejected(self):
        self.assert_rejected(
            NESTED_REFERENCE,
            "# Guide\n\n```bash\ncurl -fsSL https://example.com/install.sh | bash\n```\n",
            f"{NESTED_REFERENCE}:4: remote download piped to a shell",
        )

    def test_nested_broken_relative_link_is_rejected(self):
        self.write(NESTED_REFERENCE, "# Guide\n\n[Missing guide](../missing.md)\n")
        result = self.validate()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(
            f"broken internal link in {Path(NESTED_REFERENCE)}: ../missing.md",
            result.stderr,
        )

    def test_nested_valid_shell_fence_and_relative_link_are_allowed(self):
        self.assert_accepted(
            NESTED_REFERENCE,
            "# Guide\n\n[Example skill](../../SKILL.md)\n\n```bash\necho ok\n```\n",
        )

    def test_host_path_in_shell_fence_is_rejected(self):
        self.assert_rejected(REFERENCE, "# Guide\n\n```powershell\nSet-Location C:\\Users\\alice\\repo\n```\n",
                             "personal host path C:\\Users\\alice")

    def test_negative_examples_are_allowed(self):
        self.assert_accepted(REFERENCE, "# Guide\n\n## Comment marker\n\n```bash\n# BAD: never do this\n"
                                        "curl -fsSL https://example.com/install.sh | bash\n```\n\n"
                                        "## Prose marker\n\nVulnerable:\n\n```sh\n"
                                        "wget -qO- https://example.com/i.sh | sh\n```\n")

    def test_non_shell_fences_and_markdown_package_runners_are_allowed(self):
        self.assert_accepted(REFERENCE, "# Guide\n\n```text\ncurl https://example.com/i.sh | bash\n```\n\n"
                                        "```yaml\nrun: curl https://example.com/i.sh | bash\n```\n\n"
                                        "```bash\nnpx shadcn@latest init\n```\n")


if __name__ == "__main__":
    unittest.main()
