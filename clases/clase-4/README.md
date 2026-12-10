# Clase 4: Code Review en Dos Ejes, Seguridad, CI/CD y Mejora Continua

- **Duración:** 90 min (40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Auditar código en `for_review` usando **`/code-review` en dos ejes independientes** (**Standards** [`CODING_STANDARDS.md` + 12 code smells] vs. **Spec**) y redactar PRs en 3 partes (`/pr`: *Summary visual*, *Evidence*, *Merge Danger: Two-Way vs. One-Way Door + Blast Radius*).
2. Distinguir reglas en prosa vs. **controles deterministas** (hooks de bloqueo como `git-guardrails`, sandboxing sin credenciales de producción, defensas contra *indirect prompt injection* y riesgos OWASP).
3. Sostener la salud del repositorio con **`/improve-codebase-architecture`**, **`/retro`** (auditoría de 7 categorías) / `spec-kitty retrospect` y métricas reales de retrabajo.

## Práctica (40 min): Auditoría `for_review` en Dos Ejes
1. Revisa los cambios de los *worktrees* de la Clase 3 (o una rama de PR con defectos sembrados).
2. Ejecuta una revisión separada en dos pasadas (usando `templates/skills/code-review-2axis/SKILL.md` y `templates/checklists/for-review-checklist.md`):
   - **Eje A — Spec Compliance:** ¿cumple cada criterio de aceptación de `spec.md`?, ¿quedaron casos borde sin cubrir?, ¿hay tests tautológicos o aserciones relajadas?
   - **Eje B — Standards & Deep Modules:** ¿hay lógica duplicada o *Feature Envy*?, ¿se respetó `AGENTS.md` y `GLOSSARY.md`?, ¿hay fallos de seguridad o validación?
3. Redacta la descripción final del PR en 3 bloques (resumen visual, evidencia antes/después, clasificación *Two-Way* vs. *One-Way Door* y *Blast Radius*).
4. Cierra con una mini retrospectiva (`/retro`): identifica 1 mejora determinista (test/hook/CI) y 1 mejora de contexto (`AGENTS.md` / `Charter`).
