# Visual review

Capture each reachable state at every supported review width and color scheme. Record the state trigger and observable readiness condition. Treat missing evidence as incomplete review.

## Evidence matrix

- States: the view's rows in UI-SPEC › States. Without a UI-SPEC, use populated plus loading, empty, and error for each data request the view makes, and validation where it takes input. Never invent a business scenario to fill the matrix.
- Widths: 390x844, 768x1024, and 1440x900.
- Schemes: every color scheme the product supports, switched through the real in-app toggle when the product has one.
- Paths: `local-docs/tmp/ui-review/<view>/<state>/<width>-<scheme>.png`, one capture per cell. A form with five reachable states in light and dark needs 30 captures; a one-state, light-only page needs 3.

Trigger each state with deterministic demo data and the project's existing test setup. For loading, hold the relevant response until every capture of that state is taken. Wait for the observable Ready when signal, never a fixed delay. In review-only mode, change no project source: keep capture scripts and temporary setup under `local-docs/tmp/`.

Report the matrix with one row per state:

| State ID   | Trigger                        | Ready when                    | Captures                 |
| ---------- | ------------------------------ | ----------------------------- | ------------------------ |
| State name | Setup or fixture actually used | Signal observed before saving | Paths, or missing: cause |

A state that cannot be triggered, a Ready when signal that never appears, or a missing cell is missing evidence: report it as a Blocking finding with its cause, and the review stays incomplete.

## Automated evidence

Before capturing, declare the matrix in `local-docs/tmp/ui-review/expected.json` with a new run ID for each capture run; `viewports` defaults to the three review sizes:

```json
{"run_id": "signup-2026-01-15-1", "views": [{"view": "signup", "states": ["populated", "loading", "error"], "schemes": ["light", "dark"]}]}
```

With Playwright, [capture_ui_review.mjs](../scripts/capture_ui_review.mjs) takes the project's own `page` and one setup callback and Ready when signal per state. It attaches diagnostics before navigation, applies the real theme toggle when one is given, waits for the signal and fonts, and saves one capture per cell with what the page showed; its header documents the call. Copy it next to the project's E2E setup or import it from the installed skill; it adds no dependency.

Another browser runner writes `observed.json` as `{"run_id", "records": [...]}`, one record per capture: `run_id`, `view`, `state`, `viewport` `{width, height}`, `scheme`, `path` relative to the review directory, `sha256` of the file, `ready` `{signal, met}`, `observed` `{scheme, width}` as reported by the page, `overflow` `{scroll_width, client_width}` of the document, `failed_resources` (images and fonts), `out_of_bounds` controls, and `browser_errors`. Record URLs without query strings, and never credentials, personal data, or request payloads.

Then check the evidence from the installed skill's `scripts/` directory:

```bash
python check_ui_review.py --expected local-docs/tmp/ui-review/expected.json --observed local-docs/tmp/ui-review/observed.json --root local-docs/tmp/ui-review
```

It prints a coverage matrix and exits 1 for a missing, duplicate, reused, misplaced, or stale capture (another run ID or changed bytes), a scheme or state mismatch, an unmet Ready when signal, horizontal page overflow, or a broken image or font. Controls outside the viewport and browser errors are listed for triage, not rejected: an intended scroll container or below-fold content is not a defect. A pass is mechanical only; open every capture and finish the inspection below.

## Inspection

Open every capture beside the closest supplied reference, and inspect the running app in each state:

- Visual hierarchy: reading order and the primary action are clear at every width.
- Reference comparison: record the most specific gap, as described under Major.
- Keyboard operation: every control is reachable and operable in a logical order, and dialogs follow craft's focus rules.
- Visible focus: each focused control shows craft's focus ring in every scheme, never obscured by sticky content.
- Computed contrast: confirm actual token pairs or computed colors against craft's minimums; a screenshot cannot prove contrast or keyboard behavior.

## Findings

| #   | Capture                                   | Severity                   | Finding                                | Fix                 |
| --- | ----------------------------------------- | -------------------------- | -------------------------------------- | ------------------- |
| 1   | Capture path, or state for app-only check | Blocking, Major, or Polish | Concrete observed failure and location | Specific correction |

Use one row per finding; identify the control/region and the value or condition it violates. Return no invented findings when the capture passes.

## Blocking

- Horizontal scroll or clipped content, especially at 390px.
- Text/UI contrast below craft's minimums; confirm actual token pairs or computed colors.
- A control that cannot be reached or operated by keyboard, or focus that is invisible or obscured.
- Missing evidence: a reachable state, width, or scheme without a capture or observed readiness; never infer a state from the happy path.
- Placeholder or invented content, including metrics, features, customer logos, or testimonials.
- A broken image or unloaded/wrong font; verify network/font readiness before capturing again.

## Major

- No single primary action, or competing focal points within one decision region.
- Off-token colors, radii, shadows, fonts, or type sizes; inspect the affected component source.
- Inconsistent section spacing or equal-role padding without a documented content reason.
- Any generic-output tell in craft, including gradient text, arbitrary card grids, or pills everywhere.
- Compact is a scaled-down Wide layout instead of reflowed/substituted controls.
- Dark appears inverted instead of using readable foregrounds and lighter depth surfaces.

Compare each capture with the closest supplied reference and record the most specific gap - spacing rhythm, type contrast, density, depth, or imagery - at the severity its effect deserves. When the capture matches the reference, record no gap. Without a reference, compare against craft. Never invent a reference or a gap.

## Polish

- Grid edges or equal-role spacing are misaligned.
- Icons lack optical alignment or vary in stroke width at the same role.
- Heading widows, unbalanced wrapping, or prose exceeding 75ch weaken reading.
- Image crops cut useful product content or distort the image's proportions.

## Four review tests

- Neutral: mentally remove accent color. Can type, position, and spacing still identify reading order and the primary action?
- Card: mentally remove card borders. Do objects and sections remain grouped without nested decorative boxes?
- Zoom: view the 390px capture at reduced scale. Can you identify page purpose, major regions, and the primary CTA before reading details?
- Realism: check that data, actions, roles, statuses, dates, and charts agree with the same credible product scenario across views.

## Fix and capture again

Fix Blocking and Major findings, then recapture affected routes, states, widths, and schemes. Open the new captures; never infer a visual pass from compilation or tests alone.

After three rounds, report remaining findings and their severity. Blocking or Major findings mean visual review is incomplete; keep screenshot evidence and explain the unresolved cause. Report Polish findings explicitly rather than silently expanding scope.
