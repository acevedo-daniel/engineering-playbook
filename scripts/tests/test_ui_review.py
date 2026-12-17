"""Exercise the build-ui review evidence checker, and optionally the capture helper in a real browser.

Offline cases run under unittest discovery. The browser smoke test is opt-in:

  python scripts/tests/test_ui_review.py --browser-smoke [--output DIR]

It needs Node.js and a Playwright package with an installed Chromium. Set
PLAYWRIGHT_MODULE to a Playwright package directory when `playwright` does not
resolve from the repository. A missing browser exits 2 and is reported, never
replaced by fixtures.
"""

import argparse
import functools
import hashlib
import http.server
import json
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / ".agents" / "skills" / "build-ui" / "scripts"
CHECKER = SCRIPTS / "check_ui_review.py"
HELPER = SCRIPTS / "capture_ui_review.mjs"
sys.path.insert(0, str(SCRIPTS))
import check_ui_review as checker  # noqa: E402

PNG = b"\x89PNG\r\n\x1a\n"
VIEWPORTS = ((390, 844), (768, 1024), (1440, 900))
FORM_STATES = ["populated", "loading", "empty", "error", "validation"]


class Evidence:
    """Writes a review directory with one capture and record per cell."""

    def __init__(self, root, run_id="run-1"):
        self.root = Path(root)
        self.run_id = run_id
        self.records = []
        self.views = []

    def declare(self, view, states, schemes, **extra):
        self.views.append({"view": view, "states": states, "schemes": schemes, **extra})

    def capture(self, view, state, width, height, scheme, **overrides):
        path = f"{view}/{state}/{width}-{scheme}.png"
        data = PNG + f"{self.run_id}:{path}".encode()
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        record = {
            "run_id": self.run_id, "view": view, "state": state,
            "viewport": {"width": width, "height": height}, "scheme": scheme, "path": path,
            "sha256": hashlib.sha256(data).hexdigest(),
            "ready": {"signal": f"[data-state={state}]", "met": True},
            "observed": {"scheme": scheme, "width": width},
            "overflow": {"scroll_width": width, "client_width": width},
            "failed_resources": [], "out_of_bounds": [], "browser_errors": [],
            "page_errors": [], "a11y": {"status": "ran", "violations": []},
        }
        record.update(overrides)
        self.records.append(record)
        return record

    def capture_all(self):
        for view in self.views:
            for state in view["states"]:
                for width, height in VIEWPORTS:
                    for scheme in view["schemes"]:
                        self.capture(view["view"], state, width, height, scheme)

    def expected(self):
        return {"run_id": self.run_id, "views": self.views}

    def observed(self):
        return {"run_id": self.run_id, "records": self.records}

    def check(self):
        return checker.check(self.expected(), self.observed(), self.root)


class CheckerTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.evidence = Evidence(self.root)

    def form(self):
        self.evidence.declare("signup", FORM_STATES, ["light", "dark"])
        self.evidence.capture_all()

    def problems(self):
        return self.evidence.check()[3]

    def assert_rejected(self, fragment):
        problems = self.problems()
        self.assertTrue(any(fragment in problem for problem in problems), problems)

    def test_five_state_form_in_two_schemes_needs_thirty_unique_captures(self):
        self.form()
        _, cells, status, problems, triage = self.evidence.check()
        self.assertEqual(len(cells), 30)
        self.assertEqual(len({record["path"] for record in self.evidence.records}), 30)
        self.assertEqual(problems, [])
        self.assertEqual(triage, [])
        self.assertTrue(all(value == "ok" for value in status.values()))

    def test_one_state_light_page_needs_three_captures(self):
        self.evidence.declare("about", ["populated"], ["light"])
        self.evidence.capture_all()
        _, cells, _, problems, _ = self.evidence.check()
        self.assertEqual((len(cells), problems), (3, []))

    def test_missing_state_is_rejected_per_cell(self):
        self.evidence.declare("signup", FORM_STATES, ["light", "dark"])
        for state in FORM_STATES:
            if state != "loading":
                for width, height in VIEWPORTS:
                    for scheme in ("light", "dark"):
                        self.evidence.capture("signup", state, width, height, scheme)
        missing = [problem for problem in self.problems() if problem.startswith("missing:")]
        self.assertEqual(len(missing), 6)
        self.assertTrue(all("/loading/" in problem for problem in missing))

    def test_duplicate_record_for_one_path_is_rejected(self):
        self.form()
        self.evidence.records.append(dict(self.evidence.records[0]))
        self.assert_rejected("duplicate")
        self.assert_rejected("reused: path")

    def test_one_image_reused_for_two_states_is_rejected(self):
        self.form()
        first, second = self.evidence.records[0], self.evidence.records[2]
        shutil.copyfile(self.root / first["path"], self.root / second["path"])
        second["sha256"] = first["sha256"]
        self.assert_rejected("reused: same image bytes")

    def test_file_changed_after_recording_is_stale(self):
        self.form()
        (self.root / self.evidence.records[5]["path"]).write_bytes(PNG + b"recaptured later")
        self.assert_rejected("changed after it was recorded")

    def test_records_from_another_run_are_stale(self):
        self.form()
        self.evidence.records[3]["run_id"] = "run-0"
        self.assert_rejected("stale: run 'run-0'")
        observed = self.evidence.observed()
        observed["run_id"] = "run-0"
        problems = checker.check(self.evidence.expected(), observed, self.root)[3]
        self.assertTrue(any(problem.startswith("stale: observed run") for problem in problems))

    def test_horizontal_page_overflow_is_rejected(self):
        self.form()
        self.evidence.records[0]["overflow"] = {"scroll_width": 452, "client_width": 390}
        self.assert_rejected("horizontal page overflow")

    def test_broken_image_and_font_are_rejected(self):
        self.form()
        self.evidence.records[1]["failed_resources"] = [
            {"type": "image", "url": "http://127.0.0.1/hero.png", "reason": "HTTP 404"},
            {"type": "font", "url": "Display", "reason": "font failed to load"},
        ]
        self.assert_rejected("broken image")
        self.assert_rejected("broken font")

    def test_intentional_vertical_scrolling_passes(self):
        self.evidence.declare("feed", ["populated"], ["light"])
        self.evidence.capture_all()
        for record in self.evidence.records:
            record["overflow"] = {"scroll_width": record["viewport"]["width"], "client_width": record["viewport"]["width"],
                                  "scroll_height": 6000}
        self.assertEqual(self.problems(), [])

    def test_unready_state_and_scheme_mismatch_are_rejected(self):
        self.form()
        self.evidence.records[0]["ready"] = {"signal": "#loading", "met": False, "error": "Timeout 10000ms exceeded"}
        self.evidence.records[1]["observed"] = {"scheme": "light", "width": 390}
        self.assert_rejected("not ready: signal '#loading'")
        self.assert_rejected("scheme mismatch")

    def test_path_outside_root_or_for_another_cell_is_rejected(self):
        self.form()
        self.evidence.records[0]["path"] = "../outside.png"
        self.evidence.records[1]["path"] = "signup/error/390-dark.png"
        self.assert_rejected("invalid path '../outside.png'")
        self.assert_rejected("does not match its cell")

    def test_undeclared_cell_is_rejected(self):
        self.form()
        self.evidence.capture("signup", "success", 390, 844, "light")
        self.assert_rejected("unexpected cell")

    def triage(self):
        return self.evidence.check()[4]

    def test_unexpected_console_error_is_rejected_and_allowed_one_is_triaged(self):
        self.evidence.declare("signup", FORM_STATES, ["light", "dark"],
                              allowed_console_errors={"error": ["status of 503"]})
        self.evidence.capture_all()
        error = next(r for r in self.evidence.records if r["state"] == "error")
        error["browser_errors"] = ["Failed to load resource: the server responded with a status of 503"]
        self.assertEqual(self.problems(), [])
        self.assertEqual(sum("allowed console error: Failed to load resource" in line for line in self.triage()), 1)
        populated = self.evidence.records[0]
        populated["browser_errors"] = ["Failed to load resource: the server responded with a status of 503"]
        self.assert_rejected("console error: Failed to load resource")

    def test_star_pattern_allows_a_console_error_in_every_state_and_keeps_it_listed(self):
        self.evidence.declare("signup", FORM_STATES, ["light"], allowed_console_errors={"*": ["analytics blocked"]})
        self.evidence.capture_all()
        for record in self.evidence.records:
            record["browser_errors"] = ["analytics blocked by client"]
        self.assertEqual(self.problems(), [])
        self.assertEqual(sum("allowed console error" in line for line in self.triage()), len(self.evidence.records))

    def test_invalid_allowed_console_errors_exit_2(self):
        for allowed in ({"success": ["503"]}, {"error": []}, {"error": [""]}, ["503"]):
            with self.subTest(allowed=allowed):
                evidence = Evidence(self.root)
                evidence.declare("signup", FORM_STATES, ["light"], allowed_console_errors=allowed)
                with self.assertRaises(checker.InputError):
                    evidence.check()
                expected = self.root / "expected-invalid.json"
                observed = self.root / "observed-invalid.json"
                expected.write_text(json.dumps(evidence.expected()), encoding="utf-8")
                observed.write_text(json.dumps(evidence.observed()), encoding="utf-8")
                result = subprocess.run([sys.executable, str(CHECKER), "--expected", str(expected), "--observed",
                                         str(observed), "--root", str(self.root)], capture_output=True,
                                        encoding="utf-8")
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)

    def test_page_errors_are_rejected_and_absent_ones_are_triaged_once_per_view(self):
        self.form()
        self.evidence.records[0]["page_errors"] = ["TypeError: x is undefined"]
        self.assert_rejected("page error: TypeError: x is undefined")
        self.evidence.records[0]["page_errors"] = "TypeError"
        self.assert_rejected("page_errors is not a list")
        self.evidence.records[0]["page_errors"] = []
        for record in self.evidence.records[:4]:
            del record["page_errors"]
        self.assertEqual(self.problems(), [])
        self.assertEqual([line for line in self.triage() if "page errors not recorded" in line],
                         ["page errors not recorded for 4 captures of signup"])

    def test_accessibility_impacts_errors_and_missing_scans(self):
        self.form()
        records = self.evidence.records
        records[0]["a11y"] = {"status": "ran", "violations": [
            {"id": "color-contrast", "impact": "serious", "help": "Contrast", "nodes": 3},
            {"id": "button-name", "impact": "critical", "help": "Name", "nodes": 1},
            {"id": "region", "impact": "moderate", "help": "Landmarks", "nodes": 2},
            {"id": "list", "impact": "minor", "help": "Lists", "nodes": 1}]}
        records[1]["a11y"] = {"status": "error", "error": "axe failed to inject", "violations": []}
        records[2]["a11y"] = {"status": "skipped", "violations": []}
        del records[3]["a11y"]
        records[4]["a11y"] = {"status": "unknown"}
        problems, triage = self.problems(), self.triage()
        for fragment in ("accessibility serious: color-contrast (3 nodes)", "accessibility critical: button-name (1 nodes)",
                         "accessibility scan failed: axe failed to inject", "a11y not recorded"):
            self.assertTrue(any(fragment in line for line in problems), (fragment, problems))
        for fragment in ("moderate", "minor"):
            self.assertFalse(any(f"accessibility {fragment}" in line for line in problems), problems)
            self.assertTrue(any(f"accessibility {fragment}" in line for line in triage), triage)
        self.assertEqual([line for line in triage if "accessibility scan not run" in line],
                         ["accessibility scan not run for 2 captures of signup: check contrast and semantics manually"])

    def test_image_dimensions_and_out_of_bounds_controls_are_triage(self):
        self.form()
        self.evidence.records[0]["images_without_dimensions"] = {
            "count": 2, "examples": ["http://127.0.0.1/hero.png", "http://127.0.0.1/logo.svg"]}
        self.evidence.records[1]["out_of_bounds"] = [{"control": "button \"Next\"", "left": 380, "right": 420}]
        self.assertTrue(all("images_without_dimensions" not in record for record in self.evidence.records[2:]))
        problems, triage = self.problems(), self.triage()
        self.assertEqual(problems, [])
        self.assertEqual(len(triage), 2, triage)
        self.assertIn("images without width or height: 2", triage[0])
        self.assertIn("control outside the viewport", triage[1])

    def test_command_line_exit_codes_and_report(self):
        self.form()
        expected, observed = self.root / "expected.json", self.root / "observed.json"
        expected.write_text(json.dumps(self.evidence.expected()), encoding="utf-8")
        observed.write_text(json.dumps(self.evidence.observed()), encoding="utf-8")

        def run(*extra):
            return subprocess.run([sys.executable, str(CHECKER), "--expected", str(expected), "--observed",
                                   str(observed), "--root", str(self.root), *extra],
                                  capture_output=True, encoding="utf-8")

        passed = run()
        self.assertEqual(passed.returncode, 0, passed.stdout + passed.stderr)
        self.assertIn("signup: 30/30 captures accepted", passed.stdout)
        self.evidence.records.pop()
        observed.write_text(json.dumps(self.evidence.observed()), encoding="utf-8")
        failed = run("--json")
        self.assertEqual(failed.returncode, 1)
        self.assertFalse(json.loads(failed.stdout)["complete"])
        expected.write_text("{\"views\": []}", encoding="utf-8")
        self.assertEqual(run().returncode, 2)

    @unittest.skipUnless(shutil.which("node"), "Node.js is not installed")
    def test_capture_helper_parses(self):
        result = subprocess.run(["node", "--check", str(HELPER)], capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)


