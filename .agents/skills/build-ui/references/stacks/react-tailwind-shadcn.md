# React, Tailwind CSS v4, and shadcn/ui

Use the project's existing setup. This adapter builds on [web-css](web-css.md) for React and Tailwind CSS v4 projects. shadcn/ui is the preferred primitive layer for new React + Tailwind projects, not a requirement. In this reference, the primitive directory means shadcn/ui's `ui` alias in `components.json` (default `components/ui/`) or the existing library's wrapper directory. Verify version-sensitive React, Tailwind, shadcn/ui, or framework APIs against the installed versions per [external documentation](../../../implement-task/references/external-docs.md). Sources: [theming](https://ui.shadcn.com/docs/theming), [Tailwind v4](https://ui.shadcn.com/docs/tailwind-v4), [Next.js dark mode](https://ui.shadcn.com/docs/dark-mode/next), [next/font](https://nextjs.org/docs/app/api-reference/components/font), [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect), and [notFound](https://nextjs.org/docs/app/api-reference/functions/not-found).

## Primitive setup

When the project already uses another primitive or component library (such as MUI, Mantine, Chakra, or custom Radix or React Aria primitives), keep it instead of installing shadcn/ui beside it, and apply the token, guard, and rendering rules here to its primitive directory.

Ask before running init/add or installing fonts, themes, or browsers: these commands add dependencies. Once authorized, use the project's package runner:

```bash
npx shadcn@latest init
npx shadcn@latest add button input label
```

Install only the primitives the approved views in scope need, and extend the set as views require them. Never use the deprecated `toast` component; for toast notifications, use `sonner` (`npx shadcn@latest add sonner`).

`init` prompts for a base primitive library and a preset; keep the project's existing choice, and accept the CLI default for a new project. Read `components.json` for aliases and the CSS file. Enable CSS-variable theming; keep primitives in the `ui` alias that `components.json` names. Use [blocks](https://ui.shadcn.com/blocks) and component examples as code references for the required section, adapting content and tokens to the product.

## Tokens and themes

Store full `oklch()` colors in `:root` and override the same tokens in `.dark`. Expose semantic pairs through `@theme inline`; never wrap a full oklch token with `hsl()`.

