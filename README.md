# Mejores Prácticas de Agentic Coding para el SDLC

Material oficial para estudiantes del mini curso práctico de **4 clases (90 minutos cada una)** orientado a equipos que trabajan con **Spec-Driven Development (SDD)**, **`spec-kitty`** y flujos con **skills modulares (estilo Matt Pocock)**.

## Estructura de cada clase (90 minutos)

| Bloque | Duración | Enfoque |
|---|---:|---|
| **Teoría y explicación** | 45 min | Marcos conceptuales, patrones de ingeniería y demostración guiada |
| **Práctica (*Hands-on*)** | 30 min | Ejercicios en el repositorio laboratorio (`ejercicios/mindsoft-taskboard`) |
| **Dudas y preguntas** | 15–30 min | Discusión abierta aplicada a los repositorios reales del equipo |

## Programa del curso

1. **[Clase 1: Del SDLC Tradicional al SDLC Agéntico, Context Engineering y Skills](clases/clase-1/README.md)**
   - Cómo era el SDLC antes de los agentes vs. cómo se trabaja hoy.
   - Los 3 niveles de SDD y el rol de `spec-kitty`.
   - *Smart Zone vs. Dumb Zone*, `AGENTS.md`, *Constitution*, `GLOSSARY.md` y skills modulares (Matt Pocock).
2. **[Clase 2: Especificación, Alineación (*Grilling*) y Descomposición en Tasks](clases/clase-2/README.md)**
   - Los 4 modos de fallo en *agentic coding* según Matt Pocock.
   - `/grill-me` y `/grill-with-docs` → *Specify & Clarify* en `spec-kitty`.
   - `/to-spec` y `/to-tickets` (*vertical tracer bullets*) → *Plan & Tasks*, módulos profundos en *brownfield*.
3. **[Clase 3: Ejecución Paralela en Worktrees, TDD y Bucles de Verificación](clases/clase-3/README.md)**
   - Carriles de `spec-kitty` (*Planned → Doing → For Review*) y aislamiento con `git worktrees`.
   - *Verification-Driven Development*, `/tdd` (*red-green-refactor*) y `/diagnosing-bugs`.
   - Subagentes, `/handoff` entre sesiones y cuándo usar o evitar bucles autónomos (*AFK Ralph*).
4. **[Clase 4: Code Review en Dos Ejes, Seguridad, CI/CD y Mejora Continua](clases/clase-4/README.md)**
   - Auditoría en *For Review*: `/code-review` en dos ejes (**Estándares** vs. **Spec**) y formato `/pr` (*one-way vs. two-way doors*).
   - Seguridad en flujos agénticos: reglas en sistema/hooks, secretos, *prompt injection* y OWASP.
   - `/improve-codebase-architecture`, `/retro` / `spec-kitty retrospect` y métricas reales de calidad.

## Estructura del repositorio

- `clases/` — Guías de estudio y laboratorios paso a paso por clase.
- `ejercicios/mindsoft-taskboard/` — Proyecto base para las prácticas de las 4 clases.
- `templates/` — Plantillas reutilizables (`AGENTS.md`, `GLOSSARY.md`, skills y *checklists*).
- `presentations/` — Presentaciones interactivas construidas con `impress.js`.
- `recursos/fuentes-y-notebooklm.md` — Fuentes curadas para profundizar y consultar en NotebookLM.
