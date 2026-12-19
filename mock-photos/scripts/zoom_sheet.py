#!/usr/bin/env python3
"""把指定 id 的照片放大拼图（每张 2 张图），用于看缩略图上看不清的细节。

用法: python3 -I scripts/zoom_sheet.py ID [ID ...]
输出: contact_sheets/zoom_NN.jpg
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
IMAGES = ROOT / "images"
DEST = ROOT / "contact_sheets"

THUMB_W, THUMB_H, GAP, CAPTION_H = 780, 1040, 10, 36


def main():
    ids = sys.argv[1:]
    if not ids:
        sys.exit("usage: zoom_sheet.py ID [ID ...]")
    font = ImageFont.load_default(size=26)
    files = [(i, sorted(IMAGES.glob(f"{i}_*.jpg"))[0]) for i in ids]
    for index in range(0, len(files), 2):
        sheet = Image.new("RGB", (2 * THUMB_W + 3 * GAP, THUMB_H + CAPTION_H + 2 * GAP), "white")
        draw = ImageDraw.Draw(sheet)
        for slot, (entry_id, file) in enumerate(files[index:index + 2]):
            x, y = GAP + slot * (THUMB_W + GAP), GAP
            with Image.open(file) as img:
                thumb = img.convert("RGB")
                thumb.thumbnail((THUMB_W, THUMB_H))
                sheet.paste(thumb, (x, y))
            draw.text((x + 4, y + THUMB_H + 4), entry_id, fill="black", font=font)
        dest = DEST / f"zoom_{index // 2 + 1:02}.jpg"
        sheet.save(dest, quality=92)
        print(dest)


if __name__ == "__main__":
    main()
