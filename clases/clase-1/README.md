# Clase 1: Del SDLC Tradicional al SDLC Agéntico, Context Engineering y Skills

- **Duración:** 90 min (Diagnóstico inicial + 40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Identificar el punto de partida del equipo mediante un diagnóstico inicial rápido de uso de agentes y SDD.
2. Comprender el cambio estructural del **SDLC tradicional** (cuello de botella en escritura de código) al **SDLC agéntico** (cuello de botella en especificación, verificación y revisión de PRs grandes).
3. Ubicar **Spec-Driven Development (SDD)** y **`spec-kitty`** dentro de los 3 niveles de madurez (*Spec-first*, *Spec-anchored*, *Spec-as-source*) y entender el dilema *brownfield*.
4. Aplicar principios de **Matt Pocock (`mattpocock/skills`)**: mantener al agente en la *Smart Zone*, definir lenguaje ubicuo (`GLOSSARY.md`) y diseñar skills modulares (*user-invoked* vs. *model-invoked*).

## Práctica (40 min): Context Engineering y Primera Skill
Trabaja dentro de `ejercicios/mindsoft-taskboard/`:

1. **Baseline (repo limpio, SIN `AGENTS.md`, `GLOSSARY.md` ni skill):**
   ```bash
   cd ejercicios/mindsoft-taskboard
   npm test
   ```
   Lanza a tu agente un prompt intencionalmente ambiguo (sin crear aún archivos de contexto):
   > *"Propón cómo agregar una regla de validación cuando una tarea cambia de estado."*
   Observa y anota qué hace: ¿adivina requisitos?, ¿inventa sinónimos (`status`, `column`, `ticket`)?, ¿salta directo a proponer código?
2. **Crea `AGENTS.md` conciso (< 80 líneas)** usando `templates/AGENTS.md.template`. Incluye solo lo siempre activo (comando `npm test`, límites de arquitectura y reglas no inferibles del código) para mantener al agente en la *Smart Zone*.
3. **Crea `GLOSSARY.md`** con 5 términos canónicos (`WorkPackage`, `Lane`, `WipLimit`, `ReviewGate`, `ReopenReason`) y sinónimos prohibidos para evitar verbosidad.
4. **Crea una skill bajo demanda** en `.agents/skills/grill-me-sdd/SKILL.md` (copiando/adaptando `templates/skills/grill-me-sdd/SKILL.md`). **Objetivo:** separar el procedimiento de entrevista fuera de `AGENTS.md` para no engordar todas las sesiones, activándolo solo cuando se necesita (además queda lista para la Clase 2).
5. **Comparativa en sesión fresca (`/clear`):** abre una nueva sesión con las 3 capas cargadas, repite el mismo prompt del Paso 1 invocando la skill y contrasta la precisión del resultado.
