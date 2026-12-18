#!/usr/bin/env python3
"""把 out/*/ 的 ISO 象限拼成一张总览图 out/CONTACT-SHEET.png（需要 Pillow）。"""
import json
import os
import sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("跳过总览图：未安装 Pillow（pip install pillow）")
    raise SystemExit(0)


def main() -> int:
    out_dir = sys.argv[1]
    idx = os.path.join(out_dir, "index.json")
    if not os.path.exists(idx):
        print("跳过总览图：缺少 index.json")
        return 0
    assets = [a["id"] for a in json.load(open(idx, encoding="utf-8"))["assets"]]
    cell, cols, pad = 340, 4, 26
    rows = (len(assets) + cols - 1) // cols
    sheet = Image.new("RGB", (cell * cols, (cell + pad) * rows), "white")
    draw = ImageDraw.Draw(sheet)
    for i, aid in enumerate(assets):
        png = os.path.join(out_dir, aid, f"{aid}-quad.png")
        if not os.path.exists(png):
            continue
        im = Image.open(png).convert("RGB")
        w, h = im.size
        iso = im.crop((w // 2, h // 2, w, h)).resize((cell, cell))  # 右下 ISO 象限
        x, y = (i % cols) * cell, (i // cols) * (cell + pad)
        sheet.paste(iso, (x, y))
        draw.text((x + 8, y + cell + 6), aid, fill=(30, 30, 30))
    dst = os.path.join(out_dir, "CONTACT-SHEET.png")
    sheet.save(dst)
    print(f"总览图：{dst}（{sheet.width}x{sheet.height}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
