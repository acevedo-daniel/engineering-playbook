# INFORME MAESTRO — DIRECCIÓN VISUAL 2026
## Versión final consolidada y auditada v6

> [!IMPORTANT]
> **CAPA 1 — RESEARCH & EVIDENCE (EVIDENCIA FUNDACIONAL):**  
> Este documento captura el descubrimiento estético, la calibración de gusto y el análisis exhaustivo de benchmarks. Su fase está **cerrada**.  
> **NO DEBE CARGARSE DURANTE LA IMPLEMENTACIÓN DE PRODUCTOS.** Para construir vistas, componentes o interfaces de un proyecto, consultar exclusivamente la Capa 3 (`PROJECT-DESIGN.md` y `UI-SPEC.md`) o la Capa 2 (`DESIGN-STANDARD.md`). No es un input diario para codificación.

**Estado:** FINAL — fase de descubrimiento visual cerrada.  
**Propósito:** capturar el criterio visual completo antes de derivarlo a estándares y especificaciones operativas.  
**Alcance:** referencias web iniciales, todas las rondas de screenshots compartidas durante la calibración y los 51 recursos de la tanda final.  
**Idioma:** español como base; se conservan términos técnicos de UI cuando son más precisos en inglés.  
**Rol:** Evidencia fundacional. Captura qué gusta, por qué, qué se rechaza y cuál es el criterio estético global. No define tokens universales de código ni contratos de implementación.

---

# RESUMEN EJECUTIVO

## Definición

> ## **Diseño de producto neutral-first, guiado por tipografía y geometría suave**
>
> Un lenguaje profesional, amable y premium que para software administrativo parte de superficies blancas o near-white, texto negro/charcoal de alto contraste, jerarquía tipográfica fuerte, geometría suave, borders discretos y profundidad contenida. El color, las imágenes y la expresión de marca se incorporan deliberadamente cuando el dominio o la identidad los justifican.

## Baseline administrativo preferido

```text
WHITE / NEAR-WHITE
+
BLACK / CHARCOAL
+
STRONG SEMIBOLD/BOLD HIERARCHY
+
REGULAR SUPPORTING TEXT
+
SOFT RECTANGULAR GEOMETRY
+
SUBTLE BORDERS
+
LITTLE SHADOW
+
CONTROLLED ACCENT
+
CLEAR INFORMATION STRUCTURE
```

## Referencias conceptuales principales

- **Jordan Hughes / Untitled UI-like:** disciplina administrativa, no identidad.
- **Logip:** equilibrio de dashboard/workspace.
- **Europe Sector:** tables/lists, whitespace y sections before cards.
- **NexHealth:** healthcare friendly y profesional.
- **Apple:** referencia de refinamiento premium.
- **Wise:** referencia de personalidad y expresividad controlada.
- **PedidosYa:** friendly typography y geometría amable.
- **Tripadvisor / Airbnb:** discovery, media y densidad organizada.

## Doce reglas centrales

1. Jerarquía antes que decoración.
2. Neutral-first no significa sin color.
3. Reservar énfasis.
4. Sections before cards.
5. Soft, not bubbly.
6. Border-first, shadow-second.
7. El color debe tener una razón.
8. La densidad responde al workflow.
9. Friendly antes que technological.
10. La imagen debe ganarse su espacio.
11. No inventar producto para completar un layout.
12. Accesibilidad y usabilidad tienen precedencia.

---

# PARTE I — GOBERNANZA

## 1. Qué intenta resolver este documento

El objetivo no es conseguir que todos los proyectos se parezcan.

El objetivo es que compartan un **nivel reconocible de criterio**:

- jerarquía;
- claridad;
- consistencia;
- proporción;
- contexto;
- acabado;
- interacción;
- accesibilidad.

DMS, ParkCore, un marketplace y un producto editorial pueden verse muy distintos y seguir perteneciendo al mismo estándar de calidad.

---

## 2. Qué NO es este documento

No es:

- un template;
- un clon de Untitled UI;
- una paleta universal;
- una fuente universal;
- una obligación de usar blanco y negro;
- una colección de tendencias;
- una guía para hacer todo minimalista.

---

## 3. Orden de autoridad

Ante un conflicto, seguir este orden.

### 1 — Producto y reglas de negocio

Tienen prioridad:
- tareas reales;
- contenido;
- seguridad;
- privacidad;
- flujo;
- datos;
- frecuencia de uso.

### 2 — Accesibilidad y usabilidad

Tienen prioridad sobre la imitación visual:
- contraste;
- focus;
- legibilidad;
- navegación;
- affordance;
- touch targets;
- semántica.

### 3 — Diseño específico del proyecto

`PROJECT-DESIGN.md` puede adaptar el estándar por razones de:
- marca;
- dominio;
- audiencia;
- densidad;
- contexto.

### 4 — Estándar maestro

Define defaults y nivel de calidad.

### 5 — Referencias

Demuestran intención.

No se copian literalmente.

### 6 — Fallback de IA

Se usa sólo cuando nada anterior define la decisión.

---

## 4. Lenguaje normativo

### DEBE

