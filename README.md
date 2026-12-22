# Mejores Prácticas de Agentic Coding para el SDLC

Material oficial para estudiantes del mini curso práctico de **4 clases (90 minutos cada una)** orientado a equipos que trabajan con **Spec-Driven Development (SDD)**, **`spec-kitty`** y flujos con **skills modulares (estilo Matt Pocock)**.

## Estructura de las clases (90 minutos exactos)

| Bloque | Clases 1–2 | Clases 3–4 *(Lab intensivo)* | Enfoque |
|---|---:|---:|---|
| **Teoría y explicación** | 35 min | 20 min | Marcos conceptuales y decisiones de arquitectura *(detalle extra en lectura previa)* |
| **Práctica (*Hands-on*)** | 40 min | 55 min | Ejercicios en el laboratorio aislado (`~/mindsoft-taskboard-lab`) |
| **Dudas y discusión** | 15 min | 15 min | Discusión aplicada a los repositorios reales de Mindsoft |

## Principios transversales del curso
1. **Rigor proporcional al riesgo:** no todo cambio necesita spec, tickets y worktrees; también importa saber cuándo no usar un agente.
2. **Evidencia antes que autoridad:** lo que afirma un agente —o un experto— se comprueba ejecutando.
3. **Si una máquina puede verificarlo, debe ser un check.**
4. **Principios antes que herramientas:** los comandos cambian rápido; el contexto, la verificación y el aislamiento perduran.
5. **Responsabilidad humana:** quien integra el código responde por él, aunque lo haya escrito un agente.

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
3. **[Clase 3: Delegar, Verificar e Integrar](clases/clase-3/README.md)**
   - Roles de delegación, selección de modelo por fase, límite de rondas y cuándo no usar worktrees/subagentes.
   - Evaluación por capas (`validez → corrección → fuerza de tests → calidad → riesgo → evidencia`) y ciclo de vida de una skill (`VENDORED.md`, versión fija, licencia, evaluación A/B).
   - Práctica en `~/mindsoft-taskboard-lab`: `WP03` (bug sembrado) + `WP04` (`ReopenReason`), mutation testing manual, integración y resolución de conflictos.
4. **[Clase 4: Revisar, Proteger y Mejorar](clases/clase-4/README.md)**
   - Dónde va cada regla (gate, rol, `CODING_STANDARDS.md`, `AGENTS.md`), severidad y revisión en 2 ejes con contexto fresco.
   - Hooks deterministas y **sus límites reales** (qué NO detienen), *prompt injection* controlada, UI repetible con `e2e` (pre-1.0, versión fija) y retrospectivas basadas en datos.
   - Práctica en `~/mindsoft-taskboard-lab`: gate + review sobre rama con defectos sembrados (`review/seeded-defects`), prueba UI, hook + bypass test, y 1 regla convertida en check.

## Lectura previa y evaluación
- **[Lectura previa — Clases 3 y 4](recursos/lectura-previa-clases-3-4.md):** Ralph Loop, OWASP LLM Top 10 (2025), 7 categorías de `/retro`, 6 fases de `/diagnosing-bugs`, setup de `e2e` y retos avanzados.
- **[Plantilla de experimento A/B y conteo de defectos](recursos/evaluacion-experimento-ab.md):** para comparar *con vs. sin skill* y medir qué capa atrapa cada defecto.
