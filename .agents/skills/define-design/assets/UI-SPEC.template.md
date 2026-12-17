---
status: template
---

<!--
TEMPLATE — UI-SPEC.md
Place: /design/UI-SPEC.md
When: The product has more than one view whose content order or states are not obvious, or the project is greenfield or a redesign with a multi-step flow or more than one route.
Remove this comment when materializing the document.
-->

# UI Specification

This document owns routes, critical flows, view structure, states, and copy. Inherit visual decisions and Voice from `DESIGN.md`. Specify only states the product can actually reach.

## Global interface rules

| Concern               | Rule                                                     |
| --------------------- | -------------------------------------------------------- |
| Application shell     | <FILL: persistent regions and boundaries>                |
| Navigation            | <FILL: hierarchy, active item, and route transitions>    |
| Page container        | <FILL: width and alignment>                              |
| Spacing               | <FILL: section and content rhythm>                       |
| Repeated interactions | <FILL: shared action and confirmation behavior>          |
| Feedback              | <FILL: inline, toast, and persistent feedback placement> |

## System states

These are the global defaults for every view. A view's States table records only how it differs from them.

| State               | Default presentation and behavior                                              |
| ------------------- | ------------------------------------------------------------------------------ |
| Default / populated | <FILL: normal content and available actions>                                   |
| Loading             | <FILL: pending content and interaction availability>                           |
| Empty               | <FILL: explanation and next action>                                            |
| Error               | <FILL: message, preserved input, and recovery action>                          |
| Situational         | <FILL: reachable success, permission, or other states; omit irrelevant states> |

## Route inventory

| Route         | View         | Access         | Primary purpose | README screenshot                           |
| ------------- | ------------ | -------------- | --------------- | ------------------------------------------- |
| <FILL: route> | <FILL: view> | <FILL: access> | <FILL: purpose> | <FILL: docs/screenshots/name.webp, or None> |

The README screenshot column lists only views shown in README. When a listed view changes, regenerate its screenshot with the project's Screenshots command in the same change.

Beyond about eight views, split view details into `design/ui-spec/<view>.md` and link them from this document. Keep global rules, system states, route inventory, and critical flows here.

## Critical flows

<!-- <OPTIONAL: required for greenfield projects and redesigns with a multi-step flow or more than one route; otherwise omit> -->

List one or two flows whose failure would make the product unusable.

| Flow         | Entry route   | Steps (view -> action)                | Success signal               | Failure and recovery                         |
| ------------ | ------------- | ------------------------------------- | ---------------------------- | -------------------------------------------- |
| <FILL: name> | <FILL: route> | <FILL: ordered view and action pairs> | <FILL: observable end state> | <FILL: what fails and how the user recovers> |

## Views

Repeat this block per view, or link its detail file after splitting.

### View: <FILL: name>

- Route: <FILL: path and parameters>
- Purpose and success condition: <FILL: what the user accomplishes and observable success>
- Primary action: <FILL: action and destination or result>

#### Content order

<FILL: ordered regions and content; for marketing pages, list sections in reading order. Include necessary data and behavior.>

#### Wireframe

<!-- <OPTIONAL: omit when content order is sufficient> -->

```text
<FILL: the view's actual hierarchy and placement>
```

#### Responsive exceptions

<FILL: only where this view departs from DESIGN.md › Breakpoints and layout modes, or None>

#### States

<FILL: one row per state this view can reach. Keep the rows below that apply: validation only when the view takes input. Add product-specific states such as no results, permission denied, or success when reachable. Delete rows the view cannot reach; never invent a business scenario to fill one.>

Each row must be reproducible at every review width and color scheme as `<view>/<state>/<width>-<scheme>.png`. Trigger a state with deterministic demo data and the project's existing test setup, and give an observable Ready when signal, never a fixed delay.

| State ID   | Setup or fixture                                                 | Ready when                                    | Differs from System states                         | Recovery                         |
| ---------- | ---------------------------------------------------------------- | --------------------------------------------- | -------------------------------------------------- | -------------------------------- |
| populated  | <FILL: demo data or test fixture that fills the view>            | <FILL: element or text visible when complete> | <FILL: view-specific content and actions, or None> | None                             |
| loading    | <FILL: request held by the test setup until capture is complete> | <FILL: pending indicator visible>             | <FILL: view-specific pending content, or None>     | None                             |
| empty      | <FILL: fixture with no records>                                  | <FILL: empty message visible>                 | <FILL: view-specific next action, or None>         | <FILL: action that adds content> |
| error      | <FILL: test setup that fails the request>                        | <FILL: error message visible>                 | <FILL: preserved input and differences, or None>   | <FILL: retry or recovery action> |
| validation | <FILL: invalid input submitted through the form>                 | <FILL: field error associated with its input> | <FILL: inline errors and preserved values>         | <FILL: correction path>          |

#### Copy

| Element        | Copy                                     |
| -------------- | ---------------------------------------- |
| Title          | <FILL: title>                            |
| Primary action | <FILL: label>                            |
| Empty          | <FILL: message and next action, or None> |
| Error          | <FILL: message and recovery, or None>    |
| Success        | <FILL: confirmation, or None>            |