Requisito.

### DEBERÍA

Preferencia fuerte.

### PUEDE

Solución válida según contexto.

### EVITAR

No utilizar como default.

---

## 5. Nivel de confianza

### C1 — Confirmado

Preferencia repetida y explícita.

Ejemplos:
- white/near-white admin;
- black/charcoal hierarchy;
- bold/semibold contrast;
- low shadow;
- restrained color;
- friendly > tech.

### C2 — Preferencia contextual

Muy compatible, pero depende del contexto del producto.

Ejemplos:
- black CTA neutral;
- larger radius on large surfaces;
- split auth;
- light muted event color.

### C3 — Estándar técnico

Requisito objetivo de calidad, usabilidad y accesibilidad.

Ejemplos:
- accessible focus;
- keyboard navigation;
- reduced motion.

---

## 6. Cómo analizar una referencia

Separar siempre:

### Product UI

Lo que pertenece al producto.

### Presentation frame

Dribbble/Behance:
- gray backdrop;
- mockup;
- browser frame;
- Mac traffic lights;
- decorative shadow.

No trasladar a la app automáticamente.

### Brand-specific

- color;
- illustration;
- photo;
- proprietary typography;
- icon.

### Transferable principle

- hierarchy;
- spacing;
- layout;
- density;
- component behavior;
- restraint.

La última capa es la principal fuente de aprendizaje.

---

# PARTE II — ADN VISUAL

## 7. Personalidad

### Debe sentirse

- profesional;
- moderna;
- clara;
- amable;
- refinada;
- segura;
- usable;
- producto real.

### Puede sentirse

- editorial;
- playful;
- energética;
- elegante;
- visualmente fuerte;

cuando el dominio lo justifique.

### No debe sentirse por defecto

- hacker;
- cyber;
- futuristic;
- devtool;
- cold enterprise;
- template SaaS;
- infantil.

---

## 8. Premium

“Premium” se interpreta principalmente mediante Apple:

- calma;
- precisión;
- proporción;
- espacio;
- consistencia;
- acabado;
- buena fotografía/producto;
- ausencia de ruido.

No mediante:
- negro/dorado;
- blur;
- glow;
- lujo ornamental.

---

## 9. Baseline blanco + negro

Esta preferencia está fuertemente confirmada.

Para software serio/administrativo, el punto de partida más alineado es:

- canvas claro;
- surface blanca;
- foreground oscuro;
- headings fuertes;
- supporting copy calmada;
- color localizado.

Esto no prohíbe una identidad de marca.

Crea un baseline suficientemente fuerte como para que el producto no dependa del color para verse bien.

---

## 10. Contraste tipográfico como firma

Uno de los rasgos más persistentes del gusto es:

> **texto importante claramente fuerte y oscuro; texto secundario claramente subordinado.**

No gusta una interfaz donde todo tiene:
- mismo peso;
- mismo gris;
- misma escala.

---

## 11. Friendly antes que tecnológico

La sofisticación DEBERÍA aparecer mediante:
- organización;
- contenido;
- workflow;
- detalle.

No mediante:
- terminal;
- grid cyber;
- monospace dominante;
- neon;
- gradient tech.

---

# PARTE III — NIVELES DE EXPRESIÓN

## 12. E0 — Neutral Workspace

Para:
- DMS;
- admin;
- backoffice;
- finance;
- operations.

Características:
- neutrales dominantes;
- low shadow;
- strong hierarchy;
- restrained accent;
- D2–D3 density.

---

## 13. E1 — Branded Product

Para SaaS con identidad moderada.

Permite:
- accent visible;
- branded focus/selection;
- pequeñas branded surfaces;
- mayor personalidad tipográfica.

La funcionalidad sigue siendo el centro.

---

## 14. E2 — Product Marketing

Para:
- landing;
- portfolio;
- public product pages.

Permite:
- large type;
- large radius;
- product imagery;
- photography;
- asymmetry;
- stronger brand sections.

---

## 15. E3 — Brand World

Para:
- consumer;
- food;
- lifestyle;
- entertainment;
- editorial.

Permite:
- múltiples colores;
- custom type;
- illustration;
- unusual layout;
- strong media.

No elimina:
- hierarchy;
- restraint;
- accessibility.

---

## 16. Presupuesto de energía visual

No es una cuota matemática.

Es una regla contra el ruido.

En una zona o viewport, DEBERÍA existir:

- un foco principal;
- una acción dominante;
- pocas superficies de contraste fuerte;
- un accent dominante;
- semántica localizada.

EVITAR:
- varios CTAs igualmente fuertes;
- muchas cards negras;
- muchas sombras;
- múltiples accents sin jerarquía.

---

## 17. Presupuesto de contenedores

Antes de crear una nueva card/panel preguntar:

> ¿Necesito contención semántica o sólo separación visual?

Intentar primero:
- spacing;
- alignment;
- divider;
- column;
- heading;
- muted surface.

Esto protege contra el “dashboard de cajas”.

---

# PARTE IV — FUNDAMENTOS

## 18. Color

### 18.1 Base administrativa

Roles:

