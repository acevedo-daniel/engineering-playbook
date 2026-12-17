---
name: define-design
description: Use when starting a product's visual design, creating or revising design/DESIGN.md, design/UI-SPEC.md, or design tokens, choosing a visual direction or style for a website or app, preparing a Google Stitch prompt, planning the visual side of a redesign, or when UI work starts in a project without design/DESIGN.md. Also use for "definir el diseño", "elegir el estilo visual", or "tokens de diseño".
---

# Define Design

Use this skill once per product, and again when its visual direction changes.

## Core contract

- The user approves what they see, not prose. The outcome is an approved `design/DESIGN.md`, `design/UI-SPEC.md` when [Specify](#specify) requires it, and approved captures of a static preview in `design/references/`.
- Approval never waits for app code. This skill writes no framework code, component library setup, or app scaffold; tokens and primitives reach code later, in [build-ui](../build-ui/SKILL.md) › Materialize.
- Ask for facts and taste; decide the craft. Never invent the audience, brand assets, product scope, routes, or flows.
- Keep `design/DESIGN.md` short and concrete. Every rule in it must be checkable in a screenshot or in the code.
- Product language, locale, and writing register are separate decisions; never infer register, pronouns, or regional style from a locale.
- Run the stages in order: Gather, Direction, Decide, Specify, Redesign inventory (only when a UI already exists), Preview, Approve, Hand off.

## Ask before

- adding or configuring any optional adapter from [adapters](references/adapters.md);
- renaming the legacy design file, or changing a root `DESIGN.md`;
- setting `status: approved`.

## Gather

Ask in one message and wait for the answers:

1. What the product is, who uses it, on which devices, and how often.
2. Which surfaces matter most: public marketing pages, the app workspace, or both.
3. The main routes or screens, and the one or two tasks users must be able to complete.
4. Optional references it should feel like: screenshots for direction, and URLs or code of sections to reproduce for execution. Each gets its source and license, one thing to take, and one to avoid.
5. Existing brand assets: logo, colors, and fonts.
6. Light, dark, or both, and whether users can switch.

Detect from the repository, without asking, whether a UI already exists and whether `design/DESIGN.md`, the legacy `design/PROJECT-DESIGN.md`, or a root `DESIGN.md` exists.

## Direction

1. Propose one Expression tier and one Density tier from [craft](../build-ui/references/craft.md) › Expression and density, each justified by a Gather fact; Decide confirms them.
2. When the user has no references, propose three directions in one sentence each, named after their closest real product, and let the user choose before continuing.
3. Save every direction screenshot as `design/references/NN-<name>.png`, and record its source and license in `design/DESIGN.md` › References. Use an image only when its license allows it or it is the user's own work; otherwise describe what to take from it in words.
4. Recommend optional adapters only from the trigger table in [adapters](references/adapters.md), and only when a row's observable condition holds. Each is a recommendation the user may decline; the stages below never depend on one.
5. When the user chooses Google Stitch, fill [the Stitch prompt](assets/STITCH-PROMPT.template.md) with the Gather facts, key routes, critical flows, and proposed tiers, and return it in chat for the user to paste. Never save the prompt in the project. Wait for the user's exported screenshots or files.

Import exported or pre-existing design files with this rule:

When the project root has a `DESIGN.md` (for example, one exported by Google Stitch), ask before changing it. If `design/DESIGN.md` does not exist, move it with `git mv DESIGN.md design/DESIGN.md` and normalize it to the template's headings. If it exists, map the export's decisions into `design/DESIGN.md` and delete the root file. Never keep two `DESIGN.md` files. Map exported CSS or components into tokens and primitives; never copy them unmapped.

An exported `DESIGN.md` follows its tool's own section order; the playbook's `design/DESIGN.md` follows [the template](assets/DESIGN.template.md), so normalize headings instead of keeping both structures.

## Decide

When the project has only the legacy `design/PROJECT-DESIGN.md`, ask before renaming it to `design/DESIGN.md` with `git mv`, then revise it there.

Fill `design/DESIGN.md` from [the template](assets/DESIGN.template.md):

- confirm the Expression and Density tiers from Direction, with the product fact that justifies each;
- derive every token value in Token registry and check each text and background pair against the contrast minimums in craft;
- name one signature move concrete enough to build, such as "section titles in the display face at 64px with -0.03em tracking", not "bold typography";
- name the token file path that build-ui will create or update; do not create it here.

## Specify

Write `design/UI-SPEC.md` from [its template](assets/UI-SPEC.template.md) only when the product has more than one view whose content order or states are not obvious, or the project is greenfield or a redesign with a multi-step flow or more than one route. Otherwise, Specify writes nothing.

When a greenfield project or a redesign has a multi-step flow or more than one route, record these before any code:

1. the route map in Route inventory;
2. the navigation model in Global interface rules › Navigation;
3. one or two Critical flows, each with its entry route, steps, success signal, and recovery.

For each specified view, list every reachable state with a State ID, the setup or fixture that triggers it from deterministic demo data and the project's existing test setup, and an observable Ready when signal, so build-ui can reproduce and capture each state. List only states the product can reach.

## Redesign inventory

Run this stage only when the project already has a UI. Before Preview:

1. Inventory the current styles: token or variable files, raw color, size, radius, shadow, and font values in components, and the legacy components that duplicate a primitive.
2. Map each raw value and legacy component to a token or primitive in `design/DESIGN.md`, or mark it for removal.
3. Define the progressive migration scope: which directories or views move first, which stay legacy until migrated, and how the boundary is enforced (for example, lint rules limited to migrated directories through the matching stack reference in build-ui).
4. Hand the mapping and scope to [plan-implementation](../plan-implementation/SKILL.md) as the redesign's input; do not migrate code here.

## Preview

Render a zero-scaffold preview: self-contained static HTML and CSS in `local-docs/tmp/design-preview/`, using the token values from `design/DESIGN.md` as CSS custom properties. Use no framework, package install, component library setup, or app scaffold. The preview is a throwaway approval artifact, never app code.

It has two pages:

1. **Specimen:** the type scale; every color token as a labeled swatch with the contrast ratio you computed against its surface; buttons in each variant and state; inputs including an error; a card; three table rows; status badges; an empty state; and the signature move.
2. **Key screen:** the layout of one representative screen from the main routes, with realistic content and no invented metrics, logos, or testimonials.

Render both in every supported color scheme. Capture each page at 390 and 1440 wide in each scheme with the browser tool the session provides, and check the captures against craft's accessibility minimums and `design/DESIGN.md` › Visual rules before showing them. Fix what fails and capture again.

## Approve

1. Show the user the captures and the `design/DESIGN.md` diff, plus `design/UI-SPEC.md` when Specify wrote it.
2. After the user accepts, copy the 1440-wide captures of the accepted preview to `design/references/00-approved-specimen-<scheme>.png` and `design/references/00-approved-key-screen-<scheme>.png`, one per supported scheme.
3. Only then set `status: approved` in `design/DESIGN.md`, and in UI-SPEC when it was written.

When the user rejects the direction, return to Direction or Decide, update the preview, and capture again. To change direction later, edit `design/DESIGN.md`, render the preview again, and replace the approved captures after the user accepts.

## Hand off

- Token and primitive materialization belongs to [build-ui](../build-ui/SKILL.md) › Materialize at the `full` verification level: it writes the token file named in Token registry and the primitive layer through the matching stack reference, then compares the result with the `00-approved-*` captures.
- For a redesign, the inventory mapping and migration scope go to plan-implementation.
- Leave `local-docs/tmp/design-preview/` untracked; the approved captures in `design/references/` are the durable record.
