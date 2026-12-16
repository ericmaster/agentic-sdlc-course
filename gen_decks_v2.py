import os
import pathlib

R = pathlib.Path.home() / "courses" / "agentic-sdlc-course"
P = R / "presentations"

def write(rel, content):
    p = R / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content.lstrip("\n"), encoding="utf-8")

# Sync student README & class guides with v4 proposal (40/40/10-30 + Diagnostico inicial + NotebookLM link)
write("README.md", """
# Mejores Prácticas de Agentic Coding para el SDLC

Material oficial para estudiantes del mini curso práctico de **4 clases (90 minutos cada una)** orientado a equipos que trabajan con **Spec-Driven Development (SDD)**, **`spec-kitty`** y flujos con **skills modulares (estilo Matt Pocock)**.

## Estructura de cada clase (90 minutos)

| Bloque | Duración | Enfoque |
|---|---:|---|
| **Teoría y explicación** | 40 min | Marcos conceptuales, patrones de ingeniería y demostración guiada |
| **Práctica (*Hands-on*)** | 40 min | Ejercicios en el repositorio laboratorio (`ejercicios/mindsoft-taskboard`) |
| **Dudas y preguntas** | 10–30 min | Discusión abierta aplicada a los repositorios reales del equipo |

## Cuaderno compartido de referencia (NotebookLM)
- **NotebookLM del curso (51 fuentes curadas):** https://notebooklm.google.com/notebook/39b3e9f5-da35-40c0-af04-989e50c60e35

## Laboratorio aislado (sin spoilers ni fugas de contexto)
Para evitar que el agente descubra `templates/`, `clases/` o el guion de ejercicios futuros dentro de `agentic-sdlc-course`, inicializa el proyecto de práctica en una carpeta separada con su propio `.git`:
```bash
./scripts/bootstrap-lab.sh
cd ~/mindsoft-taskboard-lab
```

## Programa del curso

1. **[Clase 1: Del SDLC Tradicional al SDLC Agéntico, Context Engineering y Skills](clases/clase-1/README.md)**
   - Diagnóstico inicial de conocimientos y aplicación.
   - Cómo era el SDLC antes de los agentes vs. cómo se trabaja hoy.
   - Los 3 niveles de SDD y el rol de `spec-kitty` (*Charter* y `kitty-specs/`).
   - *Smart Zone vs. Dumb Zone*, `AGENTS.md`, `GLOSSARY.md` y skills modulares (Matt Pocock).
2. **[Clase 2: Especificación, Alineación (*Grilling*) y Descomposición en Tasks](clases/clase-2/README.md)**
   - Los 4 modos de fallo en *agentic coding* según Matt Pocock.
   - `/grill-me` y `/grill-with-docs` → *Specify & Clarify* en `spec-kitty` + ADRs con 3 compuertas.
   - `/to-spec` y `/to-tickets` (*vertical tracer bullets*) → *Plan & Tasks*, módulos profundos en *brownfield*.
3. **[Clase 3: Ejecución Paralela en Worktrees, TDD y Bucles de Verificación](clases/clase-3/README.md)**
   - Carriles de `spec-kitty` (`planned → in_progress → for_review → approved → done`) y aislamiento en `.worktrees/`.
   - *Verification-Driven Development*, `/tdd` (evitando tests tautológicos o sobre-mockeados) y `/diagnosing-bugs` (6 fases).
   - Subagentes, `/handoff` entre sesiones y cuándo usar o evitar bucles autónomos (*AFK Ralph*).
4. **[Clase 4: Code Review en Dos Ejes, Seguridad, CI/CD y Mejora Continua](clases/clase-4/README.md)**
   - Auditoría en *for_review*: `/code-review` en dos ejes independientes (**Standards** vs. **Spec**) y formato `/pr` (*Two-Way vs. One-Way Doors* y *Blast Radius*).
   - Seguridad en flujos agénticos: controles deterministas (hooks/sandboxing) vs. texto, *indirect prompt injection* y OWASP.
   - `/improve-codebase-architecture`, `/retro` (auditoría de 7 categorías) / `spec-kitty retrospect` y métricas reales.
""")

write("clases/clase-1/README.md", """
# Clase 1: Del SDLC Tradicional al SDLC Agéntico, Context Engineering y Skills

- **Duración:** 90 min (Diagnóstico inicial + 40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Identificar el punto de partida del equipo mediante un diagnóstico inicial rápido de uso de agentes y SDD.
2. Comprender el cambio estructural del **SDLC tradicional** (cuello de botella en escritura de código) al **SDLC agéntico** (cuello de botella en especificación, verificación y revisión de PRs grandes).
3. Ubicar **Spec-Driven Development (SDD)** y **`spec-kitty`** dentro de los 3 niveles de madurez (*Spec-first*, *Spec-anchored*, *Spec-as-source*) y entender el dilema *brownfield*.
4. Aplicar principios de **Matt Pocock (`mattpocock/skills`)**: mantener al agente en la *Smart Zone*, definir lenguaje ubicuo (`GLOSSARY.md`) y diseñar skills modulares (*user-invoked* vs. *model-invoked*).

## Práctica (40 min): Context Engineering y Primera Skill
Inicializa primero el ejercicio **fuera** de `agentic-sdlc-course` para que el agente no suba a `templates/`, `clases/` o spoilers de ejercicios futuros y solo vea el contexto que tú le des:

1. **Bootstrap aislado + Baseline (repo limpio, SIN `AGENTS.md`, `GLOSSARY.md` ni skill):**
   ```bash
   ./scripts/bootstrap-lab.sh
   cd ~/mindsoft-taskboard-lab
   npm test
   ```
   *(Si necesitas reiniciar desde cero usa `./scripts/bootstrap-lab.sh --force`.)*
   Lanza a tu agente un prompt intencionalmente ambiguo (sin crear aún archivos de contexto):
   > *"Propón cómo agregar una regla de validación cuando una tarea cambia de estado."*
   Observa y anota qué hace: ¿adivina requisitos?, ¿inventa sinónimos (`status`, `column`, `ticket`)?, ¿salta directo a proponer código?
2. **Crea `AGENTS.md` (< 80 líneas) y `GLOSSARY.md`:**
   - `AGENTS.md` (desde `templates/AGENTS.md.template`): solo lo siempre activo (comando `npm test`, límites de arquitectura y reglas no inferibles del código) para mantener al agente en la *Smart Zone*.
   - `GLOSSARY.md`: los 5 términos canónicos (`WorkPackage`, `Lane`, `WipLimit`, `ReviewGate`, `ReopenReason`) y sus sinónimos prohibidos para evitar verbosidad.
3. **Crea la skill de forma agéntica** en `.agents/skills/grill-me-sdd/SKILL.md`: en lugar de copiar o redactar a mano, pídele a tu agente (`agy`, `claude`, `codex` u `opencode`) que genere la skill especificando su propósito (entrevistar antes de codear para SDD), tipo *user-invoked*, uso obligatorio de `GLOSSARY.md` y prohibición de escribir código hasta cerrar decisiones.
4. **Instala y contrasta con `mattpocock/skills`:** ejecuta `npx skills@latest add mattpocock/skills` (seleccionando `grill-me`, o `--skill grill-me`) y compara lado a lado la skill generada vs. la de Matt Pocock: frontmatter y disparador, concisión sin relleno, árbol de decisiones (*decision frontier*) con opción recomendada, y separación fuera de `AGENTS.md` para cuidar la *Smart Zone*.
5. **Comparativa en sesión fresca (`/clear`):** abre una nueva sesión con las 3 capas cargadas, repite el mismo prompt del Paso 1 invocando la skill y contrasta la precisión del resultado frente al Baseline.
""")

write("clases/clase-2/README.md", """
# Clase 2: Especificación, Alineación (Grilling) y Descomposición en Tasks

- **Duración:** 90 min (40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Distinguir los **3 niveles de madurez SDD** (*Spec-First*, *Spec-Anchored*, *Spec-As-Source* según Birgitta Böckeler), evitar sus anti-patrones (*Waterfall*, *Instruction Bloat*, *Spec Drift*) y cerrar el **Testing Gap (Bug0)** convirtiendo *Given/When/Then* en pruebas ejecutables.
2. Identificar los **4 modos de fallo** en *agentic coding* según Matt Pocock y aplicar **`/grill-me` / `/grill-with-docs` → `/to-spec`** (frontera de decisión, `GLOSSARY.md` y 3 compuertas de ADR) junto con las fases **Specify y Clarify** de `spec-kitty`.
3. Descomponer especificaciones en **Work Packages** (*vertical tracer bullets*, nunca capas horizontales) con aristas `Blocked by`, aplicando **enrutamiento por presupuesto de contexto**, **deltas *brownfield*** (OpenSpec) y **módulos profundos** (*Ousterhout*: *locality*, *leverage*, *seam*).

## Práctica (40 min): Del Requerimiento Vago al Plan y Tasks Atómicos
Trabaja dentro de tu lab aislado **`~/mindsoft-taskboard-lab`** (creado en Clase 1 con `./scripts/bootstrap-lab.sh`).

Requerimiento inicial (intencionalmente ambiguo):
> *"Queremos soportar límites WIP (Work-In-Progress) por carril en mindsoft-taskboard para que no se acumulen tareas en revisión."*

1. **Sesión de Grilling (sin código):** usa tu `.agents/skills/grill-me-sdd/SKILL.md` o `/grill-with-docs` (`mattpocock/skills`). No aceptes código todavía: responde sus preguntas hasta cerrar todas las ramas de decisión (¿qué carriles?, ¿qué código de error?, ¿límite inferior al actual?, ¿comportamiento al reabrir?) y verifica si alguna decisión pasa las **3 compuertas ADR**. **No ejecutes `/clear` antes de pasar a spec.**
2. **Especificación y Plan:** redacta `specs/001-wip-limits/spec.md` (o comprime la sesión con `/to-spec`), definiendo invariantes numéricas explícitas, contrato exacto de funciones/errores (`WIP_LIMIT_EXCEEDED`, `WIP_LIMIT_BELOW_CURRENT`, `INVALID_WIP_LIMIT`), un plan técnico breve (< 100 líneas) y criterios de aceptación verificables con `node --test` (cerrando el *testing gap*).
3. **Slicing en Work Packages:** divide en 2 rebanadas verticales independientes dentro de `specs/001-wip-limits/tasks/` (`WP01.md`: guarda WIP en `moveLane` y `reopenWorkPackage` + tests; `WP02.md`: métricas de ocupación por carril + tests, `Blocked by: WP01`), aplicando la prueba de fuego: *"¿Qué puedo demostrar en vivo al terminar este WP?"*.
""")

