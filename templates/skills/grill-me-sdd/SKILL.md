---
name: grill-me-sdd
description: Entrevista técnica estructurada antes de escribir una spec o plan en spec-kitty. Úsala cuando el requerimiento aún tiene ambigüedades, casos borde o decisiones de arquitectura abiertas.
---

# Grill Me (Adaptado a SDD / Spec-Kitty)

No escribas código ni generes el `plan.md` todavía.

## Reglas de la entrevista
1. Lee primero los archivos relevantes del repositorio (`AGENTS.md`, `GLOSSARY.md`, código existente del módulo afectado) para no preguntar lo que ya está en el repo.
2. Identifica el árbol de decisiones técnicas y de negocio abiertas (modelos de datos, estados, errores, límites, compatibilidad hacia atrás, permisos y criterios de aceptación).
3. Haz preguntas **en rondas cortas (3–5 preguntas por ronda)**, empezando por las decisiones de mayor impacto arquitectónico.
4. Para cada pregunta, sugiere una opción recomendada basada en las convenciones del repo.
5. Repite hasta que todas las ramas críticas estén resueltas.
6. Solo al final, sintetiza las decisiones acordadas en formato listo para `kitty-specs/<feature>/spec.md` (Invariantes, Contratos y Criterios de Aceptación verificables).
