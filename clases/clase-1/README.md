# Clase 1: Del SDLC Tradicional al SDLC Agéntico, Context Engineering y Skills

- **Duración:** 90 min (35 min Diagnóstico + Teoría · 40 min Práctica · 15 min dudas y discusión)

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
   > **Nota metodológica (experimento justo):** esta práctica cambia 3 variables a la vez (`AGENTS.md`, `GLOSSARY.md` y skill). Para medir realmente qué aportó cada pieza en sus proyectos, aíslen una variable por corrida, repitan desde el mismo commit base y registren resultados en `recursos/evaluacion-experimento-ab.md`.