```text
canvas
surface
surface-muted
foreground
foreground-muted
border
border-strong
accent
success
warning
danger
info
```

### 18.2 Neutral-first

Significa que un workspace DEBERÍA seguir siendo:

- comprensible;
- atractivo;
- jerárquico

aunque se reduzca el accent.

### 18.3 No significa `#FFFFFF` en todo

PUEDE existir:

- warm white;
- cool near-white;
- pale neutral canvas;
- white surface.

La separación tonal debe ser discreta.

### 18.4 Brand

Agregar color cuando:
- orienta;
- identifica;
- selecciona;
- comunica marca;
- diferencia categorías.

### 18.5 Semántica

Success/warning/danger/info deben mantener significado propio.

No reutilizar brand color como reemplazo universal.

### 18.6 Muchos colores

Pueden funcionar si pertenecen a un sistema coherente.

Swirlzy y Wise confirman:

> el problema no es la cantidad absoluta de color, sino la arbitrariedad.

### 18.7 Dark mode

Light-first está confirmado.

Dark mode es:
- opcional;
- contextual;
- no requisito de modernidad.

Si existe, rediseñar hierarchy; no invertir hexes mecánicamente.

---

## 19. Tipografía

### 19.1 Principio

> La tipografía debe crear jerarquía antes que el color.

### 19.2 UI sans

DEBERÍA sentirse:
- moderna;
- legible;
- amigable;
- fuerte en semibold/bold;
- no excesivamente geométrica;
- no sci-fi.

### 19.3 Peso

Usar contraste real:

```text
page / hero          bold
section              semibold/bold
component title      semibold
nav / label          medium/semibold
body                 regular/medium
metadata/helper      regular + muted
```

### 19.4 “Bold” no significa todo bold

Si todo pesa 600–700, la jerarquía desaparece.

### 19.5 Marketing

Puede usar:
- display sans;
- serif;
- mayores escalas;
- mayor personalidad.

Sólo cuando encaja con la marca.

### 19.6 Line length

Long-form:
- readable measure.

Admin:
- scanability > literary measure.

---

## 20. Geometría

### Principio

> **Soft, not bubbly.**

### Grandes superficies

Pueden ser claramente redondeadas.

### Cards

Radius medio.

### Controls

Rounded rectangle.

### Tables

Mayormente planas.

### Status / filters

Pill natural.

### Regla

La redondez debe responder al rol.

No usar un único radius exagerado en toda la app.

---

## 21. Spacing y layout

### Ritmo

Usar escala consistente basada en múltiplos de 8 px con pasos de 4 px para micro-alineación:
- 4 px micro-alineación;
- 8 px ritmo base.

### Jerarquía espacial

El espacio entre secciones debe ser mayor que el espacio interno de una sección.

### Alignment

Priorizar:
- common edges;
- consistent columns;
- baseline;
- predictable gaps.

### Regla

Una mala composición no se arregla agregando cards.

---

## 22. Densidad

### D0 — Marketing

Muy aireado.

### D1 — Light SaaS

Amplio, productivo, poco denso.

### D2 — Standard Workspace

Default administrativo.

### D3 — Operational

Tables, schedules, finance, inventory.

### D4 — Expert Dense

Sólo si más información visible mejora eficiencia real.

### Principio

> Usar el máximo whitespace compatible con el workflow.

---

## 23. Surfaces, borders y shadow

### Static

- border;
- subtle tone;
- little/no shadow.

### Floating

- border;
- shadow visible pero discreta.

### Modal / command palette

Mayor separación + backdrop cuando corresponde.

### Regla

Depth debe comunicar capas, no decorar.

---

## 24. Iconografía

Default:
- outline;
- small;
- monochrome;
- consistent stroke.

Color sólo cuando:
- semántico;
- brand;
- file/app identity.

No poner cada icono en un square colorido.

---

## 25. Avatars

Usar si una persona importa funcionalmente:

- owner;
- sender;
- patient;
- collaborator;
- participant.

No para llenar espacios.

---

## 26. Imágenes y media

Una imagen DEBE justificar su superficie.

Útil para:
- travel;
- property;
- product;
- editorial;
- lifestyle;
- human context.

EVITAR stock filler.

### Screenshot de producto

Debe:
- estar nítida;
- mostrar un estado útil;
- usar datos coherentes;
- apoyar una historia.

---

## 27. Motion

No fue calibrado como preferencia.

Default técnico:

- functional;
- subtle;
- no bounce;
- no parallax ornamental;
- no infinite decorative animation;
- reduced-motion.

---

## 28. Accesibilidad

Prevalece sobre la referencia.

DEBE incluir:
- contrast;
- focus visible;
- semantic status;
- labels;
- keyboard where relevant;
- touch-friendly targets;
- reduced motion.

---

# PARTE V — APPLICATION UI

## 29. App shell

### Sidebar

Default:

```text
brand / workspace
optional search
primary nav
secondary groups
flexible space
settings / support / profile
```

Visual:
- white/near-white;
- dark text;
- outline icons;
- semibold important labels.

### Active

Opciones:
- soft neutral;
- charcoal high contrast;
- brand only when justified.

