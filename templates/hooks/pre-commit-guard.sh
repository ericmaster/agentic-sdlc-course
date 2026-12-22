#!/usr/bin/env bash
# Hook determinista de ejemplo para Clase 4 (pre-commit).
# Instalación en el lab:
#   mkdir -p .githooks && cp <ruta>/pre-commit-guard.sh .githooks/pre-commit
#   chmod +x .githooks/pre-commit && git config core.hooksPath .githooks
#
# IMPORTANTE — Qué NO detiene este hook:
# - `git commit --no-verify`
# - `git -c core.hooksPath=/dev/null commit`
# - Cambios hechos vía API/MCP o scripts que omitan el cliente git local
# Por eso la protección real requiere branch protection + CI gate + sandbox.

set -euo pipefail

STAGED_FILES="$(git diff --cached --name-only)"
if [[ -z "$STAGED_FILES" ]]; then
  exit 0
fi

# 1. Bloquear archivos .env o claves privadas
if echo "$STAGED_FILES" | grep -qE '(^|/)\.env($|\.)|\.(pem|key)$'; then
  echo "BLOCKED [pre-commit-guard]: no se permite commitear archivos de secretos (.env/.pem/.key)." >&2
  exit 1
fi

# 2. Bloquear .only / .skip en tests staged
if git diff --cached -U0 -- 'test/*' | grep -qE '^\+.*\btest\.(only|skip)\('; then
  echo "BLOCKED [pre-commit-guard]: se detectó test.only/test.skip en cambios staged." >&2
  exit 1
fi

# 3. Bloquear modificación accidental de gate.mjs sin etiqueta explícita
if echo "$STAGED_FILES" | grep -q '^scripts/gate\.mjs$' && [[ "${ALLOW_GATE_EDIT:-0}" != "1" ]]; then
  echo "BLOCKED [pre-commit-guard]: modificar scripts/gate.mjs requiere revisión humana (ALLOW_GATE_EDIT=1)." >&2
  exit 1
fi

exit 0
