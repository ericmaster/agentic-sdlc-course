# Mindsoft Taskboard (Laboratorio del Curso)

Pequeño servicio de dominio en Node.js (sin dependencias externas) para practicar las 4 clases sin fricción:

```bash
npm test
```

## Cómo se usa en cada clase
- **Clase 1:** Crear `AGENTS.md`, `GLOSSARY.md` y una primera skill en `.agents/skills/`.
- **Clase 2:** Hacer *grilling* y especificar el requerimiento de **límites WIP por carril** (`spec.md` + `plan.md` + `WP01`/`WP02`).
- **Clase 3:** Usar `git worktrees` en paralelo para (a) implementar validación WIP con TDD y (b) diagnosticar y corregir el bug latente en `reopenWorkPackage` (el contador de reaperturas / limpieza de revisión).
- **Clase 4:** Auditar los diffs con el checklist de 2 ejes (*Standards + Spec*) antes de hacer *merge*.
