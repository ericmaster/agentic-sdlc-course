#!/usr/bin/env bash
set -euo pipefail

FORCE=0
TARGET_ARG=""

for arg in "$@"; do
  case "$arg" in
    --force|-f)
      FORCE=1
      ;;
    -h|--help)
      cat <<'EOF'
Uso: ./scripts/bootstrap-lab.sh [TARGET_DIR] [--force|-f]

Inicializa mindsoft-taskboard en una carpeta aislada fuera de agentic-sdlc-course
(por defecto: $HOME/mindsoft-taskboard-lab) con su propio repositorio Git y sin
spoilers ni archivos del repo del curso, evitando que el agente cargue contexto extra.
EOF
      exit 0
      ;;
    -*)
      echo "Error: opción desconocida: $arg" >&2
      exit 1
      ;;
    *)
      if [[ -n "$TARGET_ARG" ]]; then
        echo "Error: solo se acepta un TARGET_DIR (recibido '$TARGET_ARG' y '$arg')." >&2
        exit 1
      fi
      TARGET_ARG="$arg"
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd -P)"
SRC_LAB="$REPO_ROOT/ejercicios/mindsoft-taskboard"

if [[ ! -d "$SRC_LAB/src" || ! -d "$SRC_LAB/test" || ! -f "$SRC_LAB/package.json" ]]; then
  echo "Error: no se encontró el laboratorio fuente en $SRC_LAB" >&2
  exit 1
fi

RAW_TARGET="${TARGET_ARG:-$HOME/mindsoft-taskboard-lab}"
PARENT_RAW="$(dirname "$RAW_TARGET")"
BASE_NAME="$(basename "$RAW_TARGET")"
mkdir -p "$PARENT_RAW"
PARENT_ABS="$(cd "$PARENT_RAW" && pwd -P)"
TARGET_DIR="$PARENT_ABS/$BASE_NAME"

if [[ "$TARGET_DIR" == "$REPO_ROOT" || "$TARGET_DIR" == "$REPO_ROOT/"* ]]; then
  echo "Error: '$TARGET_DIR' está dentro de $REPO_ROOT." >&2
  echo "Debes elegir una carpeta FUERA de agentic-sdlc-course para que el agente no escale al repo padre ni lea templates/spoilers." >&2
  exit 1
fi

if [[ -e "$TARGET_DIR" ]]; then
  if [[ "$FORCE" -eq 1 ]]; then
    rm -rf "$TARGET_DIR"
  else
    echo "Error: '$TARGET_DIR' ya existe. Usa --force (-f) para recrearlo limpio." >&2
    exit 1
  fi
fi

mkdir -p "$TARGET_DIR"
cp "$SRC_LAB/package.json" "$TARGET_DIR/package.json"
cp -R "$SRC_LAB/src" "$TARGET_DIR/src"
cp -R "$SRC_LAB/test" "$TARGET_DIR/test"
if [[ -d "$SRC_LAB/scripts" ]]; then cp -R "$SRC_LAB/scripts" "$TARGET_DIR/scripts"; fi
if [[ -d "$SRC_LAB/public" ]]; then cp -R "$SRC_LAB/public" "$TARGET_DIR/public"; fi

cat > "$TARGET_DIR/README.md" <<'EOF'
# Mindsoft Taskboard

Servicio de dominio en Node.js sin dependencias externas.

## Pruebas

```bash
npm test
```
EOF

cat > "$TARGET_DIR/.gitignore" <<'EOF'
node_modules/
.worktrees/
EOF

git -C "$TARGET_DIR" init -b main >/dev/null
if [[ -z "$(git -C "$TARGET_DIR" config user.name || true)" ]]; then
  git -C "$TARGET_DIR" config user.name "Mindsoft Student"
fi
if [[ -z "$(git -C "$TARGET_DIR" config user.email || true)" ]]; then
  git -C "$TARGET_DIR" config user.email "student@mindsoft.local"
fi

git -C "$TARGET_DIR" add -A
git -C "$TARGET_DIR" commit -m "chore: initial mindsoft-taskboard lab baseline" >/dev/null

echo "✅ Laboratorio aislado creado en: $TARGET_DIR"
(cd "$TARGET_DIR" && npm test)
echo ""
echo "Siguiente paso:"
echo "  cd \"$TARGET_DIR\""
