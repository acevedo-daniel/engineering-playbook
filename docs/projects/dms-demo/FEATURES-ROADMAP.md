---
document: FEATURES-ROADMAP
version: 1
mode: decision
type: clinical-features-roadmap
status: approved
scope: single-project-extensions
authority: planning-and-execution
---

# DMS — Clinical Ergonomics Features Roadmap

> Actionable execution roadmap for the 4 targeted clinical ergonomics features in DMS: Command Menu (`⌘K`), Appointment Status `Arrived`, Operatory Filter, and Daily Huddle Sheet.

---

## 1. Context & Objective

DMS is a public portfolio demo of a focused dental practice operations workspace for **Atelier Dental**. Having completed the visual/UX transformation to an **Apple-grade, serene, and warm clinical experience** (eliminating generic tech jargon, establishing the Cupertino typographic system with Plus Jakarta Sans and Inter, and refining all touchpoints), this roadmap defines the implementation specifications for four high-impact clinical ergonomics features.

These four features address real-world dental practice flow while remaining strictly within the supported project scope (no external billing, no real third-party chat widgets, and zero PII leaks):

1. **Global Command Menu (`⌘K` / Spotlight):** Instant keyboard-driven lookup for patients, treatments, navigation, and core actions.
2. **Clinical Status `"Arrived"` (In Waiting Room):** Reflecting true practice arrival and reception check-in before chair seating.
3. **Operatory Filter in Schedule (`ScheduleBoard`):** Multi-chair isolation across Operatory 1, Operatory 2, or full practice view.
4. **Daily Huddle Sheet (Printable Practice Briefing):** Quick clinical morning briefing with patient alerts and schedule summary.

---

## 2. Feature Specifications

---

### Feature 1: Global Command Menu (`⌘K` Spotlight Palette)

#### 1.1 Objective
Provide instantaneous, keyboard-first navigation and search across the entire Atelier Dental workspace, mirroring macOS Spotlight and modern productivity tools (Linear, Raycast). Eliminates repetitive clicking for receptionists and clinicians.

#### 1.2 User Experience & Visual Design
- **Trigger:**
  - Keyboard shortcut: `⌘K` (macOS) or `Ctrl+K` (Windows/Linux).
  - Visual trigger in top navigation bar (`WorkspaceShell`): A quiet search pill with a magnifying icon and keyboard badge (`⌘K`).
- **Surface Aesthetics:**
  - Frosted glass dialog overlay (`bg-surface/85 backdrop-blur-md border border-border/80 shadow-2xl`).
  - Input field with prominent search icon, placeholder `"Search patients, treatments, or jump to..."`, and clear button.
  - Sectioned results list with smooth hover and active keyboard focus (`bg-secondary/70 text-foreground`).
  - Accessible footer shortcut strip: `↑↓ Navigate` · `↵ Select` · `esc Dismiss`.

#### 1.3 Result Categories & Actions
1. **Navigation:**
   - Today (`/demo/dashboard`)
   - Schedule (`/demo/schedule`)
   - Patients (`/demo/patients`)
   - Treatments (`/demo/treatments`)
   - Notes (`/demo/notes`)
2. **Patients (Live Query):**
   - Fuzzy search against patient name, identifier (`PT-0081`), phone, or email.
   - Item shows patient avatar initials, identifier, and visit count.
   - Action: navigates to `/demo/patients/[id]`.
3. **Treatments (Live Query):**
   - Fuzzy search against clinical catalog procedures (e.g., *"Comprehensive Exam"*, *"Crown Preparation"*).
   - Item shows treatment name, category badge, and default duration (`45 min`).
   - Action: navigates to `/demo/treatments?treatment=[id]`.
4. **Quick Actions:**
   - `"New Appointment"` → opens Schedule with create form pre-opened (`/demo/schedule?create=1`).
   - `"Add Patient"` → navigates to Patients with add patient dialog opened.
   - `"Log Clinical Note"` → navigates to Notes with composer opened.

#### 1.4 Technical Architecture
- **Component:** `src/components/command-menu.tsx` mounted globally in `src/app/demo/(workspace)/layout.tsx`.
- **Primitives:** Radix Dialog primitive or headless dialog with focus trap, WAI-ARIA `combobox` / `listbox` pattern.
- **Data Source:** Reuses client-side patient and treatment lists or lightweight server query with debouncing.
- **Accessibility:** Full keyboard traversal, `aria-activedescendant`, screen reader announcements on result count changes.

---

### Feature 2: Appointment Status `"Arrived"` (In Waiting Room)

#### 2.1 Objective
Model the authentic clinical intake moment: when a patient arrives at reception, staff mark them as *"Arrived"*. The clinician in the operatory immediately sees that their patient is seated in the waiting room and ready for the chair.

#### 2.2 Lifecycle & Business Rules
- **Existing Lifecycle:** `Scheduled` → `Confirmed` → `Completed` / `Cancelled`.
- **Enhanced Lifecycle:**
  ```text
  Scheduled ──► Confirmed ──► Arrived ──► Completed
      │              │            │
      └──────────────┴────────────┴──► Cancelled
  ```
- **Domain Invariants:**
  - Appointments in `Arrived` status remain active and occupy their scheduled chair/time slot (preventing overlaps).
  - Patients with future or today's appointments in `Arrived` status cannot be archived (consistent with active appointment archive constraints).
  - Appointments can transition:
    - `Scheduled` → `Confirmed` or `Arrived` or `Cancelled`.
    - `Confirmed` → `Arrived` or `Completed` or `Cancelled`.
    - `Arrived` → `Completed` or `Cancelled`.