### Search

Sólo si producto lo necesita.

---

## 30. Topbar

Sólo global:
- workspace;
- global search;
- global create;
- notification;
- account.

No duplicar page actions.

---

## 31. Page header

```text
breadcrumb optional
page title
description optional
view controls
secondary actions
primary action
```

Una zona de decisión debe tener una acción dominante.

---

## 32. Breadcrumbs

Sólo si existe jerarquía real.

- ancestor muted;
- current strong;
- chevrons subtle;
- deep paths collapse.

Un segment PUEDE abrir scope switcher si corresponde.

---

## 33. Dashboard

No es obligatorio.

Debe responder:

> ¿Qué necesita saber o hacer el usuario ahora?

### Métricas

Puede usar:
- inline;
- subtle card;
- hero metric.

Europe Sector confirma que una métrica grande puede existir sin card.

### Evitar

- 4 KPI cards;
- chart;
- recent activity

como receta automática.

---

## 34. Tables y lists

### Desktop

Cuando comparar columnas importa.

Visual:
- integrated into page;
- muted headers;
- strong data;
- light/no row separators;
- consistent alignment;
- compact actions.

### Numeric

Right-align si ayuda comparación.

### Status

- dot + label;
- small pill;
- light tint.

### Selección

Subtle row surface.

---

## 35. Detail page

```text
breadcrumb
entity title + status + actions
tabs if needed
primary data
secondary data
activity / history / related
```

Sections first.

No card por atributo.

### Contextual dominant area

Puede ser:
- photos;
- appointments;
- session;
- preview;
- product.

---

## 36. Cards

Una card representa:
- objeto;
- decisión;
- módulo;
- grupo real.

### Subtle card

Admin default.

### Contrast card

Featured.

### Media card

Image-first.

### Overlay card

Contextual.

### Selectable card

Forms/onboarding.

### Evitar

Deep card nesting.

---

## 37. Calendar

### Base

- white;
- light grid;
- strong dates;
- neutral controls.

### Events

Muted colored surfaces PUEDE mejorar scanning.

### Week/day

More detail.

### Month

Summarize.

### Current day

High contrast allowed.

---

## 38. Forms

Default:

```text
label
control
helper/error
```

### Labels

Visible y suficientemente fuertes.

Placeholder no reemplaza label.

### Field width

Semántica:
- date compact;
- code compact;
- email larger;
- description full.

### Layout

1–2 columns salvo expert workflow.

### Error

Local, clear, recoverable.

### Disabled

Debe seguir legible.

---

## 39. Buttons

### Fallback neutral

Primary:
- black/charcoal;
- white.

Secondary:
- white;
- border.

Tertiary:
- quiet/text.

Destructive:
- semantic red.

### Brand primary

Puede reemplazar black cuando existe identidad sólida.

### Shape

App:
- rounded rectangle.

Marketing:
- puede ser más pill.

---

## 40. Search / command palette

Patrón de alta afinidad.

```text
search
optional type filters
result groups
quick actions
keyboard hints
```

- white;
- restrained;
- rows;
- subtle selection.

---

## 41. Filters

Desktop:
- chips;
- segmented;
- dropdown;
- range.

Selected:
- neutral high contrast;
- controlled brand.

Mobile:
- dedicated sheet/page.

---

## 42. Popovers

- white;
- subtle border;
- floating shadow;
- simple hierarchy.

No convertir en mini-page.

---

## 43. Drawer / side panel

Usar para preservar contexto:

- inspect;
- quick edit;
- order;
- product;
- patient;
- session;
- workflow.

### Anatomy

```text
header
identity/status/actions
sections
related/history
footer if necessary
```

### Drawer vs modal vs page

Drawer:
- context.

Modal:
- short blocking decision.

Page:
- long/primary workflow.

---

## 44. Modal

Usar para:
- confirm;
- destructive;
- upload;
- short create;
- short blocking step.

No para workflow complejo.

---

## 45. Notifications

- floating white panel;
- rows;
- sender/avatar/icon;
- context;
- timestamp;
- unread marker.

No card per notification.

Inline action when necessary.

Mobile → page/sheet/list.

---

## 46. Settings

### Desktop

- title;
- tabs OR settings sidebar;
- sections;
- fields;
- dividers.

No card por opción.

### Toggle

Only binary direct setting.

### Danger zone

Separated.

### Mobile

Grouped one-column rows.

---

## 47. Billing

### Checkout / upgrade

Desktop:
```text
configuration | summary
```

Summary can be sticky.

Mobile:
- stack;
- visible total;
- clear CTA.

### Plan card

Appropriate because plan is comparable object.

### Billing history

Table/list.

### Payment method

Object with:
- brand;
- last four;
- expiry;
- default;
- actions.

---

## 48. Authentication

High-affinity:
- Voice Aura;
- PineMin.

Preferred:

```text
product/brand visual | clean form
```

### Form

- strong heading;
- minimal fields;
- visible labels;
- clear primary;
- secondary social login;
- recovery.

The visual side should ideally communicate product/domain, not generic stock.

---