write("clases/clase-3/README.md", """
# Clase 3: Ejecución Paralela en Worktrees, TDD y Bucles de Verificación

- **Duración:** 90 min (40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Ejecutar trabajo en paralelo de forma segura usando **`.worktrees/`** y los carriles de `spec-kitty` (`planned → in_progress → for_review → approved → done`).
2. Aplicar **Verification-Driven Agentic Coding** y **`/tdd`** (*red-green-refactor*, evitando tests tautológicos, sensibles a estructura o sobre-mockeados) junto con **`/diagnosing-bugs`** (6 fases).
3. Gestionar contexto con **`/handoff`**, subagentes especializados y entender los mecanismos y riesgos de los bucles autónomos (**Ralph Loop / AFK Ralph**).

## Práctica (40 min): Worktrees Paralelos + TDD + Diagnóstico
Dentro de `ejercicios/mindsoft-taskboard/`:

1. **Crea dos worktrees paralelos** desde la rama principal:
   ```bash
   git worktree add .worktrees/wp01-wip-guard -b feat/wp01-wip-guard
   git worktree add .worktrees/wp02-fix-reopen-bug -b fix/wp02-reopen-bug
   ```
2. **En `.worktrees/wp02-fix-reopen-bug` (Bug Hunt en 6 fases + TDD):**
   - `src/task-service.mjs` tiene un bug intencional en `reopenWorkPackage()`.
   - Sigue `/diagnosing-bugs`: **test en rojo que reproduzca el fallo → aislar → hipótesis → corregir → test de regresión en verde** sin relajar aserciones existentes.
3. **En `.worktrees/wp01-wip-guard` (Feature con TDD):**
   - Implementa la validación de límite WIP definida en la Clase 2 escribiendo primero las pruebas unitarias (`red → green → refactor`).
4. **Handoff y limpieza:** genera un `HANDOFF.md` corto simulando cambio de sesión y revisa `git diff` en ambos worktrees antes de pasar a `for_review`.
""")

write("clases/clase-4/README.md", """
# Clase 4: Code Review en Dos Ejes, Seguridad, CI/CD y Mejora Continua

- **Duración:** 90 min (40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Auditar código en `for_review` usando **`/code-review` en dos ejes independientes** (**Standards** [`CODING_STANDARDS.md` + 12 code smells] vs. **Spec**) y redactar PRs en 3 partes (`/pr`: *Summary visual*, *Evidence*, *Merge Danger: Two-Way vs. One-Way Door + Blast Radius*).
2. Distinguir reglas en prosa vs. **controles deterministas** (hooks de bloqueo como `git-guardrails`, sandboxing sin credenciales de producción, defensas contra *indirect prompt injection* y riesgos OWASP).
3. Sostener la salud del repositorio con **`/improve-codebase-architecture`**, **`/retro`** (auditoría de 7 categorías) / `spec-kitty retrospect` y métricas reales de retrabajo.

## Práctica (40 min): Auditoría `for_review` en Dos Ejes
1. Revisa los cambios de los *worktrees* de la Clase 3 (o una rama de PR con defectos sembrados).
2. Ejecuta una revisión separada en dos pasadas (usando `templates/skills/code-review-2axis/SKILL.md` y `templates/checklists/for-review-checklist.md`):
   - **Eje A — Spec Compliance:** ¿cumple cada criterio de aceptación de `spec.md`?, ¿quedaron casos borde sin cubrir?, ¿hay tests tautológicos o aserciones relajadas?
   - **Eje B — Standards & Deep Modules:** ¿hay lógica duplicada o *Feature Envy*?, ¿se respetó `AGENTS.md` y `GLOSSARY.md`?, ¿hay fallos de seguridad o validación?
3. Redacta la descripción final del PR en 3 bloques (resumen visual, evidencia antes/después, clasificación *Two-Way* vs. *One-Way Door* y *Blast Radius*).
4. Cierra con una mini retrospectiva (`/retro`): identifica 1 mejora determinista (test/hook/CI) y 1 mejora de contexto (`AGENTS.md` / `Charter`).
""")

write("recursos/fuentes-y-notebooklm.md", """
# Fuentes de Referencia y Cuaderno NotebookLM del Curso

- **Cuaderno compartido en NotebookLM (51 fuentes cargadas):**  
  https://notebooklm.google.com/notebook/39b3e9f5-da35-40c0-af04-989e50c60e35

## Selección de fuentes primarias clave

### 1. Evolución del SDLC: Tradicional vs. SDLC Agéntico
- **Sonar — What is Agentic SDLC**  
  https://www.sonarsource.com/resources/library/what-is-agentic-sdlc/
- **Incident.io — Agentic SDLC vs Traditional SDLC**  
  https://incident.io/blog/agentic-sdlc-vs-traditional-sdlc
- **Anthropic / Claude Code — Best Practices for Agentic Coding**  
  https://code.claude.com/docs/en/best-practices

### 2. Spec-Driven Development (SDD) y Spec-Kitty
- **Martin Fowler (Birgitta Böckeler) — Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl**  
  https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- **Spec Kitty — GitHub Repository & Getting Started**  
  https://github.com/spec-kitty/spec-kitty  
  https://github.com/spec-kitty/spec-kitty/blob/main/docs/guides/tutorials/getting-started.md
- **AGENTS.md — Open Standard for Coding Agents**  
  https://agents.md/

### 3. Mejores Prácticas y Skills de Matt Pocock
- **Matt Pocock — Skills For Real Engineers (`mattpocock/skills`)**  
  https://github.com/mattpocock/skills
- **AI Hero — Guías de Skills (`/grill-me`, `/grill-with-docs`, `/to-tickets`, `/diagnosing-bugs`, `/improve-codebase-architecture`, `/pr`, `/retro`, `GLOSSARY.md`)**  
  https://www.aihero.dev/skills-grill-me  
  https://www.aihero.dev/skills-grill-with-docs  
  https://www.aihero.dev/skills-to-tickets  
  https://www.aihero.dev/skills-diagnosing-bugs  
  https://www.aihero.dev/skills-improve-codebase-architecture  
  https://www.aihero.dev/skills-pr  
  https://www.aihero.dev/skills-retro
- **Ralph Loop (Contexto fresco y límites)**  
  https://www.aihero.dev/tips-for-ai-coding-with-ralph-wiggum
""")

# Presentations CSS additions for SVG diagrams & visual polish
(P / "shared/curso.css").write_text("""* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: radial-gradient(circle at 20% 20%, #172554 0%, #0b1120 55%, #060913 100%);
  color: #e2e8f0;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  min-height: 100%;
}
body.impress-enabled { overflow: hidden; }
.fallback-message {
  display: none;
  padding: 16px;
  background: #7f1d1d;
  color: #fecaca;
  text-align: center;
}
.impress-not-supported .fallback-message { display: block; }

.step {
  width: 1140px;
  min-height: 710px;
  padding: 40px 50px;
  border-radius: 22px;
  background: rgba(15, 23, 42, 0.92);
  border: 1px solid rgba(148, 163, 184, 0.22);
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
  transition: opacity 0.6s ease, border-color 0.4s ease;
}
.impress-enabled .step { opacity: 0.20; }
.impress-enabled .step.active {
  opacity: 1;
  border-color: rgba(56, 189, 248, 0.55);
}
.step.overview-step {
  background: transparent;
  border: none;
  box-shadow: none;
  pointer-events: none;
}

.badge-row {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
  margin-bottom: 16px;
}
.badge {
  display: inline-flex;
  align-items: center;
  padding: 5px 12px;
  border-radius: 999px;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.03em;
  text-transform: uppercase;
}
.badge-theory { background: rgba(56, 189, 248, 0.16); color: #7dd3fc; border: 1px solid rgba(56, 189, 248, 0.35); }
.badge-lab { background: rgba(16, 185, 129, 0.16); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.35); }
.badge-qa { background: rgba(245, 158, 11, 0.16); color: #fcd34d; border: 1px solid rgba(245, 158, 11, 0.35); }
.badge-meta { background: rgba(148, 163, 184, 0.14); color: #cbd5e1; border: 1px solid rgba(148, 163, 184, 0.28); }
.badge-danger { background: rgba(239, 68, 68, 0.16); color: #fca5a5; border: 1px solid rgba(239, 68, 68, 0.35); }

h1 { font-size: 44px; line-height: 1.12; margin: 0 0 16px 0; color: #f8fafc; }
h2 { font-size: 32px; line-height: 1.2; margin: 0 0 16px 0; color: #f1f5f9; }
h3 { font-size: 21px; margin: 0 0 10px 0; color: #38bdf8; }
p, li { font-size: 20px; line-height: 1.45; color: #cbd5e1; }
ul, ol { margin: 8px 0; padding-left: 24px; }
li { margin-bottom: 8px; }
strong { color: #f8fafc; }
code {
  font-family: "JetBrains Mono", "Fira Code", monospace;
  background: rgba(30, 41, 59, 0.95);
  color: #7dd3fc;
  padding: 2px 7px;
  border-radius: 6px;
  font-size: 0.86em;
}
pre {
  background: #020617;
  border: 1px solid rgba(148, 163, 184, 0.22);
  border-radius: 12px;
  padding: 14px 18px;
  font-size: 16px;
  line-height: 1.42;
  overflow-x: auto;
  color: #e2e8f0;
  margin: 12px 0;
}
.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 12px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 12px; }
.card {
  background: rgba(30, 41, 59, 0.65);
  border: 1px solid rgba(148, 163, 184, 0.2);
  border-radius: 14px;
  padding: 18px 20px;
}
.card p, .card li { font-size: 18px; }
.card-accent { border-color: rgba(56, 189, 248, 0.45); }
.card-warn { border-color: rgba(245, 158, 11, 0.45); }
.card-ok { border-color: rgba(16, 185, 129, 0.45); }
.card-danger { border-color: rgba(239, 68, 68, 0.45); }

table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 17px; }
th, td { border: 1px solid rgba(148, 163, 184, 0.24); padding: 9px 13px; text-align: left; vertical-align: top; }
th { background: rgba(30, 41, 59, 0.9); color: #7dd3fc; }

.quote {
  border-left: 4px solid #38bdf8;
  padding: 10px 18px;
  background: rgba(30, 41, 59, 0.5);
  border-radius: 0 12px 12px 0;
  font-style: italic;
  font-size: 20px;
  color: #e2e8f0;
  margin: 12px 0;
}

.diagram-box {
  background: rgba(2, 6, 23, 0.72);
  border: 1px solid rgba(148, 163, 184, 0.22);
  border-radius: 14px;
  padding: 14px;
  margin: 12px 0;
  text-align: center;
}
.diagram-box svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }

.hud {
  position: fixed;
  bottom: 16px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  gap: 14px;
  background: rgba(15, 23, 42, 0.88);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(148, 163, 184, 0.25);
  border-radius: 999px;
  padding: 8px 18px;
  z-index: 9999;
  font-size: 14px;
  color: #cbd5e1;
}
.hud a, .hud button {
  background: rgba(30, 41, 59, 0.9);
  color: #e2e8f0;
  border: 1px solid rgba(148, 163, 184, 0.25);
  border-radius: 999px;
  padding: 5px 12px;
  font-size: 13px;
  cursor: pointer;
  text-decoration: none;
}
.hud a:hover, .hud button:hover { border-color: #38bdf8; color: #7dd3fc; }
""", encoding="utf-8")