#### 2.3 Visual Design & Components
- **Status Badge (`AppointmentStatusBadge`):**
  - Text: `Arrived`.
  - Color role: Soft cyan/sky tint (`bg-sky-500/10 text-sky-700 dark:text-sky-300 border-sky-500/20`), distinct from `Confirmed` (emerald/primary) and `Scheduled` (amber/secondary).
  - Icon: `Clock` or `UserCheck` (12px, accessible).
- **Fast 1-Click Action:**
  - In `Today` view: An inline action button on Confirmed appointments: `[Mark arrived]`.
  - In `ScheduleContextPanel`: Status selector includes `Arrived` with immediate update feedback.
  - In `AppointmentForm`: Status dropdown updated with `Arrived` option.

#### 2.4 Technical Architecture
- **Schema Update:** Update `appointmentStatusEnum` in `src/db/schema.ts` to include `"ARRIVED"`.
- **Contract & Validation:** Update `appointmentStatusSchema` in `src/lib/contracts/appointment.ts` and domain services in `src/lib/domain/appointments.ts`.
- **Seed Data:** Include at least one morning appointment in `Arrived` status to showcase the feature on demo load.
- **Tests:** Update unit tests in `src/lib/contracts/appointment.test.ts` and integration/E2E specs.

---

### Feature 3: Operatory Filter in Schedule (`ScheduleBoard`)

#### 2.1 Objective
Allow practitioners to focus the 5-day week schedule and day agenda on a specific chair/operatory (`Operatory 1`, `Operatory 2`) or view all operatories simultaneously.

#### 3.2 User Experience & Visual Design
- **Placement:** Positioned in the `ScheduleBoard` header toolbar, adjacent to the week navigation controls (`[Prev] [Today] [Next]`).
- **UI Element:** Segmented pill controls styled with Apple tactile depth:
  ```text
  [ All Chairs ]  [ Operatory 1 ]  [ Operatory 2 ]
  ```
- **Interactions:**
  - Selecting `Operatory 1` filters out appointments belonging to other operatories.
  - Retains the 30-minute time grid structure and empty-slot creation (pre-filling the selected operatory).
  - Preserves selected appointment inspector and deep linking (`?week=...&operatory=1`).
  - In mobile Day Agenda: filters the daily timeline by the active operatory.

#### 3.3 Technical Architecture
- **State:** Shallow query parameter (`?operatory=1`) or client-side filter state within `ScheduleBoard`.
- **Empty State:** If an operatory has no appointments for a selected week, displays an elegant, calm notice with a direct `"Schedule slot"` action.
- **Data Attributes:** Operatory assignment remains bound to deterministic demo seed fixtures.

---

### Feature 4: Daily Huddle Sheet (Printable Practice Briefing)

#### 4.1 Objective
Provide dental teams with a dedicated "Morning Huddle" summary sheet. Dental practices rely on a 5-minute morning briefing before the first patient arrives to review the day's schedule, operatory allocations, and critical medical alerts.

#### 4.2 User Experience & Visual Design
- **Trigger:** An accessible action button in the `Today` operating view header (`/demo/dashboard`):
  ```text
  [ 🖨 Print Daily Huddle ]
  ```
- **Modal Preview:**
  - Displays a clean, structured overview of Tuesday, 12 May 2026:
    - **Practice Vital Statistics:** Total patients scheduled, confirmed, arrived, chair utilization.
    - **Morning Session Table (09:00 – 12:30):** Time, Patient Name, Operatory, Procedure, Clinician, and **Medical Alerts** (highlighting Penicillin allergy, pre-medication).
    - **Afternoon Session Table (13:30 – 17:30):** Full afternoon schedule.
    - **Operational Shift Notes:** Handover notes logged for today's active patients.
- **Print Optimization (`@media print`):**
  - High-contrast, black-and-white ink-optimized layout.
  - Strips dark backgrounds, navigation bars, buttons, and decorative shadows.
  - Perfect single or two-page pagination for physical clipboards.

#### 4.3 Technical Architecture
- **Component:** `src/components/daily-huddle-dialog.tsx` opened from `Today` view.
- **Print Stylesheet:** Targeted CSS classes or `@media print` rules in `globals.css` ensuring pristine physical and PDF printing.
- **Data Hook:** Reuses the existing server-rendered dashboard data model (`src/lib/dashboard.ts`).

---

## 3. Implementation Sequencing

| Step | Feature | Scope / Files | Estimated Effort |
| :--: | :--- | :--- | :--: |
| **1** | **Appointment Status `"Arrived"`** | `schema.ts`, `appointment.ts`, `AppointmentStatusBadge`, `Today`, `ScheduleContextPanel` | Moderate |
| **2** | **Operatory Filter in Schedule** | `schedule-board.tsx`, segmented filter pills, empty state | Quick |
| **3** | **Daily Huddle Sheet** | `daily-huddle-dialog.tsx`, `Today` page header, `@media print` CSS | Moderate |
| **4** | **Global Command Menu (`⌘K`)** | `command-menu.tsx`, `WorkspaceShell`, keyboard listener, search index | Moderate |

---

## 4. Quality & Release Verification

Each feature must satisfy the full DMS verification release gates:
1. `pnpm format:check` — 100% Prettier compliance.
2. `pnpm lint` — 0 ESLint errors.
3. `pnpm typecheck` — Strict TypeScript validation.
4. `pnpm test` — Unit tests for contracts, schedule logic, and status lifecycle.
5. `pnpm test:integration` — PostgreSQL migration and query validation.
6. `pnpm test:e2e` — Multi-viewport responsive tests and automated WCAG 2.2 AA audits.
7. `pnpm build` — Next.js 16 Turbopack production build.
