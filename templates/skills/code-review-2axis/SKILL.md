---
name: code-review-2axis
description: Revisión de diff/PR en dos ejes independientes (Spec Compliance vs. Standards & Security) con contexto fresco para el carril For Review.
disable-model-invocation: true
---

# Code Review en Dos Ejes (Contexto Fresco)

Evalúa el cambio sobre un **mismo commit SHA** desde dos perspectivas separadas (sin compartir contexto con el agente implementador).

## Eje 1 — Adherencia a la Spec (`Spec Compliance`)
- Contrastar `git diff` contra `specs/<feature>/spec.md` y los criterios de aceptación del `WorkPackage`.
- Verificar casos borde, códigos de error exactos y ausencia de requisitos omitidos o inventados (*scope creep*).
- Confirmar que las pruebas ejercitan el comportamiento real (sin tests tautológicos, `.skip`/`.only` ni *mocks* que oculten el fallo).

## Eje 2 — Estándares, Diseño y Seguridad (`Standards & Security`)
- ¿Se respeta `CODING_STANDARDS.md`, la profundidad de módulos y la separación de capas?
- ¿Hay lógica duplicada, *code smells* de Fowler o desviaciones de `GLOSSARY.md`?
- ¿Existen riesgos de seguridad (inyección, falta de validación de entrada, exposición de secretos, rutas peligrosas)?

## Salida obligatoria
1. **Commit evaluado:** `<git-sha>` y resultado de `npm run gate`.
2. **Veredicto por eje:** `PASS` / `CHANGES_REQUESTED`.
3. **Hallazgos priorizados** (`P0` bloqueante, `P1` importante, `P2` mejora opcional), indicando **archivo:línea** y si fue **`[EJECUTADO]`** o **`[LEÍDO]`**.
4. **Riesgo de merge:** *Two-way door* vs. *One-way door* + *Blast Radius*.
