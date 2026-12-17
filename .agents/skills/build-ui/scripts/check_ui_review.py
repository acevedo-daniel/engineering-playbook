#!/usr/bin/env python3
"""Check UI review evidence against a declared state matrix.

Reads an expected matrix and the observed capture records, then reports a
coverage matrix and a diagnostic list. Uses the Python standard library only
and never changes a file.

  python check_ui_review.py --expected expected.json --observed observed.json --root REVIEW_DIR

Exit 0 when every expected cell has one valid, current, ready capture without
confirmed overflow, broken resources, page errors, unexpected console errors, or
serious accessibility violations; 1 when evidence is missing or rejected; 2 when
the inputs cannot be read. A pass is mechanical only: visual judgment
stays with the review.
"""

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path, PurePosixPath

DEFAULT_VIEWPORTS = ((390, 844), (768, 1024), (1440, 900))
SCHEMES = ("light", "dark")
SLUG = re.compile(r"[a-z0-9][a-z0-9-]*")
RUN_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,99}")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
TEXT_LIMIT = 200
OVERFLOW_TOLERANCE = 1
BLOCKING_IMPACTS = ("critical", "serious")
ALL_STATES = "*"


class InputError(Exception):
    """The expected matrix or observed records cannot be used."""


def read_json(path, label):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise InputError(f"{label}: cannot read {path}: {error}") from error


def short(text):
    text = " ".join(str(text).split())
    return text if len(text) <= TEXT_LIMIT else text[:TEXT_LIMIT - 3] + "..."


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def load_expected(data):
    if not isinstance(data, dict) or not isinstance(data.get("run_id"), str) \
            or not RUN_ID.fullmatch(data["run_id"]):
        raise InputError("expected: needs a run_id of letters, digits, '.', '_', ':' or '-'")
    views = data.get("views")
    if not isinstance(views, list) or not views:
        raise InputError("expected: views must be a non-empty list")
    cells, seen_views, allowances = [], set(), {}
    for index, view in enumerate(views):
        where = f"expected views[{index}]"
        if not isinstance(view, dict) or not isinstance(view.get("view"), str) or not SLUG.fullmatch(view["view"]):
            raise InputError(f"{where}: view must be a lowercase slug")
        if view["view"] in seen_views:
            raise InputError(f"{where}: view {view['view']!r} is declared twice")
        seen_views.add(view["view"])
        states, schemes = view.get("states"), view.get("schemes")
        viewports = view.get("viewports", [list(size) for size in DEFAULT_VIEWPORTS])
        if not isinstance(states, list) or not states or len(set(map(str, states))) != len(states) \
                or not all(isinstance(state, str) and SLUG.fullmatch(state) for state in states):
            raise InputError(f"{where}: states must be distinct lowercase slugs")
        if not isinstance(schemes, list) or not schemes or len(set(map(str, schemes))) != len(schemes) \
                or not all(scheme in SCHEMES for scheme in schemes):
            raise InputError(f"{where}: schemes must be distinct values from {', '.join(SCHEMES)}")
        if not isinstance(viewports, list) or not viewports or not all(
                isinstance(size, list) and len(size) == 2 and all(isinstance(n, int) and n > 0 for n in size)
                for size in viewports) or len({size[0] for size in viewports}) != len(viewports):
            raise InputError(f"{where}: viewports must be [width, height] pairs with distinct widths")
        allowed = view.get("allowed_console_errors", {})
        if not isinstance(allowed, dict) or not all(
                (key == ALL_STATES or key in states) and isinstance(patterns, list) and patterns
                and all(isinstance(pattern, str) and pattern for pattern in patterns)
                for key, patterns in allowed.items()):
            raise InputError(f"{where}: allowed_console_errors must map '*' or a declared state "
                             "to a non-empty list of non-empty strings")
        allowances[view["view"]] = allowed
        for state in states:
            for width, height in viewports:
                for scheme in schemes:
                    cells.append((view["view"], state, width, height, scheme))
    return data["run_id"], cells, allowances


