# Clase 4: Code Review en Dos Ejes, Seguridad, CI/CD y Mejora Continua

- **Duración:** 90 min (45 min teoría · 30 min práctica · 15–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Auditar código en el carril *For Review* usando **`/code-review` en dos ejes independientes** (**Estándares/Arquitectura** vs. **Adherencia a la Spec**) y redactar PRs claros (`one-way vs. two-way doors` y *blast radius*).
2. Distinguir reglas que van en texto (`AGENTS.md`) vs. controles deterministas en sistema/CI/hooks (secretos, permisos, prevención de *prompt injection* y OWASP).
3. Sostener la salud del repositorio con **`/improve-codebase-architecture`**, **`/retro` / `spec-kitty retrospect`** y métricas reales de retrabajo.

## Práctica (30 min): Auditoría For Review en Dos Ejes
1. Revisa los cambios de los *worktrees* de la Clase 3 (o una rama de PR con defectos sembrados).
2. Ejecuta una revisión separada en dos pasadas (usando `templates/skills/code-review-2axis/SKILL.md` y `templates/checklists/for-review-checklist.md`):
   - **Eje A — Spec Compliance:** ¿cumple cada criterio de aceptación de `spec.md`?, ¿quedaron casos borde sin cubrir?, ¿se relajaron assertions?
   - **Eje B — Standards & Deep Modules:** ¿hay lógica duplicada?, ¿se rompió la interfaz limpia del módulo?, ¿hay riesgos de seguridad o validación faltante?
3. Redacta la descripción final del PR indicando si el cambio es **one-way door** o **two-way door**, el *blast radius* y la evidencia de pruebas ejecutadas.
4. Cierra con una mini retrospectiva (`/retro`): identifica 1 mejora concreta para `AGENTS.md`, `Constitution` o las pruebas automáticas del repo.
