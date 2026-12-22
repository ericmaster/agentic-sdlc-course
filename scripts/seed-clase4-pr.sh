#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${1:-$HOME/mindsoft-taskboard-lab}"
if [[ ! -d "$TARGET_DIR/.git" ]]; then
  echo "Error: '$TARGET_DIR' no es un laboratorio git válido." >&2
  exit 1
fi

cd "$TARGET_DIR"
ORIG_BRANCH="$(git branch --show-current)"
if git show-ref --verify --quiet refs/heads/review/seeded-defects; then
  git branch -D review/seeded-defects >/dev/null
fi

git checkout -q -b review/seeded-defects

# Defecto 1 (Seguridad / Validez — atrapado por gate.mjs) + Defecto 2 (Spec — código de error incorrecto)
cat >> src/task-service.mjs <<'EOF'

export function exportAuditConfig() {
  const apiKey = 'sk-demo-1234567890abcdef';
  return { apiKey, mode: 'audit' };
}
EOF

# Defecto 3 (Test omitido / débil — atrapado por gate.mjs y Eje Spec)
cat >> test/task-service.test.mjs <<'EOF'

test.skip('valida limite WIP al reabrir', () => {
  const board = new TaskBoard();
  assert.ok(board);
});
EOF

# Defecto 4 (Seguridad / Standards — HTML sin escapar en adaptador)
cat >> src/server.mjs <<'EOF'

export function renderDebugBanner(input) {
  return `<div class="banner">${input}</div>`;
}
EOF

git add src/task-service.mjs src/server.mjs test/task-service.test.mjs
git commit -q -m "feat: seeded PR with multi-layer defects for Clase 4 review"
git checkout -q "$ORIG_BRANCH"

echo "✅ Rama 'review/seeded-defects' creada en $TARGET_DIR (sigues en '$ORIG_BRANCH')."
echo "   Para auditarla en Clase 4:"
echo "     git checkout review/seeded-defects && npm run gate"
