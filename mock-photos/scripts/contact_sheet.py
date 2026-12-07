#!/usr/bin/env python3
"""把 mock 照片拼成带标签的缩略图总览，用于逐张目检和分享。

每张总览 6 张图（3 列 2 行），图下标注 id 和预期标签。
输出到 mock-photos/contact_sheets/sheet_NN.jpg

用法: python3 -I scripts/contact_sheet.py
"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
IMAGES = ROOT / "images"
DEST = ROOT / "contact_sheets"

COLS, ROWS = 3, 2
THUMB_W, THUMB_H, GAP, CAPTION_H, PER_SHEET = 520, 693, 10, 36, 6


def entries():
    for line in (SCRIPTS / "prompts.jsonl").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        if "_style" not in obj:
            yield obj


def main():
    DEST.mkdir(exist_ok=True)
    font = ImageFont.load_default(size=24)
    pairs = [(e, f) for e in entries() for f in sorted(IMAGES.glob(f"{e['id']}_*.jpg"))]
    sheet_w = COLS * THUMB_W + (COLS + 1) * GAP
    sheet_h = ROWS * (THUMB_H + CAPTION_H) + (ROWS + 1) * GAP
    for index in range(0, len(pairs), PER_SHEET):
        sheet = Image.new("RGB", (sheet_w, sheet_h), "white")
        draw = ImageDraw.Draw(sheet)
        for slot, (entry, file) in enumerate(pairs[index:index + PER_SHEET]):
            col, row = slot % COLS, slot // COLS
            x = GAP + col * (THUMB_W + GAP)
            y = GAP + row * (THUMB_H + CAPTION_H + GAP)
            with Image.open(file) as img:
                thumb = img.convert("RGB")
                thumb.thumbnail((THUMB_W, THUMB_H))
                sheet.paste(thumb, (x + (THUMB_W - thumb.width) // 2, y))
            label = f"{entry['id']}  [{entry['intended_label']}]"
            draw.text((x + 4, y + THUMB_H + 4), label, fill="black", font=font)
        dest = DEST / f"sheet_{index // PER_SHEET + 1:02}.jpg"
        sheet.save(dest, quality=90)
        print(dest)


if __name__ == "__main__":
    main()
