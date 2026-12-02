# Clase 2: Especificación, Alineación (Grilling) y Descomposición en Tasks

- **Duración:** 90 min (45 min teoría · 30 min práctica · 15–30 min dudas y preguntas)

## Objetivos de aprendizaje
1. Identificar los **4 modos de fallo** en *agentic coding* según Matt Pocock (desalineación, verbosidad, código sin feedback, *Ball of Mud*).
2. Combinar **`/grill-me` / `/grill-with-docs`** con las fases **Specify y Clarify** de `spec-kitty` para resolver ramas de diseño antes de generar código.
3. Descomponer especificaciones en **Work Packages** (*vertical tracer bullets*) atómicos con contratos y criterios de aceptación automatizables, aplicando diseño de **módulos profundos** (*Ousterhout*).

## Práctica (30 min): Del Requerimiento Vago al Plan y Tasks Atómicos
Requerimiento inicial (intencionalmente ambiguo):
> *"Queremos soportar límites WIP (Work-In-Progress) por carril en mindsoft-taskboard para que no se acumulen tareas en revisión."*

1. **Sesión de Grilling (10 min):** usa la skill `templates/skills/grill-me-sdd/SKILL.md` (o `/grill-me`) con tu agente. No aceptes código todavía: responde sus preguntas hasta cerrar todas las ramas de decisión (¿el límite aplica a todos los carriles?, ¿qué error retorna?, ¿es configurable por tablero?, ¿qué pasa al reabrir una tarea?).
2. **Especificación y Plan (10 min):** redacta `kitty-specs/001-wip-limits/spec.md` y `plan.md` definiendo:
   - Invariantes de negocio.
   - Contrato exacto de funciones/errores.
   - Criterios de aceptación verificables con `node --test`.
3. **Slicing en Work Packages (10 min):** divide en 2 paquetes independientes (`WP01`: configuración/validación de límites en el dominio; `WP02`: métricas de ocupación por carril y alertas), declarando archivos tocados y dependencias para evitar conflictos.