(P / "index.html").write_text("""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Agentic Coding para el SDLC — Presentaciones (impress.js)</title>
  <link rel="stylesheet" href="/shared/curso.css">
  <style>
    body { padding: 44px 24px; }
    .container { max-width: 1080px; margin: 0 auto; }
    .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px; margin-top: 26px; }
    .deck-card {
      display: block; text-decoration: none;
      background: rgba(15, 23, 42, 0.9);
      border: 1px solid rgba(148, 163, 184, 0.25);
      border-radius: 18px;
      padding: 24px;
      transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .deck-card:hover { transform: translateY(-3px); border-color: #38bdf8; }
    .deck-card h2 { font-size: 24px; margin-bottom: 10px; }
    .deck-card p { font-size: 17px; margin: 0; }
  </style>
</head>
<body>
  <div class="container">
    <div class="badge-row">
      <span class="badge badge-meta">Mindsoft × Nimblersoft</span>
      <span class="badge badge-theory">4 Clases</span>
      <span class="badge badge-lab">impress.js</span>
    </div>
    <h1>Mejores Prácticas de Agentic Coding para el SDLC</h1>
    <p>Presentaciones interactivas por clase. Cada sesión combina teoría con ejemplos concretos, práctica <em>hands-on</em> y espacio abierto para dudas y preguntas. Usa flechas <code>←</code> / <code>→</code> o <code>O</code> para vista general.</p>

    <div class="cards">
      <a class="deck-card" href="/clase-1/">
        <div class="badge-row"><span class="badge badge-theory">Clase 1</span></div>
        <h2>SDLC Antes vs. Ahora, Context Engineering y Skills</h2>
        <p>Diagnóstico inicial, evolución del SDLC tradicional al agéntico, 3 niveles de SDD, <code>spec-kitty</code>, Smart Zone, <code>AGENTS.md</code>, <code>GLOSSARY.md</code> y skills de Matt Pocock.</p>
      </a>
      <a class="deck-card" href="/clase-2/">
        <div class="badge-row"><span class="badge badge-theory">Clase 2</span></div>
        <h2>Especificación, Grilling y Descomposición en Tasks</h2>
        <p>4 modos de fallo, <code>/grill-me</code> y <code>/grill-with-docs</code> hacia <em>Specify &amp; Clarify</em>, ADRs, <em>vertical tracer bullets</em> y módulos profundos en <em>brownfield</em>.</p>
      </a>
      <a class="deck-card" href="/clase-3/">
        <div class="badge-row"><span class="badge badge-theory">Clase 3</span></div>
        <h2>Worktrees Paralelos, TDD y Verificación</h2>
        <p>Aislamiento en <code>.worktrees/</code>, carriles <code>spec-kitty</code>, <code>/tdd</code> (sin tests tautológicos), <code>/diagnosing-bugs</code>, subagentes, <code>/handoff</code> y Ralph Loop.</p>
      </a>
      <a class="deck-card" href="/clase-4/">
        <div class="badge-row"><span class="badge badge-theory">Clase 4</span></div>
        <h2>Code Review en 2 Ejes, Seguridad y Mejora Continua</h2>
        <p><code>/code-review</code> (<em>Standards</em> + <em>Spec</em>), <code>/pr</code> (<em>Two-Way vs. One-Way Doors</em>), hooks/sandboxing, <code>/improve-codebase-architecture</code> y <code>/retro</code>.</p>
      </a>
    </div>
  </div>
</body>
</html>
""", encoding="utf-8")

