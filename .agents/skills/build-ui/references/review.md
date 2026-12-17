# Visual review

Capture each state, width, and color scheme the verification level requires. Record the state trigger and observable readiness condition. Treat missing evidence as incomplete review.

## Verification levels

Choose the level from what the diff changes. When a diff matches more than one level, use the highest; when unsure, use the higher level.

| Level  | Applies when                                                                                                                                                                                                  | Evidence                                                                                                                                                                                                                                                                                                                                                 |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `spot` | Only copy, accessibility attributes, an icon, or a spacing adjustment with existing tokens inside existing components of at most one view; no layout or breakpoint, token, shared primitive, or state change. | A non-visual change, such as an `aria-label`, needs no capture when a test or an accessibility-tree check covers it. A visible change needs the touched state at 390 and 1440 in the default scheme: declare only that state and `viewports: [[390, 844], [1440, 900]]` in `expected.json`.                                                              |
| `view` | A new or changed view, state, variant, local layout, or interaction within the existing tokens and shell.                                                                                                     | The full matrix of each affected view. When the change is isolated to one state, `populated` plus that state at every review width and scheme.                                                                                                                                                                                                           |
| `full` | A change to `design/DESIGN.md` or tokens, a shared primitive, or the global shell or layout; or a new project or redesign.                                                                                    | Use `define-design` first when no approved `design/DESIGN.md` exists. Capture every new or redesigned view's full matrix. For a cross-cutting change (shared primitive or shell), capture the optional `design-preview` route when it exists plus a representative set, each at its full matrix: at least one dense view and one form or marketing view. |

## Evidence matrix

The verification level decides which states, widths, and schemes are required; a view's full matrix is every row below. A required cell without a capture is missing evidence.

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
{"run_id": "signup-2026-01-15-1", "views": [{"view": "signup", "states": ["populated", "loading", "error"], "schemes": ["light", "dark"], "allowed_console_errors": {"error": ["status of 503"]}}]}
```

`allowed_console_errors` is optional. Each key is a declared state, or `"*"` for every state of the view, and each value lists specific substrings of a known console message, such as the browser's report of an intended 503 response. Never use broad patterns such as `"Error"` or `"Warning"`; every match stays listed in triage.

With Playwright, [capture_ui_review.mjs](../scripts/capture_ui_review.mjs) takes the project's own `page` and one setup callback and Ready when signal per state. It attaches diagnostics before navigation and detaches them when it returns, applies the real theme toggle when one is given, waits for the signal and fonts, and saves one capture per cell with what the page showed; its header documents the call. Copy it next to the project's E2E setup or import it from the installed skill; it adds no dependency.

- `ready` is a CSS selector string (waited for on its first match), a Playwright Locator, or an async callback. A Locator must resolve to exactly one element: the helper never adds `.first()` to it, so strict mode still rejects a duplicated render.
- A callback receives `(page, { signal })` and passes `signal` to the waits it starts.
- `maxWait` (milliseconds, default 15000, per call or per state) bounds each cell's readiness; when it expires, the wait is aborted and the cell records an unmet signal. The helper never passes a timeout to Playwright, so the config's `actionTimeout` still applies.
- Under `@playwright/test`, run capture in a dedicated `ui-review` project in `playwright.config.ts` whose `timeout` is at least the number of cells times (`maxWait` + 5000 ms). Set it in the config, never at a call site.
- `runA11y(page)` is optional and runs in each ready cell after the screenshot. The helper never imports an accessibility engine; the project passes its own:

```javascript
import { AxeBuilder } from "@axe-core/playwright";
const runA11y = (page) => new AxeBuilder({ page }).analyze();
```

Add `@axe-core/playwright` as a dev dependency only after asking.

Another browser runner writes `observed.json` as `{"run_id", "records": [...]}`, one record per capture: `run_id`, `view`, `state`, `viewport` `{width, height}`, `scheme`, `path` relative to the review directory, `sha256` of the file, `ready` `{signal, met}`, `observed` `{scheme, width}` as reported by the page, `overflow` `{scroll_width, client_width}` of the document, `failed_resources` (images and fonts), `out_of_bounds` controls, `images_without_dimensions` `{count, examples}`, `page_errors` (uncaught exceptions), `browser_errors` (console errors only), and `a11y` `{status, violations}`. `status` is `ran`, `skipped`, or `error`, and each violation keeps only its `id`, `impact`, short `help`, and node count, never node HTML. Record URLs without query strings, and never credentials, personal data, or request payloads.

Then check the evidence from the installed skill's `scripts/` directory:

```bash
python check_ui_review.py --expected local-docs/tmp/ui-review/expected.json --observed local-docs/tmp/ui-review/observed.json --root local-docs/tmp/ui-review
```

It prints a coverage matrix and exits 1 when anything is blocking:

- a missing, duplicate, reused, misplaced, or stale capture (another run ID, changed bytes, or the same image bytes as another capture), a scheme or state mismatch, an unmet Ready when signal, horizontal page overflow, or a broken image or font;
- any page error;
- a console error not matched by the view's `allowed_console_errors` for that state or `"*"`;
- a `critical` or `serious` accessibility violation, or a failed accessibility scan.

It lists for triage, without rejecting:

- every allowed console error;
- `moderate` and `minor` accessibility violations;
- a skipped or absent accessibility scan, and absent page errors, once per view;
- images without `width` or `height` attributes;
- controls outside the viewport: an intended scroll container or below-fold content is not a defect.

A pass is mechanical only; open every capture and finish the inspection below.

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
- Missing evidence: a state, width, or scheme the level requires without a capture or observed readiness; never infer a state from the happy path.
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

## Review tests

- Neutral: mentally remove accent color. Can type, position, and spacing still identify reading order and the primary action?
- Card: mentally remove card borders. Do objects and sections remain grouped without nested decorative boxes?
- Zoom: view the 390px capture at reduced scale. Can you identify page purpose, major regions, and the primary CTA before reading details?
- Realism: check that data, actions, roles, statuses, dates, and charts agree with the same credible product scenario across views.
- Specificity: if the product name were swapped for another product, would the headline, primary visual, and signature move still feel interchangeable? Apply this to E1-E3 product and marketing surfaces; E0 operational screens prioritize clarity over brand expression.

## Fix and capture again

Fix Blocking and Major findings, then recapture affected routes, states, widths, and schemes. Open the new captures; never infer a visual pass from compilation or tests alone.

After three rounds, report remaining findings and their severity. Blocking or Major findings mean visual review is incomplete; keep screenshot evidence and explain the unresolved cause. Report Polish findings explicitly rather than silently expanding scope.