# Browser smoke ---------------------------------------------------------------

SMOKE_PAGE = """<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Orders</title>
<link rel="icon" href="data:,">
<style>
  :root { --bg: #ffffff; --fg: #1f2328; --muted: #f3f4f6; --danger: #b42318; }
  [data-theme=dark] { --bg: #16181d; --fg: #e6e8eb; --muted: #23262d; --danger: #ff8a80; }
  body { margin: 0; font: 16px/1.5 system-ui, sans-serif; background: var(--bg); color: var(--fg); }
  main { max-width: 960px; margin: 0 auto; padding: 24px 16px; }
  header { display: flex; justify-content: space-between; align-items: center; gap: 12px; }
  button { font: inherit; padding: 8px 14px; border: 1px solid currentColor; border-radius: 6px;
           background: var(--muted); color: var(--fg); }
  .scroller { overflow-x: auto; margin: 24px 0; }
  table { width: 1100px; border-collapse: collapse; }
  td, th { border: 1px solid var(--muted); padding: 6px 10px; text-align: left; }
  #error { color: var(--danger); }
  .tall { height: 1800px; background: linear-gradient(var(--muted), var(--bg)); }
</style>
</head>
<body>
<main>
  <header><h1>Orders</h1><button id="theme" type="button">Toggle theme</button></header>
  <section id="status" aria-live="polite"></section>
  <div class="scroller"><table><tr><th>Order</th><th>Customer</th><th>Total</th><th>Status</th>
    <th><button type="button">Export</button></th></tr></table></div>
  <img src="/logo.svg" alt="Store logo" width="48" height="48">
  <div class="tall"></div>
</main>
<script>
  const root = document.documentElement;
  document.getElementById("theme").addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  });
  const status = document.getElementById("status");
  status.innerHTML = '<p id="loading" role="status">Loading orders</p>';
  fetch("/api/orders").then((response) => {
    if (!response.ok) throw new Error("HTTP " + response.status);
    return response.json();
  }).then((orders) => {
    status.innerHTML = '<ul id="orders">' + orders.map((order) => "<li>" + order + "</li>").join("") + "</ul>";
  }).catch(() => {
    status.innerHTML = '<div id="error" role="alert"><p>Orders could not load.</p>' +
      '<button type="button">Retry</button></div>';
  });
</script>
</body>
</html>
"""

