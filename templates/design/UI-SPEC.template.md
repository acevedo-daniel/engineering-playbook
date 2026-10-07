---
mode: decision
status: template
---

<!--
TEMPLATE — UI-SPEC.md
Place: /design/UI-SPEC.md
When: the project needs view-level layouts, states, responsive behavior, and interactions.
Rules:
- Use this as the authoritative specification for interface views, states, and components alongside the existing codebase, architecture, and data contracts.
- Inherit visual treatments and product language, locale, writing register, regional voice, and terminology from PROJECT-DESIGN.md.
- Specify concrete view-level copy, layout, interactions, and every meaningful reachable state; justify visual overrides and never invent states.
- On conflict, UI-SPEC wins over PROJECT-DESIGN for layout, states, and interactions.
- The README screenshot column is the only list of views shown in the README; a change that alters a listed view regenerates its screenshot.
- Past about eight views, move each view section to design/ui-spec/<view>.md and keep this file as the index: global rules, system states, route inventory, and shared components.
- When materializing, set status: approved and remove this comment.
-->

# <FILL: Project Name> — UI specification

> Detailed interface, state, responsive, and interaction specification.

## Global interface rules

| Concern | Specification |
|---|---|
| Application shell | <FILL: header, navigation, main content, and footer> |
| Navigation | <FILL: sidebar, top navigation, bottom tabs, command palette, or minimal header> |
| Page container | <FILL: max width, horizontal padding, and centering using PROJECT-DESIGN tokens> |
| Spacing | <FILL: section gaps and internal spacing using token roles> |
| Repeated interactions | <FILL: confirmation dialogs, contextual sheets, dropdowns, tooltips, and popovers> |
| Feedback | <FILL: notifications, inline validation, and banner patterns using semantic tokens> |

### System states

Specify only states the product can enter. Give each a clear presentation, guidance, and recovery action.

| State | Include when |
|---|---|
| Default / populated | Always; show the expected data or form. |
| Loading | Data arrives asynchronously. |
| Empty | A collection or search can return no results. |
| Error | An operation or data request can fail. |
| Situational | Only when reachable: success, permission denied, required action, unavailable, offline, or degraded data. |

### View acceptance criteria

Every view meets these; a view section adds only criteria specific to it.

- [ ] The view fulfills its purpose and success condition using real product data and reachable behavior.
- [ ] Wide, Medium, and Compact layouts follow PROJECT-DESIGN › Breakpoints and layout modes.
- [ ] Every reachable state has appropriate guidance and recovery.
- [ ] Actions, copy, data formatting, and view-specific accessibility additions match the view.

## Route inventory

| Route | View | Access | Primary purpose | README screenshot |
|---|---|---|---|---|
| <FILL: /path> | <FILL: view name> | <FILL: public / private> | <FILL: user objective> | <FILL: docs/screenshots/<file>.webp with state and layout mode, or —> |

## View specification template

Copy this section for each key view.

### View: <FILL: view name>

#### Overview

| Field | Specification |
|---|---|
| Route | <FILL: /route> |
| Access | <FILL: public / authenticated / admin> |
| Primary user | <FILL: target persona> |
| Related workflow | <FILL: core workflow from PROJECT.md> |

- **Purpose:** <FILL: what the user accomplishes in this view>
- **Success condition:** <FILL: observable completion state>

#### Information hierarchy and actions

1. <FILL: highest-priority content>
2. <FILL: primary content or interaction>
3. <FILL: supporting details and actions>

- **Primary action:** <FILL: action, emphasis, and position, or None>
- **Secondary actions:** <FILL: relevant secondary or contextual actions, or None>
- **Destructive actions:** <FILL: action and confirmation flow, or None>

#### Layout

**Wireframe:**
~~~text
[Header: view context, title, primary action]
[Main: structure tailored to the user's task]
[Footer or auxiliary status and actions, when needed]
~~~

**Notes:** <FILL: alignment, grid, and visual anchors>

#### Responsive behavior

Describe the view in each layout mode defined in PROJECT-DESIGN › Breakpoints and layout modes.

| Layout mode | Layout and key adaptations | Intent |
|---|---|---|
| Wide | <FILL: multi-column layout, side inspector, or wide data view> | <FILL: preserve or reflow> |
| Medium | <FILL: two-column reflow or collapsed secondary navigation> | <FILL: reflow, collapse, or replace> |
| Compact | <FILL: single-column stack, sheet, or bottom actions> | <FILL: reflow, replace, collapse, or hide> |

- **Maximum width:** <FILL: only when it overrides Global interface rules › Page container, or delete this line>
- **Columns:** <FILL: grid structure across the tiers>
- **Sticky elements:** <FILL: sticky header or compact bottom actions, or None>

#### Content and data

- **Sections:** <FILL: purpose, content, components, and interactions for each section>
- **Required data:** <FILL: fields needed to render the view>
- **Optional data:** <FILL: nullable or conditional fields>
- **Formatting:** <FILL: date, currency, and relative-time rules>

| Component | Purpose | Variant | Reusable |
|---|---|---|---|
| <FILL: component> | <FILL: role> | <FILL: variant> | <FILL: yes / no> |

#### Interactions

**Primary action:** <FILL: trigger, behavior, loading, success, and failure outcomes>

<!-- <OPTIONAL: include when this view has forms> -->
**Forms:** <FILL: fields, types, required state, validation, help text, submission, server errors, and unsaved changes>

<!-- <OPTIONAL: include when this view has collections> -->
**Collections:** <FILL: organization, sorting, search, volume handling, and item actions>

<!-- <OPTIONAL: include when this view has dialogs> -->
**Dialogs:** <FILL: trigger, purpose, content, primary action, dismissal, and compact behavior>

#### States

Use the System states glossary above. Include only states this view can reach and specify view-specific presentation and recovery.

| State | View-specific presentation and recovery |
|---|---|
| <FILL: state> | <FILL: presentation, guidance, and recovery> |

#### Accessibility

**Baseline:** PROJECT-DESIGN › Accessibility baseline

<FILL: view-specific exceptions or additions, or None>

#### Microcopy

| Element | Copy |
|---|---|
| Page title | <FILL: title> |
| Primary action | <FILL: label> |
| Empty state | <FILL: message or remove if not applicable> |
| Error | <FILL: message or remove if not applicable> |
| Success | <FILL: confirmation or remove if not applicable> |

<!-- <OPTIONAL: include when the view has criteria beyond the global ones> -->
#### Additional acceptance criteria

- [ ] <FILL: view-specific observable criterion>

## Shared component specification

### Component: <FILL: component name>

- **Purpose:** <FILL: reusable role>
- **Variants:** <FILL: available variants inheriting PROJECT-DESIGN styles>
- **Anatomy:** <FILL: leading element, label or content, trailing status or action>
- **Inputs:** <FILL: key props>
- **States:** <FILL: reachable states, such as default, focus, active, or disabled>
- **Responsive behavior:** <FILL: wide presentation and compact adaptation>

## Implementation constraints

<FILL: constraints the implementation must respect, such as existing APIs, data contracts, or performance budgets; architecture facts belong in ARCHITECTURE.md>
