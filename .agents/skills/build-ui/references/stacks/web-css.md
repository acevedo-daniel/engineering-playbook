# Web and CSS

Read this adapter for any browser UI. It maps [craft](../craft.md) and [patterns](../patterns.md) to CSS and HTML. A framework adapter, such as [React, Tailwind CSS, and shadcn/ui](react-tailwind-shadcn.md), maps these properties to its own utilities and components.

## Units and tokens

- Craft's logical pixels are CSS px; express type sizes in `rem` from a 16px root when the project already does.
- Store tokens as CSS custom properties in `:root` and override the same names in `.dark` (or the project's scheme attribute). Write colors as full `oklch()` values.
- Set `color-scheme: light dark` on the root when both schemes are approved, so native controls and scrollbars follow the scheme.

## Mappings

| Craft or pattern rule   | CSS or HTML                                                                                                                         |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Focus ring              | `:focus-visible { outline: 2px solid var(--ring); outline-offset: 2px; }`                                                           |
| Focus under sticky bars | `scroll-padding-top` on the scroll container equal to the sticky header's height                                                    |
| Tabular numerals        | `font-variant-numeric: tabular-nums`                                                                                                |
| Balanced headings       | `text-wrap: balance` on headings                                                                                                    |
| Prose measure           | `max-width: 65ch` on prose blocks                                                                                                   |
| Control shadow token    | `--shadow-xs: 0 1px 2px rgb(0 0 0 / 0.05)`                                                                                          |
| Enter easing            | `cubic-bezier(0.16, 1, 0.3, 1)`                                                                                                     |
| Press feedback          | `transform: scale(0.98)` on `:active`                                                                                               |
| Hover lift              | `transform: translateY(-1px)` on `:hover` of clickable cards in D0-D2                                                               |
| Reduced motion          | `@media (prefers-reduced-motion: reduce)` removes transforms and smooth scrolling and keeps opacity or immediate changes            |
| Overflow guard          | `min-width: 0` on flex and grid children that hold text; `overflow-wrap: anywhere` on long identifiers                              |
| Intrinsic media         | `width` and `height` attributes on every `<img>`, or `aspect-ratio` on its box, so the layout reserves space before the image loads |
| Explicit transitions    | List animated properties explicitly (prefer `transform` and `opacity`); never `transition: all`                                     |
| Contained overlays      | `overscroll-behavior: contain` on dialogs, drawers, sheets, and inner scroll containers                                             |
| Unclipped overlays      | Keep `overflow: hidden` or `clip` off menu and tooltip ancestors; if the layout needs it, use the `popover` top layer or a portal   |
| Zoom preservation       | Never `user-scalable=no` or `maximum-scale=1` in the viewport meta tag                                                              |
| Locale formatting       | `Intl.DateTimeFormat` and `Intl.NumberFormat` with the BCP 47 locale in `DESIGN.md` › Voice; no hardcoded formats                   |

## Breakpoints

Default layout breakpoints are 768px (Medium) and 1024px (Wide) unless `DESIGN.md` › Breakpoints and layout modes registers others. Write mobile-first `@media (min-width: ...)` queries, and use container queries for a component whose layout depends on its slot rather than the viewport.

## Semantics and ARIA state

Use native elements first; add ARIA only to expose state that the element cannot express.

- Active navigation destination: `aria-current="page"`.
- Field error: `aria-invalid="true"` on the control and `aria-describedby` pointing to the error text.
- Disclosure, menu, or accordion trigger: `aria-expanded` and `aria-controls`.
- Sorted table column: `aria-sort` on its header cell.
- Region loading in place: `aria-busy="true"` until content is ready; announce completion or failure through a polite live region.
- Icon-only control: `aria-label`, or visually hidden text inside the control.

## Token enforcement

CSS-only projects enforce raw-value discipline with an existing Stylelint configuration when present, disallowing raw hex, rgb, hsl, or oklch colors outside the token file. Otherwise `build-ui` review enforces it (Detection on the `record-lesson` prevention ladder); do not add a linter only for this check.
