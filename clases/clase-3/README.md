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
