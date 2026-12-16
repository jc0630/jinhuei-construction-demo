#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
產生灰階「建築示意圖」SVG 佔位圖。
正式圖到位後，直接把 site/assets/img/ 下的同名檔換成 .jpg 並修改 HTML 的 src 即可。
"""
import os, random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "assets", "img")
os.makedirs(OUT, exist_ok=True)

def facade(name, w, h, seed, dark=False, label=""):
    r = random.Random(seed)
    if dark:
        sky1, sky2 = "#333331", "#121212"
        mass   = ["#232323", "#333332", "#1b1b1b", "#3d3c3a"]
        line   = "#5a5955"; win = "#6b6a66"; grd = "#0d0d0d"
    else:
        sky1, sky2 = "#f1efec", "#d6d2cc"
        mass   = ["#b6b2aa", "#cbc7bf", "#9f9b93", "#c2bdb4"]
        line   = "#8d8981"; win = "#86827a"; grd = "#a9a59d"

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="建築示意圖">']
    s.append(f'<defs><linearGradient id="sky{seed}" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{sky1}"/><stop offset="1" stop-color="{sky2}"/></linearGradient>'
             f'<linearGradient id="vig{seed}" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="#000" stop-opacity="{0.18 if dark else 0.05}"/>'
             f'<stop offset=".55" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#000" stop-opacity="{0.34 if dark else 0.10}"/></linearGradient></defs>')
    s.append(f'<rect width="{w}" height="{h}" fill="url(#sky{seed})"/>')

    base = int(h * r.uniform(0.88, 0.96))          # 地平線
    # 遠景量體
    x = -int(w*0.05)
    i = 0
    while x < w*1.05:
        bw = int(w * r.uniform(0.10, 0.24))
        bh = int(h * r.uniform(0.40, 0.95))
        top = base - bh
        c = mass[i % len(mass)]
        s.append(f'<rect x="{x}" y="{top}" width="{bw}" height="{bh}" fill="{c}"/>')
        # 水平樓層線
        floors = max(3, int(bh / r.uniform(26, 46)))
        fh = bh / floors
        for k in range(1, floors):
            y = top + fh * k
            s.append(f'<line x1="{x}" y1="{y:.1f}" x2="{x+bw}" y2="{y:.1f}" stroke="{line}" stroke-width="1" opacity=".55"/>')
        # 垂直開窗
        if r.random() < 0.8:
            cols = max(2, int(bw / r.uniform(26, 44)))
            cw = bw / cols
            for k in range(cols):
                if r.random() < 0.32: continue
                wx = x + cw*k + cw*0.26
                s.append(f'<rect x="{wx:.1f}" y="{top+fh*0.4:.1f}" width="{cw*0.48:.1f}" '
                         f'height="{bh-fh*0.8:.1f}" fill="{win}" opacity="{r.uniform(.22,.5):.2f}"/>')
        # 頂部女兒牆
        s.append(f'<rect x="{x-3}" y="{top-4}" width="{bw+6}" height="4" fill="{c}"/>')
        x += bw + int(w * r.uniform(0.005, 0.03))
        i += 1

    # 地面
    s.append(f'<rect x="0" y="{base}" width="{w}" height="{h-base}" fill="{grd}"/>')
    s.append(f'<line x1="0" y1="{base}" x2="{w}" y2="{base}" stroke="{line}" stroke-width="1.5"/>')
    s.append(f'<rect width="{w}" height="{h}" fill="url(#vig{seed})"/>')

    if label:
        fs = max(11, int(w/58))
        col = "#8d8a85" if not dark else "#6a6a6a"
        s.append(f'<text x="{w-16}" y="{h-14}" text-anchor="end" font-family="sans-serif" '
                 f'font-size="{fs}" letter-spacing="{fs*0.18:.1f}" fill="{col}">{label}</text>')
    s.append("</svg>")
    open(os.path.join(OUT, name), "w", encoding="utf-8").write("".join(s))
    return name

L = "示意圖 IMAGE PENDING"
made = []
made.append(facade("hero.svg",        1920, 1080, 11, dark=True))
made.append(facade("pagehead-1.svg",  1920,  600, 21, dark=True))
made.append(facade("pagehead-2.svg",  1920,  600, 22, dark=True))
made.append(facade("pagehead-3.svg",  1920,  600, 23, dark=True))
made.append(facade("pagehead-4.svg",  1920,  600, 24, dark=True))
made.append(facade("pagehead-5.svg",  1920,  600, 25, dark=True))
made.append(facade("pagehead-6.svg",  1920,  600, 26, dark=True))
made.append(facade("about-1.svg",      900, 1200, 31, label=L))
made.append(facade("about-2.svg",     1200,  900, 32, label=L))
made.append(facade("philosophy.svg",  1400,  900, 33, label=L))
made.append(facade("construct-1.svg", 1200,  900, 41, dark=True, label=L))
made.append(facade("construct-2.svg", 1200,  900, 42, label=L))
for n in range(1, 13):
    made.append(facade("proj-%02d.svg" % n, 1200, 900, 100+n, label=L))
print("產生 %d 張：" % len(made))