def render_deck(clase_num, title, slides):
    parts = []
    for i, s in enumerate(slides):
        x = (i % 4) * 1460
        y = (i // 4) * 980
        rot = s.get("rot", 0)
        scale = s.get("scale", 1)
        sid = s.get("id", f"slide-{i+1}")
        parts.append(
            f'<div id="{sid}" class="step" data-x="{x}" data-y="{y}" data-z="{s.get("z", 0)}" data-rotate-y="{rot}" data-scale="{scale}">\n{s["html"]}\n</div>'
        )
    parts.append(
        '<div id="overview" class="step overview-step" data-x="2190" data-y="1020" data-scale="4.7"></div>'
    )
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Clase {clase_num}: {title}</title>
  <link rel="stylesheet" href="/shared/curso.css">
</head>
<body class="impress-not-supported">
  <div class="fallback-message">Tu navegador no soporta las transformaciones 3D requeridas por impress.js.</div>
  <div id="impress" data-transition-duration="650">
    {chr(10).join(parts)}
  </div>
  <div class="hud">
    <a href="/">← Índice</a>
    <span><strong>Clase {clase_num}</strong></span>
    <span id="hud-counter">Slide 1 / {len(slides)}</span>
    <button id="hud-prev" type="button">← Ant</button>
    <button id="hud-next" type="button">Sig →</button>
    <button id="hud-overview" type="button">Mapa (O)</button>
  </div>
  <script src="/shared/impress.js"></script>
  <script src="/shared/deck.js"></script>
</body>
</html>
"""

clase1_slides = [
    {"id": "portada", "html": """
      <div class="badge-row"><span class="badge badge-meta">Clase 1 de 4</span><span class="badge badge-theory">Teoría</span><span class="badge badge-lab">Práctica</span><span class="badge badge-qa">Dudas</span></div>
      <h1>Del SDLC Tradicional al SDLC Agéntico, Context Engineering y <em>Skills</em></h1>
      <p>Cómo cambió la ingeniería de software con agentes autónomos y cómo potenciar <strong>SDD / <code>spec-kitty</code></strong> con <strong>skills modulares estilo Matt Pocock</strong>.</p>
      <div class="grid-3">
        <div class="card card-accent"><h3>Diagnóstico + Teoría</h3><p>SDLC antes vs. ahora, 3 niveles de SDD, Smart Zone y anatomía de skills.</p></div>
        <div class="card card-ok"><h3>Práctica Hands-on</h3><p><code>AGENTS.md</code>, <code>GLOSSARY.md</code> y primera skill sobre <code>mindsoft-taskboard</code>.</p></div>
        <div class="card card-warn"><h3>Dudas y Preguntas</h3><p>Fricciones reales del equipo de Mindsoft en sus repositorios.</p></div>
      </div>
    """},
    {"id": "diagnostico-inicial", "html": """
      <div class="badge-row"><span class="badge badge-meta">Diagnóstico Inicial</span></div>
      <h2>Punto de partida del equipo</h2>
      <p>Antes de entrar en teoría, alineemos cómo trabaja hoy el equipo de Mindsoft:</p>
      <div class="grid-2">
        <div class="card card-accent">
          <h3>Uso actual de Agentes y SDD</h3>
          <ul>
            <li>¿Qué herramientas usan más (Claude Code, Codex, Cursor, Copilot, Gemini CLI)?</li>
            <li>¿En qué nivel sienten que están usando <code>spec-kitty</code>: <em>Spec-first</em> o <em>Spec-anchored</em>?</li>
          </ul>
        </div>
        <div class="card card-warn">
          <h3>Fricciones reales</h3>
          <ul>
            <li>¿Dónde pierden más tiempo hoy: al escribir specs, al corregir código generado o en <em>Code Review</em>?</li>
            <li>¿Qué errores repite su agente aunque ya se los hayan explicado antes?</li>
          </ul>
        </div>
      </div>
    """},
    {"id": "sdlc-antes-ahora", "rot": 6, "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Evolución del SDLC</span></div>
      <h2>SDLC Antes de los Agentes vs. SDLC Agéntico</h2>
      <div class="diagram-box">
        <svg viewBox="0 0 980 230" xmlns="http://www.w3.org/2000/svg">
          <rect x="10" y="15" width="960" height="82" rx="12" fill="#1e293b" stroke="#475569"/>
          <text x="28" y="42" fill="#94a3b8" font-size="14" font-weight="700">ANTES (SDLC TRADICIONAL — CUELLO DE BOTELLA: ESCRIBIR CÓDIGO)</text>
          <rect x="28" y="54" width="150" height="30" rx="6" fill="#334155"/><text x="103" y="74" text-anchor="middle" fill="#e2e8f0" font-size="14">Ticket / PM</text>
          <text x="192" y="74" fill="#64748b" font-size="18">→</text>
          <rect x="210" y="54" width="180" height="30" rx="6" fill="#334155"/><text x="300" y="74" text-anchor="middle" fill="#e2e8f0" font-size="14">Diseño humano</text>
          <text x="404" y="74" fill="#64748b" font-size="18">→</text>
          <rect x="422" y="54" width="220" height="30" rx="6" fill="#7c2d12" stroke="#f97316"/><text x="532" y="74" text-anchor="middle" fill="#fed7aa" font-size="14" font-weight="700">Codear línea a línea (Lento)</text>
          <text x="656" y="74" fill="#64748b" font-size="18">→</text>
          <rect x="674" y="54" width="130" height="30" rx="6" fill="#334155"/><text x="739" y="74" text-anchor="middle" fill="#e2e8f0" font-size="14">PR pequeño</text>
          <text x="818" y="74" fill="#64748b" font-size="18">→</text>
          <rect x="836" y="54" width="115" height="30" rx="6" fill="#334155"/><text x="893" y="74" text-anchor="middle" fill="#e2e8f0" font-size="14">QA / Ops</text>

          <rect x="10" y="122" width="960" height="92" rx="12" fill="#0f172a" stroke="#38bdf8"/>
          <text x="28" y="148" fill="#7dd3fc" font-size="14" font-weight="700">AHORA (SDLC AGÉNTICO — CUELLO DE BOTELLA: SPEC, VERIFICACIÓN Y REVIEW)</text>
          <rect x="28" y="162" width="215" height="36" rx="6" fill="#0c4a6e" stroke="#38bdf8"/><text x="135" y="185" text-anchor="middle" fill="#e0f2fe" font-size="14" font-weight="700">Spec + Contexto (Humano)</text>
          <text x="255" y="185" fill="#38bdf8" font-size="18">→</text>
          <rect x="272" y="162" width="245" height="36" rx="6" fill="#1e293b" stroke="#64748b"/><text x="394" y="185" text-anchor="middle" fill="#cbd5e1" font-size="14">Agente en Worktree + TDD</text>
          <text x="529" y="185" fill="#38bdf8" font-size="18">→</text>
          <rect x="546" y="162" width="215" height="36" rx="6" fill="#78350f" stroke="#f59e0b"/><text x="653" y="185" text-anchor="middle" fill="#fef3c7" font-size="14" font-weight="700">Review 2 Ejes + Gates</text>
          <text x="773" y="185" fill="#38bdf8" font-size="18">→</text>
          <rect x="790" y="162" width="160" height="36" rx="6" fill="#064e3b" stroke="#10b981"/><text x="870" y="185" text-anchor="middle" fill="#d1fae5" font-size="14" font-weight="700">Merge + Retro</text>
        </svg>
      </div>
      <ul>
        <li><strong>Inversión estructural:</strong> generar código pasó a ser rápido y barato; el valor humano se mueve a <strong>especificar intención</strong>, diseñar fronteras y gobernar el bucle.</li>
        <li><strong>Riesgo real:</strong> PRs gigantes de miles de líneas que saturan la revisión humana y multiplican deuda técnica si no hay tests deterministas.</li>
      </ul>
    """},
    {"id": "sdd-niveles", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · SDD (Martin Fowler / Böckeler)</span></div>
      <h2>Los 3 Niveles de Spec-Driven Development y <code>spec-kitty</code></h2>
      <div class="grid-3">
        <div class="card"><h3>1. Spec-first</h3><p>Spec escrita antes de codear para una tarea puntual, pero luego se archiva o queda desactualizada.</p></div>
        <div class="card card-accent"><h3>2. Spec-anchored</h3><p>La spec vive en Git (<code>kitty-specs/</code>) y se actualiza en cada cambio posterior como fuente de verdad.</p></div>
        <div class="card"><h3>3. Spec-as-source</h3><p>Solo se edita la spec; el código se regenera por completo como artefacto derivado (aún experimental).</p></div>
      </div>
      <div class="card card-ok" style="margin-top:14px;">
        <h3><code>spec-kitty</code>: "Bright Software Factory, Not a Black Box"</h3>
        <p>Flujo en repositorio: <code>charter → specify → clarify → plan → tasks → next → review → accept → merge</code> + retrospectiva automática. <em>Specs dicen qué construir; Charter gobierna cómo construirlo.</em></p>
      </div>
    """},
    {"id": "dag-paralelizacion", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Flujo y Paralelización (DAG / ADG)</span></div>
      <h2>Grafo Acíclico Dirigido (DAG / ADG): Dependencias y Paralelización</h2>
      <div class="diagram-box">
        <svg viewBox="0 0 960 225" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
            </marker>
          </defs>
          <text x="20" y="22" fill="#94a3b8" font-size="13" font-weight="700">FASE 1 · RAÍZ (BLOQUEANTE)</text>
          <text x="315" y="22" fill="#6ee7b7" font-size="13" font-weight="700">FASE 2 · READY FRONTIER (EN PARALELO · .worktrees/)</text>
          <text x="745" y="22" fill="#fcd34d" font-size="13" font-weight="700">FASE 3 · CONVERGENCIA</text>

          <rect x="20" y="82" width="210" height="72" rx="10" fill="#0c4a6e" stroke="#38bdf8"/>
          <text x="125" y="109" text-anchor="middle" fill="#e0f2fe" font-size="15" font-weight="700">WP01 · Contrato / DB</text>
          <text x="125" y="132" text-anchor="middle" fill="#bae6fd" font-size="13">Schema + API + Tipos</text>

          <line x1="230" y1="104" x2="310" y2="62" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr)"/>
          <line x1="230" y1="118" x2="310" y2="118" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr)"/>
          <line x1="230" y1="132" x2="310" y2="174" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr)"/>

          <rect x="315" y="38" width="275" height="48" rx="8" fill="#064e3b" stroke="#10b981"/>
          <text x="452" y="60" text-anchor="middle" fill="#d1fae5" font-size="14" font-weight="700">WP02 · Lógica de Dominio</text>
          <text x="452" y="77" text-anchor="middle" fill="#a7f3d0" font-size="12">Agente A · Blocked by: WP01</text>

          <rect x="315" y="94" width="275" height="48" rx="8" fill="#064e3b" stroke="#10b981"/>
          <text x="452" y="116" text-anchor="middle" fill="#d1fae5" font-size="14" font-weight="700">WP03 · UI / Adaptador</text>
          <text x="452" y="133" text-anchor="middle" fill="#a7f3d0" font-size="12">Agente B · Blocked by: WP01</text>

          <rect x="315" y="150" width="275" height="48" rx="8" fill="#064e3b" stroke="#10b981"/>
          <text x="452" y="172" text-anchor="middle" fill="#d1fae5" font-size="14" font-weight="700">WP04 · Suite E2E / Fixtures</text>
          <text x="452" y="189" text-anchor="middle" fill="#a7f3d0" font-size="12">Agente C · Blocked by: WP01</text>

          <line x1="590" y1="62" x2="735" y2="104" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr)"/>
          <line x1="590" y1="118" x2="735" y2="118" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr)"/>
          <line x1="590" y1="174" x2="735" y2="132" stroke="#38bdf8" stroke-width="2" marker-end="url(#arr)"/>

          <rect x="740" y="82" width="205" height="72" rx="10" fill="#78350f" stroke="#f59e0b"/>
          <text x="842" y="109" text-anchor="middle" fill="#fef3c7" font-size="15" font-weight="700">WP05 · Integración</text>
          <text x="842" y="132" text-anchor="middle" fill="#fde68a" font-size="13">Review 2 Ejes + Merge</text>
        </svg>
      </div>
      <div class="grid-3">
        <div class="card card-accent"><h3>Aristas <code>Blocked by</code></h3><p>Definen el orden real: qué contrato o migración debe existir antes de liberar dependientes.</p></div>
        <div class="card card-ok"><h3><em>Ready Frontier</em></h3><p>Todos los nodos sin bloqueadores pendientes pueden ejecutarse en paralelo en <code>.worktrees/</code>.</p></div>
        <div class="card card-warn"><h3>Acíclico = Sin Deadlocks</h3><p>Si dos tareas se bloquean entre sí, falta extraer un contrato común en un nodo previo.</p></div>
      </div>
    """},
    {"id": "smart-zone", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Context Engineering</span></div>
      <h2>La <em>Smart Zone</em> vs. <em>Dumb Zone</em> (Dex Horthy / Matt Pocock)</h2>
      <div class="diagram-box">
        <svg viewBox="0 0 940 160" xmlns="http://www.w3.org/2000/svg">
          <rect x="20" y="25" width="440" height="90" rx="12" fill="#064e3b" stroke="#10b981"/>
          <text x="240" y="58" text-anchor="middle" fill="#6ee7b7" font-size="18" font-weight="700">SMART ZONE (&lt; ~125k tokens útiles)</text>
          <text x="240" y="88" text-anchor="middle" fill="#d1fae5" font-size="15">Alta precisión · Obedece reglas · Contexto curado</text>
          <rect x="480" y="25" width="440" height="90" rx="12" fill="#7f1d1d" stroke="#ef4444"/>
          <text x="700" y="58" text-anchor="middle" fill="#fca5a5" font-size="18" font-weight="700">DUMB ZONE (Contexto saturado / ruidoso)</text>
          <text x="700" y="88" text-anchor="middle" fill="#fecaca" font-size="15">Olvida reglas · Alucina APIs · Repite parches rotos</text>
          <text x="470" y="146" text-anchor="middle" fill="#94a3b8" font-size="15">Un agente sin estado solo conoce lo que está en la conversación actual → usar /clear o /handoff entre tareas.</text>
        </svg>
      </div>
      <p><strong>Ejemplo típico de caída a Dumb Zone:</strong> pegar 600 líneas de logs + 3 archivos de reglas contradictorias → el agente ignora la regla de usar el logger del proyecto e inventa un `console.log` o endpoint inexistente.</p>
    """},
    {"id": "tres-capas-contexto", "rot": -6, "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Memoria del Repositorio</span></div>
      <h2><code>AGENTS.md</code>, <em>Charter</em> y <code>GLOSSARY.md</code></h2>
      <div class="grid-3">
        <div class="card card-accent">
          <h3><code>AGENTS.md</code> (&lt; 150 líneas)</h3>
          <p>Solo lo que el agente <strong>no puede inferir</strong> del código: comandos exactos (<code>npm test</code>), fronteras de módulos y rutas intocables.</p>
        </div>
        <div class="card">
          <h3><code>Charter</code> (<code>spec-kitty</code>)</h3>
          <p>Gobernanza transversal del proyecto: estándares arquitectónicos, políticas de pruebas y criterios de calidad en <code>.kittify/</code>.</p>
        </div>
        <div class="card card-ok">
          <h3><code>GLOSSARY.md</code> (Matt Pocock)</h3>
          <p>Renombrado desde <code>CONTEXT.md</code> (v1.3) para cargar con precisión. Unifica el lenguaje ubicuo DDD y ahorra tokens.</p>
        </div>
      </div>
      <pre># Ejemplo real de GLOSSARY.md:
- ❌ "Cuando un WorkPackage vuelve de revisión porque falló algo..." (20 palabras)
- ✅ "Al disparar ReopenTransition con ReopenReason..." (término canónico único)</pre>
    """},
    {"id": "matt-pocock-skills", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Matt Pocock</span></div>
      <h2>Skills Modulares (<code>mattpocock/skills</code>) + <code>spec-kitty</code> + MCP</h2>
      <div class="grid-2">
        <div class="card card-accent">
          <h3>User-invoked vs. Model-invoked</h3>
          <ul>
            <li><strong>User-invoked</strong> (<code>/grill-me</code>, <code>/to-spec</code>, <code>/retro</code>): tú decides cuándo orquestan un flujo. Nunca llaman a otra skill <em>user-invoked</em>.</li>
            <li><strong>Model-invoked</strong> (<code>tdd</code>, <code>code-review</code>, <code>diagnosing-bugs</code>): disciplina reutilizable que el agente carga bajo demanda.</li>
          </ul>
        </div>
        <div class="card card-ok">
          <h3>Convivencia práctica</h3>
          <ul>
            <li><code>spec-kitty</code> gestiona misiones, carriles y <code>.worktrees/</code> en Git.</li>
            <li>Las <strong>skills</strong> aportan rigor de ingeniería paso a paso.</li>
            <li><strong>MCP</strong> conecta herramientas externas (GitHub, DB, docs, navegador) sin copiar/pegar manual.</li>
          </ul>
        </div>
      </div>
    """},
    {"id": "mcp-vs-api", "rot": 6, "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · MCP vs. API Tradicional</span></div>
      <h2>MCP vs. API: No compiten, se complementan (M×N → M+N)</h2>
      <div class="diagram-box">
        <svg viewBox="0 0 960 118" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <marker id="mcp-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
            </marker>
          </defs>
          <rect x="15" y="18" width="155" height="58" rx="10" fill="#0c4a6e" stroke="#38bdf8"/>
          <text x="92" y="43" text-anchor="middle" fill="#e0f2fe" font-size="14" font-weight="700">Agente IA / Host</text>
          <text x="92" y="63" text-anchor="middle" fill="#bae6fd" font-size="12">Intención en runtime</text>
          <line x1="170" y1="47" x2="205" y2="47" stroke="#38bdf8" stroke-width="2" marker-end="url(#mcp-arr)"/>

          <rect x="210" y="14" width="275" height="66" rx="10" fill="#064e3b" stroke="#10b981"/>
          <text x="347" y="38" text-anchor="middle" fill="#d1fae5" font-size="14" font-weight="700">MCP Server (JSON-RPC 2.0)</text>
          <text x="347" y="57" text-anchor="middle" fill="#a7f3d0" font-size="12">Tools · Resources · Prompts (tools/list)</text>
          <line x1="485" y1="47" x2="520" y2="47" stroke="#38bdf8" stroke-width="2" marker-end="url(#mcp-arr)"/>

          <rect x="525" y="18" width="195" height="58" rx="10" fill="#1e293b" stroke="#64748b"/>
          <text x="622" y="43" text-anchor="middle" fill="#f1f5f9" font-size="14" font-weight="700">Lógica de Negocio</text>
          <text x="622" y="63" text-anchor="middle" fill="#94a3b8" font-size="12">Auth · Retries · Validación</text>
          <line x1="720" y1="47" x2="755" y2="47" stroke="#38bdf8" stroke-width="2" marker-end="url(#mcp-arr)"/>

          <rect x="760" y="18" width="185" height="58" rx="10" fill="#78350f" stroke="#f59e0b"/>
          <text x="852" y="43" text-anchor="middle" fill="#fef3c7" font-size="14" font-weight="700">API REST / gRPC / DB</text>
          <text x="852" y="63" text-anchor="middle" fill="#fde68a" font-size="12">Ejecución determinista</text>

          <text x="480" y="106" text-anchor="middle" fill="#94a3b8" font-size="13">MCP no reemplaza APIs: las envuelve con descubrimiento en runtime (5 clientes × 10 servicios: 50 integraciones → 15).</text>
        </svg>
      </div>
      <table>
        <thead><tr><th>Dimensión</th><th>API Tradicional (REST / GraphQL / gRPC)</th><th>Model Context Protocol (MCP)</th></tr></thead>
        <tbody>
          <tr><td><strong>Consumidor y Decisión</strong></td><td>Código determinista (<em>design-time</em>: OpenAPI/docs)</td><td>Agente IA (<em>runtime</em>: <code>tools/list</code> + JSON Schema)</td></tr>
          <tr><td><strong>Cuándo elegirla</strong></td><td>Webhooks, <em>bulk</em>/paginación, alto volumen, &lt; 5 integraciones</td><td>Selección dinámica de herramientas y portabilidad entre hosts</td></tr>
        </tbody>
      </table>
      <div class="grid-2">
        <div class="card card-ok"><h3>Buenas prácticas</h3><p>Exponer <em>Tools</em> orientadas a <strong>resultados</strong> (ej. <code>replace_customer_order</code>), no wrappers 1:1 de endpoints. Usar patrón híbrido.</p></div>
        <div class="card card-danger"><h3>Trampas: Token Bloat y Seguridad</h3><p>Cargar 40+ schemas en <code>tools/list</code> consume <strong>4×–32× más tokens</strong> (empuja a la <em>Dumb Zone</em>). Credenciales siempre fuera del contexto.</p></div>
      </div>
    """},
    {"id": "lab-1", "html": """
      <div class="badge-row"><span class="badge badge-lab">Práctica Hands-on</span></div>
      <h2>Laboratorio 1: Context Engineering + Skill Agéntica vs. Matt Pocock</h2>
      <ol>
        <li><strong>Bootstrap aislado + Baseline (SIN contexto):</strong> corre <code>./scripts/bootstrap-lab.sh</code> y entra a <code>~/mindsoft-taskboard-lab</code> (repo aparte con su propio <code>.git</code> y sin spoilers). Ejecuta <code>npm test</code> y lanza el prompt <em>"Propón cómo agregar una regla de validación cuando una tarea cambia de estado"</em> antes de crear archivos.</li>
        <li><strong>Crea <code>AGENTS.md</code> (&lt; 80 líneas) y <code>GLOSSARY.md</code>:</strong> reglas siempre activas (<code>npm test</code>, fronteras de dominio) + 5 términos canónicos (<code>WorkPackage</code>, <code>Lane</code>, <code>WipLimit</code>, <code>ReviewGate</code>, <code>ReopenReason</code>) y sinónimos prohibidos.</li>
        <li><strong>Crea la skill de forma agéntica (<code>.agents/skills/grill-me-sdd/SKILL.md</code>):</strong> pide a tu agente (<code>agy</code> / <code>claude</code> / <code>codex</code> / <code>opencode</code>) que genere la skill (entrevista SDD <em>user-invoked</em>, usa <code>GLOSSARY.md</code>, prohibido codear antes de cerrar decisiones).</li>
        <li><strong>Instala y contrasta con <code>mattpocock/skills</code>:</strong> ejecuta <code>npx skills@latest add mattpocock/skills</code> (ej. <code>grill-me</code>) y compara frontmatter, concisión, <em>decision frontier</em> con recomendación y ahorro en la <em>Smart Zone</em>.</li>
        <li><strong>Comparativa en <code>/clear</code>:</strong> repite el mismo prompt del Paso 1 en sesión fresca invocando la skill y contrasta contra el Baseline.</li>
      </ol>
    """},
    {"id": "qa-1", "html": """
      <div class="badge-row"><span class="badge badge-qa">Dudas y Preguntas</span></div>
      <h2>Discusión abierta — Clase 1</h2>
      <ul>
        <li>¿Qué conocimiento "tribal" en los proyectos de Mindsoft (p. ej. Drupal, APIs o deploys) obliga hoy a corregir al agente manualmente?</li>
        <li>¿Sus archivos <code>AGENTS.md</code> o <em>Charter</em> actuales sufren de <em>instruction bloat</em>?</li>
        <li>¿Qué términos de negocio se nombran distinto entre clientes, specs y código?</li>
      </ul>
    """},
]