def load_observed(data):
    if not isinstance(data, dict) or not isinstance(data.get("records"), list):
        raise InputError("observed: needs a records list")
    return data.get("run_id"), data["records"]


def console_problems(record, state, allowed):
    """Split console errors into rejections and allowed triage lines."""
    rejections, triage = [], []
    patterns = allowed.get(state, []) + allowed.get(ALL_STATES, [])
    for message in record.get("browser_errors") or []:
        if any(pattern in str(message) for pattern in patterns):
            triage.append(f"allowed console error: {short(message)}")
        else:
            rejections.append(f"console error: {short(message)}")
    return rejections, triage


def a11y_problems(record):
    """Return (rejections, triage, scanned) for the record's accessibility scan."""
    rejections, triage = [], []
    a11y = record.get("a11y")
    if a11y is None and "a11y" not in record:
        return rejections, triage, False
    status = a11y.get("status") if isinstance(a11y, dict) else None
    if status == "skipped":
        return rejections, triage, False
    if status == "error":
        rejections.append(f"accessibility scan failed: {short(a11y.get('error', 'unknown error'))}")
    elif status == "ran" and isinstance(a11y.get("violations"), list):
        for violation in a11y["violations"]:
            violation = violation if isinstance(violation, dict) else {"id": violation}
            impact = violation.get("impact") or "unknown"
            nodes = violation.get("nodes")
            text = (f"accessibility {short(impact)}: {short(violation.get('id', '?'))} "
                    f"({nodes if is_number(nodes) else '?'} nodes)")
            (rejections if impact in BLOCKING_IMPACTS else triage).append(text)
    else:
        rejections.append("a11y not recorded as ran with a violations list, skipped, or error")
    return rejections, triage, True