```css
@import "tailwindcss";
@import "shadcn/tailwind.css"; /* shadcn/ui projects only */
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

With shadcn/ui, retain the generated mappings for card, popover, secondary, muted, accent, destructive, border, input, ring, and any chart/sidebar tokens used by the project; with another primitive library, map the same semantic tokens its primitives read. Set `--radius` and contrast-checked `--destructive-foreground`, `--success`, `--warning`, `--info` plus their `-foreground` pairs in both schemes. Use the values from `DESIGN.md`.

In Next.js, load approved families with `next/font` using `variable: "--font-ui"` and `variable: "--font-heading"`, and attach their `.variable` classes on the root layout. In other React setups (such as Vite or React Router), load them with local `@font-face` rules or stylesheet imports mapped to the same `--font-ui` and `--font-heading` variables. Use local fonts when brand files are supplied. For a single family, map both roles to its variable.

When both schemes are approved in Next.js, wrap the layout with `next-themes` using `attribute="class"`, `defaultTheme="system"`, `enableSystem`, and `disableTransitionOnChange`; set `suppressHydrationWarning` on `<html>` and wait for mount before rendering theme-dependent toggle state. In other React apps, toggle the `.dark` class on `document.documentElement` from the project's existing theme state, or a small provider synced to `prefers-color-scheme`. A single-scheme product does not need a switch.

## Variants and utilities

- Customize tokens first; for a distinct control role, add a variant inside the primitive directory with the project's variant helper (`cva` with shadcn/ui) and expose it through the primitive's typed variant prop.
- Use the project's class-merge helper (`cn()` with shadcn/ui) for conditional utility composition (current shadcn installs it from the `cn` package; older projects define it with `clsx` plus `tailwind-merge`); never use it to hide per-call color, radius, or shadow overrides.
- Use `text-balance` for headings, `tabular-nums` for comparable numbers, and `size-*` for equal width/height controls or icons.
- Use one lucide stroke width (default 2) across equal-role icons; use an existing approved icon family instead when the product already has one.
- Avoid boolean-prop proliferation on product components; prefer `children`, compound subcomponents, or explicit variants or wrapper components.

## Lint guards for primitives and tokens

Add this entry to the existing ESLint flat config, preserving its parser and existing rules. Merge the selectors into any existing `no-restricted-syntax` array so other restrictions stay active. Adjust file/ignore patterns for the project's source roots.

```javascript
{
  files: ["src/**/*.{jsx,tsx}"],
  ignores: ["**/components/ui/**", "**/*.{test,spec}.*"], // primitive directory: shadcn/ui default; use the project's own
  rules: {
    "no-restricted-syntax": [
      "error",
      ...["button", "input", "select", "textarea", "dialog"].map((name) => ({
        selector: `JSXOpeningElement[name.type='JSXIdentifier'][name.name='${name}']`,
        message: "Compose a primitive from the project's primitive directory instead of a raw interactive element.",
      })),
      {
        selector: "JSXAttribute[name.name='className'] Literal[value=/\\[(?:#[0-9a-fA-F]{3,8}|(?:rgb|rgba|hsl|hsla|oklch)\\(|\\d+(?:\\.\\d+)?(?:px|rem)\\b)/]",
        message: "Use a registered design token utility instead of an arbitrary color or size value.",
      },
      {
        selector: "JSXAttribute[name.name='style'] Literal[value=/(?:#[0-9a-fA-F]{3,8}\\b|\\b(?:rgb|rgba|hsl|hsla|oklch)\\()/]",
        message: "Use a CSS custom property token (var(--...)) instead of a raw color value.",
      },
    ],
  },
}
```

Template literals and standalone CSS files fall outside these JSX literal selectors; Stylelint, when configured, and code or UI review cover them.

This `ignores` applies only to this entry: primitive files still receive normal linting from other entries.

During a redesign, scope this entry to the directories already migrated, such as `files: ["src/features/billing/**/*.{jsx,tsx}"]`, and add each directory as it migrates. Return to `src/**/*.{jsx,tsx}` when the last legacy directory moves; never widen `ignores` to silence a migrated directory.

Verify that a page fixture fails lint when it contains all five raw tags, an arbitrary color or size in `className` (including inside a `cn()` call), and a raw color in `style`. A primitive inside the primitive directory and a page that composes `Button` with token utilities must pass. The rule rejects lowercase JSX elements; aliases or `createElement()` must still respect the three-layer contract in review.

## Rendering and effects

- Compute derived values during render; do not copy props or state into new state and sync it with an effect.
- Use effects only to synchronize with an external system, such as a subscription, a timer, or a browser API, and return a cleanup for each.
- Handle user-triggered work in event handlers, not in effects that watch state.
- Load route data in Server Components or the project's data layer and start independent requests together; never chain fetches through nested effects.
- Key list items by stable record IDs, never by array index for reorderable or filterable lists.
- Declare components at module level; a component defined inside another remounts on every render.
- Add memoization only where a measured render cost justifies it.

## Server and bundle boundaries

- In Next.js or other React Server Components apps, authenticate, authorize, and validate every Server Action like a public HTTP endpoint; never rely on UI guards alone.
- In server rendering and Server Components, never keep request-scoped or user-specific state in module-level mutable variables.
- Pass only the minimal non-sensitive fields across the server-to-client component boundary.
- Avoid barrel imports from large icon or component libraries when they inflate client bundles, and dynamically import heavy client-only widgets (charts, rich editors) when they slow initial load.

## Optional design preview route

A dev-only route renders the real tokens and primitives in one page. It is the capture target for cross-cutting changes at the `full` verification level, compared with the approved captures in `design/references/00-approved-specimen-<scheme>.png` and `design/references/00-approved-key-screen-<scheme>.png`. Add it only when the project wants it. The snippet is a Next.js App Router example.

```tsx
// Adjust imports to the project's primitive directory and component names.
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

In Vite or other React routers, register the route only when `import.meta.env.DEV` or the build's non-production flag is true.

Extend it with the type scale, a card, table rows, an empty state, and the signature move from `DESIGN.md`, all composed from the project's primitives.
