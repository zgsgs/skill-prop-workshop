#!/usr/bin/env python3
"""把 sculta eval --json 的结果规整成一条资产记录（NDJSON 一行）。"""
import json
import os
import sys


def main() -> int:
    d = json.load(sys.stdin)
    asset_id, category, dirpath = sys.argv[1:4]
    parts = d.get("parts", {})
    rec = {
        "id": asset_id,
        "category": category,
        "ok": d.get("ok", False),
        "elapsed_ms": round(d.get("elapsed_ms", 0.0), 2),
        "boolean_approximate": d.get("boolean_approximate", False),
        "warnings": d.get("warnings", []),
        "part_count": len(parts),
        "watertight": all(p.get("watertight") for p in parts.values()) if parts else False,
        "volume_mm3": round(sum(p.get("volume", 0.0) for p in parts.values()), 1),
        "bbox": _bbox(parts),
        "parts": {
            k: {
                "verts": v.get("verts"),
                "faces": v.get("faces"),
                "components": v.get("components"),
                "genus": v.get("genus"),
                "watertight": v.get("watertight"),
                "volume_mm3": round(v.get("volume", 0.0), 1),
                "size_mm": [round(x, 2) for x in v.get("size", [])],
            }
            for k, v in parts.items()
        },
        "files": sorted(f for f in os.listdir(dirpath) if not f.startswith("_")),
    }
    print(json.dumps(rec, ensure_ascii=False))
    return 0


def _bbox(parts):
    if not parts:
        return None
    lo = [min(p["bbox_min"][i] for p in parts.values()) for i in range(3)]
    hi = [max(p["bbox_max"][i] for p in parts.values()) for i in range(3)]
    return {"min": [round(x, 2) for x in lo], "max": [round(x, 2) for x in hi],
            "size": [round(hi[i] - lo[i], 2) for i in range(3)]}


if __name__ == "__main__":
    raise SystemExit(main())
