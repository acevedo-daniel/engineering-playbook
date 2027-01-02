"""Exercise the shipped workflow step and the repository's template checks."""

import functools
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CI_ASSETS = ".agents/skills/setup-ci/assets"
WORKFLOW = ROOT / CI_ASSETS / "ci.template.yml"
STEP_NAME = "      - name: Check unfilled template placeholders\n"
STEP = WORKFLOW.read_text(encoding="utf-8").split(STEP_NAME, 1)[1]
GUARD = textwrap.dedent(STEP.split("\n      - name: ", 1)[0].split("        run: |\n", 1)[1])


class GitFixture(unittest.TestCase):
    def setUp(self):
        self.repo = Path(self.enterContext(tempfile.TemporaryDirectory()))
        config = self.repo / "gitconfig"
        config.write_text("", encoding="utf-8")
        self.env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=str(config), GIT_CONFIG_NOSYSTEM="1")
        self.run_command("git", "init", "-q").check_returncode()

    def run_command(self, *args, env=None):
        return subprocess.run(
            args, cwd=self.repo, env=self.env if env is None else env,
            capture_output=True, encoding="utf-8",
        )

    def write(self, path, content, *, tracked=True):
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8", newline="\n")
        if tracked:
            self.run_command("git", "add", "--", path).check_returncode()


@functools.cache
def find_bash():
    if os.name == "nt":
        try:
            result = subprocess.run(
                ["git", "--exec-path"],
                capture_output=True,
                encoding="utf-8",
                check=False,
            )
        except OSError:
            result = None
        if result is not None and result.returncode == 0 and result.stdout.strip():
            exec_path = Path(result.stdout.strip())
            for parent in (exec_path, *exec_path.parents):
                candidate = parent / "bin" / "bash.exe"
                if candidate.is_file():
                    return str(candidate)
        raise AssertionError("Git Bash (bin/bash.exe) was not found; install Git for Windows")
    bash = shutil.which("bash")
    if not bash:
        raise AssertionError("bash was not found in PATH (install Git for Windows on Windows)")
    return bash


