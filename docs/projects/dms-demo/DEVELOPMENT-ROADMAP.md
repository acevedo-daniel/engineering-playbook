---
document: DEVELOPMENT-ROADMAP
version: 4
mode: decision
type: project-roadmap
status: active
scope: single-project
authority: planning-and-execution
---

# DMS — Development Roadmap

> Actionable execution roadmap for the complete visual/UX rework and final release closure of the DMS public demo for Atelier Dental.

# AI READING CONTRACT

Mode: **decision** (Canonical contract: `USAGE.md`). Defines approved target reality; specifications command the transformation of existing code.

Rules:

1. This is a rework and refinement of an already functional product, not a greenfield build. Existing domain behavior is preserved unless explicitly extended by approved feature roadmaps.
2. The **Apple-grade, serene, and warm clinical design system (Design System v2)** is the persistent visual authority:
   - **Cupertino Font Stack:** `Plus Jakarta Sans` for titles/display (`--font-display`), `Inter` for interfaces/forms/body (`--font-sans`), and `Geist Mono` strictly isolated to identifiers (`AT-1001`) and digital clock slots (`--font-mono`).
   - **Refined Weight Normalization:** Elimination of harsh `font-bold` and `font-black` in favor of Apple standard `font-semibold` and `font-medium`.
   - **Calm Product Copy:** Complete eradication of "demo-tech" developer console jargon in favor of natural clinical terminology.
   - **Tactile UI Physics:** Compound micro-depth (`1px border + --shadow-xs`), fluid spring overlays, and custom tactile controls (such as the bespoke datetime picker).
3. Complete phases in sequence. Do not perform cosmetic regressions that contradict the established design language.
4. Keep the roadmap as the living execution source alongside `docs/FEATURES-ROADMAP.md`.

---

## 1. Project Objective & Focus

### 1.1 Objective

Transform the existing DMS dental-practice demo into a finished portfolio product of the highest tier. The project brings appointments, patient records, a treatment catalog, and operational notes together for a single fictional practice (**Atelier Dental**), delivered with the serenity, elegance, and velocity of modern Apple software.

This initiative is a **complete visual/UX rework plus targeted clinical workflow refinements**, preserving strict relational PostgreSQL integrity, zero PII exposure, deterministic seed reproducibility, and full WCAG AA accessibility.

### 1.2 Current Focus

- **Active Phase:** Portfolio release closed after Phase 7 completion
- **Next Phase:** None — maintenance only
- **Immediate Outcome:** Clinical ergonomics, responsive surfaces, documentation, and release verification are complete.

---

## 2. Roadmap Overview

| Phase       | Milestone / Outcome                                                                       | Priority | Status    |
| ----------- | ----------------------------------------------------------------------------------------- | :------: | :-------: |
| **Phase 1** | Design foundation, token system & top-navigation workspace shell                          |    P0    | Completed |
| **Phase 2** | Schedule rebuilt as hero workspace with connected appointment context & ghost slots       |    P0    | Completed |
| **Phase 3** | Patient directory & record rebuilt with living context, alerts & chronology filters       |    P0    | Completed |
| **Phase 4** | Today, Notes & Treatments rebuilt with "Up Next" focus & prefilled booking links          |    P0    | Completed |
| **Phase 5** | Public Home & Demo Access transformed with Dynamic Studio Stage & Bento Grid              |    P1    | Completed |
| **Phase 6** | Design system finalization, responsive hardening & quality release gates                  |    P0    | Completed |
| **Phase 7** | Clinical features integration (`⌘K`, `Arrived`, Operatories, Huddle) & final demo closure |    P1    | Completed |

_Status values: `Active`, `Next`, `Planned`, `Completed`, `Deferred`._

---

## 3. Phase Specifications

### Phase 1 — Design Foundation & Workspace Shell

- **Priority:** P0
- **Status:** Completed
- **Depends on:** None

#### Objective
Establish the shared visual, typographic, and architectural foundation for the entire application. Replaces legacy sidebar admin layout with the approved sticky top-navigation workspace shell.

#### Delivered
- Implemented Tailwind CSS v4 `@theme inline` design tokens for canvas, surfaces, text hierarchies, border depths, and radii.
- Rebuilt `WorkspaceShell` into an elevated top-navigation bar with frosted glass (`bg-surface/85 backdrop-blur-md`) and accessible mobile `NavigationSheet`.
- Standardized tactile button, input, select, dialog, and badge primitives with compound depth.
- Created `StudioControls` for seamless dark/light theme switching.

