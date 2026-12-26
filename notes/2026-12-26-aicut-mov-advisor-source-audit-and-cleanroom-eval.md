---
id: "2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval"
title: "AI Cut Movie（aicut.mov/advisor/）原始碼分析、授權盤點與自建 Clean-Room 剪輯路線診斷器評估"
source_url: "https://aicut.mov/advisor/"
source_urls:
  - "https://aicut.mov/advisor/"
  - "https://aicut.mov/assets/site-config.js"
  - "https://github.com/kevintsai1202/ai-video-advisor"
  - "https://github.com/heygen-com/hyperframes"
source_platform: "Web (aicut.mov) / GitHub (kevintsai1202)"
author: "凱文大叔 (@kevintsai1202)"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-26"
source_images: 0
source_replies: 0
source_review_note: "2026-12-26 完整直連檢視 https://aicut.mov/advisor/（954 行、52,940 B HTML/CSS/內聯 JS）、https://aicut.mov/assets/site-config.js、robots.txt、sitemap.xml、/LICENSE（回傳首頁 SPA fallback 96,278 B），並透過 GitHub API 查驗 kevintsai1202/ai-video-advisor@d8d99a5（README 全文、檔案清單與 index.html 結構摘要，未複製專有程式碼）與 heygen-com/hyperframes 授權；惟維護者附帶之宣傳短文未提供原始社群貼文連結，無法查閱原貼文配圖與留言。"
status: pending
cluster: 2
cluster_role: "AI剪輯診斷器"
short_title: "aicut剪輯診斷器源碼分析"
tags:
  - video-editing
  - advisor
  - hyperframes
  - remotion
  - mcp
  - licensing
  - clean-room
  - single-file-html
---

# AI Cut Movie（`aicut.mov/advisor/`）原始碼分析與自建 Clean-Room 評估