SMOKE_DEFECTS = """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Defects</title></head>
<body style="margin: 0; font: 16px system-ui, sans-serif">
<p id="ready">Known defects for the checker</p>
<img src="/missing.png" alt="Missing product photo" width="120" height="80">
<div style="width: 600px; background: #ddd">Fixed-width banner wider than a phone</div>
<button type="button" style="margin-left: 420px">Next</button>
<img src="/logo.svg" alt="Logo without size">
<script>throw new Error("smoke defect: uncaught")</script>
</body>
</html>
"""

SMOKE_LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="24" r="20" fill="#4f6bed"/></svg>\n'

SMOKE_RUNNER = r"""
import { existsSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const [helperPath, expectedPath, observedPath, root, url, defectsExpectedPath, defectsObservedPath] =
  process.argv.slice(2);
const target = process.env.PLAYWRIGHT_MODULE || "playwright";
let playwright;
try {
  playwright = await import(existsSync(target) ? pathToFileURL(join(target, "index.mjs")).href : target);
} catch (error) {
  console.error(`playwright not found (${target}): ${error.message}`);
  process.exit(3);
}
const { captureUiReview, writeObserved } = await import(pathToFileURL(helperPath).href);
const expected = JSON.parse(await readFile(expectedPath, "utf8"));
let browser;
try {
  browser = await playwright.chromium.launch();
} catch (error) {
  console.error(`browser not available: ${error.message.split("\n")[0]}`);
  process.exit(3);
}
const page = await browser.newPage();
const EVENTS = ["console", "pageerror", "requestfailed", "response"];
if (typeof page.listenerCount !== "function") {
  console.error("page.listenerCount is not available in this Playwright");
  process.exit(4);
}
const counts = () => EVENTS.map((event) => page.listenerCount(event)).join(",");
const baseline = counts();
const assertDetached = (label) => {
  if (counts() !== baseline) {
    console.error(`listeners leaked after ${label}: ${baseline} before, ${counts()} after`);
    process.exit(1);
  }
};
// Deterministic stub, not axe-core: it proves the hook runs and its result is recorded.
const a11yStub = (violations) => async () => ({ violations });
const orders = (route) => route.fulfill({ json: ["A-1001 Ana Ruiz 42.00", "A-1002 Leo Park 18.50"] });
const open = async (handler) => {
  await page.unrouteAll({ behavior: "ignoreErrors" });
  await page.route("**/api/orders", handler);
  await page.goto(url, { waitUntil: "domcontentloaded" });
};
const states = {
  populated: { setup: () => open(orders), ready: page.getByRole("list") },
  loading: {
    // Hold the orders response until the capture is saved, then release it.
    setup: async () => {
      let release;
      const held = new Promise((resolve) => { release = resolve; });
      await open(async (route) => { await held; await orders(route).catch(() => {}); });
      return () => release();
    },
    ready: "#loading",
  },
  error: { setup: () => open((route) => route.fulfill({ status: 503, body: "unavailable" })), ready: "#error" },
};
const records = await captureUiReview({
  page, expected, view: "orders", root, states,
  theme: async ({ page: current, scheme }) => {
    if ((await current.locator("html").getAttribute("data-theme")) !== scheme) await current.click("#theme");
  },
  readScheme: (current) => current.locator("html").getAttribute("data-theme"),
  runA11y: a11yStub([]),
});
assertDetached("orders");
await writeObserved({ file: observedPath, runId: expected.run_id, records });
// Known defects: the same helper must record each defect the checker rejects or triages.
const openDefects = async () => {
  await page.unrouteAll({ behavior: "ignoreErrors" });
  await page.goto(new URL("defects.html", url).href, { waitUntil: "load" });
};
const defectsExpected = JSON.parse(await readFile(defectsExpectedPath, "utf8"));
const defects = await captureUiReview({
  page, expected: defectsExpected, view: "defects", root,
  states: {
    broken: { setup: openDefects, ready: "#ready" },
    stuck: { setup: openDefects, ready: "#never-present" },
  },
  runA11y: a11yStub([{ id: "color-contrast", impact: "serious", help: "Smoke stub", nodes: [{}] }]),
  maxWait: 1500,
});
assertDetached("defects");
await writeObserved({ file: defectsObservedPath, runId: defectsExpected.run_id, records: defects });
await browser.close();
console.log(`captured ${records.length} cells`);
"""


