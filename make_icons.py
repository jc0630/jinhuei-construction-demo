#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
產生「四項管理重點」的細線圖示，並同步內嵌進 src/construction.html。
改圖示只要改這支再執行，HTML 會一起更新（再跑 build.py 產出 site/）。
Enfold 做法：圖示框 Icon Box 選「使用圖片取代圖示」，上傳 site/assets/img/icons/*.svg。
"""
import io, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, "site", "assets", "img", "icons")
PAGES = {"construction": os.path.join(ROOT, "src", "construction.html"),
         "philosophy":   os.path.join(ROOT, "src", "philosophy.html")}

HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" '
        'stroke="currentColor" stroke-width="1.6" stroke-linecap="square" stroke-linejoin="miter">')

# 順序即版面順序
ICONS = {"construction": [
("foundation", "筏式基礎施工", """
<path d="M16 6h16v10H16z"/>
<path d="M3 18.5h42"/>
<path d="M9 22h30v6.5H9z"/>
<path d="M13.5 28.5v5M20.5 28.5v5M27.5 28.5v5M34.5 28.5v5"/>
<path d="M6 38h36"/>"""),

("rebar", "樓板鋼筋施工", """
<path d="M7 7h34v34H7z"/>
<path d="M18.3 7v34M29.7 7v34M7 18.3h34M7 29.7h34"/>
<circle cx="18.3" cy="18.3" r="1.7" fill="currentColor" stroke="none"/>
<circle cx="29.7" cy="29.7" r="1.7" fill="currentColor" stroke="none"/>
<circle cx="29.7" cy="18.3" r="1.7" fill="currentColor" stroke="none" opacity=".45"/>
<circle cx="18.3" cy="29.7" r="1.7" fill="currentColor" stroke="none" opacity=".45"/>"""),

# 坍度錐 + 右側高度量測線（量尺刻度在小尺寸會糊，改為單純量測記號）
("testing", "混凝土測試", """
<path d="M9 35h24L27 14H15z"/>
<path d="M4 39.5h40"/>
<path d="M39 14v21"/>
<path d="M36 14h6M36 35h6"/>"""),

("waterproof", "防水工程施工", """
<path d="M24 5.5s8.6 9.8 8.6 15.3a8.6 8.6 0 1 1-17.2 0C15.4 15.3 24 5.5 24 5.5Z"/>
<path d="M5 32.5h38"/>
<path d="M5 39h38"/>
<path d="M11 35.8h6M22 35.8h6M33 35.8h4" opacity=".55"/>"""),
],

# 建築理念：3 個數據圖示 + 3 個獎項圖示（順序＝版面順序）
"philosophy": [
# 資本額：硬幣堆疊
("capital", "初期資本額", """
<ellipse cx="24" cy="13" rx="14" ry="5.2"/>
<path d="M10 13v7.5c0 2.9 6.3 5.2 14 5.2s14-2.3 14-5.2V13"/>
<path d="M10 20.5V28c0 2.9 6.3 5.2 14 5.2s14-2.3 14-5.2v-7.5"/>
<path d="M10 28v7.5c0 2.9 6.3 5.2 14 5.2s14-2.3 14-5.2V28"/>"""),

# 認證年數：印鑑／認證章
("certify", "誠信建商認證", """
<circle cx="24" cy="21" r="13"/>
<path d="M18 21.5l4.2 4.2L30 18"/>
<path d="M16.5 32.5L13 43l11-4.5L35 43l-3.5-10.5"/>"""),

# 成立：建築量體
("since", "成立年份", """
<path d="M8 41V17l10-7 10 7v24"/>
<path d="M28 41V24h12v17"/>
<path d="M4 41h40"/>
<path d="M13.5 22h3M19.5 22h3M13.5 28.5h3M19.5 28.5h3M13.5 35h3M19.5 35h3"/>
<path d="M32.5 29h3.5M32.5 35h3.5"/>"""),

# 誠信建商：盾牌＋勾
("shield", "誠信建商", """
<path d="M24 5l15 5.5v12c0 10-6.4 17.6-15 20.5-8.6-2.9-15-10.5-15-20.5v-12z"/>
<path d="M17 23.5l5 5 9.5-10"/>"""),

# 金獅獎［首獎］：獎牌＋星＋綬帶
("medal", "金獅獎", """
<path d="M15 5l5.5 12M33 5l-5.5 12"/>
<circle cx="24" cy="30" r="12.5"/>
<path d="M24 23l2.3 4.7 5.2.8-3.8 3.6.9 5.2-4.6-2.5-4.6 2.5.9-5.2-3.8-3.6 5.2-.8z"/>"""),

# 金象獎：獎盃
("trophy", "金象獎", """
<path d="M15 6h18v11a9 9 0 0 1-18 0z"/>
<path d="M15 9H9v4.5a6 6 0 0 0 6 6M33 9h6v4.5a6 6 0 0 1-6 6"/>
<path d="M24 26v7"/>
<path d="M16.5 42h15l-2-9h-11z"/>"""),
],
}

os.makedirs(D, exist_ok=True)
for page, items in ICONS.items():
    svgs = []
    for name, label, body in items:
        svg = HEAD + body.replace("\n", "") + "</svg>"
        io.open(os.path.join(D, name + ".svg"), "w", encoding="utf-8").write(svg)
        svgs.append((name, label, svg))
    print("[%s] 產生 %d 個：%s" % (page, len(svgs), "、".join(l for _, l, _ in svgs)))

    path = PAGES[page]
    if not os.path.exists(path):
        print("    (頁面尚未建立，略過內嵌)"); continue
    doc = io.open(path, encoding="utf-8").read()
    blocks = re.findall(r'<div class="kp-ic">.*?</div>', doc, re.S)
    if not blocks:
        print("    (頁面無 .kp-ic 版位，略過內嵌)"); continue
    if len(blocks) != len(svgs):
        print("    ! .kp-ic 數量 (%d) 與圖示數 (%d) 不符，未更新頁面" % (len(blocks), len(svgs))); continue
    for blk, (_, _, svg) in zip(blocks, svgs):
        doc = doc.replace(blk, '<div class="kp-ic">%s</div>' % svg, 1)
    io.open(path, "w", encoding="utf-8").write(doc)
    print("    已內嵌至 %s" % os.path.relpath(path, ROOT))
