#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
把 src/*.html 裡的示意圖（.svg）自動換成同名的正式圖。
用法：圖片放進 site/assets/img/ 後，執行 python3 swap_images.py
      只會替換「真的存在」的檔案，找不到正式圖的就維持示意圖。
"""
import os, re, io, shutil, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC  = os.path.join(ROOT, "src")
IMG  = os.path.join(ROOT, "site", "assets", "img")
EXTS = [".jpg", ".jpeg", ".png", ".webp", ".avif"]
STAMP = datetime.date.today().strftime("%Y%m%d")

have = {}
for f in os.listdir(IMG):
    stem, ext = os.path.splitext(f)
    if ext.lower() in EXTS:
        have.setdefault(stem, f)

if not have:
    print("site/assets/img/ 裡還沒有 jpg/png/webp，沒有東西要換。")
    raise SystemExit

swapped, total = {}, 0
for page in sorted(f for f in os.listdir(SRC) if f.endswith(".html")):
    p = os.path.join(SRC, page)
    s = io.open(p, encoding="utf-8").read()
    orig = s
    def rep(m):
        global total
        stem = m.group(1)
        if stem in have:
            total += 1
            swapped[stem] = have[stem]
            return "assets/img/" + have[stem]
        return m.group(0)
    s = re.sub(r"assets/img/([A-Za-z0-9_-]+)\.svg", rep, s)
    if s != orig:
        shutil.copyfile(p, p + ".bak-" + STAMP)
        io.open(p, "w", encoding="utf-8").write(s)
        print("  更新 src/%s" % page)

if total:
    print("\n已替換 %d 處，共 %d 個檔名：" % (total, len(swapped)))
    for k in sorted(swapped):
        print("    %-16s -> %s" % (k + ".svg", swapped[k]))
    missing = sorted(set(re.findall(r"assets/img/([A-Za-z0-9_-]+)\.svg",
            "".join(io.open(os.path.join(SRC, f), encoding="utf-8").read()
                    for f in os.listdir(SRC) if f.endswith(".html")))))
    if missing:
        print("\n仍是示意圖（還沒放正式檔）：")
        print("    " + ", ".join(missing))
    print("\n接著跑：python3 build.py")
else:
    print("檔名都對不上，沒有替換。請確認檔名與示意圖同名（例如 hero.jpg 對 hero.svg）。")
