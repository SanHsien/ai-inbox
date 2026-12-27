# 獨立審查報告：2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval

- reviewer: codex/gpt-6.2-sol@01a2b5c9-82b0-77d0-949d-83abd1c6d770
- content_sha256: 7913ce1262a7ec2f87323adc937ccebe4cedc52e8712a179a182c32694f9f25b
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 5；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5c9-82b0-77d0-949d-83abd1c6d770

---
## 本次修改範圍

```diff
--- notes/2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval.md
+++ notes/2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval.md
@@ -30,17 +30,19 @@
   - licensing
   - clean-room
   - single-file-html
+revised_at: "2026-12-27"
+revised_by: "codex/gpt-6.2-sol@01a2b5c9-82b0-77d0-949d-83abd1c6d770"
 ---
 
 # AI Cut Movie（`aicut.mov/advisor/`）原始碼分析與自建 Clean-Room 評估
 
 - **來源網址**：[`https://aicut.mov/advisor/`](https://aicut.mov/advisor/)（作者：`凱文大叔 / kevintsai1202`）
-- **對應上游倉庫**：[`kevintsai1202/ai-video-advisor`](https://github.com/kevintsai1202/ai-video-advisor)（`2026-11-22`、`3` 個檔案、`0`★／`0` forks、**`NO_LICENSE`**）
+- **對照倉庫**：[`kevintsai1202/ai-video-advisor`](https://github.com/kevintsai1202/ai-video-advisor)（`2026-11-22`、`3` 個檔案、`0`★／`0` forks、**`NO_LICENSE`**）。README 所列公開版為 GitHub Pages，與 aicut.mov 的部署關係未核實。[指定提交 README](https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/README.md)
 - **分析日期**：`2026-12-26`
-- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261226-01`，**不可直接 fork 或複製**，僅可授權協商或 clean-room 另行實作）
+- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261226-01`，站內 Fork 依 GitHub 條款，站外重用須查核授權。可洽詢作者或採 Clean-Room 獨立實作。） [GitHub 授權說明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
 - **相關交叉參照**：
   - [`notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)（`HyperFrames` vs `Remotion` 控制變因實測與遙測參數）
-  - [`notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md`](2026-12-26-deanlin-4-ai-workflow-tools-eval.md)（`auto-edit-workspace` MIT 口播自動剪輯工作流）
+  - [`notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md`](2026-12-26-deanlin-4-ai-workflow-tools-eval.md)（`auto-edit-workspace` 口播自動剪輯工作流，程式碼採 MIT）。[上游授權說明](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/README.md#L470-L472)
   - [`notes/2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md`](2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md)（同作者先前已稽核之 `MIT` 技能倉庫）
 
 ---
@@ -48,7 +50,7 @@
 ## 0. 核心結論：能不能自己 Fork？
 
 - **技術上**：極簡單——整站為單一靜態 HTML（`954` 行、`52,940` B），零建置、零後端、零第三方 JS 框架，所有評分邏輯皆在瀏覽器本機運算。
-- **授權與著作權上**：**不行直接 fork 或複製程式碼**。無論線上版 `aicut.mov/advisor/`（`/LICENSE` 回傳首頁 HTML fallback，無授權檔）或公開倉庫 `kevintsai1202/ai-video-advisor`（GitHub API `license: null`）皆**未宣告任何開源授權（All Rights Reserved）**。公開倉庫按 Fork 僅屬 GitHub 平台協作檢視機制，不代表取得複製、修改、再散布或公開部署衍生網站之授權。
+- 依 GitHub 服務條款，**公開倉庫可在 GitHub 站內檢視及 Fork**。指定提交未附授權檔，GitHub API 回報 `license: null`。站外重製、改作、散布或部署，須依另行取得的授權或適用的著作權例外判斷。依本筆記當日擷取，`aicut.mov/advisor/` 未查得明示授權，`/LICENSE` 回傳首頁 HTML。 [GitHub 授權說明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)、[指定提交檔案清單](https://api.github.com/repos/kevintsai1202/ai-video-advisor/contents?ref=d8d99a5)
 - **可行路線**：若要擁有自用工具，應走 **Clean-Room 獨立重寫**（僅參考「多維度問答 → 路線推薦 → 風險提醒」這類不受著作權保護的功能概念，**完全不複製**其 HTML／CSS／JS、文案、權重常數與行銷導流結構），或先向作者取得明確 `MIT` 授權。
 
 ---
@@ -60,10 +62,9 @@
   ├─ 5 條路線：hf / remotion(59次提及) / auto_mcp / mcp_only / hybrid
   ├─ 輸出：SOP + 避坑 + 終端機指令 + AI 開工 Prompt（0 次 hahow/aicut）
   └─ 狀態：純靜態、無追蹤
-               │
-               ▼  商業化漏斗改版（移除 Remotion、隱藏 Prompt、導流 Hahow）
-https://aicut.mov/advisor/ (2026-12-26 擷取, 52,940 B, NO_LICENSE)
-  ├─ 4 條路線：hf / auto_mcp / mcp_only / hybrid（0 次 remotion，但保留舊權重殼）
+
+https://aicut.mov/advisor/ (2026-12-26 作者擷取, 52,940 B, 授權狀態見第 0 節)
+  ├─ 4 條路線：hf / auto_mcp / mcp_only / hybrid（0 次 remotion，內部以 text/data 兩桶計分）
   ├─ 輸出：SOP + 摘要複製（連結 ../survey/ 與 ../course/，fallback 價格 $2,280/$3,200）
   ├─ 外部載入：../assets/site-config.js + Cloudflare Insights beacon.min.js
   └─ 隱藏遺留：頁尾 display:none 藏 colab.aicut.mov；sitemap.xml 未收錄 /advisor/
@@ -75,11 +76,11 @@
    - 全部樣式與核心引擎（`18,801` 字元內聯 `<script>`）皆置於單一 HTML 內；外部僅載入 `../assets/site-config.js`（管理 `hahow.in/cr/ai-auto-edit` 與 `colab.aicut.mov`）及 Cloudflare Web Analytics（`beacon.min.js`）。
    - `robots.txt` 為 `Allow: /`；無 API 呼叫、無表單送出、無 `localStorage`／Cookie 寫入。
 2. **安全檢核**：
-   - URL 狀態還原參數（`?t=&f=&n=&p=`）均經白名單驗證（`TYPE_LABELS`、`FOOTAGE_LABELS`、`NEED_LABELS` 與 `["speed","easy","cinema"]`），`qp.get("n")` 亦經 `.filter((k) => NEED_LABELS[k])` 過濾後才組裝輸出，**未見反射型 XSS**。
+   - 依擷取紀錄，`p` 使用列舉值檢查，`n` 使用 `NEED_LABELS[k]` 查值。普通物件的查值可能命中繼承屬性，嚴格白名單應檢查明列值。線上版實際的輸入與渲染安全性另待驗證。 [對照提交的 URL 還原](https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/index.html#L983-L990)、[MDN 屬性檢查說明](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn)
    - `copyText()` 提供 `navigator.clipboard.writeText` 與 `execCommand("copy")` 雙路徑以相容 `file://`。
 3. **三項邏輯遺留與資料誠信缺陷（Clean-Room 重寫應避開）**：
-   - **死碼殘留**：`ROUTES` 物件仍保留 `cmdLang` 與 `cmd` 欄位，但改版為課程漏斗後已無任何 DOM 節點渲染它們。
-   - **隱藏權重殘留**：`evaluateScores()` 仍對 `text` 與 `data` 兩個內部桶分別計分（例如 `zero_react` 對 `text +40`、`data -30`，`speed` 對 `data +26`、`text -8`），最後卻直接取 `sc.hf = Math.max(sc.text, sc.data)` 合併為單一路線，使源自舊版 `Remotion` 分流之權重偏置變成使用者看不見的黑箱。
+   - **死碼殘留**：依當日網頁擷取，`ROUTES` 物件仍保留 `cmdLang` 與 `cmd` 欄位，結果區未渲染這些欄位。
+   - **隱藏權重**：同一擷取顯示 `evaluateScores()` 分別計算 `text` 與 `data`，再取兩者較高值作為 `hf` 分數。對照提交另為 `hf` 與 `remotion` 各自計分。兩份規則的演變關係尚未核實。 [對照提交的評分邏輯](https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/index.html#L679-L731)
    - **假性適合度百分比**：第一名分數被硬性夾制在 **`[84%, 98%]`**（`Math.min(98, Math.max(84, ...))`），並非校準機率；且說明文案內含未附測試環境之自述數字（如「448 個現成模組與 13 款字幕皮膚」、「5 秒 1080p 實拍要 25～27 秒」、「約 150 KB」），屬【單一來源自述】。
 4. **生態授權核對**：
    - 該頁主打之 `heygen-com/hyperframes`（`2026-12-26` GitHub API 查核）為 **`Apache-2.0`**（`114,222`★、`10,877` forks），確為開源專案。
@@ -90,9 +91,9 @@
 
 若維護者決定自建本機版 AI 剪輯路線診斷器（建議獨立單檔 HTML，採 `MIT` 授權），應以「透明、中立、對齊本機工具鏈」為原則：
 
-1. **涵蓋完整開源／實務路線**：不綁特定付費課程，納入 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（`MIT`）、`FFmpeg / Code-as-Video`、`DaVinci Resolve / NLE + MCP`、以及純人工 NLE。
+1. **涵蓋完整開源／實務路線**：不綁特定付費課程，納入 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（程式碼 MIT，情境模板、情境動畫範例與字卡動態採 CC BY 4.0）、`FFmpeg / Code-as-Video`、`DaVinci Resolve / NLE + MCP`、以及純人工 NLE。 [上游授權說明](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/README.md#L470-L472)
 2. **規則可解釋、不造假百分比**：改用「符合條件／排除原因＋硬性限制標籤」（例如「長素材 5–60 分鐘 → 不宜純網頁逐幀渲染」）與原始權重明細展開面板，取代夾制在 `84%–98%` 的裝飾性百分比。
-3. **數據皆附出處連結**：引用既有實測筆記（如 `2026-12-21` `HyperFrames vs Remotion` Token 與耗時對照、遙測關閉參數），未知條件明標待測。
+3. **數據皆附出處連結**：`2026-12-21` 筆記轉述第三方的短片比較，Token 與耗時數據限於原測試條件。其他情境標為待測。遙測關閉方式以官方文件為準。 [短片比較筆記](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)、[HyperFrames 隱私文件](https://github.com/heygen-com/hyperframes/blob/b1f85f4d1d5960c69661fc2e3569f32d86dfc369/docs/privacy.mdx#L72-L78)
 4. **零追蹤、純離線、無廣告導流**：不載入 Cloudflare beacon 或第三方 CDN，相容 `file://` 開啟與 URL 參數分享（維持白名單過濾與純文字 `textContent` 渲染）。
 
 ---
@@ -102,9 +103,9 @@
 - [ ] **`T-20261226-01`**｜**[優先級：低]** 以 Clean-Room 方式（不複製 `aicut.mov`／`kevintsai1202/ai-video-advisor` 專有程式碼與權重）設計並實作本機離線《AI 剪輯工作流選型診斷器》
   - **目標範圍**：`C:\GitHub\ai-inbox\assets\ai-video-workflow-advisor\`（或維護者指定之獨立 repo），附 `README.md` 註明靈感來源、授權區隔與引用基準；**動工前須由維護者確認存放位置與是否需要**。
   - **具體做法**：
-    1. 獨立撰寫單檔 HTML／CSS／JS（深色系、無外部相依與遙測），採用純 `textContent`／白名單 DOM 更新與 URL 狀態分享。
-    2. 設計獨立決策規則表，涵蓋 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（`MIT`）、`FFmpeg / Code-as-Video`、NLE＋MCP 粗剪與混搭路線；直接顯示觸發／排除理由與已查證限制，不使用假性 `[84%, 98%]` 夾制分數。
-    3. 內嵌實測出處連結（引用 `notes/2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md`、`notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md`）與可複製之安全起手檢查清單。
+    1. 獨立撰寫單檔 HTML／CSS／JS（深色系、無外部相依與遙測），以 `textContent` 更新文字。還原 URL 狀態時只接受明列值。 [MDN 屬性檢查說明](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn)
+    2. 設計獨立決策規則表，涵蓋 `HyperFrames`（`Apache-2.0`）、`Remotion`、`auto-edit-workspace`（程式碼 MIT，模板與範例另依上游授權）、`FFmpeg / Code-as-Video`、NLE＋MCP 粗剪與混搭路線，直接顯示觸發／排除理由與已查證限制。 [上游授權說明](https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/README.md#L470-L472)
+    3. 附第三方短片實測與工作流靜態盤點的出處。實測數據標明測試條件，工作流盤點用於說明功能與授權。附可複製的安全起手檢查清單。[短片比較筆記](2026-12-21-aipruner1991-hyperframes-vs-remotion-benchmark-eval.md)、[工作流盤點](2026-12-26-deanlin-4-ai-workflow-tools-eval.md)
   - **驗收標準（DoD）**：
     1. 以 Playwright／無頭瀏覽器驗證 `file://` 開啟零 console error、零外部網路請求、所有情境與異常 `?t=&f=&n=&p=` XSS 測試向量皆安全退回預設或過濾。
     2. 獨立規則單元測試驗證所有路線可達且無死碼欄位，並通過 `python tools/verify_inbox.py`。
```

審前內容雜湊相符。提供 5 項可套用的更正。

1. **來源**　不在本次範圍。
2. **事實**　確認 `d8d99a5` 有 3 個檔案、5 條路線，未附授權檔。GitHub 公開倉庫可在站內 Fork。HyperFrames 採 Apache-2.0。`auto-edit-workspace` 的程式碼採 MIT，指定模板與動畫資產採 CC BY 4.0。網頁工具受額度限制，`aicut.mov` 的線上實作與當日數字未能複核。
3. **證據**　README 指向 GitHub Pages，部署沿革與權重來源仍待查證。普通物件查值可能命中繼承屬性，嚴格白名單應核對明列值。[指定提交](https://github.com/kevintsai1202/ai-video-advisor/tree/d8d99a5)
4. **任務影響**　`T-20261226-01` 已補正 URL 還原、授權標示與引用前提。12 月 21 日筆記轉述短片實測，12 月 26 日工作流筆記則記錄靜態盤點。審查基準日未見指定路徑有產出。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 5,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "不可直接 fork 或複製。",
      "problem": "GitHub 服務條款允許使用者在平台上 Fork 公開倉庫。網站的 /LICENSE 回傳首頁，只能說明該位置未提供授權文字。",
      "evidence": "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository",
      "fix": "寫明站內 Fork 的權利與站外使用的授權前提，將網站授權狀態限定為當日擷取未查得明示授權。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "商業化漏斗改版，且 text/data 權重源自舊版 Remotion 分流。",
      "problem": "指定提交的 README 指向 GitHub Pages。兩份快照可呈現差異，部署沿革與權重繼承仍缺直接證據。",
      "evidence": "https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/README.md",
      "fix": "將倉庫與網站列為對照快照，保留當日觀察並移除因果與先後斷言。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "URL 狀態還原參數均經白名單驗證。",
      "problem": "普通物件的屬性查值也會查找繼承屬性。筆記所列的查值方式不足以證明嚴格白名單。",
      "evidence": "https://github.com/kevintsai1202/ai-video-advisor/blob/d8d99a5/index.html#L983-L990",
      "fix": "記錄靜態檢查的界線，要求獨立實作按明列值還原 URL 狀態。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "auto-edit-workspace（MIT）。",
      "problem": "上游將 MIT 用於程式碼，並對情境模板、動畫範例與字卡動態採 CC BY 4.0。",
      "evidence": "https://github.com/dean9703111/auto-edit-workspace/blob/605b9f5/README.md#L470-L472",
      "fix": "在交叉參照、設計原則與待辦中標明各授權的適用範圍。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "將 12 月 21 日與 12 月 26 日兩篇筆記一併列為實測出處。",
      "problem": "12 月 26 日筆記記錄工具與授權盤點及靜態掃描，當時未安裝執行。12 月 21 日轉述的數字有特定短片測試條件。",
      "evidence": "notes/2026-12-26-deanlin-4-ai-workflow-tools-eval.md",
      "fix": "標明短片數據的適用條件，並將工作流盤點用於說明功能與授權。",
      "fixed": true
    }
  ],
  "task_impact": []
}
```
