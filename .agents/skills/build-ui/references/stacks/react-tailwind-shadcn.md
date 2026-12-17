# React, Tailwind CSS v4, and shadcn/ui

Use the project's existing setup. This adapter builds on [web-css](web-css.md) and maps it to Tailwind utilities and shadcn/ui primitives. Sources: [theming](https://ui.shadcn.com/docs/theming), [Tailwind v4](https://ui.shadcn.com/docs/tailwind-v4), [Next.js dark mode](https://ui.shadcn.com/docs/dark-mode/next), and [next/font](https://nextjs.org/docs/app/api-reference/components/font), [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect), and [notFound](https://nextjs.org/docs/app/api-reference/functions/not-found).

## Primitive setup

Ask before running init/add or installing fonts, themes, or browsers: these commands add dependencies. Once authorized, use the project's package runner:

```bash
npx shadcn@latest init
npx shadcn@latest add button input label textarea select checkbox dialog sheet dropdown-menu table badge card tabs tooltip skeleton toast
```

`init` prompts for a base primitive library and a preset; keep the project's existing choice, and accept the CLI default for a new project. Read `components.json` for aliases and the CSS file. Enable CSS-variable theming; keep primitives in `components/ui/`. Use [blocks](https://ui.shadcn.com/blocks) and component examples as code references for the required section, adapting content and tokens to the product.

## Tokens and themes

Store full `oklch()` colors in `:root` and override the same tokens in `.dark`. Expose semantic pairs through `@theme inline`; never wrap a full oklch token with `hsl()`.

```css
@import "tailwindcss";
@import "shadcn/tailwind.css";
@custom-variant dark (&:is(.dark *));
@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-success: var(--success);
  --color-success-foreground: var(--success-foreground);
  --color-warning: var(--warning);
  --color-warning-foreground: var(--warning-foreground);
  --color-info: var(--info);
  --color-info-foreground: var(--info-foreground);
  --radius-sm: calc(var(--radius) * 0.6);
  --radius-md: calc(var(--radius) * 0.8);
  --radius-lg: var(--radius);
  --radius-xl: calc(var(--radius) * 1.4);
  --font-sans: var(--font-ui);
  --font-display: var(--font-heading);
}
```

Retain the generated mappings for card, popover, secondary, muted, accent, destructive, border, input, ring, and any chart/sidebar tokens used by the project. Set `--radius` and contrast-checked `--success`, `--warning`, `--info` plus their `-foreground` pairs in both schemes. Use the values from `DESIGN.md`.

Use `next/font` to load approved families with `variable: "--font-ui"` and `variable: "--font-heading"`; attach their `.variable` classes on the root layout. Use local fonts when brand files are supplied. For a single family, map both roles to its variable.

When both schemes are approved, wrap the layout with `next-themes` using `attribute="class"`, `defaultTheme="system"`, `enableSystem`, and `disableTransitionOnChange`. Set `suppressHydrationWarning` on `<html>` and wait for mount before rendering theme-dependent toggle state. A single-scheme product does not need a switch.

## Variants and utilities

- Customize tokens first; for a distinct control role, add a `cva` variant inside `components/ui/` and expose it through the primitive's typed variant prop.
- Use the project's `cn()` helper for conditional utility composition (current shadcn installs it from the `cn` package; older projects define it with `clsx` plus `tailwind-merge`); never use it to hide per-call color, radius, or shadow overrides.
- Use `text-balance` for headings, `tabular-nums` for comparable numbers, and `size-*` for equal width/height controls or icons.
- Use one lucide stroke width (default 2) across equal-role icons; use an existing approved icon family instead when the product already has one.

## Reject raw interactive elements

Add this entry to the existing ESLint flat config, preserving its parser and existing rules. Merge the selectors into any existing `no-restricted-syntax` array so other restrictions stay active. Adjust file/ignore patterns for the project's source roots.

```javascript
{
  files: ["src/**/*.{jsx,tsx}"],
  ignores: ["**/components/ui/**", "**/*.{test,spec}.*"],
  rules: {
    "no-restricted-syntax": [
      "error",
      ...["button", "input", "select", "textarea", "dialog"].map((name) => ({
        selector: `JSXOpeningElement[name.type='JSXIdentifier'][name.name='${name}']`,
        message: "Compose a primitive from components/ui instead of a raw interactive element.",
      })),
    ],
  },
}
```

This `ignores` applies only to this entry: primitive files still receive normal linting from other entries.

During a redesign, scope this entry to the directories already migrated, such as `files: ["src/features/billing/**/*.{jsx,tsx}"]`, and add each directory as it migrates. Return to `**/*.{jsx,tsx}` when the last legacy directory moves; never widen `ignores` to silence a migrated directory.

Verify one page fixture containing all five raw tags fails lint, while a primitive under `components/ui/` and a page composing `Button` pass. The rule rejects lowercase JSX elements; aliases or `createElement()` must still respect the three-layer contract in review.

## Rendering and effects

- Compute derived values during render; do not copy props or state into new state and sync it with an effect.
- Use effects only to synchronize with an external system, such as a subscription, a timer, or a browser API, and return a cleanup for each.
- Handle user-triggered work in event handlers, not in effects that watch state.
- Load route data in Server Components or the project's data layer and start independent requests together; never chain fetches through nested effects.
- Key list items by stable record IDs, never by array index for reorderable or filterable lists.
- Declare components at module level; a component defined inside another remounts on every render.
- Add memoization only where a measured render cost justifies it.

## Optional design preview route

A dev-only route renders the real tokens and primitives in one page. It is the capture target for cross-cutting changes at the `full` verification level, compared with the approved captures in `design/references/00-approved-specimen-<scheme>.png` and `design/references/00-approved-key-screen-<scheme>.png`. Add it only when the project wants it.

```tsx
// src/app/design-preview/page.tsx
import { notFound } from "next/navigation";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

const swatches = ["background", "foreground", "primary", "muted", "success", "warning", "info"];

export default function DesignPreviewPage() {
  if (process.env.NODE_ENV === "production") {
    notFound();
  }

  return (
    <main className="mx-auto grid max-w-5xl gap-12 p-8">
      <section className="grid grid-cols-2 gap-4 md:grid-cols-4">
        {swatches.map((name) => (
          <div key={name} className="rounded-lg border p-4" style={{ background: `var(--${name})` }}>
            <span className="text-sm">{name}</span>
          </div>
        ))}
      </section>
      <section className="flex flex-wrap items-center gap-4">
        <Button>Primary</Button>
        <Button variant="outline">Secondary</Button>
        <Input aria-label="Email" aria-invalid placeholder="name@example.com" />
        <Badge>Active</Badge>
      </section>
    </main>
  );
}
```

Extend it with the type scale, a card, table rows, an empty state, and the signature move from `DESIGN.md`, all composed from the project's primitives.
