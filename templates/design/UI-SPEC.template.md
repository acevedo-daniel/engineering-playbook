---
document: UI-SPEC
type: implementation-interface-specification
status: approved
project: <FILL: project name>
authority: implementation-ui
inherits_from:
  - DESIGN-STANDARD.md
  - DESIGN.md
version: 1.0
last_reviewed: <FILL: YYYY-MM-DD>
---

# <FILL: Project Name> — UI Specification

> Detailed interface, state, responsive, and interaction specification.

# AI READING CONTRACT

This document is the authoritative, implementation-level source of truth for all user interfaces.

Core principle:
> **Generation IS specification and approval.** Every view, layout, responsive adaptation, interaction flow, and system state defined here is **APPROVED and READY FOR IMPLEMENTATION**. Do not leave `<TBD>` markers, ambiguous specifications, or pending reviews. The frontend developer or AI agent should be able to write working UI code immediately based solely on this document.

The AI must:

1. Follow specified hierarchy, component structure, and layout rules.
2. Implement all required states: default, loading, empty, and error.
3. Preserve semantic structure and accessibility (keyboard, focus, aria attributes).
4. Provide concrete numbers, values, and interaction behaviors for every view.
5. Keep responsive reflow logic explicit for mobile, tablet, and desktop.

# 1. Global interface rules

## Application shell

<FILL: header, sidebar, main content wrapper, and footer structure>

## Navigation

<FILL: public navigation, authenticated navigation, mobile drawer/bottom bar, breadcrumbs>

## Page container

<FILL: max-width, horizontal padding, centering rules>

## Standard spacing

<FILL: section gaps, card internal padding, item spacing>

## Repeated interaction patterns

<FILL: modal confirmations, slide-over sheets, dropdown menus, tooltips>

## Feedback patterns

<FILL: toast notifications (success/error/info), inline error messages, banner alerts>

## System states

Every production view must handle:
- **Default:** Clean display with standard data.
- **Loading:** Skeleton loaders or minimal spinners matching content geometry.
- **Empty:** Helpful guidance, illustration/icon, and a clear primary action to get started.
- **Error:** Human-readable error message with retry capability.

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
Related workflow: <FILL: core workflow from DESIGN.md>
```

**Purpose:** <FILL: what this view allows the user to accomplish>

**User goal:** <FILL: specific outcome the user expects>

**Success condition:** <FILL: measurable completion state>

## Information hierarchy

1. <FILL: highest priority element / metric / heading>
2. <FILL: primary content area or interactive list>
3. <FILL: secondary metadata / actions>

**Primary action:** <FILL: e.g. "Create New Project" button (primary color, top right)>

**Secondary actions:** <FILL: e.g. "Export CSV", "Filter" (outline buttons)>

**Destructive actions:** <FILL: e.g. "Delete" (danger text / dialog confirmation) or None>

## Layout

### Wireframe structure

```text
┌────────────────────────────────────────────────────────────┐
│ [Breadcrumbs / Page Title]             [Primary Action]    │
├────────────────────────────────────────────────────────────┤
│ [Search Bar / Filters]                                     │
├────────────────────────────────────────────────────────────┤
│                                                            │
│ [Primary Content Area: Table / Grid / Form]                │
│                                                            │
├────────────────────────────────────────────────────────────┤
│ [Pagination / Summary Stats]                               │
└────────────────────────────────────────────────────────────┘
```

**Wireframe notes:** <FILL: layout details, flex/grid alignment, visual anchors>

### Responsive behavior

| Viewport | Layout | Key changes |
|---|---|---|
| Desktop (>=1024px) | <FILL: multi-column layout, persistent navigation> | <FILL> |
| Tablet (768px - 1023px) | <FILL: 2-column or stacked layout> | <FILL> |
| Mobile (<768px) | <FILL: single-column, full-width cards, drawer menu> | <FILL> |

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

### Table / List behavior (if applicable)

**Columns / fields:** <FILL: column names and alignment>

**Default sort:** <FILL: e.g. updated_at descending>

**Search:** <FILL: e.g. instant filter debounced at 300ms>

**Filters:** <FILL: e.g. status dropdown with multi-select>

**Pagination:** <FILL: e.g. 25 items per page with server pagination controls>

**Row actions:** <FILL: view details, edit, delete menu>

### Dialogs and overlays (if applicable)

#### Dialog: <FILL: Dialog Name>

**Trigger:** <FILL: button or action that opens it>

**Purpose:** <FILL: confirmation, quick edit, detail preview>

**Content:** <FILL: inputs or message text>

**Primary action:** <FILL: "Confirm" / "Save Changes">

**Cancel / dismiss:** <FILL: Esc key, backdrop click, "Cancel" button>

**Mobile behavior:** <FILL: full-screen modal or bottom sheet>

## States

| State | Visual presentation & Behavior |
|---|---|
| **Default** | <FILL: populated view with healthy data> |
| **Loading** | <FILL: skeleton screens matching exact card/table row geometry> |
| **Empty** | <FILL: icon, message, and direct call-to-action button> |
| **Error** | <FILL: error illustration, friendly description, and "Retry" button> |

## Accessibility

**Heading structure:** <FILL: h1 for page title, h2 for sections, h3 for cards>

**Keyboard order:** <FILL: tab order: header -> filters -> table rows -> pagination>

**Focus behavior:** <FILL: visible ring-2 focus indicator on all interactive controls>

**Screen-reader labels:** <FILL: aria-labels on icon-only buttons and status badges>

## Microcopy

| Element | Copy |
|---|---|
| Page title | <FILL> |
| Primary CTA | <FILL> |
| Empty-state message | <FILL> |
| Error message | <FILL> |
| Success confirmation | <FILL> |

## Acceptance criteria

- [ ] View matches the responsive layout for desktop, tablet, and mobile.
- [ ] Loading skeletons accurately mirror the loaded layout.
- [ ] Empty state renders with actionable primary CTA.
- [ ] Error state provides clear feedback and retry mechanism.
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

**States:** default, hover, focus, active, disabled, loading.

**Responsive behavior:** <FILL: desktop size vs touch-friendly mobile target (min 44px)>

# 5. Global state matrix

| View / Feature | Loading | Empty | Error | Disabled | Offline / Network |
|---|:---:|:---:|:---:|:---:|:---:|
| <FILL: View 1> | Skeleton | Actionable CTA | Alert + Retry | Grayed + Tooltip | Banner |
| <FILL: View 2> | Spinner | Message | Toast | Opacity 50% | Banner |

# 6. Responsive matrix

| View | Mobile (<768px) | Tablet (768-1023px) | Desktop (>=1024px) |
|---|---|---|---|
| <FILL: View 1> | <FILL: single column card stack> | <FILL: 2-col grid> | <FILL: full table with side panel> |
| <FILL: View 2> | <FILL> | <FILL> | <FILL> |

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
