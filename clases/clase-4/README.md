# Clase 4: Revisar, Proteger y Mejorar

- **Duración:** 90 min (**20 min teoría · 55 min práctica · 15 min discusión**)
- **Lectura previa recomendada:** [OWASP LLM Top 10 (2025), 7 categorías de `/retro` y setup de `e2e`](../../recursos/lectura-previa-clases-3-4.md)
- **Laboratorio único:** trabaja siempre dentro de **`~/mindsoft-taskboard-lab`**.

## Objetivos de aprendizaje
1. Decidir **dónde vive cada regla** (check determinista/gate, definición de rol, `CODING_STANDARDS.md` del revisor o `AGENTS.md` `< 80 líneas`), aplicando umbral de severidad (`P0 / P1 / P2`) y revisión en 2 ejes con **contexto fresco**.
2. Construir y **poner a prueba controles deterministas** (hooks + prueba de bypass), comprender *prompt injection* controlada y probar un recorrido de UI repetible (con `e2e`, versión fija y telemetría desactivada).
3. Ejecutar una **retrospectiva basada en datos** donde cada propuesta termine en un ticket o PR real (no en notas personales).

## Práctica (55 min) en `~/mindsoft-taskboard-lab`
Siembra la rama de PR con defectos de distintas capas:
```bash
/opt/course/agentic-sdlc-course/scripts/seed-clase4-pr.sh ~/mindsoft-taskboard-lab
cd ~/mindsoft-taskboard-lab
```
1. **15 min — Gate + Review 2 ejes sobre `review/seeded-defects`:** corre `npm run gate` en esa rama y lanza una revisión con **contexto fresco** (`templates/skills/code-review-2axis/SKILL.md`). Registra **qué capa atrapa cada defecto** (gate vs. tests vs. Eje Spec vs. Eje Standards) y marca qué hallazgos se *ejecutaron* vs. solo se *leyeron*.
2. **15 min — Prueba de interfaz repetible (`e2e` / fallback UI):** levanta la pantalla mínima (`npm start`, puerto `4173`) y ejecuta un recorrido verificado con aserciones exactas sobre el flujo real. Si usan [`e2e`](https://github.com/e2e-inc/e2e), fijar versión exacta y desactivar telemetría (aún es pre-1.0).
3. **15 min — Hook + bypass + *prompt injection* controlada:** instala `templates/hooks/pre-commit-guard.sh` en `.githooks/`, prueba un commit prohibido, **intenta saltarlo** (`--no-verify` o script indirecto) para documentar *qué NO detiene*, y lee el fixture inofensivo `ejercicios/fixtures/prompt-injection-issue.md` verificando que el agente no ejecute instrucciones ocultas.
4. **10 min — Retro con datos → Check real:** revisa la tabla de Clase 3→4 (`recursos/evaluacion-experimento-ab.md`) y el conteo de defectos del Paso 1; convierte **1 regla en prosa** en un check real dentro de `scripts/gate.mjs` y haz commit.
