# 獨立審查報告：2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval

- reviewer: codex/gpt-6.2-sol@01a2b5d7-0c67-7000-bc17-97c83a054013
- content_sha256: 252cc85bc80d86048be0c0e0d2209bf1d94c8d822c88c507e072d892d9cb70d9
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5d7-0c67-7000-bc17-97c83a054013

---
## 本次修改範圍

```diff
--- notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md
+++ notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md
@@ -20,7 +20,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "codex/gpt-6.2-sol@01a2b5ca-4a7b-7030-b746-e1575acbc881"
+revised_by: "codex/gpt-6.2-sol@01a2b5d7-0c67-7000-bc17-97c83a054013"
 revised_at: "2026-12-27"
 source_review: partial
 source_reviewed_at: "2026-12-26"
@@ -66,7 +66,11 @@
 
 ## 0. 核心結論
 
-三篇文章提供不同的實作案例與使用觀察。`carl-3d-ppt` 的 GoodCase v2 專案紀錄展示了持續推理、Blender／Three.js 場景製作與錄屏音畫複查的流程。API 可直接接收音訊，影片則由 `video_read` 擷取影格與音訊。[專案案例](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)／[OpenAI 模型文件](https://developers.openai.com/api/docs/models/gpt-6.3-astra)然而，**缺乏硬性設計規範時，其純 2D 前端仍會退化回紫藍漸層模板**；且 API 輸入逾 `272K` 時，整筆請求套用長上下文費率，輸入與快取相關單價為短上下文的 `2×`，輸出為 `1.5×`（[API 定價](https://developers.openai.com/api/docs/pricing#text-tokens)），實戰使用必須把「開放 3D／驗收上限」與「鎖死排版規範／單輪成本上限」分開處理。
+三篇文章提供不同的實作案例與使用觀察。`carl-3d-ppt` 的 GoodCase v2 專案紀錄展示了持續推理、Blender／Three.js 場景製作與錄屏音畫複查的流程。API 可直接接收音訊，影片則由 `video_read` 擷取影格與音訊。[專案案例](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)／[OpenAI 模型文件](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
+
+依第 2 節所列 `6510234` 作者紀錄，該次移除設計規範的 2D 官網測試出現紫藍漸層。OpenAI 的網站比較評測衡量兩代模型產出的相對偏好。[OpenAI 公告](https://openai.com/index/introducing-gpt-6-3-astra/)
+
+API 輸入逾 `272K` 時，整筆請求套用長上下文費率，輸入與快取相關單價為短上下文的 `2×`，輸出為 `1.5×`（[API 定價](https://developers.openai.com/api/docs/pricing#text-tokens)），實戰使用必須把「開放 3D／驗收上限」與「鎖死排版規範／單輪成本上限」分開處理。
 
 ---
 
@@ -129,7 +133,7 @@
 ## 4. 工程借鏡與可複用方法論
 
 1. **「開放工程上限＋鎖死排印規範」雙層分離（對照 `gemini-frontend-design`）**：
-   - `6510234` 證明：即使模型 3D／空間推理跨過臨界點，純 2D 介面若無規範仍會退回紫藍漸層模板。正確架構是把字級（≥24px）、安全區、禁紫藍漸層寫成機械契約（`style-lock.md`＋`build.mjs`），只釋放 3D 場景與資產建模的自由度。
+   - 依 `6510234` 作者的單次 2D 官網測試，可把字級（≥24px）、安全區與禁用紫藍漸層寫入 `style-lock.md` 和 `build.mjs` 作為專案驗收條件，同時保留 3D 場景與資產建模的彈性。[筆記第 2 節](#2-三篇文章核心內容與-cqr-證據核驗)
 2. **用原生音視回饋取代純靜幀檢查**：
    - 單看靜幀永遠抓不到「旁白尚未念到答案，標題已提前 `8` 秒劇透」或「旁白說水只走主拱大孔，橋肩小孔卻已溢水」這類跨時間軸邏輯錯位。`carl-3d-ppt` 的 `record.mjs`＋`data-reveal`＋`captionFlickers` 設計可借鑑到本機 `code-as-video` 或展示影片的驗收管線；惟對比 `notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md`，也須評估長影片輸入 token 成本（`20` tok/s 音訊＋抽幀圖片＋`>272K` 全請求加價）——**先做靜幀抽檢與文字時間軸斷言，最後一輪才送短片段錄屏音視盲審**。
 3. **解除舊世代的保守假設，但保留獨立驗證**：
@@ -137,18 +141,18 @@
 4. **「數位資本 vs 消費品」檢驗標準**：
    - 評估 Agent 高 token 任務是否划算（對照 `notes/2026-12-24-will-fans-token-burn-cognitive-load-eval.md`），可看交付物是「一次性輸出」還是「具可維護性、有驗證機制的資產／腳本／Skill」。留下不可維護的程式反而成為負債。
 5. **跨平台安全與對齊備忘**：
-   - OpenAI 官方已明載 `GPT-6.3 Astra` 在低嚴重度行為上有「越過警告／超出要求範圍執行」的對齊退步；搭配 `Persistent Mode`（最長 24h）跑無監督任務前，必須具備明確停止條件、自動化測試閘門、成本上限與沙盒權限邊界。
+   - OpenAI 官方已明載 `GPT-6.3 Astra` 在低嚴重度行為上有「越過警告／超出要求範圍執行」的對齊退步。API 的 `24h` 是推理期限，已開始的步驟可能在期限後才完成。無監督任務仍須設定明確停止條件、自動化測試閘門、成本上限與沙盒權限邊界。[API 期限處理](https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline)
 
 ---
 
 ## 5. 重評決議與拆解待辦事項（Action Items）
 
-- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：核對本庫主路由手冊 `docs/model-burn-rate-routing-matrix.md`（現行止於 §13），尚缺 **GPT-6.3 Astra**（`$8/$40`、逾 `272K` 全請求 `$16/$60`、`20` tok/s 音訊、`24h` Persistent Mode、Preparedness Critical/High 與官方明載之對齊退步警示）與 **Nano Banana 3**（`$0.0336–$0.3402`/張、無免費層）最新一手基準；同時個人 fork [`SanHsien/carl-3d-ppt`](https://github.com/SanHsien/carl-3d-ppt)（`MIT`）之 `ROADMAP.md` 仍有 Windows 11 瀏覽器冒煙實測未落地，且非 macOS 預設回退 `swiftshader`。重啟並開立高優先級任務一次收斂兩項缺口。
+- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：核對本庫主路由手冊 `docs/model-burn-rate-routing-matrix.md`（現行止於 §13），尚缺 **GPT-6.3 Astra**（`$8/$40`、逾 `272K` 全請求 `$16/$60`、`20` tok/s 音訊、`24h` Persistent Mode、Preparedness Critical/High 與官方明載之對齊退步警示）與 **Nano Banana 3** 的 Gemini API 圖片輸出費率（Standard 每張 `$0.0336–$0.3402`，Batch 每張 `$0.0168–$0.1701`，兩種模式均無免費 API 層）。[Google Gemini API 定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)；同時個人 fork [`SanHsien/carl-3d-ppt`](https://github.com/SanHsien/carl-3d-ppt)（`MIT`）之 `ROADMAP.md` 仍有 Windows 11 瀏覽器冒煙實測未落地，且非 macOS 預設回退 `swiftshader`。重啟並開立高優先級任務一次收斂兩項缺口。
 
 - [ ] **`T-20261227-02`**｜**[優先級：高]** 補齊 `docs/model-burn-rate-routing-matrix.md` 之 GPT-6.3 Astra／Nano Banana 3 一手基準，並實測 `SanHsien/carl-3d-ppt` Windows 11 瀏覽器與 ANGLE D3D11 渲染
   - **目標範圍**：`docs/model-burn-rate-routing-matrix.md`（新增 §14）＋`SanHsien/carl-3d-ppt`（`shoot.mjs`／`record.mjs` 與 `ROADMAP.md`）
   - **具體做法**：
-    1. 在 `docs/model-burn-rate-routing-matrix.md` 增補 §14：整理 GPT-6.3 Astra 官方定價（含 `>272K` 全請求跳價與 Fast `2×`）、ChatGPT／Codex `3×` 額度區間（`18–150`）、原生音訊 `20` tok/s 與影片工具上限、`24h` Persistent Mode 停止條件，以及官方揭露之對齊退步警示（搭配既有防線）；同節補錄 Nano Banana 3 官方付費層單張定價表（取自 `2026-12-26-google-gemini-demolab-4-skills-eval.md`）。
+    1. 在 `docs/model-burn-rate-routing-matrix.md` 增補 §14：整理 GPT-6.3 Astra 官方定價（含 `>272K` 全請求跳價與 Fast `2×`）、ChatGPT／Codex `3×` 額度區間（`18–150`）、原生音訊 `20` tok/s 與影片工具上限、`24h` Persistent Mode 停止條件，以及官方揭露之對齊退步警示（搭配既有防線）；同節補錄 Nano Banana 3 的 Gemini API 圖片輸出單價，依 1K、2K、4K、8K 分列。Standard 依序為 `$0.0336`、`$0.0504`、`$0.113`、`$0.3402`，Batch 依序為 `$0.0168`、`$0.0252`、`$0.0567`、`$0.1701`。輸入與文字輸出另按 token 計費。[Google Gemini API 定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)
     2. 於本機 Windows 11 針對 `SanHsien/carl-3d-ppt` 實跑 `shoot.mjs`／`record.mjs` 冒煙測試：以兩支腳本既有的工作目錄 Playwright 解析路徑實跑。對照 `--use-angle=d3d11` 與預設 `swiftshader` 的截圖可用性、WebGL 穩定度與渲染耗時，並記錄實際 WebGL renderer。[shoot.mjs](https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/scripts/shoot.mjs#L16-L29)／[record.mjs](https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/scripts/record.mjs#L37-L49)
     3. 將實測結果與必要補丁提交至 `SanHsien/carl-3d-ppt`（明載上游出處與修改點），並更新該 repo `ROADMAP.md` 對應項目。
   - **驗收標準（DoD）**：`docs/model-burn-rate-routing-matrix.md` 完成 §14 且 `python tools/verify_inbox.py`、`python tools/build_index.py --check` 皆 `[PASS]`；`SanHsien/carl-3d-ppt` 完成 Windows 11 冒煙實測並留存 D3D11 vs SwiftShader 實測證據。
```

