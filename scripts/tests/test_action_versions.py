"""Tests for the pinned-version drift check. Release lookups are replaced; nothing queries GitHub."""

import contextlib
import importlib.util
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "check_action_versions.py"
SPEC = importlib.util.spec_from_file_location("check_action_versions", SCRIPT)
drift = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(drift)
WORKFLOW = Path(".github/workflows/ci.yml")


class PinnedVersionTest(unittest.TestCase):
    def check(self, tags, workflow="- uses: actions/checkout@v7\n- run: npm install playwright@1.66.0\n"):
        previous = Path.cwd()
        with tempfile.TemporaryDirectory() as directory:
            os.chdir(directory)
            try:
                WORKFLOW.parent.mkdir(parents=True)
                WORKFLOW.write_text(workflow, encoding="utf-8")
                output = io.StringIO()
                with mock.patch.object(drift, "list_tracked_files", return_value=[WORKFLOW]), \
                        mock.patch.object(drift, "fetch_latest_tag", side_effect=lambda name: tags[name]), \
                        contextlib.redirect_stdout(output):
                    return drift.main(), output.getvalue()
            finally:
                os.chdir(previous)

    def test_patch_releases_are_current(self):
        code, output = self.check({"actions/checkout": ("v7.2.0", None), "microsoft/playwright": ("v1.66.1", None)})
        self.assertEqual((code, output), (0, "ok: 1 actions and 1 Playwright pins current\n"))

    def test_newer_versions_are_outdated(self):
        code, output = self.check({"actions/checkout": ("v8.0.0", None), "microsoft/playwright": ("v1.67.0", None)})
        self.assertEqual(code, 1, output)
        self.assertIn("OUTDATED .github/workflows/ci.yml:1 actions/checkout@v7 (latest v8)", output)
        self.assertIn("OUTDATED .github/workflows/ci.yml:2 playwright@1.66 (latest 1.67", output)

    def test_failed_lookup_is_unverified(self):
        code, output = self.check({"actions/checkout": ("v7", None), "microsoft/playwright": (None, "HTTP 502")})
        self.assertEqual(code, 2, output)
        self.assertIn("UNVERIFIED playwright: HTTP 502", output)

    def test_third_party_full_tag_uses_reference(self):
        workflow = "- uses: astral-sh/setup-uv@v10.4.2\n"
        code, output = self.check({"astral-sh/setup-uv": ("v10.5.0", None)}, workflow=workflow)
        self.assertEqual((code, output), (0, "ok: 1 actions and 0 Playwright pins current\n"))

        code, output = self.check({"astral-sh/setup-uv": ("v11.0.0", None)}, workflow=workflow)
        self.assertEqual(code, 1, output)
        self.assertIn("OUTDATED .github/workflows/ci.yml:1 astral-sh/setup-uv@v10.4.2 (latest v11)", output)

    def test_bare_actions_reference_outside_uses_line(self):
        workflow = "Pin actions/checkout@v7 in workflow templates.\n"
        code, output = self.check({"actions/checkout": ("v8.0.0", None)}, workflow=workflow)
        self.assertEqual(code, 1, output)
        self.assertIn("OUTDATED .github/workflows/ci.yml:1 actions/checkout@v7 (latest v8)", output)


if __name__ == "__main__":
    unittest.main()
