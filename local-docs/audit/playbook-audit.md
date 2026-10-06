# Auditoría del engineering playbook

> Fase de diagnóstico. No se aplicó ningún cambio. Base: `main` @ `64a95b0` (2026-10-06).
> Evidencia: lectura de los 42 archivos rastreados, `gh run list`, `gh api` (rulesets y protección),
> documentación oficial de skills de Claude Code (code.claude.com/docs/en/skills) y de Codex
> (learn.chatgpt.com/docs/build-skills).

## Resumen

- **El CI del playbook está en rojo en `main` desde el 2026-09-16** (runs `35060809720`, `35066477525`:
  `non-canonical placeholder in templates/agents/AGENTS.template.md`). El PR #1 se mergeó con el CI fallando
  porque `main` no tiene protección (`rulesets: []`, `Branch not protected`). El playbook no cumple su
  propio `GITHUB-RULESET-STANDARD`.
- **Las plantillas no fallan de forma confiable**: `ci.template.yml` no es YAML válido tal como está, y
  completada a medias pasa en verde (H1). En los proyectos nada detecta un `<FILL:` o un encabezado de
  plantilla que quedó sin borrar.
- **Las plantillas Decision apuntan a archivos que no existen en el proyecto** (`USAGE.md`,
  `DESIGN-STANDARD.md`), así que un agente de código no puede resolver su contrato.
- **Las skills no tienen un camino documentado hacia los proyectos** y solo las descubre Codex
  (`.agents/skills/`); Claude Code solo lee `.claude/skills/`.
- **Las reglas se repiten mucho**: contrato Evidence/Decision (5 lugares), regla de "phase" (5),
  precedencia de diseño (3), base WCAG (9), formato de commits/PR (4, con drift).
- **Diseño**: `PROJECT-DESIGN` y `UI-SPEC` (36 KB entre las dos) duplican estados, responsive y
  accesibilidad internamente. Hay dos plantillas de mantenimiento que nadie usa.

Hipótesis: H3, H4 y H8 se confirman. H1, H2, H5 y H6 se confirman con matices (H1 se corrigió después
de la primera versión). H7 queda matizada:
se crea una skill nueva (`apply-playbook`), una pasa a ser una sección de una skill existente y una
se descarta.

---

## 1. Inventario

Consumidores: **chat** = Projects de ChatGPT/Claude con el repo conectado · **repo-agent** = agente de
código en el proyecto (consume lo materializado) · **ambos** · **mant.** = mantenimiento del playbook.
Tamaño: líneas / KB (≈ KB×250 tokens).

| Archivo | Consumidor | Tamaño | Veredicto | Motivo (hallazgos) |
|---|---|---|---|---|
| `README.md` | chat + mant. | 138 / 9.5 | UPDATE | Lista los mismos archivos 3 veces; no menciona skills ni `.gitignore` (F15, F24) |
| `USAGE.md` | chat | 289 / 21.1 | UPDATE | Duplica git-delivery, el contrato y la precedencia; tiene contenido de un solo consumidor (F05, F08, F10, F16) |
| `.github/workflows/ci.yml` | mant. | 87 / 2.8 | UPDATE | Rojo en `main`; no valida `ci.template.yml`, skills ni higiene (F03, F04) |
| `.editorconfig`, `.gitattributes` (raíz) | mant. | 23+42 | KEEP | El playbook usa sus propias plantillas (idénticas a `templates/github/`) |
| `LICENSE` | mant. | 21 / 1.1 | KEEP | — |
| `.agents/skills/git-delivery/SKILL.md` | repo-agent (+chat) | 208 / 6.2 | UPDATE | Dueño de commit/PR/branch; sintaxis `$skill` atada a Codex (F06, F24) |
| `.agents/skills/plan-implementation/SKILL.md` | repo-agent | 207 / 6.7 | UPDATE | `local-docs` sin definir; no actualiza el estado del roadmap (F25, F27) |
| `.agents/skills/implement-task/SKILL.md` | repo-agent | 157 / 6.8 | UPDATE | Le falta "reproducir primero" para bugs y una regla de corte ante fallos (F26, F28) |
| `.agents/skills/apply-playbook/SKILL.md` | ambos | — | CREATE | Bootstrap + sync + auditoría de conformidad; absorbe secciones de USAGE (H7) |
| `docs/CI-TESTING-STANDARD.md` | chat | 931 / 22.4 | UPDATE | Drift MUST/SHOULD; §20/§22 repiten; 25 H1 (F19, F29) |
| `docs/GITHUB-RULESET-STANDARD.md` | chat | 249 / 10.2 | UPDATE | No menciona el requisito de plan para repos privados; duplica la lista de branches (F03, F06) |
| `docs/DESIGN-STANDARD.md` | chat | 920 / 43.9 | UPDATE | Lista de marcas duplicada; checklist que repite §1/§10; 16 H1 (F12, F20) |
| `docs/DESIGN-REFERENCES.md` | chat | 1023 / 33.8 | UPDATE | §4 duplica STANDARD §12; las entradas son redundantes; espacios al final de línea (F12, F21) |
| `docs/research/INFORME-MAESTRO-DIRECCION-VISUAL.md` | mant. | 2531 / 38.3 | KEEP | Cerrado y declarado en español (línea 13); se exime de las reglas de headings |
| `templates/project/README.template.md` | ambos | 92 / 3.0 | UPDATE | Absorbe el "README standard" de USAGE (F16) |
| `templates/project/PROJECT.template.md` | ambos | 63 / 1.7 | KEEP | — |
| `templates/project/ARCHITECTURE.template.md` | ambos | 56 / 1.8 | KEEP | — |
| `templates/project/DEVELOPMENT.template.md` | ambos | 65 / 1.6 | KEEP | — |
| `templates/project/TESTING.template.md` | ambos | 66 / 2.7 | KEEP | — |
| `templates/project/DEPLOYMENT.template.md` | ambos | 70 / 1.9 | KEEP | — |
| `templates/project/DEVELOPMENT-ROADMAP.template.md` | ambos | 85 / 4.1 | UPDATE | H5; dos H1; headings en Title Case (F22, F29) |
| `templates/github/workflows/ci.template.yml` | repo-agent / proyecto | 192 / 6.1 | UPDATE | H1; el `ci-gate` usa 40 líneas donde alcanzan 4 (F01, F02, F18) |
| `templates/github/dependabot.yml` | proyecto | 109 / 3.6 | UPDATE | La plantilla es 4 veces más grande que el archivo que produce (F17) |
| `templates/github/.gitignore` | proyecto | — | CREATE | Hace falta para `local-docs/`, `.env` y `CLAUDE.local.md` (H3) |
| `templates/github/PULL_REQUEST_TEMPLATE.md` | proyecto | 9 / 0.2 | KEEP | Es la fuente correcta (coincide con git-delivery) |
| `templates/github/CONTRIBUTING.md` | proyecto | 54 / 1.8 | UPDATE | La convención de commits contradice git-delivery (F06) |
| `templates/github/CODE_OF_CONDUCT.md`, `SECURITY.md`, `CHANGELOG.md`, `LICENSE-MIT`, `ISSUE_TEMPLATE/*` | proyecto | — | KEEP | Textos estándar; el guard de F02 detecta sus `<FILL:` |
| `templates/github/.gitattributes`, `.editorconfig` | proyecto | 42+23 | KEEP | Documentar la excepción `*.ps1` CRLF (F32) |
| `templates/agents/AGENTS.template.md` | repo-agent | 158 / 6.4 | UPDATE | H8; placeholders no canónicos (rompen el CI); ruta de skills (F03, F24, F26) |
| `templates/agents/CLAUDE.template.md` | repo-agent | 19 / 0.8 | KEEP | El `@AGENTS.md` está bien (Claude Code no lee AGENTS.md de forma nativa) |
| `templates/agents/GEMINI.template.md` | repo-agent | 19 / 0.9 | KEEP | — |
| `templates/design/README.md` | chat | 112 / 6.7 | UPDATE | Dueño de la precedencia; diagrama en español; contrato duplicado (F10, F30) |
| `templates/design/PROJECT-DESIGN.template.md` | ambos | 386 / 19.2 | UPDATE | H6; punteros rotos; densidad duplicada (F07, F13) |
| `templates/design/UI-SPEC.template.md` | ambos | 345 / 17.3 | UPDATE | H6; estados ×3, responsive ×2, a11y ×3; 11 H1 (F07, F13) |
| `templates/design/maintenance/DESIGN-STANDARD.template.md` | ninguno | 374 / 8.5 | REMOVE | Plantilla de un documento único que ya existe (F14) |
| `templates/design/maintenance/DESIGN-REFERENCES.template.md` | ninguno | 113 / 3.0 | REMOVE | Mismo motivo (F14) |

