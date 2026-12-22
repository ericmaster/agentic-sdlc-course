# Checklist de Carril `For Review` (SDD + Agentic Coding)

Antes de aprobar o fusionar un `WorkPackage`:

## 1. Validez y Evidencia (Mismo Commit)
- [ ] `npm run gate` terminó en `PASS` sobre el **mismo commit SHA** del PR.
- [ ] Cada hallazgo o verificación distingue si se **ejecutó** algo o solo se **leyó** el código.

## 2. Trazabilidad y Spec
- [ ] El PR referencia explícitamente el `WorkPackage` (`WP01..WP0N`) y `specs/<feature>/spec.md`.
- [ ] Todos los criterios *Given/When/Then* tienen verificación automatizada asociada (sin `.skip`, `.only` ni aserciones relajadas).
- [ ] Sin cambios fuera de alcance (*scope creep*).

## 3. Diseño y Estándares
- [ ] Sin duplicación innecesaria; lógica encapsulada en módulos profundos.
- [ ] Nombres y códigos de error alineados con `GLOSSARY.md`.

## 4. Seguridad y Riesgo
- [ ] Sin secretos, tokens ni credenciales en el diff.
- [ ] Entradas externas validadas y errores manejados explícitamente.
- [ ] Clasificación explícita en el PR: **Two-way door** vs. **One-way door** + *Blast Radius* + umbral de severidad (`P0` bloquea merge).