clase2_slides = [
    {"id": "portada", "html": """
      <div class="badge-row"><span class="badge badge-meta">Clase 2 de 4</span><span class="badge badge-theory">Teoría</span><span class="badge badge-lab">Práctica</span><span class="badge badge-qa">Dudas</span></div>
      <h1>Especificación, Alineación (<em>Grilling</em>) y Descomposición en <em>Tasks</em></h1>
      <p>Cómo eliminar supuestos silenciosos antes de codear combinando <strong>SDD</strong> (<em>Spec-Anchored</em>), <code>/grill-me</code>, <code>/grill-with-docs</code>, <code>/to-spec</code>, <code>/to-tickets</code> y <strong><code>spec-kitty</code></strong>.</p>
      <div class="grid-3">
        <div class="card card-accent"><h3>Teoría</h3><p>3 niveles SDD y anti-patrones, 4 modos de fallo, ADRs, <em>tracer bullets</em>, RPI y módulos profundos.</p></div>
        <div class="card card-ok"><h3>Práctica</h3><p>Grilling + <code>spec.md</code> + <code>plan.md</code> + <code>WP01 / WP02</code> en <code>~/mindsoft-taskboard-lab</code>.</p></div>
        <div class="card card-warn"><h3>Dudas y Preguntas</h3><p>Calibrar rigor de specs en proyectos <em>brownfield</em> sin caer en burocracia.</p></div>
      </div>
    """},
    {"id": "sdd-levels", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Niveles y Anti-patrones SDD</span></div>
      <h2>Spec-Driven Development: Madurez y Riesgos Reales</h2>
      <div class="grid-3">
        <div class="card"><h3>1. Spec-First</h3><p>La spec guía la tarea inicial y luego queda congelada (<em>spec decay</em>). Ej.: AWS Kiro, Spec Kit por rama.</p></div>
        <div class="card card-ok"><h3>2. Spec-Anchored ⭐</h3><p>La spec vive versionada con el código; todo cambio parte de ella. Ej.: <code>spec-kitty</code> y OpenSpec (deltas).</p></div>
        <div class="card card-warn"><h3>3. Spec-As-Source</h3><p>Humanos solo editan la spec (Tessl). Riesgo alto de no-determinismo y <em>Context Rot</em>.</p></div>
      </div>
      <div class="grid-2" style="margin-top:12px;">
        <div class="card card-danger"><h3>Anti-patrones SDD</h3><p><strong>Waterfall / Bloat:</strong> 4 historias para un bug chico (Kiro). <strong>Spec Drift:</strong> planes de 20 págs que nadie lee (<em>anti-leverage</em>).</p></div>
        <div class="card card-warn"><h3>The Testing Gap (Bug0)</h3><p>Una spec <em>afirma</em> qué debe pasar, pero no prueba la app real. Regla: cada <em>Given/When/Then</em> se convierte en test ejecutable.</p></div>
      </div>
    """},
    {"id": "failure-modes", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Los 4 Modos de Fallo</span></div>
      <h2>Por qué fallan los proyectos con agentes (Matt Pocock)</h2>
      <div class="grid-2">
        <div class="card card-warn"><h3>1. El agente no hizo lo que quería</h3><p>Brecha de alineación inicial. Fix: <strong><code>/grill-me</code> → <code>/grill-with-docs</code> → <code>/to-spec</code></strong> antes de codear.</p></div>
        <div class="card card-warn"><h3>2. El agente es demasiado verboso</h3><p>Inventa sinónimos entre sesiones. Fix: <strong><code>GLOSSARY.md</code></strong> (antes <code>CONTEXT.md</code>) + <code>domain-modeling</code>.</p></div>
        <div class="card card-warn"><h3>3. El código no funciona</h3><p>Falta <em>backpressure</em> determinista. Fix: <strong>tipos estáticos, <code>/tdd</code>, <code>run_silent</code>, <code>/diagnosing-bugs</code></strong>.</p></div>
        <div class="card card-warn"><h3>4. Construimos un "Ball of Mud"</h3><p>Entropía acelerada por IA. Fix: <strong>módulos profundos (<code>codebase-design</code>)</strong> y refactor continuo.</p></div>
      </div>
    """},
    {"id": "grilling", "rot": 6, "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Alineación</span></div>
      <h2><code>/grill-me</code> vs. <code>/grill-with-docs</code> → <code>/to-spec</code></h2>
      <div class="grid-2">
        <div class="card card-accent">
          <h3>Árbol de Decisiones (<em>Decision Frontier</em>)</h3>
          <p><code>/grill-with-docs</code> inspecciona el repo con subagentes para no preguntar lo obvio, actualiza <code>GLOSSARY.md</code> y propone defaults:</p>
          <pre>Q1 - Persistencia del límite WIP:
¿Se configura en memoria por instancia o en JSON?
→ Recomendado: en memoria (mantiene dominio puro).</pre>
          <p style="font-size:0.85em; margin-top:6px;">⚠️ <strong>Regla operativa:</strong> usa tu mejor modelo para <em>grilling</em> y <strong>no hagas <code>/clear</code></strong> antes de ejecutar <code>/to-spec</code>.</p>
        </div>
        <div class="card card-ok">
          <h3>3 Compuertas para escribir un ADR</h3>
          <p>Solo crea un ADR en <code>docs/adr/</code> si pasa <strong>los tres filtros</strong> (evita ruido documental):</p>
          <ol>
            <li><strong>Hard to Reverse</strong> (difícil de revertir)</li>
            <li><strong>Surprising Without Context</strong></li>
            <li><strong>Real Trade-Off</strong> (alternativa viable descartada)</li>
          </ol>
        </div>
      </div>
    """},
    {"id": "spec-precision", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Ejemplo Concreto de Fallo</span></div>
      <h2>Qué pasa sin invariantes en la Spec (Inventario / Auth / E2E)</h2>
      <div class="grid-2">
        <div class="card card-danger">
          <h3>Spec ambigua → Alucinación</h3>
          <ul>
            <li><strong>Inventario:</strong> <em>"Descontar stock al confirmar pedido"</em> → esquema sin índices compuestos, consultas N+1 y sin bloqueo optimista (<em>overselling</em>).</li>
            <li><strong>Auth / 2FA:</strong> <em>"Proteger endpoint con JWT"</em> → <code>decode()</code> sin verificar firma/<code>exp</code>/<code>aud</code> ni recuperación 2FA sin móvil.</li>
          </ul>
        </div>
        <div class="card card-ok">
          <h3>Spec ejecutable + Cierre del Testing Gap</h3>
          <ul>
            <li><strong>Invariantes explícitas:</strong> <code>stock &gt;= 0</code> atómico (<code>UPDATE ... WHERE stock &gt;= qty</code>), índice <code>(sku, warehouse_id)</code>.</li>
            <li><strong>Contratos de error exactos:</strong> <code>WIP_LIMIT_EXCEEDED</code> / <code>409 CONFLICT</code> (sin suavizar números en prosa).</li>
            <li><strong>Criterios verificables (Bug0):</strong> cada <em>Given/When/Then</em> mapeado a un test determinista.</li>
          </ul>
        </div>
      </div>
    """},
    {"id": "slicing", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Vertical Tracer Bullets</span></div>
      <h2><code>/to-tickets</code> y <em>Plan → Tasks</em>: Rebanadas Verticales</h2>
      <div class="diagram-box">
        <svg viewBox="0 0 940 165" xmlns="http://www.w3.org/2000/svg">
          <rect x="20" y="18" width="420" height="128" rx="10" fill="#7f1d1d" fill-opacity="0.35" stroke="#ef4444"/>
          <text x="230" y="42" text-anchor="middle" fill="#fca5a5" font-size="16" font-weight="700">❌ Slicing Horizontal (75% retrabajo)</text>
          <rect x="40" y="54" width="380" height="22" rx="4" fill="#334155"/><text x="230" y="70" text-anchor="middle" fill="#cbd5e1" font-size="13">WP01: Todas las tablas de DB</text>
          <rect x="40" y="82" width="380" height="22" rx="4" fill="#334155"/><text x="230" y="98" text-anchor="middle" fill="#cbd5e1" font-size="13">WP02: Todos los endpoints API</text>
          <rect x="40" y="110" width="380" height="22" rx="4" fill="#334155"/><text x="230" y="126" text-anchor="middle" fill="#cbd5e1" font-size="13">WP03: Toda la UI (nada es testeable hasta el final)</text>

          <rect x="490" y="18" width="430" height="128" rx="10" fill="#064e3b" fill-opacity="0.35" stroke="#10b981"/>
          <text x="705" y="42" text-anchor="middle" fill="#6ee7b7" font-size="16" font-weight="700">✅ Vertical Tracer Bullets (WP01 / WP02)</text>
          <rect x="515" y="56" width="175" height="74" rx="8" fill="#0f172a" stroke="#38bdf8"/>
          <text x="602" y="80" text-anchor="middle" fill="#7dd3fc" font-size="14" font-weight="700">WP01: Guarda WIP</text>
          <text x="602" y="102" text-anchor="middle" fill="#cbd5e1" font-size="12">Dominio + Error + Tests</text>
          <text x="602" y="120" text-anchor="middle" fill="#6ee7b7" font-size="12">Demoable al instante</text>
          <text x="705" y="98" fill="#38bdf8" font-size="18">→</text>
          <rect x="725" y="56" width="175" height="74" rx="8" fill="#0f172a" stroke="#38bdf8"/>
          <text x="812" y="80" text-anchor="middle" fill="#7dd3fc" font-size="14" font-weight="700">WP02: Métricas</text>
          <text x="812" y="102" text-anchor="middle" fill="#cbd5e1" font-size="12">Blocked by: WP01</text>
          <text x="812" y="120" text-anchor="middle" fill="#6ee7b7" font-size="12">Cabe en Smart Zone</text>
        </svg>
      </div>
      <ul>
        <li><strong>Prueba de fuego:</strong> <em>"¿Qué puedo demostrar en vivo cuando termine este ticket?"</em> Si no hay respuesta, es horizontal.</li>
        <li><strong>Enrutamiento por contexto:</strong> &gt;60% libre y 1 módulo → <code>/implement</code> directo; contexto lleno → <code>/to-spec</code> → <code>/clear</code>; 4+ tickets → <code>/to-tickets</code> + worktrees.</li>
      </ul>
    """},
    {"id": "deep-modules-brownfield", "rot": -6, "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Brownfield, RPI &amp; Módulos Profundos</span></div>
      <h2>El Dilema <em>Brownfield</em>, RPI y Módulos Profundos (Ousterhout)</h2>
      <div class="quote">"Los mejores módulos son profundos: mucha funcionalidad encapsulada detrás de una interfaz simple y testeable."</div>
      <ul>
        <li><strong>Brownfield sin burocracia:</strong> especifica solo el <strong>delta</strong> (<code>ADDED / MODIFIED / REMOVED</code> como en OpenSpec) y separa <strong>Research–Plan–Implement (RPI)</strong>: investiga el código con preguntas objetivas antes de contaminar el contexto con la solución.</li>
        <li><strong>Alineación humana:</strong> es viable revisar <strong>200 líneas de plan</strong> antes de codear; nadie revisa bien 2.000 líneas de código en una PR.</li>
        <li><strong><code>codebase-design</code> + <code>expand–contract</code>:</strong> cuida <em>Locality</em>, <em>Leverage</em> y <em>Seam</em>; en refactors grandes, expande interfaz → migra → contrae manteniendo CI en verde.</li>
      </ul>
    """},
    {"id": "lab-2", "html": """
      <div class="badge-row"><span class="badge badge-lab">Práctica Hands-on</span></div>
      <h2>Laboratorio 2: Del Requerimiento Vago a <code>spec.md</code> + <code>WP01 / WP02</code></h2>
      <p><strong>Directorio aislado:</strong> <code>cd ~/mindsoft-taskboard-lab</code> · <strong>Requerimiento:</strong> <em>"Soportar límites WIP por carril."</em></p>
      <ol>
        <li><strong>Paso 1 — Grilling sin código:</strong> usa <code>.agents/skills/grill-me-sdd/SKILL.md</code> o <code>/grill-with-docs</code>. Cierra carriles, errores y reapertura; evalúa las <strong>3 compuertas ADR</strong>. (No hagas <code>/clear</code> aún).</li>
        <li><strong>Paso 2 — Specify &amp; Plan (Markdown directo / <code>/to-spec</code>):</strong> crea <code>specs/001-wip-limits/spec.md</code> con invariantes numéricas, <code>WIP_LIMIT_EXCEEDED</code>, plan breve (&lt; 100 líneas) y pruebas deterministas (cierra el <em>testing gap</em>).</li>
        <li><strong>Paso 3 — Tasks (Tracer Bullets):</strong> divide en <code>specs/001-wip-limits/tasks/WP01.md</code> (guarda WIP + tests) y <code>WP02.md</code> (métricas, <code>Blocked by: WP01</code>), declarando qué se demuestra en vivo en cada uno.</li>
      </ol>
    """},
    {"id": "qa-2", "html": """
      <div class="badge-row"><span class="badge badge-qa">Dudas y Preguntas</span></div>
      <h2>Discusión abierta — Clase 2</h2>
      <ul>
        <li>¿Cuándo usar flujo ligero tipo <strong>OpenSpec</strong> (deltas <em>brownfield</em>) vs. <strong><code>spec-kitty</code></strong> (worktrees paralelos) en Mindsoft?</li>
        <li>¿Cómo evitar caer en planes de 20 páginas o <em>Waterfall</em> cuando el cliente cambia de opinión a mitad de semana?</li>
        <li>¿Qué módulos de su stack actual tienen <em>testing gaps</em> E2E o lógica dispersa sin <em>seams</em> claros para pruebas?</li>
      </ul>
    """},
]