## 49. Onboarding

### Professional

- one main question per step;
- strong heading;
- concise copy;
- option cards/chips;
- clear selected state;
- Back / Continue;
- discreet progress.

### Brand-forward

Can use:
- illustration;
- large color;
- expressive type.

---

## 50. File management

Confirms scalability of the style.

Can combine:
- sidebar;
- create;
- recent;
- folders;
- table;
- filters;
- context menu;
- storage.

Without becoming visually heavy.

---

## 51. System states

Separate:

- empty;
- no results;
- error;
- permission denied;
- required action;
- unavailable;
- success.

### Anatomy

```text
optional small visual
strong title
short explanation
primary action/recovery
secondary optional
```

Neutral illustration pack is a high-weight reference.

---

## 52. Loading

Structured → skeleton.

Small action → spinner.

Skeleton should resemble final content.

---

## 53. Feedback

### Inline

Preferred when attached to field/section.

### Toast

For non-blocking transient feedback.

### Banner

For page-wide persistent concern.

Critical information must not disappear only as toast.

---

# PARTE VI — ANALYTICS

## 54. Principle

> **One question per chart.**

Every chart must justify:
- question;
- measure;
- type;
- comparison;
- color;
- exact values;
- no-data;
- mobile.

---

## 55. Visual language

Preferred:
- light canvas;
- strong metric;
- muted label;
- one primary hue;
- subtle grid;
- semantic deltas.

Insight is the strongest baseline from the final analytics set.

---

## 56. Color

### One series

One controlled hue.

### Previous period

Same hue:
- lighter;
- opacity;
- dashed/dotted.

### Categories

Limited qualitative palette only if categories need color.

### Delta

Green/red for semantic change.

---

## 57. Line

For continuous/time trend.

- limited markers;
- tooltip for exact value.

---

## 58. Area

Subtle same-hue fill allowed.

No decorative heavy gradient.

---

## 59. Bar

For discrete comparison/rank.

Useful pattern:
- neutral bars;
- one highlight.

---

## 60. Stacked bar

Only for composition/part-to-whole over categories/time.

Limit segments.

---

## 61. Donut / radial / gauge

Donut:
- few parts.

Radial:
- bounded progress.

Gauge:
- meaningful min/max + threshold.

Do not turn ordinary metrics into gauges.

---

## 62. Pie

Restricted.

Bars are better when precise comparison matters.

---

## 63. Heatmap

Good for:
- cohorts;
- matrix;
- occupancy/intensity.

Prefer monochromatic scale.

---

## 64. Sparkline

Only if trend context adds value.

Not decoration.

---

## 65. Grid / axis / legend

- low contrast grid;
- minimal axis lines;
- few useful ticks;
- direct labels when possible;
- compact legend otherwise.

---

## 66. Tooltip

- high contrast;
- exact values;
- concise;
- date/period;
- comparison optional.

---

## 67. Analytics layout

Analytics is a justified exception to strict anti-card-wall.

Cards may represent independent analytic modules.

But hierarchy is required:

### Primary

Dominant question.

### Secondary

Supporting KPIs/trends.

### Diagnostic

Tables, cohorts, breakdowns.

No equal-weight grid of 8 widgets.

---

## 68. No data

Do not fake zero chart.

Show:
- no data;
- why;
- next action.

---

# PARTE VII — RESPONSIVE Y MOBILE

## 69. Principle

> **Preservar jerarquía y workflow, no geometría desktop.**

---

## 70. Conceptual modes

### Compact

Mobile.

### Medium

Tablet/narrow desktop.

### Wide

Desktop.

Exact breakpoints remain implementation tokens.

---

## 71. Navigation

### Marketing

Navbar → menu/sheet.

### Simple mobile product

Bottom nav possible for 3–5 frequent destinations.

### Complex admin

Menu/drawer preferable when architecture is deep.

### Tablet

Rail may work.

---

## 72. Typography

Do not shrink excessively.

Reflow content.

Strong hierarchy must survive.

---

## 73. Tables

Choose:

### Priority list

Good default.

### Expandable record

More detail.

### Horizontal scroll

When column comparison must survive.

### List → detail

When sequential flow is better.

---

## 74. Drawer / modal

Desktop drawer → mobile:
- full screen;
- full-height sheet;
- bottom sheet if short.

---

## 75. Filters

Toolbar → focused mobile filter surface.

Sticky Apply/Show results allowed.

---

## 76. Calendar

Mobile priority:
- agenda;
- day;
- date strip.

Week:
- paged/horizontal.

Month:
- summary + selected-day detail.

---

## 77. Forms/settings

- single column;
- correct keyboard/input;
- adequate touch targets;
- sticky action if long/high-stakes.

---

## 78. Analytics

- metric first;
- chart one per row;
- fewer labels;
- tap tooltip;
- scroll only for truly wide matrix/time data.

---

## 79. Marketing

Split desktop usually stacks:

```text
copy
CTA/proof
media
next content
```

Do not shrink the visual into irrelevance.

---

## 80. Native mobile vs responsive web

Use platform/context appropriate patterns.

