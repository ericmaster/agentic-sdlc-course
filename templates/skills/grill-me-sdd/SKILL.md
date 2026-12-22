---
name: grill-me-sdd
description: Entrevista técnica estructurada antes de escribir una spec o plan en SDD. Úsala cuando el requerimiento aún tiene ambigüedades, casos borde o decisiones de arquitectura abiertas.
disable-model-invocation: true
---

# Grill Me (Adaptado a SDD)

No escribas código ni generes el plan todavía.

## Reglas de la entrevista
1. Lee primero los archivos relevantes del repositorio (`AGENTS.md`, `GLOSSARY.md`, código del módulo afectado) para no preguntar lo que ya está en el repo.
2. Identifica la frontera de decisión (*decision frontier*): preguntas abiertas cuyos prerrequisitos ya están resueltos (estados, invariantes, errores, límites, compatibilidad y criterios de aceptación).
3. Haz preguntas **en rondas cortas (3–5 preguntas por ronda)**, proponiendo una opción recomendada basada en el repo.
4. Repite hasta que todas las ramas críticas estén cerradas.
5. No hagas `/clear` antes de sintetizar las decisiones en `specs/<feature>/spec.md` (Invariantes, Contratos exactos, Criterios *Given/When/Then* mapeados a tests y *Out-of-Scope*).
