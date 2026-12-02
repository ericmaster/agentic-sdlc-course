# Clase 3: Ejecución Paralela en Worktrees, TDD y Bucles de Verificación

- **Duración:** 90 min (45 min teoría · 30 min práctica · 15–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Ejecutar trabajo en paralelo de forma segura usando **git worktrees** y los carriles de `spec-kitty` (*Planned → Doing → For Review → Done*).
2. Aplicar **Verification-Driven Agentic Coding** y **`/tdd`** (*red-green-refactor*) junto con **`/diagnosing-bugs`** para corregir fallos con pruebas deterministas.
3. Gestionar contexto con **`/handoff`**, subagentes especializados y entender los límites de bucles autónomos (*AFK Ralph*).

## Práctica (30 min): Worktrees Paralelos + TDD + Diagnóstico
Dentro de `ejercicios/mindsoft-taskboard/`:

1. **Crea dos worktrees paralelos** desde la rama principal:
   ```bash
   git worktree add .worktrees/wp01-wip-guard -b feat/wp01-wip-guard
   git worktree add .worktrees/wp02-fix-reopen-bug -b fix/wp02-reopen-bug
   ```
2. **En `.worktrees/wp02-fix-reopen-bug` (Bug Hunt + TDD):**
   - `src/task-service.mjs` tiene un bug intencional cuando un paquete regresa de `for_review` a `in_progress` (o en el conteo de historial/asignación).
   - Pide al agente seguir el ciclo `/diagnosing-bugs`: **reproducir con un test que falle (rojo) → aislar → corregir → verificar todo en verde** sin relajar aserciones existentes.
3. **En `.worktrees/wp01-wip-guard` (Feature con TDD):**
   - Implementa la validación de límite WIP definida en la Clase 2 escribiendo primero las pruebas unitarias (`red → green → refactor`).
4. **Handoff y limpieza:** genera un `HANDOFF.md` corto simulando cambio de sesión y revisa `git diff` en ambos worktrees antes de pasar a *For Review*.