---

### Phase 2 — Schedule Workspace & Appointment Flow

- **Priority:** P0
- **Status:** Completed
- **Depends on:** Phase 1 — Design Foundation & Workspace Shell

#### Objective
Rebuild Schedule as the central operational surface with connected appointment context, conflict-free booking, and responsive layout adaptivity.

#### Delivered
- 5-day time grid for desktop/tablet and compact Day Agenda for mobile.
- Context panel / inspector breakpoint contract: integrated sidebar at `2xl`, overlay sheet at `md–xl`, full-height panel below `md`.
- Provisional "Ghost Slot" interaction on empty cell selection with immediate duration preview.
- Selected appointment deep linking (`week=<weekKey>&appointment=<appointmentId>`).
- Strict conflict prevention preventing double bookings across active appointments.

---

### Phase 3 — Patient Directory, Record & Connected Context

- **Priority:** P0
- **Status:** Completed
- **Depends on:** Phase 2 — Schedule Workspace & Appointment Flow

#### Objective
Transform Patients into an typography-led directory and living patient record with medical alerts, visit history, and direct links to scheduling and treatments.

#### Delivered
- Typography-led patient directory with live search and clear Empty vs No-results states.
- Living patient record with Patient Summary Badges (visit count, morning preferences, medical alerts like Penicillin allergy).
- Segmented activity chronology tabs (All, Appointments, Notes).
- Deep links to schedule upcoming visits and view treatment protocol details.
- Strict soft-archiving constraints preventing deletion of patients with active appointments.

---

### Phase 4 — Today, Notes & Treatment Reference

- **Priority:** P0
- **Status:** Completed
- **Depends on:** Phase 3 — Patient Directory, Record & Connected Context

#### Objective
Complete the daily operational loop so Today, Notes, and Treatments act as a single continuous clinical thread.

#### Delivered
- Rebuilt `/demo/dashboard` as the **Today** daily operating view.
- Added the "Up Next" hero card with pulsing emerald live indicator for the imminent appointment.
- Today agenda with 1-click appointment confirmation and direct link to schedule view.
- Notes chronological feed with clinician attribution and audit trail preservation.
- Treatments catalog with standardized protocol duration baselines and 1-click booking prefill (`/demo/schedule?create=1&treatment=<id>`).

---

### Phase 5 — Public Product Surfaces & Demo Framing

- **Priority:** P1
- **Status:** Completed
- **Depends on:** Phase 4 — Today, Notes & Treatment Reference

#### Objective
Elevate the public-facing entry surfaces (`/` and `/demo/access`) into an Apple-grade product keynote that showcases the live workspace with generous spatial rhythm and zero marketing clutter.

#### Delivered
- Rebuilt `/` with the **Apple Dynamic Studio Stage**:
  - Centered prestigious headline with subtle ambient radial glow.
  - macOS/Atelier studio window frame with live practice indicators and embedded schedule preview.
  - Layered floating glassmorphism cards (*Elena Rostova 09:30 Confirmed*, *Clinical Handover Note*).
  - 4-column value metrics band grounding the hero (`30m blocks`, `0 conflicts`, `100% context`, `<100ms speed`).
- Implemented the **4-Pillar Bento Grid** with live visual mockups for Schedule, Patients, Protocols, and Handover notes.
- Added the 12-column **Connected Clinical Journey Rail** illustrating a patient visit from intake to handover.
- Expanded the **Engineering Signals** and **Domain Integrity Manifesto** sections with balanced 3-pillar philosophy grids.
- Rebuilt `/demo/access` as an inviting reception pass with zero-credential instant workspace provisioning.

---

### Phase 6 — Design System Finalization, Responsive Hardening & Release Gates

- **Priority:** P0
- **Status:** Completed
- **Depends on:** Phase 5 — Public Product Surfaces & Demo Framing

#### Objective
Finalize the ongoing design iterations (Cupertino font stack, custom datetime pickers, weight normalization, form validation UX), protect them against regressions, and execute the full suite of automated responsive and WCAG AA accessibility tests.