clase3_slides = [
    {"id": "portada", "html": """
      <div class="badge-row"><span class="badge badge-meta">Clase 3 de 4</span><span class="badge badge-theory">Teoría</span><span class="badge badge-lab">Práctica</span><span class="badge badge-qa">Dudas</span></div>
      <h1>Ejecución Paralela en <em>Worktrees</em>, TDD y Bucles de Verificación</h1>
      <p>Cómo paralelizar trabajo sin colisiones usando <strong><code>.worktrees/</code></strong>, <strong><code>/tdd</code></strong>, <strong><code>/diagnosing-bugs</code></strong>, <strong><code>/handoff</code></strong> y <strong>Ralph Loop</strong>.</p>
      <div class="grid-3">
        <div class="card card-accent"><h3>Teoría</h3><p>Carriles <code>spec-kitty</code>, worktrees, TDD anti-tautología, 6 fases de debug y AFK Ralph.</p></div>
        <div class="card card-ok"><h3>Práctica</h3><p>2 worktrees paralelos: bug hunt en <code>reopenWorkPackage</code> + feature WIP con TDD.</p></div>
        <div class="card card-warn"><h3>Dudas y Preguntas</h3><p>Conflictos de migraciones, costos y diseño de pruebas deterministas.</p></div>
      </div>
    """},
    {"id": "worktrees", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Aislamiento en Git</span></div>
      <h2>Carriles de <code>spec-kitty</code> y Aislamiento en <code>.worktrees/</code></h2>
      <div class="diagram-box">
        <svg viewBox="0 0 940 165" xmlns="http://www.w3.org/2000/svg">
          <rect x="20" y="18" width="900" height="44" rx="8" fill="#1e293b" stroke="#475569"/>
          <text x="470" y="46" text-anchor="middle" fill="#e2e8f0" font-size="16" font-weight="700">Carriles: planned → in_progress → for_review → approved → done</text>

          <rect x="20" y="82" width="270" height="66" rx="10" fill="#0f172a" stroke="#38bdf8"/>
          <text x="155" y="108" text-anchor="middle" fill="#7dd3fc" font-size="15" font-weight="700">Repo Principal (main)</text>
          <text x="155" y="132" text-anchor="middle" fill="#94a3b8" font-size="13">Limpio · Sin ediciones simultáneas</text>

          <line x1="290" y1="102" x2="360" y2="95" stroke="#38bdf8" stroke-width="2"/>
          <line x1="290" y1="126" x2="360" y2="132" stroke="#10b981" stroke-width="2"/>

          <rect x="360" y="74" width="560" height="34" rx="8" fill="#0c4a6e" stroke="#38bdf8"/>
          <text x="640" y="96" text-anchor="middle" fill="#e0f2fe" font-size="14">.worktrees/wp01-wip-guard (Agente A + su propia suite de tests)</text>

          <rect x="360" y="116" width="560" height="34" rx="8" fill="#064e3b" stroke="#10b981"/>
          <text x="640" y="138" text-anchor="middle" fill="#d1fae5" font-size="14">.worktrees/wp02-fix-reopen (Agente B + su propia suite de tests)</text>
        </svg>
      </div>
      <p><strong>Cuidado en paralelo:</strong> serializar migraciones numeradas de DB, lockfiles (<code>package-lock.json</code>) y contratos compartidos antes de lanzar ramas dependientes.</p>
    """},
    {"id": "tdd-antipatterns", "rot": 6, "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Verification-Driven Coding</span></div>
      <h2><code>/tdd</code> y los 3 Anti-Patrones de Tests Generados por IA</h2>
      <p>Un CI en verde <strong>no garantiza</strong> código correcto si el agente escribió pruebas trampa:</p>
      <div class="grid-3">
        <div class="card card-danger">
          <h3>1. Tests Tautológicos</h3>
          <p>Re-calculan la misma fórmula del código fuente:</p>
          <pre>assert.equal(
  discount(150),
  150 - 10
); // ❌</pre>
          <p>Usar literales independientes: <code>140</code>.</p>
        </div>
        <div class="card card-danger">
          <h3>2. Sensibles a Estructura</h3>
          <p>Verifican detalles internos o texto exacto del código en vez de comportamiento en la interfaz del módulo.</p>
        </div>
        <div class="card card-danger">
          <h3>3. Imposibles de Fallar</h3>
          <p>Mockean la base de datos o la API completa (o relajan aserciones) de modo que el test nunca detecta errores reales.</p>
        </div>
      </div>
    """},
    {"id": "diagnosing-bugs", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · /diagnosing-bugs</span></div>
      <h2>Loop de Diagnóstico en 6 Fases (Cero Adivinanzas)</h2>
      <div class="grid-2">
        <div class="card card-accent">
          <ol>
            <li><strong>Feedback en rojo:</strong> escribir test/check mínimo que falle por el bug.</li>
            <li><strong>Reproducir y minimizar:</strong> aislar entrada exacta y estado previo.</li>
            <li><strong>Formular hipótesis</strong> leyendo código real y <code>GLOSSARY.md</code>.</li>
            <li><strong>Instrumentar</strong> logs/trazas si la causa raíz no es obvia.</li>
            <li><strong>Corregir</strong> de forma acotada.</li>
            <li><strong>Test de regresión + limpieza</strong> de instrumentación temporal.</li>
          </ol>
        </div>
        <div class="card card-ok">
          <h3>Ejemplo en el Lab (Clase 3)</h3>
          <p>En <code>reopenWorkPackage()</code> el agente sin protocolo suele "parchar" una línea sin notar 3 fallos juntos:</p>
          <ul>
            <li>Permite reabrir desde <code>planned</code> o <code>done</code>.</li>
            <li>Sobrescribe <code>reviewNotes</code> perdiendo historial.</li>
            <li>No incrementa <code>reopenCount</code>.</li>
          </ul>
        </div>
      </div>
    """},
    {"id": "ralph-handoff", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Subagentes, /handoff y Ralph Loop</span></div>
      <h2>Contexto Fresco: Subagentes, <code>/handoff</code> y <em>AFK Ralph</em></h2>
      <div class="grid-2">
        <div class="card card-accent">
          <h3>Subagentes y <code>/handoff</code></h3>
          <ul>
            <li><strong>Subagentes:</strong> explorar repos grandes o revisar PRs con ventana limpia sin contaminar al implementador.</li>
            <li><strong><code>/handoff</code>:</strong> resumir estado, decisiones y siguiente paso en un documento antes de abrir nueva sesión.</li>
          </ul>
        </div>
        <div class="card card-warn">
          <h3>Ralph Loop (<code>ralph-once</code> vs. <code>afk-ralph</code>)</h3>
          <ul>
            <li>Cada iteración arranca un proceso nuevo con <strong>0% de contexto usado</strong> leyendo <code>PRD.md</code> + <code>progress.txt</code> + Git.</li>
            <li><strong>Contrapresión mecánica:</strong> si fallan tests/tipos, el commit se bloquea.</li>
            <li><strong>Peligro:</strong> sin tope de iteraciones/presupuesto ni specs atómicas, entra en bucles destructivos o quema tokens en tests flojos.</li>
          </ul>
        </div>
      </div>
    """},
    {"id": "lab-3", "html": """
      <div class="badge-row"><span class="badge badge-lab">Práctica Hands-on</span></div>
      <h2>Laboratorio 3: Dos Worktrees Paralelos + Bug Hunt + TDD</h2>
      <pre>git worktree add .worktrees/wp01-wip-guard -b feat/wp01-wip-guard
git worktree add .worktrees/wp02-fix-reopen -b fix/wp02-reopen-bug</pre>
      <ol>
        <li><strong>Worktree A (<code>wp02-fix-reopen</code>):</strong> aplica las 6 fases de <code>/diagnosing-bugs</code> sobre <code>reopenWorkPackage()</code> y deja tests de regresión.</li>
        <li><strong>Worktree B (<code>wp01-wip-guard</code>):</strong> implementa con <code>/tdd</code> el límite WIP especificado en la Clase 2 (sin tests tautológicos).</li>
        <li><strong>Cierre:</strong> genera un <code>HANDOFF.md</code> breve e inspecciona <code>git diff</code> antes de mover ambos a <code>for_review</code>.</li>
      </ol>
    """},
    {"id": "qa-3", "html": """
      <div class="badge-row"><span class="badge badge-qa">Dudas y Preguntas</span></div>
      <h2>Discusión abierta — Clase 3</h2>
      <ul>
        <li>¿Qué tipo de tareas en Mindsoft se benefician de worktrees paralelos y cuáles deben correr secuenciales?</li>
        <li>¿Qué red de verificación (tests de integración, linters, tipos) falta hoy para confiar en un agente autónomo?</li>
        <li>¿Dónde han visto al agente "hacer trampa" en tests o mocks?</li>
      </ul>
    """},
]

