# `open-slide`（`@open-slide/cli`）Windows 11 架構審查與簡報匯出路線評估

> **狀態**：**未實測，僅唯讀檢閱**（本文件於 Windows 11 環境彙整，基於安全與隔離規範，**未在本機安裝或執行 `npx @open-slide/cli`、未啟動 `dev` server、亦未產出實際 HTML/PDF/PPTX 測試檔案**；`open-slide` 技術機制均核對自官方 [`open-slide/open-slide`](https://github.com/open-slide/open-slide) 一手原始碼與 `CHANGELOG.md`，對照數據則取自本庫已完成實測之 [`claude-artifact-slides-export-test.md`](claude-artifact-slides-export-test.md)）。  
> **定位**：收錄於知識圖譜集群 2，來源筆記 [`2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md`](../notes/2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval.md)（`T-20261205-01`）。  
> **安全邊界**：若後續維護者決定於隔離目錄實測，**嚴禁將 `open-slide` 內建 skills（`/create-slide` 等）全域安裝至 `~/.claude/skills/` 或 `~/.agents/skills/`**，以免與既有 `huashu-design`／`pptx` 技能觸發詞衝突，亦不可將測試簡報專案提交進 `ai-inbox`。

---

## 1. 一手原始碼唯讀核對摘要（`open-slide/open-slide`）

- **專案資訊**：[`open-slide/open-slide`](https://github.com/open-slide/open-slide)（原 `1weiho/open-slide` 移轉，MIT 授權），`pnpm` + `Turbo` Monorepo，涵蓋 `packages/core`（`@open-slide/core@2.6.0`）、`packages/cli`（`@open-slide/cli@2.0.1`）、`apps/demo`、`apps/web` 與 `apps/desktop`。
- **核心技術棧**（核對自 `packages/core/package.json`）：React 19 + Vite 8 + Tailwind CSS v4 + `@babel/parser` / `@babel/types`（畫布操作雙向寫回 `.tsx`）+ `fflate`（ZIP/OOXML 封裝）+ `html-to-image`。
- **Windows 相容性修復紀錄（核對自 `packages/core/CHANGELOG.md`）**：
  - **PR #54**（`v1.0.6`）：修復 Windows 磁碟機路徑 `/@fs/` 正規化問題。
  - **PR #172**：修復 Inspect overlay 在 Windows 的路徑分隔符處理。
  - **PR #604**：修復 Windows command shims 尋找本機 agent CLI（`claude` / `codex`）的問題。
  - **未實測說明**：上述僅確認上游程式碼已針對 Windows 路徑與 shim 進行過修正；本機 Windows 11 實際執行 `init` / `dev` / HMR 與中文字型渲染表現**尚未實測**。

---

## 2. 三種匯出機制原始碼結構審查（HTML / PDF / PPTX）

以下逐檔唯讀檢閱 `packages/core/src/app/lib/` 匯出模組與 `apps/web/content/docs/core-feature/export.mdx`：

| 匯出格式 | 對應實作檔案 | 一手原始碼機制解析 | 待實測關鍵風險（未實測） |
| --- | --- | --- | --- |
| **靜態 HTML / 網站** | `export-html.ts`、`open-slide build` | `exportSlideAsHtml` 在離屏 DOM 渲染每頁 React 元件、收集 `document.styleSheets` 與外部樣式連結，並抓取資源（字型、圖片、音訊等）；無外部資源時下載單一 `<slideId>.html`，有資源時透過 `fflate` 打包為 `<slideId>.zip`（內含 `assets/`）。`open-slide build` 則產出靜態 `dist/` 供 Vercel/Cloudflare Pages 部署。 | 本機離線開啟若依賴 Google Fonts CDN（`externalLinks`），斷網環境會退回系統字型；中文無襯線體（如 Noto Sans TC / Microsoft JhengHei）實際載入穩定度待實測。 |
| **PDF** | `export-pdf.ts` | 建立 `@page { size: 1920px 1080px; margin: 0; }` 的列印容器 `os-print-root`，等待字型與動畫結束幀，並透過 `os-print-supersample`（`zoom: 2` + `scale(0.5)`）保留文字／plain CSS 漸層／SVG 的向量清晰度、同時提升濾鏡點陣圖解析度；為防止 macOS Preview 翻頁卡頓，主動移除 `box-shadow` 與偽元素漸層；明確標註不支援 Safari。 | **非點陣整頁貼圖**：與 Claude Artifact PDF 全頁點陣不同，理論上可保留向量文字與可選取文字層；實際 Chromium Print-to-PDF 在 Windows 11 下中文內嵌與陰影移除後的視覺落差待實測。 |
| **PPTX（雙路徑發現）** | `export-pptx.ts`、`pptx/ooxml.ts`、`pptx/fonts.ts`、`pptx/render.ts` | **文件與實碼落差發現**：公開文件 `export.mdx` 仍寫「Native editable PPTX export is not available yet（僅提圖片版 PPTX）」，但實際原始碼 `export-pptx.ts` 已包含 **`exportSlideAsPptx`（原生可編輯物件模式）** 與 `exportSlideAsImagePptx`（整頁圖片備援）兩條函式！<br>`exportSlideAsPptx` 透過 `measure` 量測瀏覽器實際斷行後，以 `pptx/ooxml.ts` 自組 OOXML：將文字轉為原生 PowerPoint 文字框（保留行內連結，見 PR #639）、方塊與邊框轉為形狀、圖片轉為 PictureNode，僅將 PowerPoint 無法表達的 CSS 特效轉為點陣圖。`pptx/fonts.ts` 以 Canvas 實測瀏覽器可用字型，把 CSS font stack 解析為單一具體字型名稱寫入 OOXML。 | 中文長段在瀏覽器量測斷行（`measure`）轉進 Windows PowerPoint 後是否會因字寬誤差產生二次折行或文字溢框，以及圖表 SVG 是否轉為向量／圖片，須以 `python-pptx` 與 PowerPoint 實測驗證（**本次未實測**）。 |

---

## 3. 三條簡報路線橫向對照與選型建議

以下結合本庫已有實測數據（[`claude-artifact-slides-export-test.md`](claude-artifact-slides-export-test.md)）與本次 `open-slide` 唯讀原始碼審查結果（已明確標註未實測邊界）：

| 評估維度 | Claude Artifact Slides（已實測） | `pptx` Skill / `pptxgenjs`（已實測） | `open-slide`（**未實測，僅唯讀檢閱**） |
| --- | --- | --- | --- |
| **資料隱私與版控** | 須上傳 `claude.ai` 雲端託管，不適合內部機密簡報 | 完全本機離線，可納入 Git 版控 | 設計為本機 React 專案＋Vite 運行＋Git 版控（若不開 Agent Panel 連外部 API 可完全離線；待實測確認） |
| **視覺自由度與排版** | Canva 級現代網頁美感，高度還原設計 | 自由度低，中文版型須反覆手工微調，不忠實還原設計稿 | 完整 React + Tailwind CSS v4 + `1920 × 1080` 畫布＋Babel AST 雙向微調，設計自由度最高 |
| **PDF 匯出性質** | **實測**：每頁為 `3840×2160` 整頁點陣圖＋隱形文字層（662 KB／5 頁） | 無直接網頁 PDF 匯出（需 PowerPoint 轉存） | **原始碼審查**：Chromium Print-to-PDF（向量文字與 SVG 保留，但會剝除 `box-shadow`） |
| **PPTX 可編輯性與圖表** | **實測**：原生文字框＋原生表格，但**圖表變成靜態 PNG**，缺字型時退成襯線體 | **實測**：原生文字框＋原生表格＋**原生可改數據圖表**（`chart1.xml`），檔案最小（30 KB） | **原始碼審查**：`exportSlideAsPptx` 已實作自組 OOXML 原生文字框／形狀／圖片（無原生 PowerPoint 資料圖表物件）；中文實機誤差未測 |
| **技能生態風險** | 雲端功能，無本地 skill 衝突 | 本機單一工具技能 | 內建 `create-slide` 等 5 個通用名 skill，**禁止全域安裝進 `~/.claude/skills/`** |

### 選型建議
1. **機密／技術簡報且需長期 Git 版控與網頁發佈**：優先評估 **`open-slide`**（但導入前需先在獨立暫存目錄完成一次 5 頁中文實測，檢查 `exportSlideAsPptx` 中文折行與中文字型退回機制）。
2. **簡報內含大量可編輯數據長條／折線圖且須交付客戶於 PowerPoint 改數字**：維持 **`pptx` skill（`pptxgenjs`）**，它是三者中目前唯一經實測產出原生 PowerPoint `chart1.xml` 的路線。
3. **非機密內容、追求最快視覺成品且僅需不可編輯 PDF**：維持 **Claude Artifact Slides（PDF Best / PPTX 基本字型）**。