def browser_smoke(output):
    node = shutil.which("node")
    if not node:
        print("browser smoke not run: Node.js is not installed", file=sys.stderr)
        return 2
    run_id = time.strftime("smoke-%Y%m%dT%H%M%S")
    output = Path(output).resolve() / run_id
    site = output / "site"
    site.mkdir(parents=True)
    (site / "index.html").write_text(SMOKE_PAGE, encoding="utf-8", newline="\n")
    (site / "defects.html").write_text(SMOKE_DEFECTS, encoding="utf-8", newline="\n")
    (site / "logo.svg").write_text(SMOKE_LOGO, encoding="utf-8", newline="\n")
    root = output / "ui-review"
    root.mkdir()
    expected = output / "expected.json"
    observed = output / "observed.json"
    defects_expected = output / "defects-expected.json"
    defects_observed = output / "defects-observed.json"
    defects_expected.write_text(json.dumps({"run_id": run_id + "-defects", "views": [
        {"view": "defects", "states": ["broken", "stuck"], "schemes": ["light"], "viewports": [[390, 844]]}]}),
        encoding="utf-8")
    runner = output / "run_smoke.mjs"
    runner.write_text(SMOKE_RUNNER, encoding="utf-8", newline="\n")
    expected.write_text(json.dumps({"run_id": run_id, "views": [
        {"view": "orders", "states": ["populated", "loading", "error"], "schemes": ["light", "dark"],
         "allowed_console_errors": {"error": ["status of 503"]}}]}, indent=2),
        encoding="utf-8")
    handler = functools.partial(QuietHandler, directory=str(site))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/index.html"
        result = subprocess.run([node, str(runner), str(HELPER), str(expected), str(observed), str(root), url,
                                 str(defects_expected), str(defects_observed)],
                                capture_output=True, encoding="utf-8", timeout=600)
    finally:
        server.shutdown()
        server.server_close()
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    if result.returncode == 4:
        print("browser smoke blocked: page.listenerCount is unavailable in the installed Playwright",
              file=sys.stderr)
        return 1
    if result.returncode == 3:
        print("browser smoke not run: the browser is unavailable (see above)", file=sys.stderr)
        return 2
    if result.returncode != 0:
        print(f"browser smoke failed: runner exited {result.returncode}", file=sys.stderr)
        return 1
    status = checker.main(["--expected", str(expected), "--observed", str(observed), "--root", str(root)])
    records = json.loads(observed.read_text(encoding="utf-8"))["records"]
    digests = {(record["state"], record["viewport"]["width"], record["scheme"]): record["sha256"] for record in records}
    distinct = all(digests.get(("loading", w, s)) != digests.get(("error", w, s))
                   for w, _ in VIEWPORTS for s in ("light", "dark"))
    if not distinct:
        print("browser smoke failed: loading and error captures are identical", file=sys.stderr)
    _, _, _, problems, triage = checker.check(json.loads(defects_expected.read_text(encoding="utf-8")),
                                              json.loads(defects_observed.read_text(encoding="utf-8")), root)
    print("\nKnown-defect page, which must be rejected:")
    for line in problems + triage:
        print(f"  {line}")
    rejected = ("page error", "accessibility serious", "horizontal page overflow", "broken image",
                "readiness not observed within maxWait")
    triaged = ("control outside the viewport", "images without width or height")
    uncaught = [text for text in rejected if not any(text in line for line in problems)] + \
        [text for text in triaged if not any(text in line for line in triage)]
    caught = not uncaught
    if not caught:
        print(f"browser smoke failed: the defect page did not report {', '.join(uncaught)}", file=sys.stderr)
    print("Open these captures to review them:")
    for state in ("loading", "error"):
        for width, _ in VIEWPORTS:
            print(f"  {root / 'orders' / state / f'{width}-light.png'}")
            print(f"  {root / 'orders' / state / f'{width}-dark.png'}")
    print(f"  {root / 'defects' / 'broken' / '390-light.png'}")
    return 0 if status == 0 and distinct and caught else 1


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UI review evidence tests")
    parser.add_argument("--browser-smoke", action="store_true", help="capture a local page in a real browser")
    parser.add_argument("--output", default=str(ROOT / "local-docs" / "tmp" / "ui-review-smoke"),
                        help="directory for smoke captures (default: local-docs/tmp/ui-review-smoke)")
    args, rest = parser.parse_known_args()
    if args.browser_smoke:
        sys.exit(browser_smoke(args.output))
    unittest.main(argv=[sys.argv[0], *rest])
