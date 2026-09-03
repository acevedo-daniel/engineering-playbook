---
document: UI-SPEC
mode: decision
type: implementation-interface-specification
status: template
project: <FILL: project name>
authority: implementation-ui
inherits_from:
  - DESIGN-STANDARD.md
  - PROJECT-DESIGN.md
---

# <FILL: Project Name> — UI Specification

> Detailed interface, state, responsive, and interaction specification.

# AI READING CONTRACT

Mode: **decision** (Canonical contract: `USAGE.md`). Authoritative specification for interface views, states, and components. Implemented alongside existing codebase patterns, architecture, and real data contracts without inventing visual or interaction decisions.

Rules:
1. Specify concrete layout, wireframe structure, component hierarchy, and responsive reflow for every view.
2. Specify every reachable and meaningful state (e.g. default, loading, empty, error). Never invent states that the product cannot enter.
3. Preserve semantic structure, accessibility (contrast, keyboard focus), and user workflows.

# 1. Global interface rules

## Application shell

<FILL: header, sidebar, main content wrapper, and footer structure>

## Navigation

<FILL: navigation pattern suited to the product structure (e.g. sidebar, top navigation, bottom tabs, command palette, or minimal header)>

## Page container

<FILL: max-width constraints, horizontal padding, centering rules>

## Standard spacing

<FILL: section gaps, container internal padding, item spacing>

## Repeated interaction patterns

<FILL: confirmation dialogs, contextual sheets, dropdowns, tooltips, popovers>

## Feedback patterns

<FILL: system notifications, inline validation cues, banner alerts>

## System states

Specify every reachable and meaningful state. Never invent states that the product cannot enter:
- **Default / Populated:** Standard view presentation with expected data.
- **Asynchronous / Loading:** Required when data arrives over a network boundary (e.g. progressive rendering, skeleton structure, inline indicators). Omit if view is static or immediately synchronous.
- **Zero-data / Empty:** Required when collections or search results can be empty, providing contextual guidance and next action. Omit if view always has fixed content (e.g. settings forms, static information).
- **Failure / Error:** Required when operations or data requests can fail, providing clear recovery actions.

# 2. Route inventory

| Route | View | Access | Primary purpose | Priority |
|---|---|---|---|---|
| <FILL: /path> | <FILL: View Name> | <FILL: Public / Private> | <FILL: main user objective> | <FILL: P0 / P1 / P2> |

# 3. View specification template

Copy this entire section for each key view in the application.

---

# View: <FILL: View Name>

## Overview

```text
Route:            <FILL: /route>
Access:           <FILL: Public / Authenticated / Admin>
Priority:         <FILL: P0 / P1 / P2>
Primary user:     <FILL: target persona>
Related workflow: <FILL: core workflow from PROJECT-DESIGN.md>
```

**Purpose:** <FILL: what this view allows the user to accomplish>

**User goal:** <FILL: specific outcome the user expects>

**Success condition:** <FILL: measurable completion state>

## Information hierarchy

1. <FILL: highest priority element / metric / heading>
2. <FILL: primary content area or interactive list>
3. <FILL: secondary metadata / actions>

**Primary action:** <FILL: dominant call-to-action for this view, visual emphasis, and position, or None>

**Secondary actions:** <FILL: secondary or contextual actions relevant to this view's user goal, or None>

**Destructive actions:** <FILL: destructive or irreversible actions and their confirmation flow, or None>

## Layout

### Wireframe structure

```text
┌────────────────────────────────────────────────────────────┐
│ [Header Area: View context, title, primary action]         │
├────────────────────────────────────────────────────────────┤
│                                                            │
│ [Main Content Area: visual structure tailored to user goal │
│  e.g. master-detail, grid, feed, form, editor, dashboard]  │
│                                                            │
├────────────────────────────────────────────────────────────┤
│ [Footer / Status / Auxiliary Actions (if applicable)]      │
└────────────────────────────────────────────────────────────┘
```

**Wireframe notes:** <FILL: layout details, flex/grid alignment, visual anchors>

### Responsive behavior

| Viewport | Layout | Key changes |
|---|---|---|
| Desktop (>=1024px) | <FILL: layout structure for wide viewports> | <FILL> |
| Tablet (768px - 1023px) | <FILL: reflow and column adaptation for medium viewports> | <FILL> |
| Mobile (<768px) | <FILL: layout and interaction adaptation for compact viewports> | <FILL> |

**Maximum width:** <FILL: e.g. 1280px / 1440px / 100%>

**Columns:** <FILL: e.g. 12-column grid desktop / 1-column mobile>

**Sticky elements:** <FILL: e.g. Header bar sticky on scroll, actions anchored at bottom on mobile>

## Content sections

### Section: <FILL: Section Name>

**Purpose:** <FILL: what this section presents>

**Content:** <FILL: data fields, graphs, controls>

**Components:** <FILL: list of components used>

**Interaction:** <FILL: click, hover, filter triggers>

### Component inventory

| Component | Purpose | Variant | Reusable |
|---|---|---|---|
| <FILL: name> | <FILL: role> | <FILL: primary/secondary/ghost> | <FILL: Yes / No> |

## Data requirements

**Required data:** <FILL: mandatory fields to render view>

**Optional data:** <FILL: nullable or conditional fields>

**Formatting rules:** <FILL: date format, currency, relative timestamps>

## Interactions

### Primary action: <FILL: Action Name>

**Trigger:** <FILL: e.g. click on button or Enter in form>

**Behavior:** <FILL: what happens immediately (optimistic UI, loading overlay)>

