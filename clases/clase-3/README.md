# Clase 3: Delegar, Verificar e Integrar

- **Duración:** 90 min (**20 min teoría · 55 min práctica · 15 min discusión**)
- **Lectura previa recomendada:** [Ralph Loop, 6 fases de `/diagnosing-bugs` y retos avanzados](../../recursos/lectura-previa-clases-3-4.md)
- **Laboratorio único:** trabaja siempre dentro de **`~/mindsoft-taskboard-lab`** (no en `ejercicios/mindsoft-taskboard/`).

## Objetivos de aprendizaje
1. Redactar un **encargo de delegación** claro (rol, alcance, archivos disjuntos, modelo por fase y formato de reporte), fijar **límite de rondas de corrección** y decidir cuándo **no** usar *worktrees* ni subagentes.
2. Gestionar el **ciclo de vida de una skill** (`Incorporar con versión fija y licencia → Leer y adaptar → Evaluar con vs. sin skill → Actualizar vía PR → Mover a check o retirar`) y usar `disable-model-invocation: true`.
3. Aplicar **evaluación por capas** (`validez → corrección → fuerza de tests → calidad → riesgo → evidencia`) e integrar ramas paralelas resolviendo conflictos sobre el commit final.

## Práctica (55 min) en `~/mindsoft-taskboard-lab`
Primero siembra el estado limpio de la Clase 3 **sin borrar** tu trabajo de Clases 1–2 (`AGENTS.md`, `GLOSSARY.md`, `specs/`):
```bash
/opt/course/agentic-sdlc-course/scripts/seed-clase3.sh ~/mindsoft-taskboard-lab
cd ~/mindsoft-taskboard-lab
```
1. **10 min — Vendoring de skills:** incorpora `tdd` y `diagnosing-bugs` fijando **commit SHA exacto**, licencia MIT y registro en `VENDORED.md` (plantilla: `templates/VENDORED.md.template`), revisando qué hace cada archivo antes de usarlo.
2. **25 min — Delegar dos cambios en *worktrees* paralelos** (usando `WP03` y `WP04` — sin reusar `WP01/WP02` de Clase 2):
   ```bash
   git worktree add .worktrees/wp03-fix-reopen -b fix/wp03-reopen-bug
   git worktree add .worktrees/wp04-require-reason -b feat/wp04-require-reason
   ```
   - **`WP03` (`fix/wp03-reopen-bug`):** reproduce el bug sembrado en `reopenWorkPackage()` con tests en rojo antes de corregir (evitando tests tautológicos o sobre-mockeados).
   - **`WP04` (`feat/wp04-require-reason`):** rechaza una reapertura sin `ReopenReason` válido (`INVALID_REOPEN_REASON`) usando `/tdd`.
3. **10 min — Fuerza de los tests (mutation manual):** introduce 1–2 errores pequeños a propósito en `src/task-service.mjs`, corre `npm test` para comprobar que la suite **falla**, y revierte el cambio temporal.
4. **10 min — Integración y gate:** fusiona ambas ramas en `main`, resuelve cualquier conflicto (normalmente en `src/task-service.mjs` y `test/`), limpia los worktrees y ejecuta `npm run gate` sobre el commit integrado.

## Tarea entre clases (para la retro de Clase 4)
Ejecuta una misma tarea pequeña **con y sin una skill** desde el mismo commit base y registra `tokens`, `tiempo`, `correcciones` y `defectos` en `recursos/evaluacion-experimento-ab.md`.
