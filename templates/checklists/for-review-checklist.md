# Checklist de Carril `For Review` (SDD + Agentic Coding)

Antes de aprobar o fusionar un Work Package generado con agentes:

## 1. Trazabilidad y Spec
- [ ] El PR referencia explícitamente el `WorkPackage` y su `spec.md`.
- [ ] Todos los criterios de aceptación tienen al menos una verificación automatizada asociada.
- [ ] No hay cambios fuera de alcance (*scope creep*) en archivos ajenos al paquete.

## 2. Verificación Real
- [ ] Se ejecutó la suite completa de tests después de la última edición (sin tests omitidos ni aserciones debilitadas).
- [ ] Tipos, linter y build pasan sin advertencias nuevas.

## 3. Diseño y Mantenibilidad
- [ ] Sin duplicación innecesaria de lógica.
- [ ] Interfaces limpias y nombres alineados con `GLOSSARY.md`.
- [ ] Sin comentarios superfluos que solo repiten lo obvio del código.

## 4. Seguridad y Riesgo
- [ ] Sin secretos, tokens o credenciales en el diff.
- [ ] Entradas externas validadas y errores manejados explícitamente.
- [ ] Clasificación explícita en el PR: **Two-way door** (reversible fácilmente) vs. **One-way door** (requiere cuidado especial: migraciones, contratos públicos, borrados).
