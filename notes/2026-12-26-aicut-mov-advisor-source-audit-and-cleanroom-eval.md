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
status: done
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
revised_at: "2026-12-27"
revised_by: "codex/gpt-6.2-sol@01a2b5d7-1b90-7212-a08d-5e8369275da1"
---

# AI Cut Movie（`aicut.mov/advisor/`）原始碼分析與自建 Clean-Room 評估

- **來源網址**：[`https://aicut.mov/advisor/`](https://aicut.mov/advisor/)（作者：`凱文大叔 / kevintsai1202`）
- **對照倉庫**：[`kevintsai1202/ai-video-advisor`](https://github.com/kevintsai1202/ai-video-advisor)（`2026-11-22`、`3` 個檔案、`0`★／`0` forks、**`NO_LICENSE`**）。README 所列公開版為 GitHub Pages，與 aicut.mov 的部署關係未核實。[指定提交 README](https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/README.md)
- **分析日期**：`2026-12-26`
- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261226-01`，站內 Fork 依 GitHub 條款，站外重用須查核授權。可洽詢作者或採 Clean-Room 獨立實作。） [GitHub 授權說明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
- **相關交叉參照**：
  - [`notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)（`HyperFrames` vs `Remotion` 控制變因實測與遙測參數）
  - [`notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md`](2026-12-26-deanlin-4-ai-workflow-tools-eval.md)（`auto-edit-workspace` 口播自動剪輯工作流，程式碼採 MIT）。[上游授權說明](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/README.md#L470-L472)
  - [`notes/2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md`](2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md)（同作者先前已稽核之 `MIT` 技能倉庫）

---

## 0. 核心結論：能不能自己 Fork？

- **技術上**：作者當日擷取的診斷頁 HTML 為 `954` 行、`52,940` B，核心評分在瀏覽器內執行。頁面另載入站方的 `site-config.js` 與 Cloudflare Web Analytics 腳本。[診斷頁](https://aicut.mov/advisor/)
- 依 GitHub 服務條款，**公開倉庫可在 GitHub 站內檢視及 Fork**。指定提交未附授權檔，GitHub API 回報 `license: null`。站外重製、改作、散布或部署，須依另行取得的授權或適用的著作權例外判斷。依本筆記當日擷取，`aicut.mov/advisor/` 未查得明示授權，`/LICENSE` 回傳首頁 HTML。 [GitHub 授權說明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)、[指定提交檔案清單](https://api.github.com/repos/kevintsai1202/ai-video-advisor/contents?ref=d8d99a5)
- **可行路線**：若要擁有自用工具，應走 **Clean-Room 獨立重寫**（僅參考「多維度問答 → 路線推薦 → 風險提醒」這類不受著作權保護的功能概念，**完全不複製**其 HTML／CSS／JS、文案、權重常數與行銷導流結構），或先向作者取得明確 `MIT` 授權。

---

## 1. 線上版 `aicut.mov/advisor/` 與 GitHub 倉庫差異拆解

```text
kevintsai1202/ai-video-advisor (2026-11-22, 59,433 B, NO_LICENSE)
  ├─ 5 條路線：hf / remotion(59次提及) / auto_mcp / mcp_only / hybrid
  ├─ 輸出：SOP + 避坑 + 終端機指令 + AI 開工 Prompt（0 次 hahow/aicut）
  └─ 狀態：純靜態、無追蹤

https://aicut.mov/advisor/ (2026-12-26 作者擷取, 52,940 B, 授權狀態見第 0 節)
  ├─ 4 條路線：hf / auto_mcp / mcp_only / hybrid（0 次 remotion，內部以 text/data 兩桶計分）
  ├─ 輸出：SOP + 摘要複製（連結 ../survey/ 與 ../course/，fallback 價格 $2,280/$3,200）
  ├─ 外部載入：../assets/site-config.js + Cloudflare Insights beacon.min.js
  └─ 隱藏遺留：頁尾 display:none 藏 colab.aicut.mov；sitemap.xml 未收錄 /advisor/
```

### 程式碼架構與實測發現

1. **單檔架構與依賴**：
   - 全部樣式與核心引擎（`18,801` 字元內聯 `<script>`）皆置於單一 HTML 內；外部僅載入 `../assets/site-config.js`（管理 `hahow.in/cr/ai-auto-edit` 與 `colab.aicut.mov`）及 Cloudflare Web Analytics（`beacon.min.js`）。
   - `robots.txt` 為 `Allow: /`；無 API 呼叫、無表單送出、無 `localStorage`／Cookie 寫入。
2. **安全檢核**：
   - 依擷取紀錄，`p` 使用列舉值檢查，`n` 使用 `NEED_LABELS[k]` 查值。普通物件的查值可能命中繼承屬性，嚴格白名單應檢查明列值。線上版實際的輸入與渲染安全性另待驗證。 [對照提交的 URL 還原](https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/index.html#L983-L990)、[MDN 屬性檢查說明](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn)
   - `copyText()` 提供 `navigator.clipboard.writeText` 與 `execCommand("copy")` 雙路徑以相容 `file://`。
3. **三項邏輯遺留與資料誠信缺陷（Clean-Room 重寫應避開）**：
   - **死碼殘留**：依當日網頁擷取，`ROUTES` 物件仍保留 `cmdLang` 與 `cmd` 欄位，結果區未渲染這些欄位。
   - **隱藏權重**：同一擷取顯示 `evaluateScores()` 分別計算 `text` 與 `data`，再取兩者較高值作為 `hf` 分數。對照提交另為 `hf` 與 `remotion` 各自計分。兩份規則的演變關係尚未核實。 [對照提交的評分邏輯](https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/index.html#L679-L731)
   - **假性適合度百分比**：第一名分數被硬性夾制在 **`[84%, 98%]`**（`Math.min(98, Math.max(84, ...))`），並非校準機率；且說明文案內含未附測試環境之自述數字（如「448 個現成模組與 13 款字幕皮膚」、「5 秒 1080p 實拍要 25～27 秒」、「約 150 KB」），屬【單一來源自述】。
4. **生態授權核對**：
   - 該頁主打之 `heygen-com/hyperframes`（`2026-12-26` GitHub API 查核）為 **`Apache-2.0`**（`114,222`★、`10,877` forks），確為開源專案。

---

## 2. Clean-Room 自建工具設計原則（與 `aicut.mov` 做出區隔）

若維護者決定自建本機版 AI 剪輯路線診斷器（建議獨立單檔 HTML，採 `MIT` 授權），應以「透明、中立、對齊本機工具鏈」為原則：

1. **涵蓋完整開源／實務路線**：不綁特定付費課程，納入 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（程式碼 MIT，情境模板、情境動畫範例與字卡動態採 CC BY 4.0）、`FFmpeg / Code-as-Video`、`DaVinci Resolve / NLE + MCP`、以及純人工 NLE。 [上游授權說明](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/README.md#L470-L472)
2. **規則可解釋、不造假百分比**：改用「符合條件／排除原因＋硬性限制標籤」（例如「長素材 5–60 分鐘 → 不宜純網頁逐幀渲染」）與原始權重明細展開面板，取代夾制在 `84%–98%` 的裝飾性百分比。
3. **數據皆附出處連結**：`2026-12-21` 筆記轉述第三方的短片比較，Token 與耗時數據限於原測試條件。其他情境標為待測。遙測關閉方式以官方文件為準。 [短片比較筆記](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)、[HyperFrames 隱私文件](https://github.com/heygen-com/hyperframes/blob/b1f85f4d1d5960c69661fc2e3569f32d86dfc369/docs/privacy.mdx#L72-L78)
4. **零追蹤、純離線、無廣告導流**：不載入 Cloudflare beacon 或第三方 CDN，相容 `file://` 開啟與 URL 參數分享（維持白名單過濾與純文字 `textContent` 渲染）。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261226-01`**｜**[優先級：低]** 以 Clean-Room 方式（不複製 `aicut.mov`／`kevintsai1202/ai-video-advisor` 專有程式碼與權重）設計並實作本機離線《AI 剪輯工作流選型診斷器》
  - **目標範圍**：`C:\GitHub\ai-inbox\assets\ai-video-workflow-advisor\`（或維護者指定之獨立 repo），附 `README.md` 註明靈感來源、授權區隔與引用基準；**動工前須由維護者確認存放位置與是否需要**。
  - **具體做法**：
    1. 獨立撰寫單檔 HTML／CSS／JS（深色系、無外部相依與遙測），以 `textContent` 更新文字。還原 URL 狀態時只接受明列值。 [MDN 屬性檢查說明](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn)
    2. 設計獨立決策規則表，涵蓋 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（程式碼 MIT，模板與範例另依上游授權）、`FFmpeg / Code-as-Video`、NLE＋MCP 粗剪與混搭路線，直接顯示觸發／排除理由與已查證限制。 [上游授權說明](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/README.md#L470-L472)
    3. 附第三方短片實測與工作流靜態盤點的出處。實測數據標明測試條件，工作流盤點用於說明功能與授權。附可複製的安全起手檢查清單。[短片比較筆記](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)、[工作流盤點](2026-12-26-deanlin-4-ai-workflow-tools-eval.md)
  - **驗收標準（DoD）**：
    1. 以 Playwright／無頭瀏覽器驗證 `file://` 開啟零 console error、零外部網路請求、所有情境與異常 `?t=&f=&n=&p=` XSS 測試向量皆安全退回預設或過濾。
    2. 獨立規則單元測試驗證所有路線可達且無死碼欄位，並通過 `python tools/verify_inbox.py`。
    3. `README.md` 載明「Clean-Room 獨立實作、未複製 `aicut.mov`／`kevintsai1202/ai-video-advisor`（`NO_LICENSE`）程式碼」。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：assets/ai-video-workflow-advisor/{index.html,README.md}（58810b5 Clean-Room 獨立實作、40ad5d6 序列化剪貼簿複製與穩定幾何檢查）；node --test tests/video_advisor.test.cjs（2/2 pass）與 AI_INBOX_BROWSER_TESTS=1 test_video_advisor.py（96 組條件、異常 XSS 向量、零外部請求、六路線皆可達）OK。
