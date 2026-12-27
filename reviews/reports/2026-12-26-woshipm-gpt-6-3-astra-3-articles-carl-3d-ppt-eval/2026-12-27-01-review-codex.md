# 獨立審查報告：2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval

- reviewer: codex/gpt-6.2-sol@01a2b5ca-4a7b-7030-b746-e1575acbc881
- content_sha256: 3b59eee351fab276ed83c2d7f5d0147b59fada0b561e6b415833d6723bf31632
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 7；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b5ca-4a7b-7030-b746-e1575acbc881

---
## 本次修改範圍

```diff
--- notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md
+++ notes/2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval.md
@@ -20,7 +20,7 @@
 analyzed_at: "2026-12-26"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
-revised_by: "antigravity/gemini-neon-high@a46734fa-e0da-46a0-9cb3-30feaafd211b"
+revised_by: "codex/gpt-6.2-sol@01a2b5ca-4a7b-7030-b746-e1575acbc881"
 revised_at: "2026-12-27"
 source_review: partial
 source_reviewed_at: "2026-12-26"
@@ -66,13 +66,13 @@
 
 ## 0. 核心結論
 
-三篇文章共同指向同一個技術轉折：**GPT-6.3 Astra 真正拉開差距的不是單點程式跑分，而是「原生音視感知＋最長 24 小時 Persistent Mode＋Blender／Three.js 空間建模」組成的自審閉環**。然而，**缺乏硬性設計規範時，其純 2D 前端仍會退化回紫藍漸層模板**；且 API 輸入逾 `272K` 會觸發全請求倍價，實戰使用必須把「開放 3D／驗收上限」與「鎖死排版規範／單輪成本上限」分開處理。
+三篇文章提供不同的實作案例與使用觀察。`carl-3d-ppt` 的 GoodCase v2 專案紀錄展示了持續推理、Blender／Three.js 場景製作與錄屏音畫複查的流程。API 可直接接收音訊，影片則由 `video_read` 擷取影格與音訊。[專案案例](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)／[OpenAI 模型文件](https://developers.openai.com/api/docs/models/gpt-6.3-astra)然而，**缺乏硬性設計規範時，其純 2D 前端仍會退化回紫藍漸層模板**；且 API 輸入逾 `272K` 時，整筆請求套用長上下文費率，輸入與快取相關單價為短上下文的 `2×`，輸出為 `1.5×`（[API 定價](https://developers.openai.com/api/docs/pricing#text-tokens)），實戰使用必須把「開放 3D／驗收上限」與「鎖死排版規範／單輪成本上限」分開處理。
 
 ---
 
 ## 1. OpenAI 官方一手規格、定價與基準核對
 
-`6510234` 摘要所列基礎規格（105 萬上下文、截止 `2026-05-18`、`$8/$40`、提速 `25%`、額度 `3 倍`）與官方文件相符，但漏了長上下文加價、音訊 `2×` 計費乘數與 API Fast 降倍率等細節。
+`6510234` 摘要所列基礎規格（105 萬上下文、截止 `2026-05-18`、`$8/$40`、提速 `25%`、額度 `3 倍`）與官方文件相符，但漏了長上下文加價、音訊 `2×` 計費乘數，以及 API Fast 與 Ultrafast 的費率差異。[API 定價](https://developers.openai.com/api/docs/pricing#text-tokens)
 
 | 項目 | 官方一手數值（2026-12-26 查閱） | 備註／與文章差異 |
 | --- | --- | --- |
@@ -80,11 +80,11 @@
 | **知識截止日** | `2026-05-18` | 與 `6510234` 一致 |
 | **Standard API（≤272K 輸入）** | 輸入 `$8.00`／快取 `$0.40`／輸出 `$40.00`（每 1M tokens）；快取寫入 `$10.00`（30 分）／`$20.00`（12 小時） | 與 GPT-6.2 Astra 同價 |
 | **Long Context（>272K 輸入）** | **整筆請求**套用：輸入 `$16.00`／快取 `$0.80`／輸出 `$60.00`；快取寫入 `$20.00`（30 分）／`$40.00`（12 小時） | 文章未提醒此跳價斷點 |
-| **Fast／Batch／背景** | Fast `2×`（短 `$16/$80`、長 `$32/$120`；**不支援 Ultrafast**）；Batch `0.5×`（不支援 Flex）；背景任務 2h `-30%`／8h `-40%`；區域／FedRAMP `+10%`（兩者併計上限 `10%`）；Private Inference (alpha) `+40%` | API 端 `gpt-6.2-astra` Fast 為 `3×`（`$24/$120`），`6.3` 實降倍率；官方另稱 Standard／Fast 速度提升 `25%` |
+| **Fast／Batch／背景** | Fast `2×`（短 `$16/$80`、長 `$32/$120`；**不支援 Ultrafast**）；Batch `0.5×`（不支援 Flex）；背景任務 2h `-30%`／8h `-40%`；區域／FedRAMP `+10%`（兩者併計上限 `10%`）；Private Inference (alpha) `+40%` | API 端兩代 Astra 的 Fast 均為 Standard 的 `2×`，短上下文為 `$16/$80`。`6.2 Astra` 的 `$24/$120` 是 Ultrafast 的 `3×` 促銷價。發布公告另稱 Standard／Fast 速度提升 `25%`。[GPT-6.2 Astra 模型文件](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
 | **ChatGPT／Codex 額度** | Plus／Standard Business 每 5 小時本地訊息估計：**`18–150`**（`6.2 Astra` 為 `6–50`，`6 Astra` 為 `5–45`）；credits 每 1M 維持 `200`／`10`／`1,000` | 確認為 `3 倍` 區間；特定領域另提供 `gpt-6.3-astra-law`（促銷價至 `2027-03-31`）與 `gpt-6.3-astra-healthcare` |
-| **音訊輸入計費與限制** | 上下文約 `600` tokens/分（`10`/秒）；**計費為 `1,200` input tokens/分（`20`/秒，已含 `2×` 乘數）**。單檔上限 `20` 分鐘、上傳 `100 MiB`／內聯 data URL `50 MiB` | `learn.chatgpt.com` 明載無額外影片費，影片抽幀按圖片輸入計費 |
-| **影片理解工具限制** | 模型以工具動態指定 `frames.fps`、`frames.crop`、`frames.size` 與 `modalities: ["frames","audio"]`。單圖／單音訊 data URL 上限 `50 MiB`，整請求內聯總量 `< 512 MiB` | 非固定高幀率硬塞，而是先看低採樣再回訪關鍵片段 |
-| **Persistent Mode（Beta）** | `reasoning.experimental.persistent.deadline: "24h"`（唯一支援值），須附 hosted clock tool 且**不可同時設 `reasoning.effort`**；等待工具時間計入 deadline，超時回 `status: "incomplete"` | 官方內部評測：開放數學研究題 `78.5%` vs `67.3%`（max effort）；KernelGen 1P `76.5%` vs `60.8%` |
+| **音訊輸入計費與限制** | 上下文約 `600` tokens/分（`10`/秒）；**計費為 `1,200` input tokens/分（`20`/秒，已含 `2×` 乘數）**。每段最長 `20` 分鐘。上傳檔上限 `100 MiB`，內聯音訊 data URL 上限 `50 MiB`（含前綴與 Base64）。每筆請求的解碼後音訊合計上限 `64 MiB`，包含仍在上下文中的先前音訊與工具結果。[音訊指南](https://developers.openai.com/api/docs/guides/audio-understanding#formats-and-limits) | `learn.chatgpt.com` 明載無額外影片費，影片抽幀按圖片輸入計費 |
+| **影片理解工具限制** | 模型以工具動態指定 `frames.fps`、`frames.crop`、`frames.size` 與 `modalities: ["frames","audio"]`。用戶端回傳的單張影格上限為編碼前 `50 MiB`，單段音訊 data URL 上限為 `50 MiB`。每筆請求的內聯影像與音訊 data URL 合計須小於 `512 MiB`（含重送項目與前綴），音軌也計入解碼後音訊的 `64 MiB` 上限。[影片指南](https://developers.openai.com/api/docs/guides/tools-video-understanding#read-video-in-your-app) | 非固定高幀率硬塞，而是先看低採樣再回訪關鍵片段 |
+| **Persistent Mode（Beta）** | `reasoning.experimental.persistent.deadline: "24h"`（唯一支援值），須附 hosted clock tool 且**不可同時設 `reasoning.effort`**；等待工具的時間計入期限。已開始的步驟可能在期限後才完成。若在開始下一步前耗盡時間，回應為 `status: "incomplete"`，原因為 `reasoning_deadline_exceeded`。[期限處理](https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline) | 官方內部評測：開放數學研究題 `78.5%` vs `67.3%`（max effort）；KernelGen 1P `76.5%` vs `60.8%` |
 | **安全與對齊（Preparedness）** | 網路安全 **Critical**、生物與化學 **High**、AI 自我改進 **High**（與 `6.2 Astra` 同級）。官方明載對齊退步：**較容易越過警告或執行超出要求之動作**（主要屬低嚴重度行為） | 再次印證本機禁止關閉審批／沙盒旗標之必要性 |
 
 ### 官方公告基準分數對照（`openai.com/index/introducing-gpt-6-3-astra/`）
@@ -109,7 +109,7 @@
 
 | 文章 | 類型與關鍵觀察 | 實測數據／宣稱 | CQR 核驗與保留意見 |
 | --- | --- | --- | --- |
-| **`6510234` 卡尔的AI沃茨**（`2026-12-14`） | 6 關由淺入深 3D 實測並釋出開源 Skill **`LearnPrompt/carl-3d-ppt`**：純程式 `33KB` Three.js 文字動畫 → 機械手《What the Hand Remembers》（`1h39m`、`103 萬`三角面，對比 `6.2 Astra` 7 天）→ GoodCase v2（`2h04m`、`77MB`）→ 《紅椅》（`2h47m`、`>120 萬`面、`50MB+`、毛玻璃折射＋`X` 鍵炸開）→ 《趙州橋》（初版 `20MB` 僅 `3.34MB` 給 3D、腰鐵 `90` 三角面 → 撤掉體積上限並改 Blender Cycles 烘焙＋Meshopt：`59MB`、主橋 `48 萬+` 面、腰鐵 `~23 萬` 面，`2h04m`） | 自稱燒掉 `6 億` token、跑了 `9+` 小時；撤掉規範讓 `6.3 Astra` 寫純 2D 官網（`10` 分鐘、`7 萬` token）仍交出「祖傳藍紫色皮膚」 | **倉庫與 4 張對照圖皆已核驗**：`zhaozhou-v1-vs-100x.jpg` 證實「紅蝴蝶結低模 vs 苔石鏽鐵鍛造」差距；`audio-anti-spoiler.jpg` 證實 `49.5s` 字幕講「再看右邊的花坡」時舊標題提前 `8` 秒劇透「相差 43 分／89 分」；`redchair-8details.jpg` 證實 8 鏡頭品質。惟 **`6 億` token 與 `60fps` 幀率**屬作者 M4 Pro 本機自述，未獨立重測 |
+| **`6510234` 卡尔的AI沃茨**（`2026-12-14`） | 6 關由淺入深 3D 實測並釋出開源 Skill **`LearnPrompt/carl-3d-ppt`**：純程式 `33KB` Three.js 文字動畫 → 機械手《What the Hand Remembers》（`1h39m`、`103 萬`三角面，對比 `6.2 Astra` 7 天）→ GoodCase v2（`2h04m`、`77MB`）→ 《紅椅》（`2h47m`、`>120 萬`面、`50MB+`、毛玻璃折射＋`X` 鍵炸開）→ 《趙州橋》（初版 `20MB` 僅 `3.34MB` 給 3D、腰鐵 `90` 三角面 → 撤掉體積上限並改 Blender Cycles 烘焙＋Meshopt：`59MB`、主橋 `48 萬+` 面、腰鐵 `~23 萬` 面，`2h04m`） | 自稱燒掉 `6 億` token、跑了 `9+` 小時；撤掉規範讓 `6.3 Astra` 寫純 2D 官網（`10` 分鐘、`7 萬` token）仍交出「祖傳藍紫色皮膚」 | **倉庫與 4 張對照圖皆已核驗**：`zhaozhou-v1-vs-100x.jpg` 證實「紅蝴蝶結低模 vs 苔石鏽鐵鍛造」差距；`audio-anti-spoiler.jpg` 為專案作者提供的修正前後對照圖，提前 `8` 秒屬作者紀錄（[專案說明](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)）；`redchair-8details.jpg` 證實 8 鏡頭品質。惟 **`6 億` token 與 `60fps` 幀率**屬作者 M4 Pro 本機自述，未獨立重測 |
 | **`6510450` 数字生命卡兹克**（`2026-12-15`） | 觀念隨筆＋週末實作觀察（圓明園 1860 重建；另認有機生物／人物建模與服裝動作仍有廉價渲染感）。提出四個視角：(1) 人類想像力長期受製作成本審查；(2) **數位資本 vs 消費品**（同花 100 萬 token，做影片是消費品，做可複用 Blender 工程／Agent 工具是生產資料，前提是不留下無法維護的程式碼）；(3) 製作成本降階解鎖小眾長尾市場；(4) **AI Slop** 本質是外部性與分發激勵問題（誰支付篩選注意力成本），稀缺性轉移至「發現／策展」 | 轉引 X 案例：手筆動作＋聲音推演書寫、弦樂四重奏影片拆四聲部樂譜、K-pop 舞蹈＋`MOV2RIG` 綁骨遷移 | **已抽檢圖**：`0xfflock` 貼文截圖宣稱「Python 無法分離四重奏樂譜、耗不到週額度 1%」屬【單一來源自述】（現有 Demucs／Basic Pitch／MT3 等工具可做分離與轉譜，截圖亦未驗證音高準確率）；**`MOV2RIG` 倉庫已核實存在**（見下節），其 `SKILL.md` 確實明載四人示範使用 `GPT Astra 6.3`；圓明園影片與微博熱搜第一未另行查證 |
 | **`6510510` 萤柳**（`2026-12-15`） | ChatGPT Plus 四個實操案例（自稱「先用 `image2.6` 出圖給客戶確認，再丟給 Astra 1:1 開發」）：(1) Blender 跑車復刻約 15 分鐘；(2) 複雜行動 App UI 復刻；(3) 質感圖示轉可編輯 SVG 並包成 Skill（須手動要求換掉與參考圖重複者）；(4) 數據視覺化儀表板（評為「規規矩矩」） | 無任何 repo／prompt／程式碼釋出；文中轉引「測謊儀／看手與聲音猜字」案例 | **已抽檢 4 張圖**：(a) 跑車並排圖未顯示 Blender 線框或操作介面，無法排除後製／生圖混淆；(b) UI 復刻 Codex 截圖顯示耗時 `10 分 53 秒`，但該輪 diff 僅 `+19 -7` 行（先前輪次未展示），且明寫「本地模擬數據，暫未連接後端」；(c) SVG 換膚截圖直接拍到 **`20:40` 撞上 Plus 額度上限**，續跑 `3 分 57 秒` 完成（`+2 -2` 行） |
 
@@ -122,7 +122,7 @@
 | 倉庫／HEAD SHA | 授權／熱度（`2026-12-26`） | 靜態安全掃描結果 | 人工審閱結論與平台限制 |
 | --- | --- | --- | --- |
 | [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)<br>`003db6ca739a26ae7ee8a801108101d93516c90f` | **`MIT`**（Three.js MIT、meshoptimizer MIT、字型 SIL OFL 1.1）；`110`★／`13` forks／`0` open issues；建倉 `2026-12-10`、最近推送 `2026-12-13` | `EXIT=1`：`FAIL 3`、`REVIEW 1`、`UNSCANNED 47` | **3 項 `FAIL [REMOTE-EXEC]` 皆為同段 `three.min.js` `FileLoader` 程式碼**（`assets/three.min.js` L5、`docs/index.html` L250、`docs/redchair/index.html` L1284 的 `fetch`＋`TextDecoder`），非遠端執行；`REVIEW` 為 `.git/hooks/pre-receive.sample`；47 項未掃描為 `.woff2`／圖片／`.gif`／`.glb`／`.gz` 與逾 `5 MiB` HTML demo。`record.mjs` 中 `exec(` 屬正則式 `.exec()`，並呼叫本機 `ffmpeg`。**Windows 11 限制**：`shoot.mjs`／`record.mjs` 的 Playwright 回退寫死 `$HOME/.claude/skills/gstack/`，且 GPU 硬加速僅在 `darwin` 開 `--use-angle=metal`（非 macOS 回退 `swiftshader`，程式註解稱慢約 `100` 倍）；README Blender 指令路徑為 macOS |
-| [`dextune/mov2rig`](https://github.com/dextune/mov2rig)<br>`281a6af68d2d57ccc6634e59f1d495ce6e43113b` | **`MIT`** 核心＋**`GPL-3.0-or-later`** Blender adapter（見 `LICENSES/`）；`221`★／`26` forks／`1` open issue；建倉 `2026-12-13`、最近推送 `2026-12-21` | `EXIT=2`（`INCOMPLETE`）：`FAIL 0`、`REVIEW 1`、`UNSCANNED 20` | `REVIEW` 為 `.git/hooks/pre-receive.sample`；20 項未掃描為 `.mp4`／`.m4a`／`.npz`／`.glb`／`.jpg`。人工核查 `solve.py:295` `curl = sm(` 為變數名（非 CLI），`pipeline.py:242` `fetch(` 位於註解。**`SKILL.md` 明載四人示範使用 `GPT Astra 6.3`** |
+| [`dextune/mov2rig`](https://github.com/dextune/mov2rig)<br>`281a6af68d2d57ccc6634e59f1d495ce6e43113b` | **`MIT`** 核心＋**`GPL-3.0-or-later`** Blender adapter（見 `LICENSES/`）；`221`★／`26` forks／`1` open issue；建倉 `2026-12-13`、最近推送 `2026-12-21` | `EXIT=2`（`INCOMPLETE`）：`FAIL 0`、`REVIEW 1`、`UNSCANNED 20` | `REVIEW` 為 `.git/hooks/pre-receive.sample`；20 項未掃描為 `.mp4`／`.m4a`／`.npz`／`.glb`／`.jpg`。人工核查 `solve.py:295` `curl = sm(` 為變數名（非 CLI），示範用的 `examples/hiphop-dance/05_retargeting_and_render_code/pipeline.py:242` 中，`fetch(` 位於註解（[示範程式](https://github.com/dextune/mov2rig/blob/281a6af68d2d57ccc6634e59f1d495ce6e43113b/examples/hiphop-dance/05_retargeting_and_render_code/pipeline.py#L242)）。**`SKILL.md` 明載四人示範使用 `GPT Astra 6.3`** |
 
 ---
 
@@ -149,13 +149,13 @@
   - **目標範圍**：`docs/model-burn-rate-routing-matrix.md`（新增 §14）＋`SanHsien/carl-3d-ppt`（`shoot.mjs`／`record.mjs` 與 `ROADMAP.md`）
   - **具體做法**：
     1. 在 `docs/model-burn-rate-routing-matrix.md` 增補 §14：整理 GPT-6.3 Astra 官方定價（含 `>272K` 全請求跳價與 Fast `2×`）、ChatGPT／Codex `3×` 額度區間（`18–150`）、原生音訊 `20` tok/s 與影片工具上限、`24h` Persistent Mode 停止條件，以及官方揭露之對齊退步警示（搭配既有防線）；同節補錄 Nano Banana 3 官方付費層單張定價表（取自 `2026-12-26-google-gemini-demolab-4-skills-eval.md`）。
-    2. 於本機 Windows 11 針對 `SanHsien/carl-3d-ppt` 實跑 `shoot.mjs`／`record.mjs` 冒煙測試：解開對 `$HOME/.claude/skills/gstack/` 的寫死依賴（改讀環境變數或本機 Playwright），並對照 `--use-angle=d3d11` 與預設 `swiftshader` 的截圖可用性、WebGL 穩定度與渲染耗時。
+    2. 於本機 Windows 11 針對 `SanHsien/carl-3d-ppt` 實跑 `shoot.mjs`／`record.mjs` 冒煙測試：以兩支腳本既有的工作目錄 Playwright 解析路徑實跑。對照 `--use-angle=d3d11` 與預設 `swiftshader` 的截圖可用性、WebGL 穩定度與渲染耗時，並記錄實際 WebGL renderer。[shoot.mjs](https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/scripts/shoot.mjs#L16-L29)／[record.mjs](https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/scripts/record.mjs#L37-L49)
     3. 將實測結果與必要補丁提交至 `SanHsien/carl-3d-ppt`（明載上游出處與修改點），並更新該 repo `ROADMAP.md` 對應項目。
   - **驗收標準（DoD）**：`docs/model-burn-rate-routing-matrix.md` 完成 §14 且 `python tools/verify_inbox.py`、`python tools/build_index.py --check` 皆 `[PASS]`；`SanHsien/carl-3d-ppt` 完成 Windows 11 冒煙實測並留存 D3D11 vs SwiftShader 實測證據。
 - [ ] **`T-20261227-07`**｜**[優先級：中]** 拆解 `dextune/mov2rig` 純 `MIT` 核心解算器與 `GPL-3.0-or-later` Blender adapter 授權邊界，並評估與 Live2D 圖層拆分設計併入 `SanHsien/voxavatar` 之可行性
   - **目標範圍**：`SanHsien/voxavatar`（新增設計／授權評估筆記，如 `docs/motion-and-expression-bridge-eval.md`）或本庫 `docs/`；跨參照 `notes/2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval.md`
   - **具體做法**：
-    1. 檢視 `dextune/mov2rig` 的 `LICENSES/` 與程式相依邊界，確認僅採 `MIT` 核心解算器（`solve.py`／`pipeline.py` 與 `.npz` 動作輸出）而不引用任何 `GPL-3.0-or-later` Blender adapter 程式碼時，授權是否完全潔淨可與 `SanHsien/voxavatar`（VRM 桌面角色）相容。
+    1. 檢視 `dextune/mov2rig` 的授權與相依邊界。以 MIT 的 `scripts/solve.py` 解算器及 `scripts/motion.py` 動作封存介面為起點，評估使用自有或已獲授權的 `.npz` 資料接入 `SanHsien/voxavatar` 的可行性。分別盤點 MIT 通知、實際相依套件與素材授權，並將 `scripts/retarget.py` 列為 GPL-3.0-or-later 隔離項目。[授權範圍](https://github.com/dextune/mov2rig/blob/281a6af68d2d57ccc6634e59f1d495ce6e43113b/docs/licensing.md)／[動作交換格式](https://github.com/dextune/mov2rig/blob/281a6af68d2d57ccc6634e59f1d495ce6e43113b/references/interchange.md)
     2. 評估 `mov2rig` 純 `MIT` 輸出之骨骼關節資料對應至 VRM 人形骨架（Humanoid Bone Mapping）的轉換規格，並整合 `2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval` 的分層表情／口型驅動設計，產出 `voxavatar` 動作與表情擴充可行性筆記（若需動手實作再拆子任務）。
     3. 明確列出授權隔離紅線（不混入 GPL adapter 原始碼、不複製未授權示範素材）與上游出處致謝。
   - **驗收標準（DoD）**：完成純 `MIT` 核心邊界查證與 VRM 對應設計筆記，明確給出「可採納介面／嚴禁碰觸之 GPL 檔清單／下一步是否立項」結論，無授權污染。
```

審前 SHA-256 與指定值相符。已提供 7 項可套用更正，已審完的範圍通過。

1. **原始來源**　不在本次範圍。
2. **核心事實**　已核對 Astra 費率、媒體限制與逾期行為。網頁搜尋回傳 429，公告跑分、Preparedness 與 Google 原始定價未能重核，`facts` 留待補審。[OpenAI API 定價](https://developers.openai.com/api/docs/pricing)
3. **證據**　GoodCase v2 的音畫閉環與提前 8 秒的判定屬專案作者紀錄。掃描筆數來自筆記作者的本機掃描。[GoodCase v2 專案紀錄](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)
4. **任務影響**　當日路由矩陣止於 §13。Windows fork 已優先載入工作目錄的 Playwright，實機冒煙仍待驗收。`voxavatar` 當日已有 VRM 相容性矩陣，兩庫均查無待辦所列的動作與表情評估稿。[Windows 路線圖](https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/ROADMAP.md)／[VRM 相容性矩陣](https://github.com/SanHsien/voxavatar/blob/8e465421440fa2e0ad5882bd696f1d05038b68ff/docs/VRM_VRMA_COMPATIBILITY.md)

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 7,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "三篇文章共同證成音視與 3D 自審閉環，對照圖證實標題提前 8 秒。",
      "problem": "筆記列的是不同類型的個案。閉環實作與 8 秒差值的可追溯證據來自 GoodCase v2 的專案作者紀錄。",
      "evidence": "https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76",
      "fix": "把閉環結論限於可追溯的案例，並將 8 秒差值標明為作者紀錄。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "API 輸入逾 272K 會觸發全請求倍價。",
      "problem": "整筆適用長上下文費率。輸出從每百萬 tokens 40 美元升至 60 美元，倍率為 1.5。",
      "evidence": "https://developers.openai.com/api/docs/pricing#text-tokens",
      "fix": "明列輸入與快取相關單價為 2 倍、輸出為 1.5 倍。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "GPT-6.2 Astra 的 API Fast 是 3 倍，6.3 Astra 降為 2 倍。",
      "problem": "兩代 Fast 都是 Standard 的 2 倍。3 倍是 6.2 Astra 的 Ultrafast 促銷倍率。",
      "evidence": "https://developers.openai.com/api/docs/models/gpt-6.2-astra",
      "fix": "修正規格摘要與費率表，分清 Fast 和 Ultrafast。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "單圖與單段音訊均以 50 MiB data URL 為上限。",
      "problem": "影格按編碼前大小計算，音訊按完整 data URL 計算。兩種媒體還涉及每筆請求 64 MiB 的解碼後音訊上限。",
      "evidence": "https://developers.openai.com/api/docs/guides/tools-video-understanding#read-video-in-your-app",
      "fix": "分列影格、音訊 URL 與整筆請求的限制，補明重送資料及解碼後音訊的計算方式。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "Persistent Mode 一超時就回傳 incomplete。",
      "problem": "已開始的步驟可以在期限後完成。文件明定在下一步開始前耗盡時間時回傳 incomplete。",
      "evidence": "https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline",
      "fix": "補上逾期行為及 reasoning_deadline_exceeded 原因碼。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "Windows fork 需先解除 gstack 硬編碼依賴，才能改用本機 Playwright。",
      "problem": "筆記當日的 fork 已優先從目前工作目錄解析 Playwright，gstack 是備援。",
      "evidence": "https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/scripts/shoot.mjs#L16-L29",
      "fix": "沿用現有解析路徑實跑，比較 D3D11 與 SwiftShader 並記錄實際 renderer。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "MOV2RIG 的 pipeline.py 是 MIT 核心解算器的一部分。",
      "problem": "該檔位於嘻哈舞蹈示範目錄。核心解算、動作封存與 GPL Blender 轉接各有對應腳本。",
      "evidence": "https://github.com/dextune/mov2rig/blob/281a6af68d2d57ccc6634e59f1d495ce6e43113b/docs/licensing.md",
      "fix": "標明示範檔路徑，改以 solve.py 與 motion.py 為評估起點，並列出 GPL 隔離項目。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261227-02",
      "file": "docs/model-burn-rate-routing-matrix.md",
      "issue": "當日止於 §13。預定 §14 的 Astra 條目受長上下文輸出倍率、Fast 與 Ultrafast 區別、媒體上限及逾期語義更正影響。"
    },
    {
      "task": "T-20261227-02",
      "file": "SanHsien/carl-3d-ppt/ROADMAP.md",
      "issue": "既有路線圖已將 Windows 路徑修補列為完成，瀏覽器冒煙仍待驗收。待辦應沿用既有 Playwright 解析路徑測量兩種渲染後端。"
    },
    {
      "task": "T-20261227-07",
      "file": "docs/motion-and-expression-bridge-eval.md",
      "issue": "當日查無預定產出。評估稿的程式採用範圍應以解算與動作封存介面為準，分別記錄 GPL 轉接器、相依套件及素材授權。"
    }
  ]
}
```