clase4_slides = [
    {"id": "portada", "html": """
      <div class="badge-row"><span class="badge badge-meta">Clase 4 de 4</span><span class="badge badge-theory">Teoría</span><span class="badge badge-lab">Práctica</span><span class="badge badge-qa">Dudas</span></div>
      <h1><em>Code Review</em> en Dos Ejes, Seguridad, CI/CD y Mejora Continua</h1>
      <p>Cómo escalar la revisión humana en <strong><code>for_review</code></strong>, blindar seguridad con controles deterministas y cerrar el ciclo con <strong><code>/retro</code></strong>.</p>
      <div class="grid-3">
        <div class="card card-accent"><h3>Teoría</h3><p><code>/code-review</code> en 2 ejes, <code>/pr</code> con Doors, seguridad 4 capas y <code>/retro</code>.</p></div>
        <div class="card card-ok"><h3>Práctica</h3><p>Auditoría completa en <em>for_review</em> de los diffs de Clase 3 antes del merge.</p></div>
        <div class="card card-warn"><h3>Dudas y Cierre</h3><p>Acuerdos de equipo y hoja de ruta de adopción en Mindsoft.</p></div>
      </div>
    """},
    {"id": "code-review-2axis", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · /code-review (Matt Pocock)</span></div>
      <h2>Revisión en Dos Ejes Ortogonales (Subagentes Paralelos)</h2>
      <div class="diagram-box">
        <svg viewBox="0 0 940 165" xmlns="http://www.w3.org/2000/svg">
          <rect x="20" y="52" width="190" height="60" rx="10" fill="#1e293b" stroke="#64748b"/>
          <text x="115" y="78" text-anchor="middle" fill="#f8fafc" font-size="15" font-weight="700">PR / Diff en</text>
          <text x="115" y="100" text-anchor="middle" fill="#7dd3fc" font-size="14">for_review</text>

          <line x1="210" y1="70" x2="290" y2="48" stroke="#38bdf8" stroke-width="2"/>
          <line x1="210" y1="95" x2="290" y2="118" stroke="#10b981" stroke-width="2"/>

          <rect x="290" y="14" width="380" height="62" rx="10" fill="#0c4a6e" stroke="#38bdf8"/>
          <text x="480" y="39" text-anchor="middle" fill="#e0f2fe" font-size="15" font-weight="700">Eje 1 · Spec Compliance (Subagente A)</text>
          <text x="480" y="61" text-anchor="middle" fill="#cbd5e1" font-size="13">¿Cumple spec.md? · ¿Casos borde? · ¿Scope creep?</text>

          <rect x="290" y="90" width="380" height="62" rx="10" fill="#064e3b" stroke="#10b981"/>
          <text x="480" y="115" text-anchor="middle" fill="#d1fae5" font-size="15" font-weight="700">Eje 2 · Standards &amp; Smells (Subagente B)</text>
          <text x="480" y="137" text-anchor="middle" fill="#cbd5e1" font-size="13">CODING_STANDARDS.md · 12 Fowler Smells · Seguridad</text>

          <line x1="670" y1="45" x2="735" y2="74" stroke="#38bdf8" stroke-width="2"/>
          <line x1="670" y1="121" x2="735" y2="92" stroke="#10b981" stroke-width="2"/>

          <rect x="735" y="50" width="185" height="66" rx="10" fill="#0f172a" stroke="#f59e0b"/>
          <text x="827" y="78" text-anchor="middle" fill="#fcd34d" font-size="14" font-weight="700">Veredicto + Fix</text>
          <text x="827" y="100" text-anchor="middle" fill="#cbd5e1" font-size="12">Sin contaminación mutua</text>
        </svg>
      </div>
      <p><em>Tip de Matt Pocock:</em> mantén <code>CODING_STANDARDS.md</code> fuera del contexto del implementador y úsalo en el revisor para no saturar la ventana al construir.</p>
    """},
    {"id": "pr-format", "rot": 6, "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · /pr (Triaje por Riesgo)</span></div>
      <h2>Formato de PR en 3 Partes (Leído de Abajo hacia Arriba)</h2>
      <div class="grid-3">
        <div class="card">
          <h3>1. Summary (Arriba)</h3>
          <p>Visual mínimo: árbol de archivos, pseudocódigo o diagrama de flujo (estilo <code>show-me</code>) para entender la intención en 20s.</p>
        </div>
        <div class="card card-accent">
          <h3>2. Evidence (Medio)</h3>
          <p><strong>UI (S-tier):</strong> capturas antes/después.<br><strong>Backend (A-tier):</strong> log real del test fallando → pasando o respuesta HTTP 500→200.</p>
        </div>
        <div class="card card-warn">
          <h3>3. Merge Danger (Leer primero)</h3>
          <p><strong>Two-Way Door:</strong> reversible con <code>git revert</code>.<br><strong>One-Way Door:</strong> <em>DROP TABLE</em>, auth, pagos, contratos públicos + <em>Blast Radius</em>.</p>
        </div>
      </div>
    """},
    {"id": "security", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Seguridad Determinista</span></div>
      <h2>Por qué las Reglas en Prosa Fallan (Hooks, Sandboxing y OWASP)</h2>
      <div class="grid-2">
        <div class="card card-danger">
          <h3>Riesgos reales con Agentes</h3>
          <ul>
            <li><strong>Indirect Prompt Injection:</strong> instrucciones ocultas en HTML/issues externos convierten al agente en <em>confused deputy</em>.</li>
            <li><strong>Atajos de Auth:</strong> el agente simplifica firma JWT, omite verificación CSRF o expone secretos en logs.</li>
            <li>Prohibiciones en texto (<em>"Nunca hagas push --force"</em>) se olvidan bajo contexto saturado.</li>
          </ul>
        </div>
        <div class="card card-ok">
          <h3>Defensa en 4 Capas + Hooks</h3>
          <ul>
            <li><strong>Hooks deterministas:</strong> bloquear físicamente <code>git push main</code>, <code>reset --hard</code>, <code>clean -fd</code> con exit code ≠ 0.</li>
            <li><strong>Sandboxing:</strong> contenedores aislados sin acceso a credenciales cloud o red de producción.</li>
            <li><strong>One-Way Door Lock:</strong> bloqueo obligatorio de firma humana en auth, pagos o migraciones.</li>
          </ul>
        </div>
      </div>
    """},
    {"id": "retro-arch", "html": """
      <div class="badge-row"><span class="badge badge-theory">Teoría · Mejora Continua</span></div>
      <h2><code>/improve-codebase-architecture</code> y <code>/retro</code> (7 Categorías)</h2>
      <ul>
        <li><strong><code>/improve-codebase-architecture</code>:</strong> encuesta periódica ("un sondeo, no un rescate") sobre <em>locality</em>, <em>leverage</em> y <em>seams</em> para evitar que el repo derive en un <em>Ball of Mud</em>.</li>
        <li><strong><code>/retro</code> (auditoría de sesión real):</strong> mejora el <strong>entorno del agente</strong>, priorizando en orden:
          <ol><li>Checks deterministas (tests, lint, hooks, CI gates),</li><li>Navegación y economía de herramientas,</li><li>Eliminar líneas inútiles de <code>AGENTS.md</code> (como <em>"escribe código limpio"</em>).</li></ol>
        </li>
        <li><strong>Métricas reales:</strong> tasa de rechazo en <code>for_review</code>, retrabajo post-merge y cobertura de invariantes — no líneas generadas.</li>
      </ul>
    """},
    {"id": "lab-4", "html": """
      <div class="badge-row"><span class="badge badge-lab">Práctica Hands-on</span></div>
      <h2>Laboratorio 4: Auditoría <code>for_review</code> en Dos Ejes + Retro</h2>
      <ol>
        <li>Toma los diffs de los dos <em>worktrees</em> de la Clase 3 (o una rama de PR con defectos).</li>
        <li>Aplica <code>templates/skills/code-review-2axis/SKILL.md</code> y <code>templates/checklists/for-review-checklist.md</code> en dos pasadas separadas (<em>Spec</em> y <em>Standards</em>).</li>
        <li>Redacta el cuerpo del PR en 3 secciones (<em>Summary</em>, <em>Evidence</em>, <em>Two-Way vs. One-Way Door</em> + <em>Blast Radius</em>).</li>
        <li>Ejecuta una mini retrospectiva (<code>/retro</code>): propón 1 check determinista nuevo y 1 ajuste al <code>AGENTS.md</code> o <code>Charter</code>.</li>
      </ol>
    """},
    {"id": "qa-4", "html": """
      <div class="badge-row"><span class="badge badge-qa">Dudas y Cierre</span></div>
      <h2>Hoja de Ruta para Mindsoft (Preguntas de Cierre)</h2>
      <ul>
        <li>¿Qué 3 compuertas mínimas adoptará el equipo antes de pasar cualquier <code>WorkPackage</code> a <code>for_review</code>?</li>
        <li>¿Qué reglas actuales en texto deberían convertirse en hooks o checks de CI?</li>
        <li>¿Qué proyecto piloto de Mindsoft consolidará <code>Charter</code> + <code>AGENTS.md</code> + <code>GLOSSARY.md</code> + 2 skills base?</li>
      </ul>
    """},
]

(P / "clase-1/index.html").write_text(render_deck(1, "SDLC Antes vs. Ahora, Context Engineering y Skills", clase1_slides), encoding="utf-8")
(P / "clase-2/index.html").write_text(render_deck(2, "Especificación, Grilling y Descomposición en Tasks", clase2_slides), encoding="utf-8")
(P / "clase-3/index.html").write_text(render_deck(3, "Worktrees Paralelos, TDD y Verificación", clase3_slides), encoding="utf-8")
(P / "clase-4/index.html").write_text(render_deck(4, "Code Review en 2 Ejes, Seguridad y Mejora Continua", clase4_slides), encoding="utf-8")

write("scripts/bootstrap-lab.sh", r"""
#!/usr/bin/env bash
set -euo pipefail

FORCE=0
TARGET_ARG=""

for arg in "$@"; do
  case "$arg" in
    --force|-f)
      FORCE=1
      ;;
    -h|--help)
      cat <<'EOF'
