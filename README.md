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