- **來源網址**：[`https://aicut.mov/advisor/`](https://aicut.mov/advisor/)（作者：`凱文大叔 / kevintsai1202`）
- **對應上游倉庫**：[`kevintsai1202/ai-video-advisor`](https://github.com/kevintsai1202/ai-video-advisor)（`2026-11-22`、`3` 個檔案、`0`★／`0` forks、**`NO_LICENSE`**）
- **分析日期**：`2026-12-26`
- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261226-01`，**不可直接 fork 或複製**，僅可授權協商或 clean-room 另行實作）
- **相關交叉參照**：
  - [`notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)（`HyperFrames` vs `Remotion` 控制變因實測與遙測參數）
  - [`notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md`](2026-12-26-deanlin-4-ai-workflow-tools-eval.md)（`auto-edit-workspace` MIT 口播自動剪輯工作流）
  - [`notes/2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md`](2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md)（同作者先前已稽核之 `MIT` 技能倉庫）

---

## 0. 核心結論：能不能自己 Fork？

- **技術上**：極簡單——整站為單一靜態 HTML（`954` 行、`52,940` B），零建置、零後端、零第三方 JS 框架，所有評分邏輯皆在瀏覽器本機運算。
- **授權與著作權上**：**不行直接 fork 或複製程式碼**。無論線上版 `aicut.mov/advisor/`（`/LICENSE` 回傳首頁 HTML fallback，無授權檔）或公開倉庫 `kevintsai1202/ai-video-advisor`（GitHub API `license: null`）皆**未宣告任何開源授權（All Rights Reserved）**。公開倉庫按 Fork 僅屬 GitHub 平台協作檢視機制，不代表取得複製、修改、再散布或公開部署衍生網站之授權。
- **可行路線**：若要擁有自用工具，應走 **Clean-Room 獨立重寫**（僅參考「多維度問答 → 路線推薦 → 風險提醒」這類不受著作權保護的功能概念，**完全不複製**其 HTML／CSS／JS、文案、權重常數與行銷導流結構），或先向作者取得明確 `MIT` 授權。

---

## 1. 線上版 `aicut.mov/advisor/` 與 GitHub 倉庫差異拆解

```text
kevintsai1202/ai-video-advisor (2026-11-22, 59,433 B, NO_LICENSE)
  ├─ 5 條路線：hf / remotion(59次提及) / auto_mcp / mcp_only / hybrid
  ├─ 輸出：SOP + 避坑 + 終端機指令 + AI 開工 Prompt（0 次 hahow/aicut）
  └─ 狀態：純靜態、無追蹤
               │
               ▼  商業化漏斗改版（移除 Remotion、隱藏 Prompt、導流 Hahow）
https://aicut.mov/advisor/ (2026-12-26 擷取, 52,940 B, NO_LICENSE)
  ├─ 4 條路線：hf / auto_mcp / mcp_only / hybrid（0 次 remotion，但保留舊權重殼）
  ├─ 輸出：SOP + 摘要複製（連結 ../survey/ 與 ../course/，fallback 價格 $2,280/$3,200）
  ├─ 外部載入：../assets/site-config.js + Cloudflare Insights beacon.min.js
  └─ 隱藏遺留：頁尾 display:none 藏 colab.aicut.mov；sitemap.xml 未收錄 /advisor/
```

### 程式碼架構與實測發現

1. **單檔架構與依賴**：
   - 全部樣式與核心引擎（`18,801` 字元內聯 `<script>`）皆置於單一 HTML 內；外部僅載入 `../assets/site-config.js`（管理 `hahow.in/cr/ai-auto-edit` 與 `colab.aicut.mov`）及 Cloudflare Web Analytics（`beacon.min.js`）。
   - `robots.txt` 為 `Allow: /`；無 API 呼叫、無表單送出、無 `localStorage`／Cookie 寫入。
2. **安全檢核**：
   - URL 狀態還原參數（`?t=&f=&n=&p=`）均經白名單驗證（`TYPE_LABELS`、`FOOTAGE_LABELS`、`NEED_LABELS` 與 `["speed","easy","cinema"]`），`qp.get("n")` 亦經 `.filter((k) => NEED_LABELS[k])` 過濾後才組裝輸出，**未見反射型 XSS**。
   - `copyText()` 提供 `navigator.clipboard.writeText` 與 `execCommand("copy")` 雙路徑以相容 `file://`。
3. **三項邏輯遺留與資料誠信缺陷（Clean-Room 重寫應避開）**：
   - **死碼殘留**：`ROUTES` 物件仍保留 `cmdLang` 與 `cmd` 欄位，但改版為課程漏斗後已無任何 DOM 節點渲染它們。
   - **隱藏權重殘留**：`evaluateScores()` 仍對 `text` 與 `data` 兩個內部桶分別計分（例如 `zero_react` 對 `text +40`、`data -30`，`speed` 對 `data +26`、`text -8`），最後卻直接取 `sc.hf = Math.max(sc.text, sc.data)` 合併為單一路線，使源自舊版 `Remotion` 分流之權重偏置變成使用者看不見的黑箱。
   - **假性適合度百分比**：第一名分數被硬性夾制在 **`[84%, 98%]`**（`Math.min(98, Math.max(84, ...))`），並非校準機率；且說明文案內含未附測試環境之自述數字（如「448 個現成模組與 13 款字幕皮膚」、「5 秒 1080p 實拍要 25～27 秒」、「約 150 KB」），屬【單一來源自述】。
4. **生態授權核對**：
   - 該頁主打之 `heygen-com/hyperframes`（`2026-12-26` GitHub API 查核）為 **`Apache-2.0`**（`114,222`★、`10,877` forks），確為開源專案。

---

## 2. Clean-Room 自建工具設計原則（與 `aicut.mov` 做出區隔）

若維護者決定自建本機版 AI 剪輯路線診斷器（建議獨立單檔 HTML，採 `MIT` 授權），應以「透明、中立、對齊本機工具鏈」為原則：

1. **涵蓋完整開源／實務路線**：不綁特定付費課程，納入 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（`MIT`）、`FFmpeg / Code-as-Video`、`DaVinci Resolve / NLE + MCP`、以及純人工 NLE。
2. **規則可解釋、不造假百分比**：改用「符合條件／排除原因＋硬性限制標籤」（例如「長素材 5–60 分鐘 → 不宜純網頁逐幀渲染」）與原始權重明細展開面板，取代夾制在 `84%–98%` 的裝飾性百分比。
3. **數據皆附出處連結**：引用既有實測筆記（如 `2026-12-21` `HyperFrames vs Remotion` Token 與耗時對照、遙測關閉參數），未知條件明標待測。
4. **零追蹤、純離線、無廣告導流**：不載入 Cloudflare beacon 或第三方 CDN，相容 `file://` 開啟與 URL 參數分享（維持白名單過濾與純文字 `textContent` 渲染）。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20261226-01`**｜**[優先級：低]** 以 Clean-Room 方式（不複製 `aicut.mov`／`kevintsai1202/ai-video-advisor` 專有程式碼與權重）設計並實作本機離線《AI 剪輯工作流選型診斷器》
  - **目標範圍**：`C:\GitHub\ai-inbox\assets\ai-video-workflow-advisor\`（或維護者指定之獨立 repo），附 `README.md` 註明靈感來源、授權區隔與引用基準；**動工前須由維護者確認存放位置與是否需要**。
  - **具體做法**：
    1. 獨立撰寫單檔 HTML／CSS／JS（深色系、無外部相依與遙測），採用純 `textContent`／白名單 DOM 更新與 URL 狀態分享。
    2. 設計獨立決策規則表，涵蓋 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（`MIT`）、`FFmpeg / Code-as-Video`、NLE＋MCP 粗剪與混搭路線；直接顯示觸發／排除理由與已查證限制，不使用假性 `[84%, 98%]` 夾制分數。
    3. 內嵌實測出處連結（引用 `notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`、`notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md`）與可複製之安全起手檢查清單。
  - **驗收標準（DoD）**：
    1. 以 Playwright／無頭瀏覽器驗證 `file://` 開啟零 console error、零外部網路請求、所有情境與異常 `?t=&f=&n=&p=` XSS 測試向量皆安全退回預設或過濾。
    2. 獨立規則單元測試驗證所有路線可達且無死碼欄位，並通過 `python tools/verify_inbox.py`。
    3. `README.md` 載明「Clean-Room 獨立實作、未複製 `aicut.mov`／`kevintsai1202/ai-video-advisor`（`NO_LICENSE`）程式碼」。
