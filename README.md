# 晉暉建設 官網 Demo

台南晉暉建設有限公司形象官網的 demo，提案階段用。
**所有排版與效果都以 WordPress Enfold 主題既有元件做得到為前提**，正式建置時可直接對照搬移。

- 預覽：`python3 serve.py` → <http://localhost:8077>
- Enfold 元件對照、待確認事項：[ENFOLD-建置對照.md](ENFOLD-建置對照.md)

## 頁面

| 檔案 | 頁面 |
|---|---|
| `index.html` | 首頁（主視覺輪播） |
| `about.html` | 關於我們 |
| `milestones.html` | 年度紀事（歷年建案左右滑動） |
| `philosophy.html` | 建築理念 |
| `projects.html` | 最新建案 |
| `project.html` | 建案內頁（固定式模板） |
| `archive.html` | 歷年建案 |
| `construction.html` | 施工管理作業 |
| `contact.html` | 聯絡我們 |

## 目錄

```
src/          頁面內容片段（只有 <main> 內容，不含 Header/Footer）
build.py      套上共用 Header/Footer 後輸出到 site/
site/         產出的靜態網站（實際預覽的就是這裡）
serve.py      本機預覽伺服器（多執行緒）
```

改內容編 `src/*.html`，改 Header／選單／Footer 編 `build.py`，之後跑 `python3 build.py`。

## 工具腳本

| 腳本 | 用途 |
|---|---|
| `build.py` | 產生 `site/`（含 CSS 版本號，改樣式不用清快取） |
| `make_brand.py` | 品牌素材：紙質紋路、梅花飾件、浮水印 |
| `make_icons.py` | 施工管理與建築理念的細線圖示，並同步內嵌進頁面 |
| `make_images.py` | 灰階示意圖產生器（正式照片到位後已不再使用） |
| `swap_images.py` | 把示意圖批次換成同名的正式照片 |

## 技術

- 無框架、無建置工具，純 HTML + CSS
- 全站 JS 僅 1 支（年度紀事的左右滑動，48 行）；**首頁輪播是純 CSS**
- 配色黑白灰，唯一彩色為 LOGO 本色 `#583010`

## 內容來源與待確認

文案多數逐字取自客戶舊官網（`chin-huei.com.tw`、`1e.nav.tw`）。
**待客戶確認的項目（含傳真號碼不一致、數據單位不明、疑似錯字等）整理在 `ENFOLD-建置對照.md` 第六節。**
