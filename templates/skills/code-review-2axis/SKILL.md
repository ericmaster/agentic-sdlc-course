---
name: code-review-2axis
description: Revisión de diff/PR en dos ejes independientes (Estándares/Arquitectura vs. Adherencia a la Spec) para el carril For Review.
---

# Code Review en Dos Ejes (Standards + Spec)

Evalúa el cambio desde dos perspectivas separadas para evitar que los detalles de estilo oculten desviaciones de la especificación (o viceversa).

## Eje 1 — Adherencia a la Spec (`Spec Compliance`)
- Contrastar `git diff` contra `spec.md` y los criterios de aceptación del `WorkPackage`.
- Verificar casos borde, códigos de error esperados y ausencia de requisitos omitidos o inventados (*scope creep*).
- Confirmar que las pruebas realmente ejercitan el comportamiento especificado (sin *assertions* relajadas ni *mocks* que oculten el fallo).

## Eje 2 — Estándares, Diseño y Seguridad (`Standards & Architecture`)
- ¿Hay lógica duplicada que deba consolidarse?
- ¿Se respeta la profundidad de módulos y separación de capas definida en `AGENTS.md`?
- ¿Existen riesgos de seguridad (inyección, validación de entradas, exposición de secretos o permisos)?
- ¿Se respetó la terminología de `GLOSSARY.md`?

## Salida esperada
1. **Veredicto por eje:** `PASS` / `CHANGES_REQUESTED`.
2. **Hallazgos priorizados** (`P0` bloqueante, `P1` importante, `P2` mejora menor) con archivo y línea exacta.
3. **Evaluación de riesgo del PR:** *One-way door* vs. *Two-way door* y *blast radius*.