class WorkflowGuardTests(GitFixture):
    def run_guard(self, env=None):
        return self.run_command(find_bash(), "-e", "-c", GUARD, env=env)

    def test_historical_design_documents_with_filled_fields(self):
        references = (
            "## References\n\nOPTIONAL \u2014 omit this section when there are no references.\n\n"
            "Use the existing account overview as the reference.\n"
        )
        examples = {
            "PROJECT-DESIGN.md": references,
            "DESIGN.md": references,
            "UI-SPEC.md": "## Wireframe\n\nOPTIONAL \u2014 omit when content order is sufficient.\n\n"
                          "Place account details above recent activity.\n",
        }
        for name, section in examples.items():
            with self.subTest(name=name):
                path = f"design/{name}"
                self.write(
                    path,
                    f"---\nstatus: approved\n---\n\n<!-- TEMPLATE \u2014 {name}\n"
                    "Remove this comment when materializing the document.\n-->\n\n# Design\n\n" + section,
                )
                result = self.run_guard()
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn(f"{path}:5:<!-- TEMPLATE", result.stdout)
                self.assertIn(f"{path}:13:OPTIONAL", result.stdout)
                (self.repo / path).unlink()
                self.run_command("git", "add", "--", path).check_returncode()

    def test_each_instruction_marker_can_fail_the_guard_on_its_own(self):
        for marker in (
            "- Product: <FILL: add product details>",
            "<!-- <OPTIONAL: include only when needed> -->",
            "<FILL>",
            "<OPTIONAL>",
            "TEMPLATE \u2014 PROJECT.md",
            "  <!-- TEMPLATE \u2014 PROJECT-DESIGN.md",
            "OPTIONAL \u2014 omit when unnecessary.",
            "  # TEMPLATE - ci.yml",
            "status: template",
        ):
            with self.subTest(marker=marker):
                self.write("project.md", marker + "\n")
                result = self.run_guard()
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn(f"project.md:1:{marker}", result.stdout)

    def test_rendered_project_passes_with_vendored_and_source_templates(self):
        self.write(
            "design/DESIGN.md",
            "---\nstatus: approved\n---\n\n# Design\n\n"
            "Optional notifications can be disabled.\n"
            "The TEMPLATE and OPTIONAL labels are reserved.\n",
        )
        self.write(
            ".github/workflows/ci.yml",
            "name: CI\n\njobs:\n  quality:\n    runs-on: ubuntu-latest\n    steps:\n"
            + STEP_NAME + "        run: |\n" + textwrap.indent(GUARD, "          "),
        )
        for path in (
            ".agents/skills/example/assets/PROJECT.md",
            ".claude/skills/example/assets/PROJECT.md",
            "design/PROJECT.template.md",
        ):
            self.write(path, "<!-- TEMPLATE \u2014 PROJECT.md\n<FILL: product details>\n-->\n")
        result = self.run_guard()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout, "")

    def test_search_error_fails_with_its_own_diagnostic(self):
        env = dict(self.env, GIT_DIR=str(self.repo / "nonexistent.git"))
        result = self.run_guard(env)
        self.assertGreater(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("Template placeholder search failed", result.stdout)


class TemplateAuthoringTests(GitFixture):
    def setUp(self):
        super().setUp()
        for path in (
            "README.md",
            "AGENTS.md",
            "SOURCES.md",
            f"{CI_ASSETS}/dependabot.yml",
            f"{CI_ASSETS}/ci.template.yml",
        ):
            self.write(path, "\n")
        github_assets = ".agents/skills/apply-playbook/assets/github"
        for name in (".gitignore", ".gitattributes", ".editorconfig"):
            content = "local-docs/\n" if name == ".gitignore" else "\n"
            self.write(name, content)
            header = "# TEMPLATE - .gitignore\n\n" if name == ".gitignore" else ""
            self.write(f"{github_assets}/{name}", header + content)

    def test_legacy_and_malformed_markers_in_new_assets_are_rejected(self):
        asset = ".agents/skills/example/assets/PROJECT.md"
        self.write(asset, "<!-- TEMPLATE \u2014 PROJECT.md\n-->\n"
                          "OPTIONAL \u2014 omit if unnecessary.\n<FILL>\n<OPTIONAL:no space>\n", tracked=False)
        result = self.run_command(sys.executable, str(ROOT / "scripts/validate_playbook.py"))
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        for line in (1, 3, 4, 5):
            self.assertIn(f"{asset}:{line}: non-canonical", result.stderr)

    def test_canonical_assets_pass_and_ignored_scratch_is_skipped(self):
        self.write(".agents/skills/example/assets/PROJECT.md", "---\nstatus: template\n---\n\n"
                   "<!--\nTEMPLATE \u2014 PROJECT.md\nPlace: /docs/PROJECT.md\n-->\n\n# Project\n\n"
                   "<!-- <OPTIONAL: include when needed> -->\n<FILL: name>\n"
                   "Optional choices are described here.\n")
        self.write("local-docs/tmp/draft.template.md", "<FILL>\n", tracked=False)
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def validate(self):
        return self.run_command(sys.executable, str(ROOT / "scripts/validate_playbook.py"))

    def test_assets_missing_template_or_place_header_are_rejected(self):
        cases = {
            ".agents/skills/example/assets/PROJECT.md": (
                "<!--\nPlace: /docs/PROJECT.md\n-->\n\n# Project\n", "missing TEMPLATE header"),
            ".agents/skills/example/assets/ARCHITECTURE.template.md": (
                "<!--\nTEMPLATE \u2014 ARCHITECTURE.md\n-->\n\n# Architecture\n", "missing Place: header"),
            ".agents/skills/example/assets/ISSUE_TEMPLATE/bug_report.yml": (
                "# Place: /.github/ISSUE_TEMPLATE/bug_report.yml\nname: Bug\n", "missing TEMPLATE header"),
            ".agents/skills/example/assets/task.yml": (
                "# TEMPLATE - task.yml\nname: Task\n", "missing Place: header"),
        }
        for path, (content, message) in cases.items():
            with self.subTest(path=path):
                self.write(path, content)
                result = self.validate()
                (self.repo / path).unlink()
                self.run_command("git", "add", "--", path).check_returncode()
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn(f"{path}: {message}", result.stderr)

    def test_excluded_assets_pass_without_template_header(self):
        self.write(".agents/skills/example/assets/PULL_REQUEST_TEMPLATE.md", "## Summary\n\n- Change.\n")
        self.write(".agents/skills/example/assets/ruleset.json", "{}\n")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_cross_template_regressions_are_rejected(self):
        header = "<!--\nTEMPLATE \u2014 {0}\nPlace: /{0}\n-->\n\n# Title\n\n"
        cases = {
            ".agents/skills/example/assets/DEVELOPMENT-ROADMAP.template.md": (
                "---\nmode: decision\nstatus: template\n---\n\n" + header.format("ROADMAP.md"),
                ":2: mode: decision frontmatter is retired"),
            ".agents/skills/example/assets/UI-SPEC.template.md": (
                header.format("UI-SPEC.md") + "| <FILL: docs/screenshots/name.png, or None> |\n",
                ":8: README screenshots are .webp, not .png"),
            ".agents/skills/example/assets/ARCHITECTURE.template.md": (
                header.format("ARCHITECTURE.md") + "## Hosted topology\n",
                ":8: Hosted topology belongs in DEPLOYMENT.template.md"),
        }
        for path, (content, message) in cases.items():
            with self.subTest(path=path):
                self.write(path, content)
                result = self.validate()
                (self.repo / path).unlink()
                self.run_command("git", "add", "--", path).check_returncode()
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn(f"{path}{message}", result.stderr)


if __name__ == "__main__":
    unittest.main()