Native-style mobile can use:
- bottom nav;
- grouped settings;
- sheets;
- edge-to-edge media.

Responsive admin can use:
- menu;
- stacked sections;
- web navigation patterns.

---

# PARTE VIII — MARKETING, LANDING Y PORTFOLIO

## 81. Direction

Across favorite marketing examples:

- strong headings;
- clean/neutral background;
- large rounded surfaces;
- few CTAs;
- one dominant visual;
- generous whitespace;
- controlled brand.

---

## 82. Hero

### Serious professional default

Split/asymmetric:

```text
headline       product/image
support        visual
CTA
```

Financial Tracking and Tax are strong references.

### Centered

When product/screenshot deserves central stage.

### Bento

Only if content is genuinely modular.

---

## 83. Section grammar

Available patterns:

- product proof;
- split feature;
- feature grid;
- contextual bento;
- social proof;
- testimonial;
- final CTA;
- footer.

No mandatory sequence.

---

## 84. One visual idea per section

A section should have a dominant language.

Avoid combining:
- photo;
- illustration;
- bento;
- gradient;
- mockup;
- multiple CTAs

without narrative reason.

---

## 85. Marketing navbar

- logo;
- restrained links;
- breathing room;
- one primary CTA.

Mega menu only if information architecture requires it.

---

## 86. Product proof

Especially important in portfolio.

Use:
- real screenshot;
- demo;
- meaningful visual;
- coherent data.

No fake client logos or fake social proof.

---

## 87. Portfolio

Likely expression level:
- E2.

Direction:

```text
Apple restraint
+
Financial Tracking / Tax structure
+
Wise confidence
+
real product screenshots
```

Present projects as products:

1. problem/context;
2. product proposition;
3. visuals;
4. key workflows/features;
5. technical decisions;
6. outcome/status;
7. links.

Stack is important, but not the hero.

Avoid:
- neon developer cliché;
- terminal-first visual identity;
- badge wall;
- giant skill cloud.

---

# PARTE IX — PROTOCOLO PARA IA

## 88. Mandatory order

### 1. Understand context

- product;
- user;
- domain;
- task;
- frequency;
- device;
- trust;
- density;
- brand.

### 2. State page purpose

One sentence.

### 3. Rank information

- primary;
- secondary;
- tertiary.

### 4. Choose structure

- table;
- list;
- detail;
- form;
- calendar;
- dashboard;
- search;
- onboarding;
- marketing.

### 5. Choose expression level

E0–E3.

### 6. Build neutral composition

Use neutrals first.

### 7. Establish typography

Hierarchy before decoration.

### 8. Add containment only where needed

Sections first.

### 9. Define primary action

One dominant action per decision region.

### 10. Add brand

Accent/media only now.

### 11. Complete states

- hover;
- focus;
- active;
- disabled;
- loading;
- empty/error if relevant.

### 12. Define responsive transformation

- preserve;
- reflow;
- collapse;
- replace;
- hide.

### 13. Polish

Only now:
- shadow;
- animation;
- illustration;
- expressive media.

---

## 89. Neutral admin fallback

When no project-specific design exists:

```text
Expression       E0 / restrained E1
Canvas           very light neutral
Surface          white
Foreground       charcoal / black
Typography       strong headings, calm body
Primary          charcoal / black
Secondary        white + border
Accent           one restrained brand color
Sidebar          light, outline icons
Cards            subtle border, little/no shadow
Inputs            white, subtle border, clear focus
Tables            page-integrated
States            neutral + semantic accent
```

Fallback ≠ final identity.

---

## 90. Stop rules

Stop when:
- page purpose is clear;
- primary task is complete;
- necessary information exists;
- action hierarchy is clear.

Do not fill whitespace with invented UI.

---

## 91. Anti-template rejection

Reject first-pass if it includes without requirement:

- generic 4 KPI cards;
- fake growth;
- random chart;
- AI assistant;
- recent activity;
- fake avatars;
- fake social proof;
- blue-purple SaaS gradient;
- nested card wall;
- every button as pill;
- everything bold;
- everything low-contrast gray;
- giant decorative stock image;
- Dribbble presentation frame as actual app.

---

## 92. Microcopy

Prefer:
- sentence case;
- direct verbs;
- clear nouns;
- short helper text;
- actionable errors.

Avoid:
- clever labels;
- marketing copy in operational controls;
- vague “Continue” when a specific action is clearer, unless step progression is obvious.

---

# PARTE X — QUALITY GATES

## 93. Weighted audit

| Área | Peso |
|---|---:|
| Relevancia del producto | 20% |
| Jerarquía | 15% |
| Tipografía | 10% |
| Layout / spacing | 10% |
| Color | 10% |
| Geometría / surfaces | 10% |
| Interacción / estados | 10% |
| Accesibilidad | 10% |
| Identidad | 5% |

Target:
- no category < 3/5;
- overall >= 4/5 before detailed polish.

---

## 94. Neutral Test

Remove accent.

Does structure survive?

---

## 95. Card Test

Remove card borders mentally.

Does hierarchy survive?

---

## 96. Zoom Test