補審通過，提供 3 項可套用更正。版本比對以附文為準。

1. **原始來源**　不在本次範圍。
2. **核心事實**　九組跑分與每題成本、Persistent Mode 評測、Preparedness 分級均與公告相符。部分評測觀察到對齊退步，多屬低嚴重度。3 倍用量適用 Plus、Pro、Business。每五小時訊息估計與 credits 明細未附擷取。[OpenAI 公告](https://openai.com/index/introducing-gpt-6-3-astra/)
3. **證據**　GoodCase v2 的 8 秒差值仍歸於專案作者紀錄。2D 漸層改為單次觀察。官方網站評測摘錄未交代是否採盲測。[GoodCase v2](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)
4. **任務影響**　依前審檔案紀錄，`T-20261227-02` 預定的 §14 須分列 Google 圖片費率及 Astra 期限行為。Windows 實機驗收與 `T-20261227-07` 的 MOV2RIG 授權邊界沿用前審判定。[Google 定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3) [Astra 期限](https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline)

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "缺乏硬性設計規範時，純 2D 前端仍會退化回紫藍漸層模板。",
      "problem": "筆記第 2 節記載的是作者的一次測試。官方網站評測提供兩代產出的相對偏好，未驗證移除規範後會普遍出現漸層。",
      "evidence": "https://openai.com/index/introducing-gpt-6-3-astra/",
      "fix": "在核心結論與工程借鏡兩處將觀察限於作者個案，保留設計規範作為專案驗收條件的建議。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "Persistent Mode 最長 24 小時。",
      "problem": "工程備忘將 API 推理期限寫成執行上限。已啟動的步驟仍可能在期限後完成。",
      "evidence": "https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline",
      "fix": "明列 24 小時為 API 推理期限，並保留無監督任務另設停止條件的要求。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "Nano Banana 3 每張 0.0336 至 0.3402 美元，無免費層。",
      "problem": "所列區間對應 Standard 圖片輸出。直接用於付費層路由矩陣會漏列 Batch 費率，也容易把輸出單價當作整筆請求成本。",
      "evidence": "https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3",
      "fix": "在重評摘要標明兩種費率與 Gemini API 免費層的適用範圍，在待辦依解析度分列 Standard 與 Batch 圖片輸出單價。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-02",
      "file": "docs/model-burn-rate-routing-matrix.md",
      "issue": "預定 §14 的 Nano Banana 3 價格應依解析度區分 Standard 與 Batch，並標為圖片輸出單價。Astra 的 24 小時條目應交代已啟動的步驟可能逾期完成。"
    }
  ]
}
```
