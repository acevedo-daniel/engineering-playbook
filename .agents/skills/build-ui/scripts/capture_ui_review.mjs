// Capture a UI review matrix with Playwright and record what each capture observed.
//
// The project supplies its own Playwright Page and one setup callback per state;
// this module imports nothing from Playwright, so it adds no dependency. Records
// follow the evidence format that check_ui_review.py reads, which other browser
// runners can also write.
//
//   import { captureUiReview, writeObserved } from "./capture_ui_review.mjs";
//   const records = await captureUiReview({ page, expected, view: "signup", root, states });
//   await writeObserved({ file, runId: expected.run_id, records });
//
// Each state is { setup, ready, timeout? }:
//   setup({ page, state, width, height, scheme }) navigates and triggers the state
//     with the project's existing test setup. It may return a cleanup function,
//     called after the capture: use it to release a response held for loading.
//   ready is a CSS selector that must be visible, or async (page) => void that
//     resolves when the state's observable signal is present. Never a fixed delay.
// Options: theme({ page, scheme }) switches the product's real theme toggle;
// readScheme(page) reports the scheme the page shows. Without them, the system
// color scheme is emulated and read back through matchMedia.

import { createHash } from "node:crypto";
import { mkdir, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";

export const DEFAULT_VIEWPORTS = [[390, 844], [768, 1024], [1440, 900]];
const SLUG = /^[a-z0-9][a-z0-9-]*$/;
const TEXT_LIMIT = 200;
const CONTROLS = "a[href], button, input, select, textarea, summary, [role=button], [role=link], [tabindex]";

function short(text) {
  const flat = String(text).replace(/\s+/g, " ").trim();
  return flat.length <= TEXT_LIMIT ? flat : `${flat.slice(0, TEXT_LIMIT - 3)}...`;
}

// Keep only origin and path: query strings and fragments can carry tokens or personal data.
function safeUrl(raw) {
  try {
    const url = new URL(raw);
    return url.protocol === "data:" ? "data: URL" : `${url.origin}${url.pathname}`;
  } catch {
    return "unparsable URL";
  }
}

function attachDiagnostics(page) {
  const sink = { errors: [], failed: [] };
  page.on("console", (message) => {
    if (message.type() === "error") sink.errors.push(short(message.text()));
  });
  page.on("pageerror", (error) => sink.errors.push(short(error.message)));
  page.on("requestfailed", (request) => {
    const type = request.resourceType();
    if (type === "image" || type === "font") {
      sink.failed.push({ type, url: safeUrl(request.url()), reason: short(request.failure()?.errorText ?? "failed") });
    }
  });
  page.on("response", (response) => {
    const type = response.request().resourceType();
    if ((type === "image" || type === "font") && response.status() >= 400) {
      sink.failed.push({ type, url: safeUrl(response.url()), reason: `HTTP ${response.status()}` });
    }
  });
  return sink;
}

async function waitReady(page, ready, timeout) {
  const signal = typeof ready === "string" ? ready : ready?.name || "custom readiness callback";
  try {
    if (typeof ready === "string") {
      await page.locator(ready).first().waitFor({ state: "visible", timeout });
    } else if (typeof ready === "function") {
      await ready(page);
    } else {
      throw new Error("no readiness signal declared");
    }
    await page.evaluate(() => document.fonts.ready.then(() => undefined));
    return { signal, met: true };
  } catch (error) {
    return { signal, met: false, error: short(error?.message ?? error) };
  }
}

async function measure(page, selector) {
  return page.evaluate((controls) => {
    const root = document.documentElement;
    const clientWidth = root.clientWidth;
    const clipped = (element) => {
      for (let node = element.parentElement; node && node !== document.body && node !== root; node = node.parentElement) {
        if (getComputedStyle(node).overflowX !== "visible") return true;
      }
      return false;
    };
    const describe = (element) => {
      const name = (element.getAttribute("aria-label") || element.textContent || element.getAttribute("name") || "").trim();
      return `${element.tagName.toLowerCase()}${element.id ? `#${element.id}` : ""}${name ? ` "${name.slice(0, 40)}"` : ""}`;
    };
    const outOfBounds = [];
    for (const element of document.querySelectorAll(controls)) {
      const box = element.getBoundingClientRect();
      const style = getComputedStyle(element);
      if (box.width === 0 || box.height === 0 || style.visibility === "hidden" || style.display === "none") continue;
      // Below-fold content scrolls vertically by design; only horizontal escape is suspicious.
      if ((box.left < -1 || box.right > clientWidth + 1) && !clipped(element)) {
        outOfBounds.push({ control: describe(element), left: Math.round(box.left), right: Math.round(box.right) });
      }
    }
    const brokenImages = [...document.images]
      .filter((image) => image.complete && image.naturalWidth === 0 && image.currentSrc)
      .map((image) => image.currentSrc);
    const brokenFonts = [...document.fonts].filter((font) => font.status === "error").map((font) => font.family);
    return {
      overflow: { scroll_width: root.scrollWidth, client_width: clientWidth },
      width: window.innerWidth,
      outOfBounds,
      brokenImages,
      brokenFonts,
    };
  }, selector);
}

function cellsFor(expected, view) {
  const entry = expected?.views?.find((candidate) => candidate.view === view);
  if (!entry) throw new Error(`view ${view} is not declared in the expected matrix`);
  if (!SLUG.test(view)) throw new Error(`view ${view} is not a lowercase slug`);
  return { states: entry.states, schemes: entry.schemes, viewports: entry.viewports ?? DEFAULT_VIEWPORTS };
}

export async function captureUiReview({ page, expected, view, root, states, theme, readScheme, timeout = 10000 }) {
  const runId = expected?.run_id;
  if (!runId) throw new Error("the expected matrix needs a run_id");
  const matrix = cellsFor(expected, view);
  const sink = attachDiagnostics(page); // before any navigation
  const records = [];
  for (const state of matrix.states) {
    const spec = states[state];
    if (!spec) {
      console.warn(`capture_ui_review: no setup for state ${state}; it stays missing evidence`);
      continue;
    }
    for (const [width, height] of matrix.viewports) {
      for (const scheme of matrix.schemes) {
        sink.errors.length = 0;
        sink.failed.length = 0;
        await page.setViewportSize({ width, height });
        await page.emulateMedia({ colorScheme: scheme });
        let cleanup;
        let ready;
        try {
          cleanup = await spec.setup({ page, state, width, height, scheme });
          if (theme) await theme({ page, scheme });
          ready = await waitReady(page, spec.ready, spec.timeout ?? timeout);
        } catch (error) {
          ready = { signal: typeof spec.ready === "string" ? spec.ready : "setup", met: false, error: short(error?.message ?? error) };
        }
        const path = `${view}/${state}/${width}-${scheme}.png`;
        const file = join(root, ...path.split("/"));
        await mkdir(dirname(file), { recursive: true });
        const image = await page.screenshot({ path: file, fullPage: true });
        const observed = await measure(page, CONTROLS);
        const shown = readScheme
          ? await readScheme(page)
          : await page.evaluate(() => (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
        if (typeof cleanup === "function") await cleanup();
        const failed = [
          ...sink.failed,
          ...observed.brokenImages.map((url) => ({ type: "image", url: safeUrl(url), reason: "not decoded" })),
          ...observed.brokenFonts.map((family) => ({ type: "font", url: short(family), reason: "font failed to load" })),
        ];
        records.push({
          run_id: runId,
          view,
          state,
          viewport: { width, height },
          scheme,
          path,
          sha256: createHash("sha256").update(image).digest("hex"),
          ready,
          observed: { scheme: shown, width: observed.width },
          overflow: observed.overflow,
          failed_resources: failed.filter(
            (item, index) => failed.findIndex((other) => other.type === item.type && other.url === item.url) === index,
          ),
          out_of_bounds: observed.outOfBounds,
          browser_errors: [...sink.errors],
        });
      }
    }
  }
  return records;
}

export async function writeObserved({ file, runId, records }) {
  await mkdir(dirname(file), { recursive: true });
  await writeFile(file, `${JSON.stringify({ run_id: runId, records }, null, 2)}\n`, "utf8");
}
