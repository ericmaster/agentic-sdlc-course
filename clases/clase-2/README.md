# Clase 2: Especificación, Alineación (Grilling) y Descomposición en Tasks

- **Duración:** 90 min (40 min teoría · 40 min práctica · 10–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Identificar los **4 modos de fallo** en *agentic coding* según Matt Pocock (desalineación, verbosidad, código sin feedback, *Ball of Mud*).
2. Combinar **`/grill-me` / `/grill-with-docs`** (árbol de decisiones y 3 compuertas de ADR) con las fases **Specify y Clarify** de `spec-kitty`.
3. Descomponer especificaciones en **Work Packages** (*vertical tracer bullets*, nunca capas horizontales) con aristas `Blocked by`, aplicando diseño de **módulos profundos** (*Ousterhout*: *locality*, *leverage*, *seam*).

## Práctica (40 min): Del Requerimiento Vago al Plan y Tasks Atómicos
Requerimiento inicial (intencionalmente ambiguo):
> *"Queremos soportar límites WIP (Work-In-Progress) por carril en mindsoft-taskboard para que no se acumulen tareas en revisión."*

1. **Sesión de Grilling:** usa `templates/skills/grill-me-sdd/SKILL.md` con tu agente. No aceptes código todavía: responde sus preguntas hasta cerrar todas las ramas de decisión (¿qué carriles?, ¿qué código de error?, ¿límite inferior al actual?, ¿comportamiento al reabrir?).
2. **Especificación y Plan:** redacta `kitty-specs/001-wip-limits/spec.md` y `plan.md` definiendo invariantes de negocio, contrato exacto de funciones/errores y criterios de aceptación verificables con `node --test`.
3. **Slicing en Work Packages:** divide en 2 rebanadas verticales independientes (`WP01`: guarda WIP en `moveLane` y `reopenWorkPackage`; `WP02`: métricas de ocupación por carril), declarando archivos tocados y dependencias.