def record_problems(record, root, run_id, allowances=None):
    """Return (rejections, triage, cell, path, gaps) for one observed record.

    gaps names the diagnostics the record did not provide; check() reports them
    once per view.
    """
    rejections, triage, gaps = [], [], []
    if not isinstance(record, dict):
        return ["record is not an object"], [], None, None, gaps
    view, state, scheme = record.get("view"), record.get("state"), record.get("scheme")
    viewport = record.get("viewport") if isinstance(record.get("viewport"), dict) else {}
    width, height = viewport.get("width"), viewport.get("height")
    if not (isinstance(view, str) and SLUG.fullmatch(view) and isinstance(state, str) and SLUG.fullmatch(state)
            and scheme in SCHEMES and isinstance(width, int) and isinstance(height, int)):
        return ["invalid record: needs view, state, viewport {width, height} and scheme"], [], None, None, gaps
    cell = (view, state, width, height, scheme)
    if record.get("run_id") != run_id:
        rejections.append(f"stale: run {record.get('run_id')!r} is not the declared run {run_id!r}")
    raw = record.get("path")
    path = None
    if not isinstance(raw, str) or not raw or "\\" in raw or ":" in raw \
            or PurePosixPath(raw).is_absolute() or ".." in PurePosixPath(raw).parts:
        rejections.append(f"invalid path {raw!r}: must be relative to the review directory")
    else:
        expected_name = f"{view}/{state}/{width}-{scheme}.png"
        if raw != expected_name:
            rejections.append(f"path {raw!r} does not match its cell; expected {expected_name!r}")
        candidate = (root / raw).resolve()
        if not candidate.is_relative_to(root.resolve()):
            rejections.append(f"invalid path {raw!r}: resolves outside the review directory")
        elif not candidate.is_file():
            rejections.append(f"capture {raw!r} does not exist")
        else:
            path = raw
            data = candidate.read_bytes()
            if not data.startswith(PNG_SIGNATURE):
                rejections.append(f"capture {raw!r} is not a PNG file")
            digest = hashlib.sha256(data).hexdigest()
            if record.get("sha256") != digest:
                rejections.append(f"stale: {raw!r} changed after it was recorded (sha256 mismatch)")
    observed = record.get("observed") if isinstance(record.get("observed"), dict) else {}
    if observed.get("scheme") != scheme:
        rejections.append(f"scheme mismatch: page reported {observed.get('scheme')!r}, cell is {scheme!r}")
    if observed.get("state", state) != state:
        rejections.append(f"state mismatch: page reported {observed.get('state')!r}, cell is {state!r}")
    if observed.get("width") is not None and observed.get("width") != width:
        rejections.append(f"viewport mismatch: page width {observed.get('width')!r}, cell is {width}")
    ready = record.get("ready") if isinstance(record.get("ready"), dict) else {}
    if ready.get("met") is not True:
        detail = f": {short(ready['error'])}" if ready.get("error") else ""
        rejections.append(f"not ready: signal {short(ready.get('signal', 'undeclared'))!r} was not observed{detail}")
    overflow = record.get("overflow") if isinstance(record.get("overflow"), dict) else None
    if overflow is None or not is_number(overflow.get("scroll_width")) or not is_number(overflow.get("client_width")):
        rejections.append("overflow not measured: needs scroll_width and client_width")
    elif overflow["scroll_width"] > overflow["client_width"] + OVERFLOW_TOLERANCE:
        rejections.append(f"horizontal page overflow: document {overflow['scroll_width']}px wide "
                          f"in a {overflow['client_width']}px viewport")
    failed = record.get("failed_resources")
    if not isinstance(failed, list):
        rejections.append("failed_resources not recorded")
    else:
        for item in failed:
            item = item if isinstance(item, dict) else {"url": item}
            rejections.append(f"broken {short(item.get('type', 'resource'))}: "
                              f"{short(item.get('url', '?'))} ({short(item.get('reason', 'failed'))})")
    for control in record.get("out_of_bounds") or []:
        control = control if isinstance(control, dict) else {"control": control}
        triage.append(f"control outside the viewport: {short(control.get('control', '?'))} "
                      f"at {short(control.get('left', '?'))}..{short(control.get('right', '?'))}px")
    images = record.get("images_without_dimensions")
    if isinstance(images, dict) and is_number(images.get("count")) and images["count"] > 0:
        examples = images.get("examples") if isinstance(images.get("examples"), list) else []
        listed = f" ({', '.join(short(example) for example in examples[:3])})" if examples else ""
        triage.append(f"images without width or height: {images['count']}{listed}")
    if "page_errors" not in record:
        gaps.append("page_errors")
    elif not isinstance(record["page_errors"], list):
        rejections.append("page_errors is not a list")
    else:
        rejections.extend(f"page error: {short(message)}" for message in record["page_errors"])
    console_rejections, console_triage = console_problems(record, state, (allowances or {}).get(view, {}))
    rejections += console_rejections
    triage += console_triage
    a11y_rejections, a11y_triage, scanned = a11y_problems(record)
    rejections += a11y_rejections
    triage += a11y_triage
    if not scanned:
        gaps.append("a11y")
    return rejections, triage, cell, path, gaps