At reduced scale, can you identify:
- page purpose;
- major regions;
- primary CTA?

---

## 97. Realism Test

Are:
- data;
- actions;
- roles;
- statuses;
- dates;
- charts

credible?

---

## 98. Reference Test

For every inspiration:

- what principle am I using?
- what is presentation-only?
- what is brand-specific?
- am I copying an incompatible pattern?

---

## 99. Responsive Test

Define:

### Preserve
Essential meaning/action.

### Reflow
Change order.

### Collapse
Group/hide behind interaction.

### Replace
Use a different component pattern.

### Hide
Only truly secondary content.

---

## 100. Chart Test

Every chart needs:

1. question;
2. metric;
3. type;
4. comparison;
5. color rationale;
6. exact value access;
7. no-data state;
8. mobile behavior.

---

# PARTE XI — PROJECT ADAPTATION

## 101. DMS / healthcare

### Level

E0–E1.

### Direction

- white/near-white;
- charcoal;
- bold clear hierarchy;
- soft geometry;
- restrained teal;
- calm;
- trustworthy;
- excellent calendar;
- clear patient detail;
- neutral states.

### Avoid

- green-tinted whole app;
- pastel rainbow;
- heavy hospital enterprise feel.

---

## 102. ParkCore / operations

### Level

E0–E1.

### Density

D2–D3.

### Direction

- neutral;
- compact tables;
- operational scanability;
- strong vehicle/session status;
- restrained brand.

### Avoid

- cyber;
- terminal;
- industrial futuristic UI.

---

## 103. Portfolio

### Level

E2.

### Direction

- white-first;
- premium restraint;
- bold display hierarchy;
- project imagery/screenshots;
- large product surfaces;
- controlled personal branding.

Projects should retain their own identity.

---

## 104. Editorial / Caffeine-like

### Level

E2–E3.

Can intentionally use:
- image-first;
- editorial typography;
- asymmetry;
- sharper geometry;
- red/black/off-white;
- stronger art direction.

It shares quality criteria, not visual skin.

---

## 105. Marketplace / discovery

### Level

E1–E3.

Can use:
- imagery;
- larger cards;
- filters;
- category color;
- denser discovery.

References:
- Tripadvisor;
- Airbnb;
- PedidosYa.

---

# PARTE XII — RANGOS DE REFERENCIA OBSERVADOS

Proporciones y dimensiones extraídas del análisis de referencias, que reflejan la escala y densidad preferida en interfaces administrativas:

| Propiedad | Rango de referencia observado | Aplicación en criterio |
|---|---:|---|
| Micro espaciado | 4 px | Micro-alineación e iconos |
| Ritmo base | 8 px | Espaciado estándar entre elementos |
| Gutter escritorio estándar | 24–32 px | Espaciado lateral en workspaces |
| Gutter escritorio amplio | 32–48 px | Superficies de marketing / landing |
| Gutter móvil | 16–20 px | Adaptación compacta |
| Altura control compacto | 36–40 px | Herramientas operativas densas |
| Altura control estándar | 40–44 px | Botones e inputs de aplicación |
| Altura control táctil | 44–48 px | Dispositivos móviles y acciones primarias |
| Radio controles (inputs/botones) | 8–12 px | Suave sin llegar a ser pill |
| Radio cards estándar | 12–16 px | Contención moderada |
| Radio cards grandes / diálogos | 16–20 px | Superficies flotantes |
| Radio superficies marketing | 20–32 px | Hero y destacados |
| Fila tabla estándar | 44–52 px | Lectura cómoda |
| Fila tabla densa | 40–44 px | Escaneo operativo |
| Sidebar completo | 220–280 px | Navegación persistente |
| Rail lateral compacto | 56–72 px | Navegación por iconos |
| Drawer compacto | 320–400 px | Edición rápida |
| Drawer estándar | 400–520 px | Formularios y detalle |
| Drawer amplio | 520–720 px | Vistas complejas |
| Tipografía body UI | 14–16 px | Texto estándar de lectura |
| Tipografía labels/captions | 12–14 px | Metadatos y etiquetas |
| Títulos de sección | 18–20 px | Cabeceras de panel |
| Títulos de página UI | 24–32 px | Títulos principales de vista |
| Marketing hero | 48–80+ px | Gran impacto visual |

*Nota de gobernanza:* Estos rangos constituyen las referencias empíricas de diseño que alimentan el estándar. `DESIGN-STANDARD.md` formaliza la jerarquía universal de estas proporciones, y cada `PROJECT-DESIGN.md` fija los tokens y valores exactos para su producto.

---

# ANEXO A — REFERENCIAS POR PESO

## Muy alto — Application UI

### Jordan Hughes / Untitled UI-like

Discipline:
- white;
- strong dark hierarchy;
- borders;
- low shadow;
- tables;
- file management;
- search;
- onboarding;
- states.

### Logip

Balance:
- dashboard;
- white workspace;
- hierarchy;
- spacing.

### Europe Sector

Data:
- lists/tables;
- inline metrics;
- whitespace;
- sections.

### NexHealth

