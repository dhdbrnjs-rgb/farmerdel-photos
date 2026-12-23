# -*- coding: utf-8 -*-
import os, sys
from PIL import Image
SRC = r"E:\0.답도(바탕화면)\0.상품이미지들"
OUT = r"C:\Users\admin\farmerdel-photos\img"
GROUPS = {"gyul": ["1. 귤"], "red": ["1. 레드향"], "halla": ["2. 한라봉"], "cheon": ["1. 천혜향"]}
LIMIT = 480
for key, folders in GROUPS.items():
    files = []
    for fo in folders:
        root = os.path.join(SRC, fo)
        for dirpath, _, names in os.walk(root):
            for n in sorted(names):
                if n.lower().endswith((".jpg", ".jpeg", ".png")):
                    files.append(os.path.join(dirpath, n))
    files = files[:LIMIT]
    d = os.path.join(OUT, key)
    os.makedirs(d, exist_ok=True)
    ok = 0
    for i, f in enumerate(files, 1):
        try:
            im = Image.open(f); im.thumbnail((1440, 1440)); im = im.convert("RGB")
            im.save(os.path.join(d, "%s_%03d.jpg" % (key, i)), "JPEG", quality=84, optimize=True)
            ok += 1
        except Exception:
            pass
    print("%-6s 원본 %4d장 → 저장 %4d장" % (key, len(files), ok))
