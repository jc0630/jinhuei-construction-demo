#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""品牌素材：紙質紋路（細緻顆粒，非圖案）＋ 梅花分隔飾件與浮水印。配色為黑白灰。"""
import io, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "assets", "img", "brand")
os.makedirs(D, exist_ok=True)

def write(name, body):
    io.open(os.path.join(D, name), "w", encoding="utf-8").write(body); return name

made = []

# --- 紙質紋路：fractalNoise 顆粒，stitchTiles 確保平鋪無接縫 ---
def texture(name, op, bf="0.86", oct_="4"):
    return write(name,
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 260" width="260" height="260">'
        '<defs><filter id="t" x="0" y="0" width="100%%" height="100%%">'
        '<feTurbulence type="fractalNoise" baseFrequency="%s" numOctaves="%s" stitchTiles="stitch" result="n"/>'
        '<feColorMatrix in="n" type="saturate" values="0"/>'
        '</filter></defs>'
        '<rect width="260" height="260" filter="url(#t)" opacity="%s"/>'
        '</svg>' % (bf, oct_, op))

made.append(texture("texture-light.svg", "0.052"))   # 淺底用：深色顆粒
made.append(texture("texture-paper.svg", "0.062"))   # 次層底用
made.append(write("texture-dark.svg",                # 深底用：淺色顆粒
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 260" width="260" height="260">'
    '<defs><filter id="t" x="0" y="0" width="100%" height="100%">'
    '<feTurbulence type="fractalNoise" baseFrequency="0.86" numOctaves="4" stitchTiles="stitch" result="n"/>'
    '<feColorMatrix in="n" type="saturate" values="0"/>'
    '<feComponentTransfer><feFuncR type="linear" slope="-1" intercept="1"/>'
    '<feFuncG type="linear" slope="-1" intercept="1"/><feFuncB type="linear" slope="-1" intercept="1"/>'
    '</feComponentTransfer></filter></defs>'
    '<rect width="260" height="260" filter="url(#t)" opacity="0.07"/></svg>'))

# --- 梅花：分隔飾件與浮水印（黑白灰） ---
def blossom(cx, cy, r, stroke, sw, op=1.0):
    p = ['<ellipse cx="%g" cy="%g" rx="%g" ry="%g" transform="rotate(%d %g %g)"/>'
         % (cx, cy - r*0.42, r*0.40, r*0.44, a, cx, cy) for a in (0,72,144,216,288)]
    return ('<g fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round" opacity="%g">%s</g>'
            % (stroke, sw, op, "".join(p)))
def svg(name, w, h, body):
    return write(name, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %g %g" width="%g" height="%g">%s</svg>'
                 % (w, h, w, h, body))

made.append(svg("mark.svg",       32, 32, blossom(16,16,14,"#583010",1.5)))
made.append(svg("mark-light.svg", 32, 32, blossom(16,16,14,"#9a7246",1.5)))
made.append(svg("mark-white.svg", 32, 32, blossom(16,16,14,"#ffffff",1.5)))
made.append(svg("watermark-light.svg", 400, 400, blossom(200,200,180,"#ffffff",3.2)))

print("產生素材 %d 個：%s" % (len(made), "、".join(made)))