Healthcare:
- friendly;
- modern;
- professional;
- white-first.

---

## Alto — Marketing

- Apple;
- Financial Tracking;
- Guiding You Through Tax;
- Wise.

---

## Contextual

- PedidosYa;
- Tripadvisor;
- Airbnb;
- Swirlzy;
- FitMe;
- travel cards;
- real-estate media;
- illustrated onboarding.

---

## Structural only

- Linear;
- Carepatron;
- Stripe;
- dense enterprise/dental systems.

---

# ANEXO B — RECORRIDO HISTÓRICO

## Initial references

- PedidosYa;
- Apple;
- Akeito;
- Tripadvisor.

## Early calibration

- Wise;
- Notion;
- Linear;
- Stripe.

## Healthcare/admin

- NexHealth;
- Pabau;
- SimplePractice;
- Carepatron;
- CareStack;
- Jane;
- Cliniko;
- Fresha.

## Workspaces

- Mondays;
- Logip;
- Welcome Back Alice;
- Shoopers;
- LoadLogic;
- Good morning, Sophie;
- Europe Sector;
- Prodex;
- Uxerflow;
- Taskk;
- Temelio Foundation.

## Marketing

- Financial Tracking;
- Guiding You Through Tax;
- FitMe;
- Swirlzy;
- property/travel concepts;
- SaaS landscape concepts.

## Auth

- Voice Aura;
- PineMin;
- Nucleus;
- BonSanté.

## Components

- cards;
- calendar;
- table/list;
- search;
- filters;
- drawers;
- detail pages;
- system states;
- file management;
- onboarding.

---

# ANEXO C — TANDA FINAL DE 51 RECURSOS

## Search / drawer / file / onboarding

- `023412` invoice detail side panel.
- `023423` financial command search.
- `023428` search no-results/results.
- `023435` smart search/actions.
- `023440` global search.
- `023451` minimal file manager.
- `023456` expanded file manager.
- `023501` dense project file manager.
- `023510` expressive mobile onboarding.
- `023523` company onboarding.
- `023530` selectable onboarding.
- `023536` onboarding form.
- `023545` branded setup flow.

## Notifications

- `023550`
- `023558`
- `023603`
- `023607`
- `023616`
- `023625`
- `023629`

## Billing / settings

- `023634`
- `023724`
- `023729`
- `023737`
- `023739`
- `023744`
- `023752`
- `023802`
- `023805`

## Landing / breadcrumb / topbar

- `023813`
- `023822`
- `023824`
- `023830`
- `023833`
- `023836`
- `023839`
- `023849`
- `023851`

## Mobile / responsive

- `023854`
- `023858`
- `023901`
- `023903`
- `023905`
- `023909`
- `023911`

## Analytics / states

- `023918` MoonRow.
- `023921` Shoopers.
- `023923` chart cards.
- `023931` NeuChart.
- `023937` Insight.
- `023943` empty table/search state.

---

# ANEXO D — COMPACT AI PROFILE

Use only as fallback when the project-specific design context is missing:

> Diseña una interfaz de producto profesional 2026 partiendo de una base neutral-first. Para software administrativo, utiliza canvas blanco o near-white, surfaces blancas, tipografía charcoal/negra con jerarquía semibold/bold clara, body más calmado, geometría suave pero no bubbly, borders sutiles y poca o ninguna shadow en superficies estáticas. Prefiere sections, lists y tables antes que envolver todo en cards. Usa black/charcoal como primary neutral sólo si no existe un brand primary mejor. Introduce un accent de marca de forma deliberada después de que la jerarquía funcione en neutrales. Mantén iconos pequeños, outline y monocromáticos. Haz que el software serio se sienta amable y refinado, no futurista o developer-centric. No inventes KPI, charts, activity feeds, avatars, AI widgets, customer logos o módulos para llenar espacio. Usa drawers para inspección contextual, skeletons para loading estructurado y system states sobrios con recovery claro. En responsive preserva la jerarquía y el workflow, no la geometría desktop. En analytics exige una pregunta real por chart, low-noise grids y color controlado.

---

# DEFINICIÓN FINAL

> ## **El criterio visual 2026 es un lenguaje de producto neutral-first y guiado por tipografía. En software administrativo privilegia blanco/near-white, negro/charcoal, jerarquía fuerte, geometría suave, borders discretos, baja profundidad y color deliberado. Busca el refinamiento premium de Apple, la disciplina administrativa observada en la familia Jordan Hughes / Untitled UI-like, el equilibrio de Logip y NexHealth y la posibilidad de una expresividad similar a Wise cuando el contexto la merece. El diseño se adapta a la densidad real del trabajo, utiliza cards por semántica, preserva jerarquía en responsive y representa datos mediante charts únicamente cuando responden una pregunta real.**

---

# CIERRE

La fase de **descubrimiento visual general está cerrada**.

Nuevas referencias sólo deberían incorporarse para:

- resolver un problema específico;
- añadir una categoría no cubierta;
- evolucionar deliberadamente el criterio con el tiempo.

El siguiente trabajo debe consistir en **derivar documentos normativos y aplicarlos a productos reales**.
