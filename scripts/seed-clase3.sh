#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${1:-$HOME/mindsoft-taskboard-lab}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd -P)"
SRC_LAB="$REPO_ROOT/ejercicios/mindsoft-taskboard"

if [[ ! -d "$TARGET_DIR/.git" ]]; then
  echo "Error: '$TARGET_DIR' no es un laboratorio git válido. Ejecuta primero ./scripts/bootstrap-lab.sh." >&2
  exit 1
fi

# Copiar gate.mjs, UI mínima y scripts sin borrar AGENTS.md, GLOSSARY.md ni specs/ de Clases 1-2
mkdir -p "$TARGET_DIR/scripts" "$TARGET_DIR/public" "$TARGET_DIR/specs/002-reopen-fixes/tasks"
cp "$SRC_LAB/scripts/gate.mjs" "$TARGET_DIR/scripts/gate.mjs"
cp "$SRC_LAB/src/server.mjs" "$TARGET_DIR/src/server.mjs"
cp "$SRC_LAB/public/index.html" "$TARGET_DIR/public/index.html"

# Actualizar package.json para asegurar npm run gate y npm start
cp "$SRC_LAB/package.json" "$TARGET_DIR/package.json"

# Reemplazar task-service.mjs solo si aún contiene el comentario spoiler de Clase 1
if grep -q "Bug intencional para el laboratorio de Clase 3" "$TARGET_DIR/src/task-service.mjs"; then
  cp "$SRC_LAB/src/task-service.mjs" "$TARGET_DIR/src/task-service.mjs"
fi

cat > "$TARGET_DIR/specs/002-reopen-fixes/tasks/WP03.md" <<'EOF'
# WP03 — Corregir comportamiento de reapertura de WorkPackage

- **Blocked by:** ninguno
- **Rama sugerida:** `fix/wp03-reopen-bug`

## Síntoma reportado
Al reabrir un `WorkPackage` desde distintos estados y varias veces consecutivas, el estado y el historial de `reviewNotes` / `reopenCount` no cumplen las reglas esperadas del tablero.

## Criterios de aceptación
- Solo se permite reabrir un `WorkPackage` que esté en `for_review` (desde `planned` o `done` debe lanzar `TaskBoardError('INVALID_TRANSITION', ...)` o `'ALREADY_DONE'`).
- `reopenCount` se incrementa en `1` en cada reapertura exitosa.
- `reviewNotes` conserva las notas anteriores en orden cronológico.
- Todos los tests se escriben primero en rojo y pasan sin relajar aserciones.
EOF

cat > "$TARGET_DIR/specs/002-reopen-fixes/tasks/WP04.md" <<'EOF'
# WP04 — Exigir ReopenReason no vacío al reabrir

- **Blocked by:** ninguno (archivos compartidos → revisar conflictos al integrar)
- **Rama sugerida:** `feat/wp04-require-reason`

## Requerimiento
Rechazar cualquier llamada a `reopenWorkPackage(id, reason)` cuando `reason` falte, no sea string o esté vacío tras `.trim()`.

## Criterios de aceptación
- Lanza `TaskBoardError('INVALID_REOPEN_REASON', ...)`.
- No muta `lane`, `reopenCount` ni `reviewNotes` si la validación falla.
- Implementado con ciclo `/tdd` (`red → green → refactor`).
EOF

echo "✅ Laboratorio Clase 3 preparado en: $TARGET_DIR"
echo "   - Archivos nuevos: scripts/gate.mjs, src/server.mjs, public/index.html"
echo "   - Tareas: specs/002-reopen-fixes/tasks/WP03.md y WP04.md"
echo "   - Tus archivos AGENTS.md, GLOSSARY.md, skills y specs/001-* fueron preservados."
