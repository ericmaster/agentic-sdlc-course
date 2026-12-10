# Clase 1: Del SDLC Tradicional al SDLC Agéntico, Context Engineering y Skills

- **Duración:** 90 min (Diagnóstico inicial + 40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Identificar el punto de partida del equipo mediante un diagnóstico inicial rápido de uso de agentes y SDD.
2. Comprender el cambio estructural del **SDLC tradicional** (cuello de botella en escritura de código) al **SDLC agéntico** (cuello de botella en especificación, verificación y revisión de PRs grandes).
3. Ubicar **Spec-Driven Development (SDD)** y **`spec-kitty`** dentro de los 3 niveles de madurez (*Spec-first*, *Spec-anchored*, *Spec-as-source*) y entender el dilema *brownfield*.
4. Aplicar principios de **Matt Pocock (`mattpocock/skills`)**: mantener al agente en la *Smart Zone*, definir lenguaje ubicuo (`GLOSSARY.md`) y diseñar skills modulares (*user-invoked* vs. *model-invoked*).

## Práctica (40 min): Context Engineering y Primera Skill
Trabaja dentro de `ejercicios/mindsoft-taskboard/`:

1. **Inspecciona el proyecto:**
   ```bash
   cd ejercicios/mindsoft-taskboard
   npm test
   ```
2. **Crea `AGENTS.md` conciso (< 80 líneas)** usando `templates/AGENTS.md.template` como guía. Incluye comandos de verificación (`npm test`), convenciones de arquitectura y reglas no inferibles del código (sin inflar con prose innecesario).
3. **Crea `GLOSSARY.md`** con 5 términos canónicos (`WorkPackage`, `Lane`, `WipLimit`, `ReviewGate`, `ReopenReason`) para evitar verbosidad del agente.
4. **Crea o adapta una skill modular** en `.agents/skills/` (por ejemplo `grill-me-sdd/SKILL.md`) y compárala con el *Charter* de `spec-kitty` (`/spec-kitty.charter`).
5. **Prueba comparativa:** pídele al agente diseñar una extensión sin leer `AGENTS.md`/`GLOSSARY.md` vs. leyéndolos, y compara la precisión de nombres, rutas y comandos.