**Success:** <FILL: toast notification, redirect, state update>

**Failure:** <FILL: inline error message, retry prompt>

**Loading:** <FILL: button disabled with inline spinner>

### Form behavior (if applicable)

| Field | Type | Required | Validation | Help text / Placeholder |
|---|---|---|---|---|
| <FILL: field> | <FILL: text/email/select> | <FILL: Yes / No> | <FILL: e.g. min 3 chars, valid email> | <FILL: example placeholder> |

**Submission:** <FILL: button label and endpoint/action triggered>

**Validation timing:** <FILL: on blur per input, on submit for form>

**Server errors:** <FILL: top-level error alert + red borders on affected fields>

**Unsaved changes:** <FILL: prompt modal before navigation if form is dirty>

### Information display & collection behavior (if applicable)

**Organization:** <FILL: how items are grouped and displayed (e.g. list, table, cards, timeline, board, canvas)>

**Ordering & sorting:** <FILL: default sort order and user sorting controls, or None>

**Search & filtering:** <FILL: retrieval mechanism suited to dataset size (e.g. live filter, structured query bar, facets, or none)>

**Volume handling:** <FILL: pagination, continuous scroll, virtualized list, or batching>

**Item actions:** <FILL: primary action per item and contextual menu actions>

### Dialogs and overlays (if applicable)

#### Dialog: <FILL: Dialog Name>

**Trigger:** <FILL: button or action that opens it>

**Purpose:** <FILL: confirmation, quick edit, detail preview>

**Content:** <FILL: inputs or message text>

**Primary action:** <FILL: "Confirm" / "Save Changes">

**Cancel / dismiss:** <FILL: Esc key, backdrop click, "Cancel" button>

**Mobile behavior:** <FILL: full-screen modal or bottom sheet>

## States

<!-- Specify every reachable and meaningful state for this view. Delete rows that this view cannot enter (e.g. static views, local forms). -->

| State | Visual presentation & Behavior |
|---|---|
| **Default** | <FILL: standard view presentation with expected data or form fields> |
| **Loading** | <FILL: visual presentation while data or state is arriving, or delete if synchronous> |
| **Empty** | <FILL: helpful guidance, context-aware explanation, and next action, or delete if not applicable> |
| **Error** | <FILL: failure description, visual indicator, and actionable recovery, or delete if not applicable> |

## Accessibility

**Heading structure:** <FILL: logical heading hierarchy for this view>

**Keyboard order:** <FILL: logical tab and focus sequence through interactive controls>

**Focus behavior:** <FILL: visible ring-2 focus indicator on all interactive controls>

**Screen-reader labels:** <FILL: aria-labels on icon-only buttons and status badges>

## Microcopy

| Element | Copy |
|---|---|
| Page title | <FILL> |
| Primary CTA | <FILL> |
| Empty-state message | <FILL: or delete if not applicable> |
| Error message | <FILL: or delete if not applicable> |
| Success confirmation | <FILL: or delete if not applicable> |

## Acceptance criteria

- [ ] View matches the responsive layout for desktop, tablet, and mobile.
- [ ] Every reachable state specified above is verified in runtime; no impossible states are implemented.
- [ ] Keyboard navigation and focus order verified.
- [ ] All interactive buttons and inputs have appropriate aria attributes.

# 4. Shared component specification

## Component: <FILL: Component Name>

**Purpose:** <FILL: reusable purpose across views>

**Variants:** <FILL: e.g. default, subtle, danger, compact>

### Anatomy

```text
<Component>
 ├── <FILL: icon / leading element>
 ├── <FILL: label / content text>
 └── <FILL: trailing badge / chevron>
```

**Props / inputs:** <FILL: list of key props>

**States:** <FILL: list only reachable component states (e.g. default, hover, focus, active, disabled, or N/A for static)>

**Responsive behavior:** <FILL: desktop presentation vs touch-friendly mobile target>

# 5. Global state matrix

<!-- Specify only reachable states for each view or feature. Delete rows or state treatments that cannot occur. -->

| View / Feature | Applicable states | State treatment & Behavior |
|---|---|---|
| <FILL: View / Feature 1> | <FILL: e.g. default, loading, error> | <FILL: visual presentation, feedback cue, and recovery path> |
| <FILL: View / Feature 2> | <FILL: e.g. default, empty> | <FILL: contextual message and direct primary next action> |

# 6. Responsive matrix

| View | Mobile Workspace | Tablet Workspace | Desktop Workspace |
|---|---|---|---|
| <FILL: View 1> | <FILL: mobile layout adaptation> | <FILL: tablet layout adaptation> | <FILL: desktop layout adaptation> |
| <FILL: View 2> | <FILL: mobile layout adaptation> | <FILL: tablet layout adaptation> | <FILL: desktop layout adaptation> |

# 7. Accessibility checklist

- [ ] Semantic HTML headings (`h1` through `h4`) in logical order.
- [ ] Full keyboard operability (Tab, Shift+Tab, Enter, Space, Esc).
- [ ] Visible focus rings on all interactive elements.
- [ ] Accessible touch targets (minimum 44x44px on mobile).
- [ ] Status indicators communicate information through text/icons, not color alone.
- [ ] Form inputs have associated `<label>` elements or `aria-label`.
- [ ] Modals trap focus and close on Escape.
- [ ] Contrast ratios meet WCAG AA (4.5:1 text, 3:1 graphical elements).

# 8. Implementation notes

<FILL: concrete engineering notes, API endpoints used, performance considerations, state management patterns>
