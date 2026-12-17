---
status: template
---

<!--
TEMPLATE — DESIGN.md
Place: /design/DESIGN.md
When: the product has a visual user interface.
Written by define-design. Set status: approved only after the user approves the design preview screenshots.
Remove this comment when materializing the document.
-->

# Design

## Brief

- Product: <FILL: what it does and which surfaces matter most>
- Audience and context: <FILL: users, devices, environment, and frequency>
- Expression tier: <FILL: one of E0-E3 from build-ui craft, and the product fact that justifies it>
- Density tier: <FILL: one of D0-D4 from build-ui craft, and the product fact that justifies it>
- Signature move: <FILL: one buildable move stated with exact values or token names, and where it appears>
- Color schemes: <FILL: light, dark, or both; default and whether users can switch>

## References

<!-- <OPTIONAL: omit this section when there are no references> -->

Store image references as `design/references/NN-<name>.png`. After approval, `design/references/00-approved-specimen-<scheme>.png` and `design/references/00-approved-key-screen-<scheme>.png` hold the approved preview captures that implementation is compared against.

| Reference (image, URL, or code path) | Source / license                        | Take              | Avoid             |
| ------------------------------------ | --------------------------------------- | ----------------- | ----------------- |
| <FILL: reference>                    | <FILL: origin and license, or Own work> | <FILL: one thing> | <FILL: one thing> |

## Voice

Language selects copy; locale formats dates, numbers, and currency; register sets tone, pronouns, and regionalisms. Never infer register, pronouns, slang, or regional voice from locale.

- Language and BCP 47 locale: <FILL: decide each explicitly>
- Register: <FILL: tone and pronouns>
- Regional voice: <FILL: explicit regionalisms or neutral wording>
- Terminology: <FILL: canonical product terms and words to avoid>

## Visual rules

Each rule is a constraint a reviewer can check on a screen. Name tokens from Token registry; never restate their values here.

- Accent limits: <FILL: accent tokens, the elements allowed to use them, and the maximum per view>
- Elevation policy: <FILL: which surfaces may use each shadow token, and where elevation is never used>
- Icon family and stroke: <FILL: one family, stroke width, and the allowed size tokens>
- Motion constraints: <FILL: animated properties allowed, duration tokens by use, and the reduced-motion behavior>
- Imagery rules: <FILL: image treatment, aspect ratios, and the surfaces allowed to show imagery>

## Product anti-patterns

<!-- <OPTIONAL: list visual choices to reject in this product; otherwise omit this section> -->

When review fixes the same visual finding twice in this project, add it here as one line: the pattern to reject and what to use instead.

## Token registry

Implemented in: <FILL: exact token file path>

Change this registry and that file in the same change. When they disagree, this registry wins and the code is corrected.

<!--
The CSS :root and oklch() examples are the Web default.
For a native mobile, desktop, or terminal UI with a different token format,
replace the CSS blocks with the project's native syntax and keep the same semantic roles.
-->

<!-- <OPTIONAL: a project that ships Web and mobile from one token set, or shares tokens across repositories, may keep a W3C DTCG 2025.10 JSON source per define-design's adapter table; name that file in Implemented in and keep the CSS custom properties as its Web output> -->

```css
:root {
  --radius: <FILL: length in rem or px>;
  --background: <FILL: oklch()>;
  --foreground: <FILL: oklch()>;
  --card: <FILL: oklch()>;
  --card-foreground: <FILL: oklch()>;
  --popover: <FILL: oklch()>;
  --popover-foreground: <FILL: oklch()>;
  --primary: <FILL: oklch()>;
  --primary-foreground: <FILL: oklch()>;
  --secondary: <FILL: oklch()>;
  --secondary-foreground: <FILL: oklch()>;
  --muted: <FILL: oklch()>;
  --muted-foreground: <FILL: oklch()>;
  --accent: <FILL: oklch()>;
  --accent-foreground: <FILL: oklch()>;
  --destructive: <FILL: oklch()>;
  --destructive-foreground: <FILL: oklch()>;
  --success: <FILL: oklch()>;
  --success-foreground: <FILL: oklch()>;
  --warning: <FILL: oklch()>;
  --warning-foreground: <FILL: oklch()>;
  --info: <FILL: oklch()>;
  --info-foreground: <FILL: oklch()>;
  --border: <FILL: oklch()>;
  --input: <FILL: oklch()>;
  --ring: <FILL: oklch()>;
  --shadow-xs: <FILL: CSS box-shadow value>;
  --shadow-sm: <FILL: CSS box-shadow value>;
  --shadow-lg: <FILL: CSS box-shadow value>;
}
```

<!-- <OPTIONAL: include `.dark` only when dark mode is selected; specify every changed color pair and shadow explicitly> -->

```css
.dark {
  /* <FILL: explicit overrides of the named root tokens, with full oklch() colors> */
}
```

| Role                                                       | Size / line height         | Weight         | Tracking         | Class         |
| ---------------------------------------------------------- | -------------------------- | -------------- | ---------------- | ------------- |
| <FILL: one row per display, heading, body, and label role> | <FILL: size / line height> | <FILL: weight> | <FILL: tracking> | <FILL: class> |

| Font role | Family and fallback         | Weights         | Token / class                  |
| --------- | --------------------------- | --------------- | ------------------------------ |
| UI        | <FILL: family and fallback> | <FILL: weights> | <FILL: --font-ui / class>      |
| Heading   | <FILL: family and fallback> | <FILL: weights> | <FILL: --font-heading / class> |

<!-- <OPTIONAL: include when the layout changes across widths; a single fixed-size surface has no modes> -->
## Breakpoints and layout modes

<!-- Widths use the platform's layout unit. Keep the defaults unless the content needs another switch point, and record any deliberate override here and in code. -->

| Mode    | Width                                          | Layout                                     |
| ------- | ---------------------------------------------- | ------------------------------------------ |
| Compact | <FILL: width range, default below 768>         | <FILL: navigation, columns, and container> |
| Medium  | <FILL: width range, default 768 to below 1024> | <FILL: navigation, columns, and container> |
| Wide    | <FILL: width range, default 1024 and above>    | <FILL: navigation, columns, and max-width> |