---

## 2. Hallazgos

Severidad: **alta** = produce un resultado incorrecto o silencioso · **media** = drift o costo de
contexto relevante · **baja** = cosmético o local.

### Fallar ruidosamente (criterio 4)

**F01 · alta · `templates/github/workflows/ci.template.yml`**
- Evidencia: líneas 54, 57, 60, 63, 93, 96, 100 y 151 usan `run: echo "<FILL: …>"`.
- **Corrección posterior a la primera versión:** tal como está, la plantilla **no es YAML válido**. El
  escalar `echo "<FILL: …>"` no lleva comillas externas y contiene `: `; el parser `yaml` 2.x lo rechaza
  en las líneas 54, 57 y 60 con "Nested mappings are not allowed in compact mappings". Copiada sin
  tocar, GitHub la rechaza como workflow inválido y no se reporta ningún check. Eso solo bloquea el
  merge si el Ruleset exige `CI Gate`, y aun así el motivo no queda claro. El paso en verde silencioso
  aparece cuando la plantilla se completa a medias:
  - las líneas 50, 90 y 144 (`run: echo "Configured runtime environment"`) son válidas, pasan y afirman
    algo que no ocurrió;
  - cualquier `echo` que se complete sin `: ` también pasa.
- Acción: cada paso con placeholder pasa a ser
  `run: echo "::error::Unfilled CI placeholder" && exit 1  # <FILL: …>`, incluido el paso de setup.

