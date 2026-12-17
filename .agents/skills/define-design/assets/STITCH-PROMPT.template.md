<!--
TEMPLATE — Google Stitch prompt
Place: returned in chat for the user to paste into Google Stitch; never saved in the project
When: the user chooses Google Stitch in define-design › Direction.
Fill every field from the user's answers and approved facts; never invent product facts. Return only the text below this comment.
-->

Design <FILL: number of directions, 2-3> distinct visual directions for the product below. Keep the content and structure identical across directions so they differ only in visual treatment.

**Product**

- Name and description: <FILL: product name and what it does in one or two sentences>
- Audience and context: <FILL: users, devices, environment, and how often they use it>
- Surfaces: <FILL: public marketing pages, the app workspace, or both, and which matters most>
- Key routes: <FILL: the main routes or screens, one line each>
- Critical flows: <FILL: one or two tasks users must complete, as ordered steps>

**Visual brief**

- Expression: <FILL: E0-E3 tier and its one-line description from build-ui craft>
- Density: <FILL: D0-D4 tier and its one-line description from build-ui craft>
- Color schemes: <FILL: light, dark, or both, and the default>
- Brand assets: <FILL: logo, colors, and fonts to use, or "none; propose them">
- References: <FILL: each reference with one thing to take and one to avoid, or "none">

**Fixed constraints**

- Body text contrast is at least 4.5:1; large text and meaningful UI graphics reach at least 3:1 against adjacent surfaces.
- Use realistic content for this product; never invent metrics, customer logos, or testimonials. Use neutral placeholders where real content is unknown.
- One accent hue per screen; semantic colors appear only on real statuses and errors.
- Never show status, error, or selection by color alone; pair it with text, an icon, or a visible marker.

**Output**

For each direction:

1. The key screen (<FILL: the key screen's route>) at 390px and 1440px wide, in every color scheme listed above.
2. A style specimen: the type scale, color swatches with their names, buttons, inputs including an error state, a card, table rows, badges, and an empty state.
3. Export the screens as screenshots and export the design system as a `DESIGN.md`.
