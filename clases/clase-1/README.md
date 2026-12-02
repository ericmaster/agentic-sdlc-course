# Clase 1: Del SDLC Tradicional al SDLC Agéntico, Context Engineering y Skills

- **Duración:** 90 min (45 min teoría · 30 min práctica · 15–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Comprender el cambio estructural del **SDLC tradicional** (cuello de botella en escritura de código) al **SDLC agéntico** (cuello de botella en especificación, verificación y revisión).
2. Ubicar **Spec-Driven Development (SDD)** y **`spec-kitty`** dentro de los 3 niveles de madurez (*Spec-first*, *Spec-anchored*, *Spec-as-source*).
3. Aplicar principios de **Matt Pocock (`mattpocock/skills`)**: mantener al agente en la *Smart Zone*, definir lenguaje ubicuo (`GLOSSARY.md`) y diseñar skills modulares (*user-invoked* vs. *model-invoked*).

## Práctica (30 min): Context Engineering y Primera Skill
Trabaja dentro de `ejercicios/mindsoft-taskboard/`:

1. **Inspecciona el proyecto:**
   ```bash
   cd ejercicios/mindsoft-taskboard
   npm test
   ```
2. **Crea `AGENTS.md` conciso (< 80 líneas)** usando `templates/AGENTS.md.template` como guía. Incluye:
   - Comandos exactos de prueba y verificación (`npm test`).
   - Convenciones de arquitectura (dónde vive la lógica de dominio vs. validaciones).
   - Reglas que el agente no puede inferir solo leyendo el código.
3. **Crea `GLOSSARY.md`** con 5 términos reales del dominio del proyecto (`WorkPackage`, `Lane`, `TransitionGuard`, `SpecAnchor`, `ReviewGate`) para evitar verbosidad del agente.
4. **Crea o adapta una skill modular** en `.agents/skills/` (por ejemplo `grill-me-sdd/SKILL.md` o `tdd-node/SKILL.md`) y compárala con la *Constitution* / *Charter* de `spec-kitty`.
5. **Prueba con tu agente:** pídele proponer un cambio sin `AGENTS.md`/`GLOSSARY.md` vs. leyéndolos, y compara la precisión de nombres y comandos.