Uso: ./scripts/bootstrap-lab.sh [TARGET_DIR] [--force|-f]

Inicializa mindsoft-taskboard en una carpeta aislada fuera de agentic-sdlc-course
(por defecto: $HOME/mindsoft-taskboard-lab) con su propio repositorio Git y sin
spoilers ni archivos del repo del curso, evitando que el agente cargue contexto extra.
EOF
      exit 0
      ;;
    -*)
      echo "Error: opción desconocida: $arg" >&2
      exit 1
      ;;
    *)
      if [[ -n "$TARGET_ARG" ]]; then
        echo "Error: solo se acepta un TARGET_DIR (recibido '$TARGET_ARG' y '$arg')." >&2
        exit 1
      fi
      TARGET_ARG="$arg"
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd -P)"
SRC_LAB="$REPO_ROOT/ejercicios/mindsoft-taskboard"

if [[ ! -d "$SRC_LAB/src" || ! -d "$SRC_LAB/test" || ! -f "$SRC_LAB/package.json" ]]; then
  echo "Error: no se encontró el laboratorio fuente en $SRC_LAB" >&2
  exit 1
fi

RAW_TARGET="${TARGET_ARG:-$HOME/mindsoft-taskboard-lab}"
PARENT_RAW="$(dirname "$RAW_TARGET")"
BASE_NAME="$(basename "$RAW_TARGET")"
mkdir -p "$PARENT_RAW"
PARENT_ABS="$(cd "$PARENT_RAW" && pwd -P)"
TARGET_DIR="$PARENT_ABS/$BASE_NAME"

if [[ "$TARGET_DIR" == "$REPO_ROOT" || "$TARGET_DIR" == "$REPO_ROOT/"* ]]; then
  echo "Error: '$TARGET_DIR' está dentro de $REPO_ROOT." >&2
  echo "Debes elegir una carpeta FUERA de agentic-sdlc-course para que el agente no escale al repo padre ni lea templates/spoilers." >&2
  exit 1
fi

if [[ -e "$TARGET_DIR" ]]; then
  if [[ "$FORCE" -eq 1 ]]; then
    rm -rf "$TARGET_DIR"
  else
    echo "Error: '$TARGET_DIR' ya existe. Usa --force (-f) para recrearlo limpio." >&2
    exit 1
  fi
fi

mkdir -p "$TARGET_DIR"
cp "$SRC_LAB/package.json" "$TARGET_DIR/package.json"
cp -R "$SRC_LAB/src" "$TARGET_DIR/src"
cp -R "$SRC_LAB/test" "$TARGET_DIR/test"

cat > "$TARGET_DIR/README.md" <<'EOF'
# Mindsoft Taskboard

Servicio de dominio en Node.js sin dependencias externas.

## Pruebas

```bash
npm test
```
EOF

cat > "$TARGET_DIR/.gitignore" <<'EOF'
node_modules/
.worktrees/
EOF

git -C "$TARGET_DIR" init -b main >/dev/null
if [[ -z "$(git -C "$TARGET_DIR" config user.name || true)" ]]; then
  git -C "$TARGET_DIR" config user.name "Mindsoft Student"
fi
if [[ -z "$(git -C "$TARGET_DIR" config user.email || true)" ]]; then
  git -C "$TARGET_DIR" config user.email "student@mindsoft.local"
fi

git -C "$TARGET_DIR" add -A
git -C "$TARGET_DIR" commit -m "chore: initial mindsoft-taskboard lab baseline" >/dev/null

echo "✅ Laboratorio aislado creado en: $TARGET_DIR"
(cd "$TARGET_DIR" && npm test)
echo ""
echo "Siguiente paso:"
echo "  cd \"$TARGET_DIR\""
""")
os.chmod(R / "scripts/bootstrap-lab.sh", 0o755)
print("Enriched student docs and impress.js presentations successfully.")