**F02 · alta · todas las plantillas materializadas**
- Evidencia: la única defensa es una casilla manual (`USAGE.md:160` "No unfilled `<FILL:` markers
  remain"). Los encabezados `<!-- TEMPLATE — … Remove this comment before use. -->` son invisibles en el
  render (p. ej. `CONTRIBUTING.md:1-9`, `SECURITY.md:1-8`, `CODE_OF_CONDUCT.md:46,52`).
- Acción: agregar un paso al job `Quality` de `ci.template.yml`:
  `! git grep -nE '<(FILL|OPTIONAL)[:>]|TEMPLATE [—-] '`. El patrón no se encuentra a sí mismo dentro del
  YAML (después de `<` viene `(` y después de `TEMPLATE` viene `[`).

**F03 · alta · `.github/workflows/ci.yml`, `AGENTS.template.md`, configuración de GitHub**
- Evidencia: el CI está rojo en `main` desde el PR #1 (`gh run list`: los últimos 3 fallan). El motivo
  son los placeholders `<FILL>` / `<FILL or delete>` en `AGENTS.template.md:97-126`, que la regex de
  `ci.yml:39` rechaza. `gh api …/rulesets` devuelve `[]` y `…/branches/main/protection` devuelve
  `Branch not protected`. El repo es privado: en una cuenta personal Free, los Rulesets no se aplican a
  repos privados (hay que verificar el plan).
- Acción: normalizar los placeholders de AGENTS.template. Decidir el enforcement (plan pago, repo
  público o aceptar que no hay enforcement) y documentar el requisito de plan en
  `GITHUB-RULESET-STANDARD.md` §3.

**F04 · media · `.github/workflows/ci.yml`**
- Evidencia: la validación YAML (74–76) omite `ci.template.yml`. La regex de placeholders (39) solo
  detecta la forma vacía `<FILL>`. Nada valida el frontmatter de las skills. Nada aplica las reglas de
  higiene de `USAGE.md:280-289`, y hoy hay violaciones: 3 `SKILL.md` sin newline final, 16 líneas con
  espacios al final en `DESIGN-REFERENCES.md` (p. ej. 42, 97, 141) y comillas tipográficas en
  `DESIGN-STANDARD.md:799` y `DESIGN-REFERENCES.md:918`.
- Acción: extender el script existente (sin scripts generadores).

### Un solo dueño por regla (criterio 2)

**F05 · alta · `USAGE.md`, `README.md`, git-delivery (H4)**
- Evidencia: `USAGE.md:182` describe el PR template con "`Summary`, `Changes`, `Verification`,
  `Risk or notes`, `Checklist`". El real (`PULL_REQUEST_TEMPLATE.md:1-9`) solo tiene Summary y Changes, y
  `git-delivery/SKILL.md:156-158` prohíbe Verification y Checklist. `README.md:53` ("PR template with
  pre-merge checklist") y `:110` ("with checklist") repiten el error. Además, `USAGE.md:183` dice "Rebase
  and squash merge", y `GITHUB-RULESET-STANDARD.md:123` deshabilita el rebase.
- Acción: dueño `git-delivery`. La sección de USAGE (169–205) queda en 2 líneas con un link. Corregir las
  descripciones del README.

**F06 · media · USAGE, GITHUB-RULESET, CONTRIBUTING, git-delivery**
- Evidencia: los prefijos de branch están en 3 listas distintas: `USAGE.md:190-196` (5),
  `GITHUB-RULESET-STANDARD.md:184-190` (5) y `git-delivery:57-70` (10 tipos: `ci/`, `test/`, `perf/`…).
  `CONTRIBUTING.md:37` pide "`Add feature`" con mayúscula, y `git-delivery:116` pide minúscula después
  de los dos puntos.
- Acción: dueño `git-delivery`. Las demás referencias quedan en una línea.

**F07 · alta · PROJECT-DESIGN, UI-SPEC, DEVELOPMENT-ROADMAP (criterio 2 + 7)**
- Evidencia: `PROJECT-DESIGN.template.md:17`, `UI-SPEC.template.md:19` y `DEVELOPMENT-ROADMAP.template.md:16`
  dicen "Canonical contract: `USAGE.md`". `PROJECT-DESIGN:8` y `UI-SPEC:9` dicen
  `inherits_from: DESIGN-STANDARD.md`, y `PROJECT-DESIGN:122` dice "from `DESIGN-REFERENCES.md`". Según
  `README.md:120`, esos archivos nunca se copian al proyecto, así que en el proyecto materializado el
  agente de código encuentra punteros a archivos que no existen. Las plantillas de proyecto ya usan otro
  patrón (un comentario HTML que se borra), así que hay dos convenciones de "contrato de plantilla".
- Acción: las instrucciones de plantilla pasan a un comentario HTML que se borra al materializar. El
  documento materializado solo conserva el frontmatter `mode` y `status`. Para el agente de código, el
  contrato vive en `AGENTS.template.md` § Sources of truth.

**F08 · media · contrato Evidence/Decision**
- Evidencia: aparece en `USAGE.md:64-94` y otra vez en `USAGE.md:235-249`, en `templates/design/README.md:51-55`,
  en `AGENTS.template.md:79-93` y en cada "AI READING CONTRACT". La propia regla 3 (`USAGE.md:87`) dice
  "Individual templates and documents do not repeat this full contract".
- Acción: dos dueños, uno por consumidor. `USAGE.md` § contrato canónico para el chat y
  `AGENTS.template.md` § Sources of truth para el proyecto. Borrar `USAGE.md:235-249` y la copia del
  README de diseño.

**F09 · media · regla de "phase" / metadata de planificación**
- Evidencia: está en `AGENTS.template.md:50-56`, `git-delivery:14-16,204`,
  `plan-implementation:19,86,124`, `implement-task:21-30,109` y `DEVELOPMENT-ROADMAP.template.md:22-23`.
- Acción: dueño `AGENTS.template.md`, porque siempre está cargado; una skill solo se carga al invocarla.
  Las skills referencian la regla en una línea, y git-delivery conserva el ítem de su final check.

**F10 · media · precedencia de diseño y "Layer 1 nunca se carga"**
- Evidencia: la precedencia está en `USAGE.md:251-258` y `templates/design/README.md:57-64`. "Nunca
  cargar Layer 1" está en `USAGE.md:259`, `design/README.md:34-37,66,78`, `DESIGN-STANDARD.md:21`,
  `README.md:29` y en el banner del informe.
- Acción: dueño `templates/design/README.md` (consumidor: chat). USAGE queda con un link. En el
  proyecto, `UI-SPEC` lleva una línea: "On conflict: UI-SPEC > PROJECT-DESIGN".

**F11 · media · base WCAG 2.2 AA en 9 lugares, con drift**
- Evidencia: `DESIGN-STANDARD.md:65,717-733,900-911`; `PROJECT-DESIGN:176-186,374-381`;
  `UI-SPEC:26,248-266,280-287,329-341`; `design/README.md:112`. El tamaño táctil dice "44–48 CSS px"
  (`DESIGN-STANDARD:732`, `PROJECT-DESIGN:186`) y "44x44" (`UI-SPEC:266,336`).
- Acción: dueño `DESIGN-STANDARD` §10 para el chat y `PROJECT-DESIGN` §7.5 como única copia
  materializada. `UI-SPEC` por vista registra solo excepciones; se elimina su §7.

**F12 · media · patrones rechazados duplicados**
- Evidencia: `DESIGN-REFERENCES.md:894-1002` (§4) repite `DESIGN-STANDARD.md:797-823` (§12): card wall,
  glassmorphism, gradiente púrpura, dark dev-tool, pills, rainbow, gráficos decorativos, fake social
  proof, framing de Dribbble.
- Acción: MERGE de §4 en STANDARD §12 como tabla con la columna "allowed exceptions".

### Costo de contexto (criterio 3)

**F13 · alta · `PROJECT-DESIGN` + `UI-SPEC` (H6)**
- Evidencia: tienen 386 y 345 líneas. Para una app de 3 pantallas, la plantilla es más grande que el
  documento que produce. Duplicaciones internas:
  - La densidad se define dos veces con vocabularios distintos: D0–D4 (`PROJECT-DESIGN:52`) y
    "compact/balanced/spacious" (`:193`).
  - §10 Responsive (`:217-226`) repite el responsive de UI-SPEC.
  - UI-SPEC define los estados tres veces (`:54-68`, `:234-246`, `:312-320`), el responsive dos
    (`:131-150`, `:322-327`) y la prioridad dos (`:74`, `:89`).
  - Los breakpoints se nombran distinto: `sm 640px = Mobile Workspace` (`PROJECT-DESIGN:361`; un
    min-width de 640 no es mobile) frente a los tiers Wide/Medium/Compact de UI-SPEC.
- Acción: recortar las duplicaciones, unificar el vocabulario y marcar como `<OPTIONAL:` las secciones
  6, 9, 11 y 12 de PROJECT-DESIGN. No se crea una versión "lite".

**F14 · media · `templates/design/maintenance/*`**
- Evidencia: son plantillas de `docs/DESIGN-STANDARD.md` y `docs/DESIGN-REFERENCES.md`, documentos
  únicos que ya existen. Nadie las materializa (su propia línea 13 dice "Never copied to individual
  project repositories").
- Acción: REMOVE. Actualizar `README.md:67-69` y `design/README.md:41-44`.

**F15 · media · `README.md` + `USAGE.md`**
- Evidencia: los mismos archivos aparecen 4 veces: el árbol (`README.md:23-70`), la lista "How to use"
  (`:76-88`), el "Destination map" (`:92-117`) y la tabla "When to create" (`USAGE.md:13-42`). Las skills
  no aparecen en ninguna.
- Acción: una sola tabla en README (Template | Destination | Create when). USAGE conserva solo
  "Responsibility boundaries".

**F16 · media · `USAGE.md`**
- Evidencia: tiene contenido de un solo consumidor. El "README standard" (`:96-125`) solo sirve al
  generar un README. El "Apply checklist" (`:127-167`) y el "AI documentation workflow" (`:207-233`) son
  un procedimiento repetido, es decir, una skill.
- Acción: el README standard pasa al comentario de `README.template.md`. Apply y Workflow se mueven
  (MERGE) a `apply-playbook`.

**F17 · baja · `dependabot.yml`**
- Evidencia: 109 líneas para un archivo final de unas 25. Cinco ejemplos comentados (`:58-109`)
  repiten el mapeo de `:32-42`.
- Acción: conservar el ejemplo genérico y el mapeo.

**F18 · baja · `ci.template.yml:164-192`**
- Evidencia: el `ci-gate` usa 30 líneas de `if`. El estándar (`CI-TESTING-STANDARD.md:379-384`) y el
  propio `ci.yml:87` usan una línea `test` por job.
- Acción: adoptar la forma corta.

**F19 · media · `CI-TESTING-STANDARD.md`**
- Evidencia: la regla 2 (`:20`) dice "MUST expose" y §6 (`:318`) dice "SHOULD expose". §6.1 (`:363`)
  dice "Optional checks MUST NOT block" y §7.7 (`:530`) "fails if … skipped", sin explicar cómo se
  concilian. §20 (`:808-866`) repite §3–§7.
- Acción: unificar en MUST, aclarar que los checks opcionales no figuran en `needs` y reducir §20 a una
  tabla.

**F20 · media · `DESIGN-STANDARD.md` (44 KB)**
- Evidencia: el roster de marcas de la declaración central (`:32-36`) duplica REFERENCES. El checklist
  §14 (`:859-920`) repite §1 (`:51-69`) y §10. Hay una sintaxis de Tailwind (`active:scale-[0.98]`,
  `:888`) en un estándar que no depende del stack.
- Acción: recortar. Las marcas pasan a REFERENCES, el checklist queda solo con lo que no está en §1/§10,
  y se eliminan las referencias al stack.

**F21 · baja · `DESIGN-REFERENCES.md`**
- Evidencia: en cada entrada, "Design lessons" y "Transferable principle" se solapan.
  "Screenshots / notes" solo aparece en la primera (`:89`). "Observed in" cita referencias que no tienen
  entrada: Good morning Sophie (`:744`), Brydge (`:772`), FitMe (`:856`) y MoonRow/Shoopers/NeuChart
  (`:884`).
- Acción: unir las dos subsecciones y usar la tabla §5 como índice al principio.

### Coherencia con sus propias reglas (criterio 5)

**F22 · alta · `DEVELOPMENT-ROADMAP.template.md` (H5)**: el detalle está en la sección 3, H5.

**F29 · media · headings**
- Evidencia: `USAGE.md:270` pide sentence-case y `:286` "`#` title, `##` section". Archivos con más de
  un H1: CI-TESTING (25), DESIGN-STANDARD (16), GITHUB-RULESET (13), UI-SPEC (11), DESIGN-REFERENCES (7),
  PROJECT-DESIGN (2) y ROADMAP (2, por "# AI READING CONTRACT"). Headings en Title Case:
  `ROADMAP:27-82`, `PROJECT-DESIGN:26-112`, `USAGE.md:64,84` (además "Core Rules:" con dos puntos),
  `design/README.md:5`, `CI-TESTING:10` y `DESIGN-STANDARD:545`.
- Acción: bajar un nivel cada heading y pasarlos a sentence-case. Agregar al CI un check de un H1 por
  archivo, con el informe de research exento.

**F30 · media · idioma**
- Evidencia: `templates/design/README.md:10-20` está en español ("CAPA 1", "destilado en", "Estándar
  Operativo Global"), contra `USAGE.md:276` y `AGENTS.template.md:36-40`. El informe de research declara
  el español (línea 13), pero USAGE no registra esa excepción.
- Acción: traducir el diagrama y declarar la excepción de `docs/research/` en USAGE.

**F31 · baja · puntuación**
- Evidencia: `USAGE.md:288` exige ASCII y `USAGE.md:165` exige títulos "`Project Name — Document`" (raya
  em, usada en 24 archivos).
- Acción: aclarar la regla: ASCII en código y config, raya permitida en títulos de prosa. Corregir las
  2 comillas tipográficas.

**F32 · baja · fin de línea**
- Evidencia: `.gitattributes:29` y `.editorconfig:22` usan CRLF para `*.ps1`, y `USAGE.md:283` dice
  "Strictly LF".
- Acción: documentar la excepción en USAGE.

**F33 · media · sintaxis de placeholders**
- Evidencia: la forma canónica es `<FILL: instruction>` / `<OPTIONAL: condition>` (`README.md:124`,
  `USAGE.md:150`). Variantes en uso:
  - `design/README.md:84`: "<OPTIONAL: optional information, delete if not applicable>".
  - `AGENTS.template:97-126`: `<FILL>` y `<FILL or delete>`.
  - `UI-SPEC:246`: `<OPTIONAL:` como valor de celda.
  - `SECURITY.md:33`: `OPTIONAL —`.
  - `ci.template:102`: `# OPTIONAL GATE:`.
  - Headings "(if applicable)" en `UI-SPEC:192,206,218` y `PROJECT-DESIGN:206`.
- Acción: dueño `README.md` § Fill the template. Normalizar todas las variantes.

**F34 · baja · metadata de modo**
- Evidencia: la lista Decision de `USAGE.md:71` incluye GITHUB-RULESET pero no CI-TESTING ni
  DESIGN-STANDARD, que también declaran `mode: decision`. Los campos `document`, `type`, `scope`,
  `authority` e `inherits_from` no tienen lector, y `USAGE.md:75` justifica la metadata solo "when useful
  for AI execution".
- Acción: dejar el frontmatter en `mode` + `status`.

**F35 · baja · `USAGE.md:89`**
- Evidencia: la regla 5 (convención de nombre `.template`) está bajo "Decision Mode Core Rules", y no es
  una regla de modo.
- Acción: moverla a "Fill the template".

**F36 · baja · `PROJECT-DESIGN:385`, `DESIGN-STANDARD:67,880`**
- Evidencia: el checklist exige una "Signature Move", pero la plantilla no tiene un campo donde
  declararla, así que el ítem no se puede verificar.
- Acción: agregar una línea "Signature move:" en §2.1 (reemplaza a §2.4, que se solapa con §3).

### Cobertura del ciclo (criterio 6)

| Paso | Cubierto por | Hueco |
|---|---|---|
| idea → roadmap | chat + `DEVELOPMENT-ROADMAP.template` | Falta la vía para preguntar cuando falta información (H2) |
| roadmap → plan | `plan-implementation` | No hay vínculo plan↔roadmap (H5) |
| plan → implementar | `implement-task` | No hay `verify` único ni regla de corte (H8) |
| implementar → auditar | diff review de `implement-task`; las herramientas ya traen `/code-review` y `/security-review` (Claude Code) y `/review` (Codex) | No hay auditoría de **conformidad con el playbook** (H7) |
| auditar → corregir | formato de plan de `plan-implementation` → `implement-task` | Falta "reproducir primero" para bugs (F28) |
| corregir → entregar | `git-delivery` + `GITHUB-RULESET-STANDARD` | Nadie marca la fase como completada en el roadmap (F27) |

**F27 · media · `implement-task:140-142`, `plan-implementation:121`**
- Evidencia: "Update current-state documentation only…". El roadmap es target-state, así que ninguna
  skill cambia su estado al terminar una fase.
- Acción: en las "Completion criteria" de plan-implementation, la última tarea actualiza la línea de
  estado del roadmap (una sola línea después de H5).

**F28 · media · `implement-task`**
- Evidencia: la descripción incluye "fix" (línea 3), pero no hay disciplina de reproducción.
- Acción: agregar una sección "Fixes": reproducir con un test que falle en el límite más bajo y después
  corregir. Ver H7.

### Portabilidad (criterio 7)

**F24 · alta · skills**
- Evidencia de descubrimiento (documentación oficial):
  - **Codex**: `$CWD/.agents/skills`, `$CWD/../.agents/skills`, `$REPO_ROOT/.agents/skills`,
    `$HOME/.agents/skills`, `/etc/codex/skills`. Mención explícita con `$skill-name`. Lee `AGENTS.md`
    de forma nativa.
  - **Claude Code**: `.claude/skills/` (proyecto y padres hasta la raíz), `~/.claude/skills/`
    (personal) y `<plugin>/skills/`. Invocación con `/skill-name` o automática por `description`. **No
    lee `.agents/skills/` ni `AGENTS.md`** (de ahí el `@AGENTS.md` de `CLAUDE.template`, que es
    correcto).
- Evidencia en el playbook:
  - Las skills solo viven en `.agents/skills/`, así que Claude Code no las ve, ni siquiera dentro del
    playbook.
  - README y USAGE no dicen cómo llegan a un proyecto: no tienen fila en el destination map ni comando.
  - `AGENTS.template.md:8,28` fija `.agents/skills/` como ruta.
  - La sintaxis `$skill` (`AGENTS:62-74`, `plan-implementation:18`, `implement-task:19,58,66`,
    `ROADMAP:23`) es la mención de Codex.
- Acción recomendada:
  - Las skills son genéricas y el usuario trabaja solo, así que se instalan **a nivel usuario, una vez
    por máquina**, copiando `.agents/skills/*` a `~/.agents/skills/` (Codex) y a `~/.claude/skills/`
    (Claude Code). README documenta el comando de 2 líneas.
  - La copia a nivel proyecto (`.agents/skills/` + `.claude/skills/`) se reserva para repos con
    colaboradores o agentes en la nube.
  - Las referencias pasan a ser neutrales respecto de la herramienta ("use the `git-delivery` skill").
  - `apply-playbook` verifica con `diff` que las skills instaladas coincidan con las del playbook (sync).

**F25 · alta · `local-docs` (H3)**: el detalle está en la sección 3.

**F26 · alta · `AGENTS.template.md` (H8)**: el detalle está en la sección 3.

**F23 · alta · modo Decision (H2)**: el detalle está en la sección 3.

---

## 3. Hipótesis

| ID | Resultado | Evidencia y matiz |
|---|---|---|
| **H1** | **Matizada (corregida)** | `ci.template.yml:54,57,60,63,93,96,100,151` usan `echo "<FILL…>"`. Copiada sin tocar, la plantilla no es YAML válido: falla como workflow inválido y sin ningún check, que es un fallo ruidoso pero accidental y confuso. El verde silencioso ocurre al completarla a medias: los pasos de setup (`:50,90,144`) pasan siempre, igual que cualquier `echo` completado sin `: `. Tampoco hay guard de placeholders en los proyectos (F02). Que el CI del playbook no valide el YAML de la plantilla (F04) es justamente lo que permitió que esto pasara. |
| **H2** | **Confirmada con matiz** | "Never output `<TBD>`" (`USAGE.md:71,247`), "Generation IS decision and approval" (`:85`) y "be decisive… generated specifications are considered approved" (`README.md:124`). No hay ninguna vía para preguntar. Matiz: `USAGE.md:248` ya prohíbe inventar requisitos de negocio, pero no dice qué hacer en su lugar, así que las dos reglas chocan. Hay que distinguir **elecciones de diseño** (el modelo decide) de **hechos** (alcance, reglas de negocio, audiencia, datos, legal), que se preguntan *antes* de generar y nunca se escriben como TBD. Y "approved" debe significar aceptado por el usuario, no generado. |
| **H3** | **Confirmada** | `local-docs` aparece en `plan-implementation:77,83`, `implement-task:146` y `AGENTS.template:150` ("when the project uses a local-docs boundary"), pero nunca se define. No hay `.gitignore` ni plantilla de `.gitignore`. El playbook tampoco tiene uno, así que este reporte queda sin rastrear. `CLAUDE.template:19` recomienda `CLAUDE.local.md` y nada lo ignora. |
| **H4** | **Confirmada** | `USAGE.md:182` (5 secciones) contra el PR template real y `git-delivery:142-158` (2 secciones; Verification y Checklist prohibidas). `README.md:53,110` dicen "with checklist". Extra: `USAGE.md:183` "Rebase and squash merge" contradice el Ruleset. |
| **H5** | **Confirmada en 4 de 5 puntos; matiz en el vínculo** | El estado de la fase está tres veces: §1.2 "Active Phase" (`:33`), la columna Status de la tabla (`:42`) y el bullet Status del bloque (`:58`). El `status: active` del frontmatter es el estado del documento, no de la fase, así que no cuenta. La prioridad está en la tabla y en el bloque (`:42,57`), y es redundante porque las fases ya están ordenadas por dependencia. "Depends on" (`:59`) se solapa con "Technical Dependencies" (`:72`). `:85` pide marcar `Completed` y conservar la fase, contra `USAGE.md:88` (Git es la fuente de la historia). No hay vínculo con el plan. Matiz: el vínculo debe ir **del plan al roadmap**. El plan vive en `local-docs/` sin rastrear, y un documento rastreado no debe enlazar un archivo que no existe para otros (`USAGE.md:275`). |
| **H6** | **Confirmada con matiz** | 19.2 KB + 17.3 KB, con duplicación interna (F13). Matiz: el problema no es solo el tamaño sino la duplicación y que las secciones opcionales no están marcadas como tales. La solución es recortar y marcar `<OPTIONAL:`, sin crear una variante "small". |
| **H7** | **Matizada** | **apply-playbook: sí (CREATE).** Cubre un hueco real: bootstrap, sync de skills y auditoría de conformidad. Absorbe `USAGE.md:127-167` y `:207-233`, así que el total de texto baja. Su salida es un plan con el formato de `plan-implementation` y el "prompt correctivo" es `Implement Task N`; no hace falta otro formato. **fix-bug: no como skill.** Pasa a ser una sección "Fixes" de `implement-task`, cuya descripción ya incluye "fix". **audit-project genérico: descartado.** La auditoría de código ya la traen las herramientas (`/code-review`, `/security-review`, `/review`), y la auditoría de conformidad la cubre `apply-playbook`. |
| **H8** | **Confirmada** | `AGENTS.template.md:115-126` tiene 8 filas de comandos y ningún `Verify` único que refleje el `CI Gate`. No hay lista de "preguntar antes de". La regla de dependencias (`:133`) es parcial, y la de mutaciones Git vive solo en git-delivery (`:19`). Ante fallos repetidos solo dice "Never claim a command passed" (`:141`) y "flaky = defect" (`:143`); no hay regla de corte. |

---

## 4. Plan correctivo

> Compatible con `implement-task`: tareas numeradas de forma global (`Implement Task N`), agrupadas en
> entregas del tamaño de un PR y ordenadas por dependencia. Los títulos de PR siguen `git-delivery`. Los
> artefactos que se editan se escriben en inglés.

### Outcome

El playbook falla de forma ruidosa ante plantillas incompletas, cada regla tiene un solo dueño, las
plantillas materializadas no apuntan a archivos inexistentes, las skills llegan a Claude Code y a Codex,
y el CI de `main` vuelve a verde.

### Non-goals

Capas nuevas, versionado de plantillas, scripts generadores, carpeta de ADRs, una skill por tipo de
documento, una variante "lite" de las plantillas de diseño y empaquetar el playbook como plugin.

---

### PR 1 — `ci: restore playbook validation and enforce text hygiene`

#### Task 1 - Normalize placeholders to the canonical syntax

##### Goal
Los placeholders usan una sola sintaxis y el CI del playbook vuelve a verde (F03, F33).

##### Changes
- `AGENTS.template.md:97-126`: `<FILL>` → `<FILL: …>`; `<FILL or delete>` → `<OPTIONAL: …>`.
- `UI-SPEC:246`, `SECURITY.md:33`, `ci.template:102` y `design/README.md:84`: llevar a
  `<OPTIONAL: condition>`. Los headings "(if applicable)" pasan a `<!-- <OPTIONAL: …> -->`.
- `README.md` § Fill the template queda como único dueño de la sintaxis.

##### Acceptance criteria
- `git grep -nE '<(FILL|OPTIONAL)>|<FILL or' templates` no devuelve nada.
- Solo existen las formas `<FILL: ` y `<OPTIONAL: `.

##### Verification
Ejecutar localmente el script Python de `ci.yml` y obtener exit 0.

#### Task 2 - Extend playbook CI coverage

##### Goal
El CI valida todo lo que el playbook declara como regla (F04).

##### Changes
- `ci.yml`: sumar `templates/github/workflows/ci.template.yml` a la validación YAML.
- Rechazar cualquier `<FILL`/`<OPTIONAL` que no siga la forma canónica.
- Validar el frontmatter de cada `SKILL.md`: `name` igual al directorio y `description` no vacío.
- Validar higiene en los archivos rastreados (excepto `docs/research/`): newline final, sin espacios al
  final de línea, sin CRLF (salvo `*.ps1`), sin comillas tipográficas.
- Corregir las violaciones actuales: 3 `SKILL.md` sin newline, 16 líneas de `DESIGN-REFERENCES.md`, y
  `DESIGN-STANDARD:799` y `DESIGN-REFERENCES:918`.

##### Acceptance criteria
El CI da verde. Un commit de prueba con un espacio al final o con `<FILL>` hace fallar `Quality`.

##### Verification
Ejecutar el script local. Hacer un push en branch y revisar `gh run watch`.

##### Documentation sync
`USAGE.md` § Text quality: agregar una línea "enforced by CI".

---

### PR 2 — `ci: fail on unfilled CI template placeholders`  *(depende de PR 1)*

#### Task 3 - Make ci.template fail loudly

##### Goal
Una `ci.yml` incompleta da rojo; un proyecto con `<FILL:` o con un encabezado de plantilla da rojo
(H1, F01, F02, F18).

##### Changes
- Cada `run: echo "<FILL…>"` y cada `echo "Configured runtime environment"` pasa a
  `run: echo "::error::Unfilled CI placeholder" && exit 1  # <FILL: …>`.
- Nuevo paso en `Quality`, "Check unfilled template placeholders":
  `! git grep -nE '<(FILL|OPTIONAL)[:>]|TEMPLATE [—-] '`.
- `ci-gate`: reemplazar los bloques `if` por `test "${{ needs.X.result }}" = "success"`.

##### Acceptance criteria
- La plantilla sin completar, copiada a un repo de prueba, falla en `Quality`, `Tests` y `Production`.
- Con todo completado y los encabezados borrados, el guard pasa.
- El guard no se encuentra a sí mismo.

##### Verification
Correr `git grep` contra la propia plantilla (debe encontrar los placeholders) y contra una copia
completada (no debe encontrar nada). Validación YAML del PR 1.

##### Documentation sync
`CI-TESTING-STANDARD.md` §3.1: agregar "unfilled template placeholders" como responsabilidad de Quality.

---

### PR 3 — `feat: define local-docs boundary and add gitignore template`

#### Task 4 - Define local-docs once and ship a .gitignore template

##### Goal
`local-docs/` está definido, se ignora en Git y se materializa (H3, F25).

##### Changes
- Crear `templates/github/.gitignore`, solo con entradas agnósticas al stack: `local-docs/`, `.env`,
  `.env.*`, `!.env.example`, `CLAUDE.local.md`, `.claude/settings.local.json`, `.DS_Store`, `Thumbs.db`.
  Un comentario indica que las entradas del stack se agregan desde github/gitignore.
- `AGENTS.template.md` § Documentation rules: una definición: "`local-docs/` is git-ignored working
  space for plans, audits, and review screenshots; tracked docs never link to it."
- `plan-implementation:74-77` e `implement-task:146` referencian esa definición en una línea.
- `README.md`: fila de `.gitignore` en "Always copy".
- Agregar `.gitignore` en la raíz del playbook (para que el propio playbook lo use).

##### Acceptance criteria
`git status` del playbook ya no muestra `local-docs/`. Hay una sola definición en el repo
(`git grep -n "local-docs/\` is"` devuelve 1).

##### Verification
`git check-ignore local-docs/audit/playbook-audit.md` devuelve la ruta.

---

### PR 4 — `docs: consolidate delivery rules under git-delivery`

#### Task 5 - Make git-delivery the single owner of branch, commit, and PR format

##### Goal
Desaparece el drift del PR template y de las convenciones (H4, F05, F06).

##### Changes
- `USAGE.md:169-205`: dos líneas, el ciclo `branch → PR → squash → delete` y un link a `git-delivery`.
  Se elimina "Rebase and".
- `README.md:53,110`: "Summary and Changes PR template".
- `GITHUB-RULESET-STANDARD.md:184-190`: "short-lived branches named per `git-delivery`".
- `CONTRIBUTING.md:37`: referenciar Conventional Commits en minúscula.
- `GITHUB-RULESET-STANDARD.md` §3: nota sobre el requisito de plan para que los Rulesets se apliquen en
  repos privados (F03).

##### Acceptance criteria
`git grep -n "Verification\`, \`Risk\|pre-merge checklist\|Rebase and squash"` devuelve vacío. Hay una
sola lista de tipos (git-delivery).

##### Verification
El grep de arriba y el CI del PR 1.

#### Task 6 - Make AGENTS.template the single owner of the planning-metadata rule

##### Goal
La regla de "phase" vive en un solo lugar (F09).

##### Changes
- Conservar `AGENTS.template.md:50-56`.
- En `git-delivery:14-16`, `plan-implementation:19` e `implement-task:21-30,109`: una línea con
  "Planning metadata stays out of delivery artifacts (see AGENTS.md › Planning and delivery boundary)" y
  los pasos propios de cada skill.
- `ROADMAP:22-23` se elimina (la tarea 12 reescribe el encabezado).

##### Acceptance criteria
`git grep -c "never generate the word \`phase\`"` devuelve 1.

##### Verification
Ese grep, más leer las skills de punta a punta para confirmar que siguen siendo autosuficientes en su
procedimiento.

---

### PR 5 — `docs: add verify, ask-first, and stop rules to agent contract`  *(depende de PR 4)*

#### Task 7 - Extend AGENTS.template with verify, ask-first, and failure rules

##### Goal
El agente tiene un comando de verificación, límites explícitos y una regla de corte (H8, F26).

##### Changes
- En `AGENTS.template.md` § Commands, la primera fila pasa a ser `Verify (mirrors CI Gate) | <FILL: … >`.
- Nueva sección "Ask before" (máximo 7 bullets): nuevas dependencias, esquema/migraciones, borrar
  archivos o datos, cambios de API pública, CI/Ruleset, editar documentos Decision aprobados, mutaciones
  de Git y GitHub.
- En Testing rules: "If the same check fails after two fix attempts, stop and report the failing
  command, output, and hypothesis; never weaken, skip, or retry tests to pass."
- `implement-task` § Verification: una línea que apunta a esta regla.

##### Acceptance criteria
AGENTS.template tiene `Verify`, "Ask before" y la regla de corte, cada uno una sola vez, y sigue por
debajo de unas 170 líneas.

##### Verification
CI del PR 1 (placeholders canónicos) y lectura.

#### Task 8 - Add an ask path to Decision mode

##### Goal
El modo Decision pregunta los hechos que faltan en lugar de inventarlos (H2, F23).

##### Changes
- `USAGE.md` § Decision rules, regla 1, reescrita: "Decide design choices. If a required fact (scope,
  business rule, audience, data, legal) is missing, ask before generating; never write TBD into the
  document. A specification is approved when the user accepts it."
- `README.md:124`: alinearlo.
- Borrar `USAGE.md:235-249` (duplicado, F08).

##### Acceptance criteria
`git grep -n "Generation IS"` devuelve vacío. Hay exactamente una regla de "ask before generating".

##### Verification
Grep y lectura de las secciones afectadas.

---

### PR 6 — `docs: simplify roadmap status tracking`

#### Task 9 - Rewrite the roadmap template

##### Goal
El estado vive en un solo lugar, sin prioridad redundante ni fases que se acumulen (H5, F22).

##### Changes
- Encabezado de plantilla como comentario HTML (patrón de F07). Frontmatter: `mode`, `status`.
- §1 Objective con una línea "Current phase: <name>" como **único** estado.
- La tabla queda como Phase | Outcome | Depends on, sin Status ni Priority.
- Bloque de fase: Objective, In scope, Out of scope, Exit criteria. Se va el bloque duplicado de
  dependencias técnicas.
- Maintenance: "Delete completed phases; Git history keeps them."
- Headings en sentence-case y un solo H1.

##### Acceptance criteria
La palabra "Status" aparece como mucho una vez en la plantilla, y no hay Priority.

##### Verification
CI del PR 1 y un `grep -c`.

#### Task 10 - Link plans to roadmap and close the loop

##### Goal
Hay un vínculo plan→roadmap y el estado se actualiza al terminar (H5, F27).

##### Changes
- La sección `## Outcome` de `plan-implementation` cita el heading de la fase del roadmap.
- Completion criteria: "When the plan completes a roadmap phase, the final task updates the roadmap's
  current-phase line and deletes the completed phase."

##### Acceptance criteria
Las dos reglas existen una sola vez.

##### Verification
Lectura.

---

### PR 7 — `feat: make skills portable and add apply-playbook`  *(depende de PR 3, 5 y 6)*

#### Task 11 - Tool-neutral skill references and install instructions

##### Goal
Las skills funcionan en Claude Code y en Codex (F24).

##### Changes
- `$skill-name` pasa a "the `skill-name` skill" en AGENTS.template, en las 3 skills y en el roadmap.
- `AGENTS.template:8,28`: "repository or user skills" (sin ruta fija).
- `README.md`: sección "Install skills" con la copia a `~/.agents/skills/` y `~/.claude/skills/`; la copia
  por proyecto queda solo para repos con colaboradores o agentes en la nube.
- `CLAUDE.template`: una línea que dice que Claude Code lee las skills desde `.claude/skills/`.

##### Acceptance criteria
`git grep -nE '\$(git-delivery|plan-implementation|implement-task)'` devuelve vacío. README documenta
las dos rutas.

##### Verification
Instalar a nivel usuario y comprobar que `/git-delivery` aparece en Claude Code y `$git-delivery` en
Codex.

#### Task 12 - Create the apply-playbook skill

##### Goal
Un solo procedimiento para hacer el bootstrap de un proyecto, sincronizarlo y auditar su conformidad
con el playbook (H7).

##### Changes
- Crear `.agents/skills/apply-playbook/SKILL.md`, de no más de unas 150 líneas, con dos modos:
  - **bootstrap**: selección por la tabla del README, materialización y verificación.
  - **sync/audit**: inventario RETAIN/UPDATE/MERGE/REMOVE, diff de las skills instaladas, guard de
    placeholders, Ruleset y `CI Gate`.
- Salida: hallazgos con evidencia más un plan en `local-docs/execution/<slug>.md` con el formato de
  `plan-implementation`. Es solo lectura hasta que el usuario pida `Implement Task N`.
- Mover (MERGE) `USAGE.md:127-167` y `:207-233` a la skill y borrarlos de USAGE.

##### Acceptance criteria
USAGE baja al menos 70 líneas. La skill pasa la validación de frontmatter del PR 1. No define otro
formato de plan.

##### Verification
CI y una ejecución en seco sobre un repo real en modo audit, comparando con este reporte.

#### Task 13 - Add reproduce-first fixes to implement-task

##### Goal
Los bugs se corrigen con evidencia (H7, F28).

##### Changes
- Sección "Fixes" en `implement-task`, de 5 líneas o menos: reproducir con un test que falle en el
  límite más bajo, confirmar que falla, corregir, confirmar que pasa y conservar el test. Si no se puede
  reproducir, reportarlo en lugar de adivinar.

##### Acceptance criteria
La sección existe y no hay una skill `fix-bug`.

##### Verification
Lectura.

---

### PR 8 — `docs: make design specs self-contained and lean`  *(depende de PR 1)*

#### Task 14 - Materialization-safe headers for design templates

##### Goal
`PROJECT-DESIGN` y `UI-SPEC` materializados no apuntan a archivos ausentes (F07, F34).

##### Changes
- Reemplazar "# AI READING CONTRACT" por un comentario HTML `TEMPLATE — …` (que captura el guard del
  PR 2).
- Frontmatter: `mode`, `status`. Se van `inherits_from`, `authority`, `type`, `document` y `project`.
- En la plantilla, `PROJECT-DESIGN §5` referencia `DESIGN-REFERENCES` solo dentro del comentario.

##### Acceptance criteria
`git grep -n "USAGE.md\|inherits_from" templates/design/*.template.md` devuelve vacío fuera de los
comentarios.

##### Verification
Grep y CI.

#### Task 15 - Slim PROJECT-DESIGN

##### Goal
Sin duplicación interna, con las secciones opcionales marcadas (H6, F11, F13, F36).

##### Changes
- Borrar §8.1 (densidad duplicada) y §10 (el responsive vive en UI-SPEC).
- Unir §2.4 con §3 y agregar "Signature move:" a §2.1.
- Marcar §6, §9, §11 y §12 como `<OPTIONAL:`.
- Usar §7.5 como única copia de WCAG en el proyecto.
- Reducir §14 a los ítems que no están en §7.5.
- Breakpoints con nombres neutrales (`sm`/`md`/`lg`/`xl`, sin "Mobile = 640").
- Headings en sentence-case y un solo H1.

##### Acceptance criteria
Menos de 250 líneas. La densidad se define una vez. El valor 44 aparece una vez.

##### Verification
`wc -l`, grep y CI.

#### Task 16 - Slim UI-SPEC

##### Goal
Estados, responsive y accesibilidad definidos una vez cada uno (H6, F11, F13).

##### Changes
- Borrar §5 (Global state matrix), §6 (Responsive matrix) y §7 (checklist de a11y), además de la
  Priority duplicada.
- "System states" queda como única lista de estados.
- La accesibilidad por vista son excepciones a `PROJECT-DESIGN §7.5`.
- Los tiers Wide/Medium/Compact se mapean a los breakpoints de PROJECT-DESIGN.
- Una línea de precedencia: "On conflict, UI-SPEC > PROJECT-DESIGN".
- Bajar los H1 un nivel.

##### Acceptance criteria
Menos de 230 líneas. Un solo H1.

##### Verification
`wc -l` y el check de headings (Task 20).

---

### PR 9 — `docs: consolidate global design standards`  *(depende de PR 8)*

#### Task 17 - Remove maintenance templates and make design README the precedence owner

##### Goal
No quedan plantillas sin consumidor y la precedencia tiene un solo dueño (F10, F14, F30).

##### Changes
- Borrar `templates/design/maintenance/`.
- `design/README.md`: traducir el diagrama; conservar la precedencia y "Layer 1 never loaded"; borrar la
  copia del contrato (`:51-55`) y el checklist (`:102-112`).
- `USAGE.md:251-260` y `DESIGN-STANDARD:21` quedan como links.
- Actualizar `README.md`.

##### Acceptance criteria
`git grep -c "Explicit current product requirements"` devuelve 1 y `git grep "CAPA "` devuelve vacío
fuera de `docs/research/`.

##### Verification
CI (links rotos) y grep.

#### Task 18 - Merge rejected patterns and trim standards

##### Goal
Menos contexto en los documentos que lee el chat (F12, F20, F21).

##### Changes
- Mover (MERGE) `DESIGN-REFERENCES §4` dentro de `DESIGN-STANDARD §12`, como tabla con la columna
  "allowed exceptions".
- Mover el roster de marcas de `STANDARD:32-36` a REFERENCES.
- Reducir el checklist §14 a lo que no está en §1/§10. Eliminar `active:scale-[0.98]`.
- REFERENCES: unir Design lessons con Transferable principle, poner §5 como índice al principio y
  agregar o quitar las referencias huérfanas de "Observed in".

##### Acceptance criteria
`DESIGN-STANDARD` + `DESIGN-REFERENCES` pesan menos de 60 KB (hoy 77.7 KB). Ningún patrón rechazado
aparece en los dos.

##### Verification
`wc -c` y CI.

---

### PR 10 — `docs: single inventory table and heading conformance`  *(último; depende de PR 1–9)*

#### Task 19 - Single inventory table in README and leaner USAGE

##### Goal
Cada archivo se lista una vez (F15, F16, F31, F32, F35).

##### Changes
- README: un solo bloque, la tabla Template | Destination | Create when, que incluye `.gitignore` y
  skills. Se borran el árbol, la lista "How to use" y el destination map.
- USAGE: se borra "When to create" (pasa a README) y "README standard" (pasa al comentario de
  `README.template.md`).
- La regla 5 se mueve a "Fill the template".
- Se aclaran la raya em y las excepciones de `*.ps1` y de `docs/research/`.

##### Acceptance criteria
Cada plantilla aparece en una sola tabla. USAGE pesa menos de 10 KB.

##### Verification
CI (links) y `wc -c`.

#### Task 20 - Heading conformance and CI check

##### Goal
Los documentos cumplen sus propias reglas de headings (F19, F29).

##### Changes
- Bajar los H1 un nivel en `docs/*.md` (menos research) y pasar los headings a sentence-case.
- `CI-TESTING-STANDARD`: unificar MUST para `CI Gate`, aclarar que los checks opcionales no figuran en
  `needs` y reducir §20 a una tabla.
- `ci.yml`: verificar un H1 por archivo `.md`, con `docs/research/` exento y los bloques de código
  ignorados.

##### Acceptance criteria
El check de headings pasa. No hay `# ` duplicados fuera de research.

##### Verification
CI y un commit de prueba con dos H1 que debe fallar.

---

### Completion criteria

- CI en verde en `main`, con el enforcement de Ruleset decidido y documentado (F03).
- Una plantilla sin completar falla en CI, tanto en el playbook como en el proyecto.
- Cada regla de la sección 2 tiene un solo dueño; las demás apariciones son links de una línea.
- Las skills se pueden invocar en Claude Code y en Codex.
- Las hipótesis H1–H8 quedan resueltas como se indica en la sección 3.
