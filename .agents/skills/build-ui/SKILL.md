---
name: build-ui
description: Use when building, restyling, or polishing user interface, such as pages, views, landing sections, dashboards, forms, or components; when the user asks to make UI look better, more premium, or more modern; or when the user asks to review a page's visual quality. Also use for "mejorar la UI", "que se vea más premium", or "revisar la página".
---

# Build UI

Use this skill for any change a user can see. It runs four stages in order, Materialize, Build, Verify, and Report, and a read-only Review mode.

## Core contract

- Before writing UI, read `design/DESIGN.md`, the view's section in `design/UI-SPEC.md` (or `design/ui-spec/<view>.md`) when it exists, and the references `DESIGN.md` lists. Use images for direction and code or URLs for execution.
- When only the legacy `design/PROJECT-DESIGN.md` exists, read it as `design/DESIGN.md`; never create a second design file beside it.
- Before writing code, choose the verification level (`spot`, `view`, or `full`) from [review](references/review.md) › Verification levels. It decides whether `define-design` runs first and which evidence Verify needs. When the diff grows past the chosen level, raise the level.
- At the `full` level, use the `define-design` skill first when no approved design file exists. At the `spot` or `view` level without one, apply the defaults in [craft](references/craft.md) and say so in the report.
- Use token values only. Colors, radii, shadows, fonts, and type sizes come from the token file named in `DESIGN.md` › Token registry. Components contain no raw color values and no one-off sizes; when a value is missing, add the token first. Each [stack reference](#stack-references) shows how its styling system reads tokens and how raw values are rejected: by a lint guard where the stack reference defines one, otherwise in review.
- Keep three layers: primitives, product components that compose them, and pages that compose only those two. Only the primitive layer styles native interactive controls; when a page or product component needs a control the primitives lack, add the missing primitive instead. A framework stack reference names the primitive location and the lint guard that enforces this; where no guard applies, enforce it in review.
- Extend a primitive with a variant instead of restyling it at the call site.
- Use real or coherent demo content. Never ship lorem ipsum, invented metrics, testimonials, customer logos, or features the product does not have.
- When polishing an existing UI and the user did not request a restyle or redesign, keep changes proportional to review findings: fix those findings while preserving a coherent existing brand, palette, and layout, and when the screen already passes review, report that with at most a few concrete optional refinements instead of redesigning it.
- The work is done when the Verify evidence passes review, not when the code compiles.

## Precedence

When sources disagree, follow the user's request, then UI-SPEC, then `DESIGN.md`, then the references, then [craft](references/craft.md). The accessibility minimums in craft are never overridden.

## Materialize

Run this stage when the token file or the primitive layer does not yet match `design/DESIGN.md`: after `define-design` approval, when a change adds or alters a token or primitive, and during a redesign. Skip it when both already match.

1. Write or update the token file named in Token registry, one entry per registry row, through the matching stack reference. Keep raw values in the token file only.
2. Set up or extend the primitive layer through the same stack reference, with one variant per distinct control role. Verify fast-moving framework or component-library APIs against the installed version per [external documentation](../implement-task/references/external-docs.md) before initializing or adding primitives.
3. Add or extend the stack's guard against raw values and unstyled native controls where its stack reference defines one; otherwise enforce the same boundary in review. During a redesign, scope the guard to the directories or views already migrated and widen it as each one migrates, per [architecture](references/architecture.md) › Incremental redesigns. Never widen its exceptions to silence a migrated directory.
4. When `design/references/00-approved-*` captures exist, capture the optional design preview route when the stack provides one, or else a representative view, at the same width and scheme, and compare it with them. Report each gap as a review finding.

## Build

1. State the view's purpose and its one primary action.
2. Rank its content before writing markup: what the eye must reach first, second, and third.
3. Build the Wide layout, then adapt Medium and Compact with [craft](references/craft.md) › Responsive.
4. Implement every state UI-SPEC lists for the view. Without a UI-SPEC, implement loading, empty, and error for each data request the view makes, and validation where it takes input; these, plus populated, are the view's review states.
5. Place state, data loading, writes, and loading, empty, and error boundaries per [architecture](references/architecture.md).
6. Read [patterns](references/patterns.md) for the section or component you are building, and the stack reference that matches the project.

## Verify

Run Verify for every change before reporting it done, at the level chosen in the core contract.

> Capture each state, width, and color scheme the level requires. Record the state trigger and observable readiness condition. Treat missing evidence as incomplete review.

1. List the required cells from [review](references/review.md) › Verification levels and Evidence matrix: the view's review states (UI-SPEC › States, or Build step 4) with each trigger and Ready when signal, crossed with the widths and schemes the level requires. A non-visual `spot` change covered by a test or an accessibility-tree check needs no capture; name that check in the report.
2. Start the app. When the project has a `playwright.config.ts`, let its `webServer` start the app, and capture from browser tests that import `test` from the `tests/e2e/fixtures.ts` readiness fixture; see [Playwright](../write-tests/references/playwright.md) › Application readiness. Only without a Playwright config, start the app with the project's Dev command and wait until the route responds.
3. For each state, apply its trigger, wait for its Ready when signal, and save one capture per required width and scheme as `local-docs/tmp/ui-review/<view>/<state>/<width>-<scheme>.png`. To capture the matrix with diagnostics and check its coverage, use the helper and checker in [review](references/review.md) › Automated evidence; projects may keep their own runner when it writes the same records. A state reachable by URL alone can use the CLI, where `<runner>` is the project's package runner:

   ```bash
   <runner> playwright screenshot --full-page --viewport-size=390,844 --color-scheme=light --wait-for-selector='<ready selector>' <url> local-docs/tmp/ui-review/<view>/populated/390-light.png
   ```

   Repeat for each other required width and scheme. Capture states that need a fixture, a held or failed response, or input through the project's E2E setup, and switch schemes through the real in-app toggle when the product has one. If Playwright browsers are missing, ask before installing them.
4. Open every capture and the closest reference, inspect the running app for keyboard operation, visible focus, and computed contrast, and review with [review](references/review.md). List findings by severity and any required cell without evidence.
5. Fix Blocking and Major findings, then capture again.
6. Stop after three rounds and report what remains, with its severity.

Never report a visual result you did not capture and look at. These captures are review evidence; refresh README screenshots only with the project's Screenshots command.

## Adapter ports

Optional adapters plug into these stages only when their row in [the adapter table](../define-design/references/adapters.md) holds, and only after asking as that row says. The table owns the triggers; do not restate them.

- Materialize: a design-token build step reads the same Token registry.
- Materialize and Build: Storybook documents primitives and product components in isolation and complements the optional design preview route without replacing it. When its MCP add-on runs on the dev server, use only the tools the server lists, because tool names and their requirements change between Storybook versions: read existing component docs before adding a component, and run story tests under the `write-tests` determinism and budget rules.
- Build: Figma MCP reads the user's Figma sources. Detect Chrome DevTools MCP passively when the session already provides it and use it to inspect the running app; never install it per project.
- Verify: axe runs through the capture helper's `runA11y` hook, and Lighthouse CI stays optional for the routes its row names.

No adapter replaces Verify captures or the inspection in [review](references/review.md).

## Drift rule

Change `design/DESIGN.md` › Token registry and the token file in the same change. When a change adds, removes, or alters a reachable view state, update that view's States in `design/UI-SPEC.md` (or `design/ui-spec/<view>.md`) in the same change. When review fixes the same visual finding twice in a project, add it to `design/DESIGN.md` › Product anti-patterns; when it applies to every project, route it through `record-lesson`. When the project keeps stories for its components, update the affected story in the same change as its primitive or variant.

## Review mode

When the user asks to review or audit a page without changing it, run Verify steps 1-4 on each reviewed view's full matrix, return the findings table and evidence matrix from [review](references/review.md), and change nothing. Review-only mode is read-only for project sources: keep any capture script under `local-docs/tmp/`, and report a state that cannot be reached without changing sources as missing evidence.

## Stack references

Read the references that match the project:

- [Web and CSS](references/stacks/web-css.md): CSS properties, breakpoints, and ARIA state for any browser UI.
- [React, Tailwind CSS v4, and shadcn/ui](references/stacks/react-tailwind-shadcn.md): primitive setup (shadcn/ui is the preferred, optional default for new projects), token mapping, theming, variants, fonts, lint guards, rendering and server boundaries, and the optional design preview route.

For another stack, apply the same contract with its own theming mechanism and an equivalent guard.

## Report

Return what changed, the verification level and why, the evidence matrix with each state's trigger, readiness, and capture paths, the findings fixed, and any finding or missing evidence left open with its severity.