def check(expected_data, observed_data, root):
    run_id, cells, allowances = load_expected(expected_data)
    observed_run, records = load_observed(observed_data)
    root = Path(root)
    if not root.is_dir():
        raise InputError(f"root: {root} is not a directory")
    problems, triage = [], []
    if observed_run != run_id:
        problems.append(f"stale: observed run {observed_run!r} is not the declared run {run_id!r}")
    by_cell, by_path, by_hash = {}, {}, {}
    expected_cells = set(cells)
    status = {cell: "missing" for cell in cells}
    gap_counts = {}
    for index, record in enumerate(records):
        rejections, notes, cell, path, gaps = record_problems(record, root, run_id, allowances)
        for gap in gaps:
            counts = gap_counts.setdefault(cell[0], {})
            counts[gap] = counts.get(gap, 0) + 1
        label = f"record {index}" + (f" {cell[0]}/{cell[1]}/{cell[2]}-{cell[4]}" if cell else "")
        if cell is not None and cell not in expected_cells:
            rejections.append("unexpected cell: not in the declared matrix")
        if cell is not None and cell in by_cell:
            rejections.append(f"duplicate: cell already captured by record {by_cell[cell]}")
        if path is not None and path in by_path:
            rejections.append(f"reused: path already used by record {by_path[path]}")
        digest = record.get("sha256") if isinstance(record, dict) else None
        if path is not None and isinstance(digest, str) and digest in by_hash:
            rejections.append(f"reused: same image bytes as record {by_hash[digest]}")
        if cell is not None:
            by_cell.setdefault(cell, index)
        if path is not None:
            by_path.setdefault(path, index)
            if isinstance(digest, str):
                by_hash.setdefault(digest, index)
        problems.extend(f"{label}: {text}" for text in rejections)
        triage.extend(f"{label}: {text}" for text in notes)
        if cell in status:
            status[cell] = "rejected" if rejections or status[cell] != "missing" else "ok"
    for view, counts in gap_counts.items():
        if counts.get("page_errors"):
            triage.append(f"page errors not recorded for {counts['page_errors']} captures of {view}")
        if counts.get("a11y"):
            triage.append(f"accessibility scan not run for {counts['a11y']} captures of {view}: "
                          "check contrast and semantics manually")
    for cell, value in status.items():
        if value == "missing":
            problems.append(f"missing: {cell[0]}/{cell[1]}/{cell[2]}-{cell[4]}.png has no record")
    return run_id, cells, status, problems, triage


def render(run_id, cells, status, problems, triage):
    lines = [f"UI review evidence for run {run_id}"]
    views = []
    for cell in cells:
        if cell[0] not in views:
            views.append(cell[0])
    for view in views:
        mine = [cell for cell in cells if cell[0] == view]
        columns = []
        for cell in mine:
            if (cell[2], cell[4]) not in columns:
                columns.append((cell[2], cell[4]))
        states = []
        for cell in mine:
            if cell[1] not in states:
                states.append(cell[1])
        done = sum(1 for cell in mine if status[cell] == "ok")
        lines += ["", f"{view}: {done}/{len(mine)} captures accepted"]
        names = [f"{width}-{scheme}" for width, scheme in columns]
        first = max(len("state"), *(len(state) for state in states))
        widths = [max(len(name), len("rejected")) for name in names]
        lines.append("| " + " | ".join(["state".ljust(first)] + [n.ljust(w) for n, w in zip(names, widths)]) + " |")
        lines.append("| " + " | ".join(["-" * first] + ["-" * w for w in widths]) + " |")
        lookup = {(cell[1], cell[2], cell[4]): status[cell] for cell in mine}
        for state in states:
            row = [lookup[(state, width, scheme)].ljust(w) for (width, scheme), w in zip(columns, widths)]
            lines.append("| " + " | ".join([state.ljust(first)] + row) + " |")
    lines += ["", f"Rejected ({len(problems)}):"] + [f"- {text}" for text in problems or ["none"]]
    lines += ["", f"Triage ({len(triage)}):"] + [f"- {text}" for text in triage or ["none"]]
    accepted = sum(1 for value in status.values() if value == "ok")
    verdict = "complete" if not problems else "incomplete"
    lines += ["", f"Result: {verdict}, {accepted}/{len(cells)} captures accepted. "
                  "Open every capture for visual review; this check does not judge design."]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--expected", required=True, help="declared matrix JSON")
    parser.add_argument("--observed", required=True, help="observed capture records JSON")
    parser.add_argument("--root", required=True, help="review directory that holds the captures")
    parser.add_argument("--json", action="store_true", help="print a JSON report instead of text")
    args = parser.parse_args(argv)
    try:
        run_id, cells, status, problems, triage = check(
            read_json(args.expected, "expected"), read_json(args.observed, "observed"), args.root)
    except InputError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps({
            "run_id": run_id,
            "complete": not problems,
            "cells": [{"view": c[0], "state": c[1], "width": c[2], "height": c[3], "scheme": c[4],
                       "status": status[c]} for c in cells],
            "rejected": problems,
            "triage": triage,
        }, indent=2))
    else:
        print(render(run_id, cells, status, problems, triage))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