#### In Scope (Deliverables)
1. **Design System Consolidation:**
   - Lock the Cupertino typographic scale (`Plus Jakarta Sans` + `Inter` + `Geist Mono`).
   - Validate weight consistency (`font-semibold` for headings/avatars, `font-medium` for pills/body; zero `font-bold`).
   - Verify custom datetime pickers and tactile form validation pills across all dialogs and panels.
   - Maintain the generous, balanced spatial composition of the public landing page.
2. **Responsive Matrix Verification:**
   - Mobile tier (375px, 430px): Day Agenda, navigation sheet, touch-friendly targets, zero horizontal scroll.
   - Tablet tier (768px): 2-column balanced grids, compact navigation, accessible drawers.
   - Desktop & Wide tier (1024px, 1280px, 1440px, 1920px): Full week schedule grid, integrated inspectors, bento grids.
3. **Automated Quality & Release Gates:**
   - `pnpm format:check` — 100% Prettier compliance.
   - `pnpm lint` — 0 ESLint errors.
   - `pnpm typecheck` — Strict TypeScript checking.
   - `pnpm test` — Vitest unit tests for domain contracts and schedule calculations.
   - `pnpm test:integration` — Isolated PostgreSQL transactional and migration tests.
   - `pnpm test:e2e` — 29 Playwright end-to-end tests and automated WCAG 2.1/2.2 AA accessibility audits.
   - `pnpm build` — Next.js 16 Turbopack production build with 16 optimized static pages.

#### Exit Criteria
- [x] All design iterations are clean, consistent, and free of generic/demo-tech artifacts.
- [x] All 7 automated quality commands pass with 100% success.
- [x] Zero WCAG AA accessibility violations reported by automated axe-core scans.
- [x] Design foundation is completely stable to receive Phase 7 feature extensions.

---

### Phase 7 — Clinical Features Integration, Portfolio Release & Demo Closure

- **Priority:** P1
- **Status:** Completed
- **Depends on:** Phase 6 — Design System Finalization, Responsive Hardening & Release Gates

#### Objective
Integrate the 4 approved clinical ergonomics features from `docs/FEATURES-ROADMAP.md`, conduct final end-to-end verification, synchronize repository documentation, and close the project as a completed, production-grade portfolio demonstration.

#### In Scope (Deliverables)
1. **Implement Feature 1 — Global Command Menu (`⌘K` Spotlight):**
   - Frosted glass command palette accessible via `⌘K`, `Ctrl+K`, or header search pill.
   - Instant search across patients, clinical treatments, navigation routes, and quick actions.
2. **Implement Feature 2 — Appointment Status `"Arrived"` (In Waiting Room):**
   - Extend appointment lifecycle (`Scheduled` → `Confirmed` → `Arrived` → `Completed`).
   - Add distinct sky/cyan badge and 1-click status advancement in Today agenda and Schedule.
3. **Implement Feature 3 — Operatory Filter in Schedule:**
   - Segmented chair controls (`All Chairs`, `Operatory 1`, `Operatory 2`) in `ScheduleBoard` header.
   - Real-time filtering of week grid and Day Agenda.
4. **Implement Feature 4 — Daily Huddle Sheet (Printable Briefing):**
   - Accessible briefing modal and print stylesheet (`@media print`) in Today view.
   - Summary of daily vital statistics, morning/afternoon schedules, and critical medical alerts.
5. **Final Quality Pass & Portfolio Closure:**
   - Re-run full test suite (`pnpm test`, `pnpm test:integration`, `pnpm test:e2e`, `pnpm build`).
   - Synchronize `README.md` and public proof screenshots with final states.
   - Mark all roadmap phases as Completed.

#### Exit Criteria
- [x] The 4 clinical features from `docs/FEATURES-ROADMAP.md` are implemented and fully functional.
- [x] All automated tests pass with 100% compliance.
- [x] README and project documentation accurately describe the final product.
- [x] Roadmap is marked Completed and the portfolio release is closed.

---

## 4. Roadmap Maintenance

- **Source-of-truth order:** `docs/PROJECT.md` → `PROJECT-DESIGN.md` / Design System v2 → `UI-SPEC.md` → `docs/FEATURES-ROADMAP.md` → `DEVELOPMENT-ROADMAP.md` → implementation.
- **Discipline:** No speculative features (external billing, real messaging, multi-tenant databases) are introduced. The project remains a privacy-safe, deterministic, and polished single-practice demonstration for Atelier Dental.
