# Plantilla de Evaluación — Experimento A/B y Conteo de Defectos por Capa

## 1. Experimento A/B: Con Skill vs. Sin Skill (entre Clases 3 y 4)
Ejecuta **la misma tarea pequeña** desde el **mismo commit base** (idealmente más de una vez) aislando una sola variable.

| Corrida | Commit base | Skill usada (y SHA) | Tiempo (min) | Tokens aprox. | Correcciones humanas | Defectos detectados | Notas |
|---|---|---|---|---|---|---|---|
| A1 (Control) | | Ninguna | | | | | |
| B1 (Con skill) | | `tdd @ <sha>` | | | | | |

## 2. Conteo de defectos por capa (Laboratorio 4 — `review/seeded-defects`)

| Capa | ¿Qué verificó? | Defectos detectados | ¿Ejecutado o leído? |
|---|---|---|---|
| **1. Validez (`npm run gate`)** | Sintaxis, `.skip/.only`, secretos | | `[EJECUTADO]` |
| **2. Corrección (Tests)** | Criterios *Given/When/Then* | | `[EJECUTADO]` |
| **3. Fuerza de tests (Mutation)** | Errores sembrados a mano | | `[EJECUTADO]` |
| **4. Calidad (Eje Spec)** | Adherencia a `spec.md` | | `[LEÍDO]` |
| **5. Calidad (Eje Standards/Seg.)** | Smells, validación, secretos | | `[LEÍDO]` |
