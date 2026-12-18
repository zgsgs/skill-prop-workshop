#!/usr/bin/env python3
"""把 out/index.ndjson 汇总成 out/index.json 和 out/INDEX.md（人读的资产台账）。"""
import json
import os
import sys

CAT_LABEL = {
    "mechanical": "机械件",
    "vessel": "器皿",
    "display": "展陈",
    "packaging": "包装",
    "signage": "标识",
}


def main() -> int:
    ndjson, out_dir = sys.argv[1], sys.argv[2]
    recs = []
    if os.path.exists(ndjson):
        for line in open(ndjson, encoding="utf-8"):
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    recs.sort(key=lambda r: (r["category"], r["id"]))

    with open(os.path.join(out_dir, "index.json"), "w", encoding="utf-8") as fh:
        json.dump(
            {"generator": "prop-workshop/build.sh", "asset_count": len(recs), "assets": recs},
            fh, ensure_ascii=False, indent=2,
        )

    lines = [
        "# 道具工坊 · 资产台账",
        "",
        f"共 {len(recs)} 个资产，全部由 `build.sh` 从 `props/**/*.sculta` 生成。",
        "",
        "| 资产 ID | 类别 | 件数 | 体积 (cm³) | 水密 | 包围盒 (mm) | 耗时 (ms) | 产物 |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in recs:
        bbox = r.get("bbox") or {}
        size = " × ".join(f"{v:g}" for v in bbox.get("size", [])) or "-"
        files = " ".join(os.path.splitext(f)[1].lstrip(".") for f in r["files"] if not f.endswith(".png"))
        lines.append(
            f"| `{r['id']}` | {CAT_LABEL.get(r['category'], r['category'])} | {r['part_count']} | "
            f"{r['volume_mm3'] / 1000:.1f} | {'✓' if r['watertight'] else '✗'} | {size} | "
            f"{r['elapsed_ms']:g} | {files} |"
        )

    bad = [r["id"] for r in recs if not r["watertight"] or not r["ok"]]
    lines += ["", "## 门禁", ""]
    lines.append("- 全部水密、无布尔近似：✅" if not bad else f"- ⚠️ 需复核：{', '.join(bad)}")
    warned = [(r["id"], w) for r in recs for w in r.get("warnings", [])]
    if warned:
        lines.append("- 警告：")
        for aid, w in warned:
            lines.append(f"  - `{aid}`: {w}")

    with open(os.path.join(out_dir, "INDEX.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"台账已生成：{len(recs)} 个资产 -> out/index.json, out/INDEX.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
