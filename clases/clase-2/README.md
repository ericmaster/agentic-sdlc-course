# Clase 2: Especificación, Alineación (Grilling) y Descomposición en Tasks

- **Duración:** 90 min (40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Distinguir los **3 niveles de madurez SDD** (*Spec-First*, *Spec-Anchored*, *Spec-As-Source* según Birgitta Böckeler), evitar sus anti-patrones (*Waterfall*, *Instruction Bloat*, *Spec Drift*) y cerrar el **Testing Gap (Bug0)** convirtiendo *Given/When/Then* en pruebas ejecutables.
2. Identificar los **4 modos de fallo** en *agentic coding* según Matt Pocock y aplicar **`/grill-me` / `/grill-with-docs` → `/to-spec`** (frontera de decisión, `GLOSSARY.md` y 3 compuertas de ADR) junto con las fases **Specify y Clarify** de `spec-kitty`.
3. Descomponer especificaciones en **Work Packages** (*vertical tracer bullets*, nunca capas horizontales) con aristas `Blocked by`, aplicando **enrutamiento por presupuesto de contexto**, **deltas *brownfield*** (OpenSpec) y **módulos profundos** (*Ousterhout*: *locality*, *leverage*, *seam*).

## Práctica (40 min): Del Requerimiento Vago al Plan y Tasks Atómicos
Trabaja dentro de tu lab aislado **`~/mindsoft-taskboard-lab`** (creado en Clase 1 con `./scripts/bootstrap-lab.sh`).

Requerimiento inicial (intencionalmente ambiguo):
> *"Queremos soportar límites WIP (Work-In-Progress) por carril en mindsoft-taskboard para que no se acumulen tareas en revisión."*

1. **Sesión de Grilling (sin código):** usa tu `.agents/skills/grill-me-sdd/SKILL.md` o `/grill-with-docs` (`mattpocock/skills`). No aceptes código todavía: responde sus preguntas hasta cerrar todas las ramas de decisión (¿qué carriles?, ¿qué código de error?, ¿límite inferior al actual?, ¿comportamiento al reabrir?) y verifica si alguna decisión pasa las **3 compuertas ADR**. **No ejecutes `/clear` antes de pasar a spec.**
2. **Especificación y Plan:** redacta `specs/001-wip-limits/spec.md` (o comprime la sesión con `/to-spec`), definiendo invariantes numéricas explícitas, contrato exacto de funciones/errores (`WIP_LIMIT_EXCEEDED`, `WIP_LIMIT_BELOW_CURRENT`, `INVALID_WIP_LIMIT`), un plan técnico breve (< 100 líneas) y criterios de aceptación verificables con `node --test` (cerrando el *testing gap*).
3. **Slicing en Work Packages:** divide en 2 rebanadas verticales independientes dentro de `specs/001-wip-limits/tasks/` (`WP01.md`: guarda WIP en `moveLane` y `reopenWorkPackage` + tests; `WP02.md`: métricas de ocupación por carril + tests, `Blocked by: WP01`), aplicando la prueba de fuego: *"¿Qué puedo demostrar en vivo al terminar este WP?"*.
