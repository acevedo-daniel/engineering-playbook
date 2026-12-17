---
name: build-ui
description: Use when building, restyling, or polishing user interface, such as pages, views, landing sections, dashboards, forms, or components; when the user asks to make UI look better, more premium, or more modern; or when the user asks to review a page's visual quality. Applies the project's design decisions with concrete craft defaults and proves the result with a screenshot review loop. Also use for "mejorar la UI", "que se vea más premium", or "revisar la página".
---

# Build UI

Use this skill for any change a user can see.

## Core contract

- Before writing UI, read `design/DESIGN.md`, the view's section in `design/UI-SPEC.md` when it exists, and the references `DESIGN.md` lists. Use images for direction and code or URLs for execution.
- When only the legacy `design/PROJECT-DESIGN.md` exists, read it as `design/DESIGN.md`; never create a second design file beside it.
- When neither design file exists, use the `define-design` skill first. For a small fix, apply the defaults in [craft](references/craft.md) and say so in the report.
- Use token values only. Colors, radii, shadows, fonts, and type sizes come from the token file named in `DESIGN.md` › Token registry. Components contain no raw hex, rgb, or oklch values and no arbitrary Tailwind values such as `bg-[#1a1a1a]` or `text-[13px]`.
- Keep three layers: primitives in `components/ui/`, product components that compose them, and pages that compose only those two. Never write a raw `button`, `input`, `select`, `textarea`, or `dialog` outside `components/ui/`; add the missing primitive instead.
- Extend a primitive with a variant instead of restyling it at the call site.
- Use real or coherent demo content. Never ship lorem ipsum, invented metrics, testimonials, customer logos, or features the product does not have.
- The work is done when the screenshots pass review, not when the code compiles.

## Precedence

When sources disagree, follow the user's request, then UI-SPEC, then `DESIGN.md`, then the references, then [craft](references/craft.md). The accessibility minimums in craft are never overridden.

## Build

1. State the view's purpose and its one primary action.
2. Rank its content before writing markup: what the eye must reach first, second, and third.
3. Build the Wide layout, then adapt Medium and Compact with [craft](references/craft.md) › Responsive.
4. Implement every state UI-SPEC lists for the view. Without a UI-SPEC, implement loading, empty, and error for each data request the view makes, and validation where it takes input; these, plus populated, are the view's review states.
5. Read [patterns](references/patterns.md) for the section or component you are building, and the stack reference that matches the project.

## Visual review loop

Run this loop for every visible change before reporting it done.

> Capture each reachable state at every supported review width and color scheme. Record the state trigger and observable readiness condition. Treat missing evidence as incomplete review.

1. Start the app with the project's Dev command and wait until the route responds. List the view's review states (UI-SPEC › States, or Build step 4) with each trigger and Ready when signal. The matrix crosses those states with `390x844`, `768x1024`, and `1440x900` and every supported scheme; see [review](references/review.md) › Evidence matrix.
2. For each state, apply its trigger, wait for its Ready when signal, and save one capture per width and scheme as `local-docs/tmp/ui-review/<view>/<state>/<width>-<scheme>.png`. A state reachable by URL alone can use the CLI:

   ```bash
   pnpm exec playwright screenshot --full-page --viewport-size=390,844 --color-scheme=light --wait-for-selector='<ready selector>' <url> local-docs/tmp/ui-review/<view>/populated/390-light.png
   ```

   Repeat with `768,1024` and `1440,900`, and with `--color-scheme=dark` when the product supports dark. Use the project's package runner when it is not pnpm. Capture states that need a fixture, a held or failed response, or input through the project's E2E setup, and switch schemes through the real in-app toggle when the product has one. If Playwright browsers are missing, ask before installing them. To capture the whole matrix with diagnostics and check its coverage, use the helper and checker in [review](references/review.md) › Automated evidence; projects may keep their own runner when it writes the same records.
3. Open every capture and the closest reference, inspect the running app for keyboard operation, visible focus, and computed contrast, and review with [review](references/review.md). List findings by severity and any state without evidence.
4. Fix Blocking and Major findings, then capture again.
5. Stop after three rounds and report what remains, with its severity.

Never report a visual result you did not capture and look at. These captures are review evidence; refresh README screenshots only with the project's Screenshots command.

## Review mode

When the user asks to review or audit a page without changing it, run steps 1-3 of the loop, return the findings table and evidence matrix from [review](references/review.md), and change nothing. Review-only mode is read-only for project sources: keep any capture script under `local-docs/tmp/`, and report a state that cannot be reached without changing sources as missing evidence.

## Stack references

Read the references that match the project:

- [Web and CSS](references/stacks/web-css.md): CSS properties, breakpoints, and ARIA state for any browser UI.
- [React, Tailwind CSS v4, and shadcn/ui](references/stacks/react-tailwind-shadcn.md): token mapping, theming, variants, fonts, lint guard, rendering hygiene, and the optional design preview route.

For another stack, apply the same contract with its own theming mechanism.

## Report

Return what changed, the evidence matrix with each state's trigger, readiness, and capture paths, the findings fixed, and any finding or missing evidence left open with its severity.
