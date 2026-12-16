#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
晉暉建設 Demo 產生器
把 src/*.html 的內容片段，套上共用的 Header / Footer，輸出到 site/。
改 Header 或選單只要改這支，再跑 python3 build.py 全站同步。
"""
import os, re, io

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC  = os.path.join(ROOT, "src")
OUT  = os.path.join(ROOT, "site")

SITE_NAME = "晉暉建設"

# 主選單（Enfold：外觀 → 選單，子分頁用下拉）
NAV = [
    ("index.html",        "首頁",       []),
    ("about.html",        "關於我們",   [("milestones.html", "年度紀事"),
                                         ("philosophy.html", "建築理念")]),
    ("projects.html",     "最新建案",   []),
    ("archive.html",      "歷年建案",   []),
    ("construction.html", "施工管理作業", []),
    ("contact.html",      "聯絡我們",   []),
]

LOGO_IMG = '<img src="assets/img/logo.png" alt="晉暉建設有限公司" width="341" height="51">'

def nav_html(current):
    parents = {c: f for f, _, subs in NAV for c, _ in subs}
    active_parent = parents.get(current, current)
    out = ['<nav class="mainnav" id="mainnav"><ul>']
    for href, label, subs in NAV:
        cls = ' class="current"' if href == active_parent else ""
        out.append(f'<li{cls}><a href="{href}">{label}</a>')
        if subs:
            out.append('<ul class="submenu">')
            for sh, sl in subs:
                out.append(f'<li><a href="{sh}">{sl}</a></li>')
            out.append("</ul>")
        out.append("</li>")
    out.append("</ul></nav>")
    return "\n".join(out)

HEAD = """<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜晉暉建設有限公司</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@200;300;400;500&family=Noto+Serif+TC:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css?v={ver}">
</head>
<body>

<!-- ===== Header：Logo 置中、主選單置中於下方、Sticky、滿版 ===== -->
<header class="site-head">
  <div class="head-inner">
    <input type="checkbox" id="navtoggle" class="nav-toggle">
    <div class="head-top">
      <label for="navtoggle" class="nav-burger" aria-label="開關選單"><span></span></label>
      <a href="index.html" class="logo">{logo}</a>
    </div>
    {nav}
  </div>
</header>

<main>
"""

FOOT = """</main>

<!-- ===== Footer：頁尾欄位 + Socket ===== -->
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-cols">
      <div class="foot-brand">
        <img class="foot-logo" src="assets/img/logo-white.png" alt="晉暉建設有限公司" width="300" height="44">

      </div>
      <div class="foot-col">
        <h5>網站導覽</h5>
        <ul>
          <li><a href="index.html">首頁</a></li>
          <li><a href="about.html">關於我們</a></li>
          <li><a href="milestones.html">年度紀事</a></li>
          <li><a href="philosophy.html">建築理念</a></li>
        </ul>
      </div>
      <div class="foot-col">
        <h5>建案與服務</h5>
        <ul>
          <li><a href="projects.html">最新建案</a></li>
          <li><a href="archive.html">歷年建案</a></li>
          <li><a href="construction.html">施工管理作業</a></li>
          <li><a href="contact.html">聯絡我們</a></li>
        </ul>
      </div>
      <div class="foot-info">
        <h5 style="font-family:var(--serif);font-size:14px;font-weight:500;letter-spacing:.2em;color:#fff;margin:0 0 20px;">聯絡資訊</h5>
        <dl>
          <dt>電話</dt><dd><a href="tel:+88662568196">(06) 256 8196</a></dd>
          <dt>傳真</dt><dd>(06) 234 1384</dd>
          <dt>地址</dt><dd>709018 台南市安南區慈安路 90 號<br><span style="color:#6d6a66;font-size:11.5px;letter-spacing:.08em;">No.90, Ci'an Rd., Annan Dist., Tainan City 709018, Taiwan (R.O.C.)</span></dd>
        </dl>
      </div>
    </div>
    <div class="socket">
      <span>&copy; 2026 晉暉建設有限公司 JIN HUEI CONSTRUCTION CO., LTD. All Rights Reserved.</span>
      <span>Design by Morcept</span>
    </div>
  </div>
</footer>

</body>
</html>
"""

def build():
    os.makedirs(OUT, exist_ok=True)
    # CSS 版本號＝樣式檔修改時間，改完樣式不用手動清瀏覽器快取
    ver = int(os.path.getmtime(os.path.join(OUT, "assets", "css", "style.css")))
    pages = sorted(f for f in os.listdir(SRC) if f.endswith(".html"))
    for f in pages:
        raw = io.open(os.path.join(SRC, f), encoding="utf-8").read()
        m = re.match(r"\s*<!--\s*TITLE:(.*?)\|DESC:(.*?)-->", raw, re.S)
        title, desc = (m.group(1).strip(), m.group(2).strip()) if m else (SITE_NAME, "")
        body = raw[m.end():] if m else raw
        html = (HEAD.format(title=title, desc=desc, logo=LOGO_IMG, nav=nav_html(f), ver=ver)
                + body.strip() + "\n\n" + FOOT)
        io.open(os.path.join(OUT, f), "w", encoding="utf-8").write(html)
        print("  build ->", f)
    print("共 %d 頁。" % len(pages))

if __name__ == "__main__":
    build()
