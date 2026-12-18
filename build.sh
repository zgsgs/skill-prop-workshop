#!/usr/bin/env bash
# 道具工坊批量出片：props/<类别>/<id>.sculta  ->  out/<id>/
# 用法：
#   ./build.sh              # 全量
#   ./build.sh pw-mec-gear  # 只跑某个 id（或 id 前缀/包含匹配）
#   SCULTA_BIN=/path/sculta ./build.sh
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="$ROOT/out"
SCULTA="${SCULTA_BIN:-sculta}"
FILTER="${1:-}"

command -v "$SCULTA" >/dev/null 2>&1 || { echo "✗ 找不到 sculta，先按 README 安装（官方二进制或 npx -y sculta-3d）"; exit 1; }

mkdir -p "$OUT"
NDJSON="$OUT/index.ndjson"
: > "$NDJSON"

count=0
fail=0

for f in "$ROOT"/props/*/*.sculta; do
  id="$(basename "$f" .sculta)"
  cat_name="$(basename "$(dirname "$f")")"

  if [ -n "$FILTER" ] && [[ "$id" != *"$FILTER"* ]]; then continue; fi

  dir="$OUT/$id"
  mkdir -p "$dir"

  # 每个资产必出：GLB（通用交换）+ 四人视图预览
  args=(eval --scene --critique --out "$dir/$id.glb" --render "$dir/$id-quad.png")

  # 按类别补导出矩阵
  case "$cat_name" in
    mechanical) args+=(--out "$dir/$id.step" --out "$dir/$id.stl" --draw "$dir/$id.svg" --profile mechanical) ;;
    vessel)     args+=(--out "$dir/$id.stl" --out "$dir/$id.3mf") ;;
    display)    args+=(--out "$dir/$id.step" --out "$dir/$id.3mf" --draw "$dir/$id.svg") ;;
    packaging)  args+=(--out "$dir/$id.3mf" --out "$dir/$id.stl" --profile print) ;;
    signage)    args+=(--out "$dir/$id.svg" --out "$dir/$id.step") ;;
    *)          args+=(--out "$dir/$id.stl") ;;
  esac

  if json="$("$SCULTA" "${args[@]}" --json "$f" 2>"$dir/_stderr.log")"; then
    printf '%s' "$json" | python3 "$ROOT/tools/record.py" "$id" "$cat_name" "$dir" >> "$NDJSON"
    printf '  ✓ %-24s %s\n' "$id" "$(printf '%s' "$json" | python3 -c 'import json,sys;d=json.load(sys.stdin);print("parts=%d  %.1fms"%(len(d["parts"]),d["elapsed_ms"]))')"
    rm -f "$dir/_stderr.log"
    count=$((count+1))
  else
    printf '  ✗ %-24s 见 out/%s/_stderr.log\n' "$id" "$id"
    fail=$((fail+1))
  fi
done

python3 "$ROOT/tools/index_md.py" "$NDJSON" "$OUT"
python3 "$ROOT/tools/contact_sheet.py" "$OUT"

echo "完成：$count 个资产，$fail 个失败。输出在 $OUT"
[ "$fail" -eq 0 ]
