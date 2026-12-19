#!/usr/bin/env bash
# 按 shotlist 里的机位批量出参考板：cam_*.json -> shots/shot_<name>.png
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
SCULTA="${SCULTA_BIN:-sculta}"
mkdir -p shots
for cam in cam_*.json; do
  name="${cam#cam_}"; name="${name%.json}"
  "$SCULTA" render --scene --camera "$cam" --out "shots/shot_$name.png" set.sculta >/dev/null
  printf '  ✓ shots/shot_%s.png\n' "$name"
done
