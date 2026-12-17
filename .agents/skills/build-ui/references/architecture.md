# UI architecture

Read this before building a view that loads data, takes input, or replaces an existing interface. It states stack-neutral rules; the matching reference in `stacks/` shows how a stack applies them.

## State ownership

Give every piece of state one owner and derive everything else from it.

- **Server state:** records the backend owns. Read them through the project's data layer, keep one cached copy per query, and invalidate it after a write instead of hand-editing copies in several components.
- **URL state:** anything a user would share, bookmark, or restore with Back: the current record, tab, filters, sort, search, and page. Read it from the address and write it back on change.
- **Local UI state:** transient presentation such as an open menu, a hover, or an unsent draft. Keep it in the smallest component that needs it.
- Never copy one owner's value into another to keep them in sync; compute the derived value where it is used.

## Component composition

- Avoid multiplying boolean mode props (such as `isCompact`, `showHeader`, `withFooter`) on shared components; compose structure through `children` and compound subcomponents, or add an explicit variant or wrapper component for each distinct role.

## Data loading without waterfalls

- Start independent requests together; a child must not wait for a parent's response before starting a request that does not depend on it.
- Fetch a view's data at its route or section boundary, not deep in leaf components that mount one after another.
- Chain requests only on a real data dependency, and show the part that is already available while the dependent part loads.
- Bound each request with the data layer's timeout and surface its failure as the view's error state.

## Forms and writes

- Validate on the client for fast feedback and again at the server boundary, which is the authority; show server errors next to the fields they concern.
- Make each submission idempotent: disable or ignore repeat submits while one is pending, and send an idempotency key or a natural unique key when a retry could create a duplicate.
- Keep entered values after a failure and say what to change.
- Update the interface optimistically only when the write is reversible and the rollback is visible; otherwise show the pending state until the server confirms.
- Give inputs a meaningful `name`, the correct `type`, `autocomplete`, and `inputmode`; never block pasting; when submission fails validation, move focus to the first invalid field.
- Warn before navigating away from unsaved edits, and give destructive actions an undo window when a confirmation step would interrupt a frequent workflow.

## Loading, empty, and error boundaries

- Place one boundary per independently loading region, so a slow or failing section never blanks the whole view.
- Each boundary renders loading, empty, and error distinctly, using the recipes in [patterns](patterns.md) › System states.
- An error boundary offers a retry that keeps the user's context: filters, scroll position, and entered values.
- Unexpected errors reach the project's error reporting; the user sees a recovery action, never a stack trace.

## Layout stability

- Reserve space for media with intrinsic dimensions or a fixed aspect ratio before it loads.
- Size loading placeholders like the content they precede, so the layout does not jump when data arrives.
- Insert late content, such as banners and notices, where it does not push content the user is reading or about to press.
- Load web fonts with a fallback whose metrics match the final font closely enough that text does not reflow visibly.

## Incremental redesigns

Replace an existing interface region by region, never in one cutover.

1. Map legacy colors, sizes, and components to the new tokens and primitives before touching views.
2. Choose a boundary that can switch on its own: a route, a section, or a shared component with every caller.
3. Build the new version behind that boundary, keep the old one working beside it, and switch callers one boundary at a time.
4. Extend the stack's enforcement, such as lint rules, to each boundary as it migrates, so new code cannot reintroduce legacy values.
5. Delete each legacy component and token mapping after its last caller moves.
