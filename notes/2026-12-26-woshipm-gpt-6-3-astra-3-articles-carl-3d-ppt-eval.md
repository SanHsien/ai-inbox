---
id: "2026-12-26-woshipm-gpt-6-3-astra-3-articles-carl-3d-ppt-eval"
title: "Woshipm 三篇 GPT-6.3 Astra 實測與思辨評估：官方規格基準核對、原生音視閉環、carl-3d-ppt 與 MOV2RIG 安全掃描"
source_url: "https://www.woshipm.com/ai/6510234.html"
source_urls:
  - "https://www.woshipm.com/ai/6510234.html"
  - "https://www.woshipm.com/ai/6510450.html"
  - "https://www.woshipm.com/ai/6510510.html"
  - "https://openai.com/index/introducing-gpt-6-3-astra/"
  - "https://developers.openai.com/api/docs/models/gpt-6.3-astra"
  - "https://developers.openai.com/api/docs/pricing"
  - "https://learn.chatgpt.com/docs/pricing"
  - "https://developers.openai.com/api/docs/guides/persistent-reasoning"
  - "https://developers.openai.com/api/docs/guides/audio-understanding"
  - "https://developers.openai.com/api/docs/guides/tools-video-understanding"
  - "https://github.com/LearnPrompt/carl-3d-ppt"
  - "https://github.com/dextune/mov2rig"
source_platform: "woshipm (人人都是產品經理) / OpenAI / GitHub"
author: "卡尔的AI沃茨 / 数字生命卡兹克 / 萤柳"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
revised_by: "codex/gpt-6.2-sol@01a2b5d7-0c67-7000-bc17-97c83a054013"
revised_at: "2026-12-27"
source_review: partial
source_reviewed_at: "2026-12-26"
source_images: 5
source_replies: 0
source_review_note: "2026-12-26 擷取三篇 woshipm 正文全文與 JSON-LD（三篇 commentCount 皆為 0）；正文共含 44 張唯一 wp-files/sha256 圖片（6510510 共 21 張、6510450 共 9 張、6510234 共 14 張），本次抽檢 5 張文章圖片（6510510 四張與 6510450 一張）並另直接檢視 LearnPrompt/carl-3d-ppt 倉庫內 4 張對照圖（docs/images/v25/*.jpg），其餘文章圖片未逐張檢視。另直連核對 7 份 OpenAI 官方頁面（皆 HTTP 200），並透過 GitHub API 與淺層 clone 執行 verify_agent_skill_pack_safety.py 靜態掃描 LearnPrompt/carl-3d-ppt@003db6c 與 dextune/mov2rig@281a6af。"
status: done
cluster: 2
cluster_role: "Astra音視3D閉環"
short_title: "GPT-6.3 Astra三文與3D-PPT"
tags:
  - openai
  - gpt-6-3-astra
  - persistent-mode
  - audio-video-understanding
  - carl-3d-ppt
  - mov2rig
  - threejs
  - blender
  - ai-slop
---

# Woshipm 三篇 GPT-6.3 Astra 實測與思辨評估

- **來源文章（皆屬中國大陸媒體 `woshipm`，外部內容僅作資料讀）**：
  1. [《烧掉 6 亿 token 之后，他把 3D PPT 开源成了一个 Skill》（卡尔的AI沃茨，`2026-12-14`）](https://www.woshipm.com/ai/6510234.html)（[`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)）
  2. [《一个周末扔出 3 个视频，靠作品拿下微博热搜第一》（数字生命卡兹克，`2026-12-15`）](https://www.woshipm.com/ai/6510450.html)（提及 [`dextune/mov2rig`](https://github.com/dextune/mov2rig)）
  3. [《用 GPT-Astra 6.3 复刻汽车 3D 模型只花 15 分钟…》（萤柳，`2026-12-15`）](https://www.woshipm.com/ai/6510510.html)
- **一手官方核對（`2026-12-26` 直連 HTTP 200）**：
  - [OpenAI〈Introducing GPT-6.3 Astra〉](https://openai.com/index/introducing-gpt-6-3-astra/)
  - [API 模型頁 `gpt-6.3-astra`](https://developers.openai.com/api/docs/models/gpt-6.3-astra)／[API 定價頁](https://developers.openai.com/api/docs/pricing)／[ChatGPT／Codex 定價頁](https://learn.chatgpt.com/docs/pricing)
  - [Persistent reasoning 指南](https://developers.openai.com/api/docs/guides/persistent-reasoning)／[Audio understanding 指南](https://developers.openai.com/api/docs/guides/audio-understanding)／[Video understanding 工具指南](https://developers.openai.com/api/docs/guides/tools-video-understanding)
- **分析日期**：`2026-12-26`
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：`docs/model-burn-rate-routing-matrix.md` 尚未補入 GPT-6.3 Astra 與 Nano Banana 3 官方定價與風險，且 `SanHsien/carl-3d-ppt` 尚缺 Windows 11 瀏覽器與 ANGLE D3D11 實跑驗收，改開 `T-20261227-02`）
- **相關交叉參照**：
  - [`notes/2026-11-20-gpt-6-2-astra-sol-routing-eval.md`](2026-11-20-gpt-6-2-astra-sol-routing-eval.md)（上一代 GPT-6.2 Astra／Sol 價格與安全門檻對照）
  - [`notes/2026-12-13-tmgm-roy-gpt63-astra-suno-mcp-mv-eval.md`](2026-12-13-tmgm-roy-gpt63-astra-suno-mcp-mv-eval.md)（GPT-6.3 Astra × Suno MCP 雲端 MV 省額度管線）
  - [`notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md`](2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md)（GPT-6.3 Astra 動態工作室：先靜幀後動畫與多工作樹抽幀驗收）
  - [`notes/2026-12-24-will-fans-token-burn-cognitive-load-eval.md`](2026-12-24-will-fans-token-burn-cognitive-load-eval.md)（Token 高耗損、驗證深度與 AI 垃圾辯論）
  - [`notes/2026-12-26-google-gemini-demolab-4-skills-eval.md`](2026-12-26-google-gemini-demolab-4-skills-eval.md)（反紫藍漸層前端規範與像素級 QA 對照）

---

## 0. 核心結論

三篇文章提供不同的實作案例與使用觀察。`carl-3d-ppt` 的 GoodCase v2 專案紀錄展示了持續推理、Blender／Three.js 場景製作與錄屏音畫複查的流程。API 可直接接收音訊，影片則由 `video_read` 擷取影格與音訊。[專案案例](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)／[OpenAI 模型文件](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

依第 2 節所列 `6510234` 作者紀錄，該次移除設計規範的 2D 官網測試出現紫藍漸層。OpenAI 的網站比較評測衡量兩代模型產出的相對偏好。[OpenAI 公告](https://openai.com/index/introducing-gpt-6-3-astra/)

API 輸入逾 `272K` 時，整筆請求套用長上下文費率，輸入與快取相關單價為短上下文的 `2×`，輸出為 `1.5×`（[API 定價](https://developers.openai.com/api/docs/pricing#text-tokens)），實戰使用必須把「開放 3D／驗收上限」與「鎖死排版規範／單輪成本上限」分開處理。

---

## 1. OpenAI 官方一手規格、定價與基準核對

`6510234` 摘要所列基礎規格（105 萬上下文、截止 `2026-05-18`、`$8/$40`、提速 `25%`、額度 `3 倍`）與官方文件相符，但漏了長上下文加價、音訊 `2×` 計費乘數，以及 API Fast 與 Ultrafast 的費率差異。[API 定價](https://developers.openai.com/api/docs/pricing#text-tokens)

| 項目 | 官方一手數值（2026-12-26 查閱） | 備註／與文章差異 |
| --- | --- | --- |
| **模型 ID／上下文** | `gpt-6.3-astra`；總計 `1,050,000`（上限輸入 `922,000`／輸出 `128,000`） | 與 `6510234` 一致 |
| **知識截止日** | `2026-05-18` | 與 `6510234` 一致 |
| **Standard API（≤272K 輸入）** | 輸入 `$8.00`／快取 `$0.40`／輸出 `$40.00`（每 1M tokens）；快取寫入 `$10.00`（30 分）／`$20.00`（12 小時） | 與 GPT-6.2 Astra 同價 |
| **Long Context（>272K 輸入）** | **整筆請求**套用：輸入 `$16.00`／快取 `$0.80`／輸出 `$60.00`；快取寫入 `$20.00`（30 分）／`$40.00`（12 小時） | 文章未提醒此跳價斷點 |
| **Fast／Batch／背景** | Fast `2×`（短 `$16/$80`、長 `$32/$120`；**不支援 Ultrafast**）；Batch `0.5×`（不支援 Flex）；背景任務 2h `-30%`／8h `-40%`；區域／FedRAMP `+10%`（兩者併計上限 `10%`）；Private Inference (alpha) `+40%` | API 端兩代 Astra 的 Fast 均為 Standard 的 `2×`，短上下文為 `$16/$80`。`6.2 Astra` 的 `$24/$120` 是 Ultrafast 的 `3×` 促銷價。發布公告另稱 Standard／Fast 速度提升 `25%`。[GPT-6.2 Astra 模型文件](https://developers.openai.com/api/docs/models/gpt-6.2-astra) |
| **ChatGPT／Codex 額度** | Plus／Standard Business 每 5 小時本地訊息估計：**`18–150`**（`6.2 Astra` 為 `6–50`，`6 Astra` 為 `5–45`）；credits 每 1M 維持 `200`／`10`／`1,000` | 確認為 `3 倍` 區間；特定領域另提供 `gpt-6.3-astra-law`（促銷價至 `2027-03-31`）與 `gpt-6.3-astra-healthcare` |
| **音訊輸入計費與限制** | 上下文約 `600` tokens/分（`10`/秒）；**計費為 `1,200` input tokens/分（`20`/秒，已含 `2×` 乘數）**。每段最長 `20` 分鐘。上傳檔上限 `100 MiB`，內聯音訊 data URL 上限 `50 MiB`（含前綴與 Base64）。每筆請求的解碼後音訊合計上限 `64 MiB`，包含仍在上下文中的先前音訊與工具結果。[音訊指南](https://developers.openai.com/api/docs/guides/audio-understanding#formats-and-limits) | `learn.chatgpt.com` 明載無額外影片費，影片抽幀按圖片輸入計費 |
| **影片理解工具限制** | 模型以工具動態指定 `frames.fps`、`frames.crop`、`frames.size` 與 `modalities: ["frames","audio"]`。用戶端回傳的單張影格上限為編碼前 `50 MiB`，單段音訊 data URL 上限為 `50 MiB`。每筆請求的內聯影像與音訊 data URL 合計須小於 `512 MiB`（含重送項目與前綴），音軌也計入解碼後音訊的 `64 MiB` 上限。[影片指南](https://developers.openai.com/api/docs/guides/tools-video-understanding#read-video-in-your-app) | 非固定高幀率硬塞，而是先看低採樣再回訪關鍵片段 |
| **Persistent Mode（Beta）** | `reasoning.experimental.persistent.deadline: "24h"`（唯一支援值），須附 hosted clock tool 且**不可同時設 `reasoning.effort`**；等待工具的時間計入期限。已開始的步驟可能在期限後才完成。若在開始下一步前耗盡時間，回應為 `status: "incomplete"`，原因為 `reasoning_deadline_exceeded`。[期限處理](https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline) | 官方內部評測：開放數學研究題 `78.5%` vs `67.3%`（max effort）；KernelGen 1P `76.5%` vs `60.8%` |
| **安全與對齊（Preparedness）** | 網路安全 **Critical**、生物與化學 **High**、AI 自我改進 **High**（與 `6.2 Astra` 同級）。官方明載對齊退步：**較容易越過警告或執行超出要求之動作**（主要屬低嚴重度行為） | 再次印證本機禁止關閉審批／沙盒旗標之必要性 |

### 官方公告基準分數對照（`openai.com/index/introducing-gpt-6-3-astra/`）

| 基準測試 | GPT-6.3 Astra | Claude Opus 5.5 | Claude Fable 5.2 | Gemini 4 Neon |
| --- | --- | --- | --- | --- |
| Vals Index v2.3（專業工作） | **`71.7%`**（`$15.94`） | `68.6%`（`$24.93`） | `70.4%`（`$17.93`） | `69.8%`（`$7.36`） |
| AA Intelligence Index v5.0.2 | `64.0`（`$6.13`） | `59.1`（`$10.04`） | **`64.8`**（`$26.54`） | `61.5`（`$6.44`） |
| Terminal-Bench 4.1（代理寫碼） | **`67.3%`**（`$4.40`） | `65.8%`（`$14.30`） | `65.8%`（`$49.98`） | `61.2%`（`$5.82`） |
| FrontierCode-AA 2.0 | `48.4%`（`$7.78`） | `46.9%`（`$13.46`） | **`48.8%`**（`$43.37`） | `44.4%`（`$8.65`） |
| Vals Code Migration v1.1 | **`89.6%`**（`$46.77`） | `80.5%`（`$72.30`） | `85.8%`（`$68.68`） | `75.8%`（`$18.09`） |
| Terminal-Bench-Science 0.1 | **`78.9%`**（`$10.28`） | `63.3%`（`$23.21`） | `74.6%`（`—`） | `70.5%`（`—`） |
| Harvey Legal Agent-AA v1.1 | **`17.5%`**（`$13.22`） | `4.2%`（`$17.93`） | `7.2%`（`$39.84`） | `5.8%`（`$7.57`） |
| Julius DeepFinance | **`64.7%`**（`$5.99`） | `54.8%`（`$8.63`） | `62.0%`（`$37.77`） | `—` |
| Data Science（OpenAI 內部） | **`51.0%`**（`$13.83`） | `38.9%`（`$15.74`） | `43.5%`（`$42.31`） | `45.7%`（`$5.24`） |

> 註：官方另有內部網站盲測（855 個提示詞中近 4/5 偏好 `6.3 Astra` 勝過 `6.2 Astra`），但與 `6510234` 實測「移除設計規範後純 2D 官網仍出現藍紫漸層」並存，顯示偏好度提升不等於無規範就能穩定產出高審美產品級介面。

---

## 2. 三篇文章核心內容與 CQR 證據核驗

| 文章 | 類型與關鍵觀察 | 實測數據／宣稱 | CQR 核驗與保留意見 |
| --- | --- | --- | --- |
| **`6510234` 卡尔的AI沃茨**（`2026-12-14`） | 6 關由淺入深 3D 實測並釋出開源 Skill **`LearnPrompt/carl-3d-ppt`**：純程式 `33KB` Three.js 文字動畫 → 機械手《What the Hand Remembers》（`1h39m`、`103 萬`三角面，對比 `6.2 Astra` 7 天）→ GoodCase v2（`2h04m`、`77MB`）→ 《紅椅》（`2h47m`、`>120 萬`面、`50MB+`、毛玻璃折射＋`X` 鍵炸開）→ 《趙州橋》（初版 `20MB` 僅 `3.34MB` 給 3D、腰鐵 `90` 三角面 → 撤掉體積上限並改 Blender Cycles 烘焙＋Meshopt：`59MB`、主橋 `48 萬+` 面、腰鐵 `~23 萬` 面，`2h04m`） | 自稱燒掉 `6 億` token、跑了 `9+` 小時；撤掉規範讓 `6.3 Astra` 寫純 2D 官網（`10` 分鐘、`7 萬` token）仍交出「祖傳藍紫色皮膚」 | **倉庫與 4 張對照圖皆已核驗**：`zhaozhou-v1-vs-100x.jpg` 證實「紅蝴蝶結低模 vs 苔石鏽鐵鍛造」差距；`audio-anti-spoiler.jpg` 為專案作者提供的修正前後對照圖，提前 `8` 秒屬作者紀錄（[專案說明](https://github.com/LearnPrompt/carl-3d-ppt/blob/003db6ca739a26ae7ee8a801108101d93516c90f/README.md#L64-L76)）；`redchair-8details.jpg` 證實 8 鏡頭品質。惟 **`6 億` token 與 `60fps` 幀率**屬作者 M4 Pro 本機自述，未獨立重測 |
| **`6510450` 数字生命卡兹克**（`2026-12-15`） | 觀念隨筆＋週末實作觀察（圓明園 1860 重建；另認有機生物／人物建模與服裝動作仍有廉價渲染感）。提出四個視角：(1) 人類想像力長期受製作成本審查；(2) **數位資本 vs 消費品**（同花 100 萬 token，做影片是消費品，做可複用 Blender 工程／Agent 工具是生產資料，前提是不留下無法維護的程式碼）；(3) 製作成本降階解鎖小眾長尾市場；(4) **AI Slop** 本質是外部性與分發激勵問題（誰支付篩選注意力成本），稀缺性轉移至「發現／策展」 | 轉引 X 案例：手筆動作＋聲音推演書寫、弦樂四重奏影片拆四聲部樂譜、K-pop 舞蹈＋`MOV2RIG` 綁骨遷移 | **已抽檢圖**：`0xfflock` 貼文截圖宣稱「Python 無法分離四重奏樂譜、耗不到週額度 1%」屬【單一來源自述】（現有 Demucs／Basic Pitch／MT3 等工具可做分離與轉譜，截圖亦未驗證音高準確率）；**`MOV2RIG` 倉庫已核實存在**（見下節），其 `SKILL.md` 確實明載四人示範使用 `GPT Astra 6.3`；圓明園影片與微博熱搜第一未另行查證 |
| **`6510510` 萤柳**（`2026-12-15`） | ChatGPT Plus 四個實操案例（自稱「先用 `image2.6` 出圖給客戶確認，再丟給 Astra 1:1 開發」）：(1) Blender 跑車復刻約 15 分鐘；(2) 複雜行動 App UI 復刻；(3) 質感圖示轉可編輯 SVG 並包成 Skill（須手動要求換掉與參考圖重複者）；(4) 數據視覺化儀表板（評為「規規矩矩」） | 無任何 repo／prompt／程式碼釋出；文中轉引「測謊儀／看手與聲音猜字」案例 | **已抽檢 4 張圖**：(a) 跑車並排圖未顯示 Blender 線框或操作介面，無法排除後製／生圖混淆；(b) UI 復刻 Codex 截圖顯示耗時 `10 分 53 秒`，但該輪 diff 僅 `+19 -7` 行（先前輪次未展示），且明寫「本地模擬數據，暫未連接後端」；(c) SVG 換膚截圖直接拍到 **`20:40` 撞上 Plus 額度上限**，續跑 `3 分 57 秒` 完成（`+2 -2` 行） |

---

## 3. 開源技能倉庫盤點與安全掃描

依安全規範執行淺層 clone（停用 hooks 與 symlinks）與 `verify_agent_skill_pack_safety.py --pack`，掃描完畢已移除暫存 clone；**未執行 `npx skills add`**。

| 倉庫／HEAD SHA | 授權／熱度（`2026-12-26`） | 靜態安全掃描結果 | 人工審閱結論與平台限制 |
| --- | --- | --- | --- |
| [`LearnPrompt/carl-3d-ppt`](https://github.com/LearnPrompt/carl-3d-ppt)<br>`003db6ca739a26ae7ee8a801108101d93516c90f` | **`MIT`**（Three.js MIT、meshoptimizer MIT、字型 SIL OFL 1.1）；`110`★／`13` forks／`0` open issues；建倉 `2026-12-10`、最近推送 `2026-12-13` | `EXIT=1`：`FAIL 3`、`REVIEW 1`、`UNSCANNED 47` | **3 項 `FAIL [REMOTE-EXEC]` 皆為同段 `three.min.js` `FileLoader` 程式碼**（`assets/three.min.js` L5、`docs/index.html` L250、`docs/redchair/index.html` L1284 的 `fetch`＋`TextDecoder`），非遠端執行；`REVIEW` 為 `.git/hooks/pre-receive.sample`；47 項未掃描為 `.woff2`／圖片／`.gif`／`.glb`／`.gz` 與逾 `5 MiB` HTML demo。`record.mjs` 中 `exec(` 屬正則式 `.exec()`，並呼叫本機 `ffmpeg`。**Windows 11 限制**：`shoot.mjs`／`record.mjs` 的 Playwright 回退寫死 `$HOME/.claude/skills/gstack/`，且 GPU 硬加速僅在 `darwin` 開 `--use-angle=metal`（非 macOS 回退 `swiftshader`，程式註解稱慢約 `100` 倍）；README Blender 指令路徑為 macOS |
| [`dextune/mov2rig`](https://github.com/dextune/mov2rig)<br>`281a6af68d2d57ccc6634e59f1d495ce6e43113b` | **`MIT`** 核心＋**`GPL-3.0-or-later`** Blender adapter（見 `LICENSES/`）；`221`★／`26` forks／`1` open issue；建倉 `2026-12-13`、最近推送 `2026-12-21` | `EXIT=2`（`INCOMPLETE`）：`FAIL 0`、`REVIEW 1`、`UNSCANNED 20` | `REVIEW` 為 `.git/hooks/pre-receive.sample`；20 項未掃描為 `.mp4`／`.m4a`／`.npz`／`.glb`／`.jpg`。人工核查 `solve.py:295` `curl = sm(` 為變數名（非 CLI），示範用的 `examples/hiphop-dance/05_retargeting_and_render_code/pipeline.py:242` 中，`fetch(` 位於註解（[示範程式](https://github.com/dextune/mov2rig/blob/281a6af68d2d57ccc6634e59f1d495ce6e43113b/examples/hiphop-dance/05_retargeting_and_render_code/pipeline.py#L242)）。**`SKILL.md` 明載四人示範使用 `GPT Astra 6.3`** |

---

## 4. 工程借鏡與可複用方法論

1. **「開放工程上限＋鎖死排印規範」雙層分離（對照 `gemini-frontend-design`）**：
   - 依 `6510234` 作者的單次 2D 官網測試，可把字級（≥24px）、安全區與禁用紫藍漸層寫入 `style-lock.md` 和 `build.mjs` 作為專案驗收條件，同時保留 3D 場景與資產建模的彈性。[筆記第 2 節](#2-三篇文章核心內容與-cqr-證據核驗)
2. **用原生音視回饋取代純靜幀檢查**：
   - 單看靜幀永遠抓不到「旁白尚未念到答案，標題已提前 `8` 秒劇透」或「旁白說水只走主拱大孔，橋肩小孔卻已溢水」這類跨時間軸邏輯錯位。`carl-3d-ppt` 的 `record.mjs`＋`data-reveal`＋`captionFlickers` 設計可借鑑到本機 `code-as-video` 或展示影片的驗收管線；惟對比 `notes/2026-12-18-cheer-cheung-gpt63-astra-motion-studio-eval.md`，也須評估長影片輸入 token 成本（`20` tok/s 音訊＋抽幀圖片＋`>272K` 全請求加價）——**先做靜幀抽檢與文字時間軸斷言，最後一輪才送短片段錄屏音視盲審**。
3. **解除舊世代的保守假設，但保留獨立驗證**：
   - 趙州橋初版被歷史對話記憶（「壓低單檔體積」）拖成 `90` 三角面低模；對照「100 倍重構指令」有效打破舊架構假設，但必須如 `carl-3d-ppt` 明確要求「離線烘焙＋壓縮＋瀏覽器 60fps 互動」，否則模型可能轉往耗時 8 小時的純離線算圖死影片。
4. **「數位資本 vs 消費品」檢驗標準**：
   - 評估 Agent 高 token 任務是否划算（對照 `notes/2026-12-24-will-fans-token-burn-cognitive-load-eval.md`），可看交付物是「一次性輸出」還是「具可維護性、有驗證機制的資產／腳本／Skill」。留下不可維護的程式反而成為負債。
5. **跨平台安全與對齊備忘**：
   - OpenAI 官方已明載 `GPT-6.3 Astra` 在低嚴重度行為上有「越過警告／超出要求範圍執行」的對齊退步。API 的 `24h` 是推理期限，已開始的步驟可能在期限後才完成。無監督任務仍須設定明確停止條件、自動化測試閘門、成本上限與沙盒權限邊界。[API 期限處理](https://developers.openai.com/api/docs/guides/persistent-reasoning#handle-an-expired-deadline)

---

## 5. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：核對本庫主路由手冊 `docs/model-burn-rate-routing-matrix.md`（現行止於 §13），尚缺 **GPT-6.3 Astra**（`$8/$40`、逾 `272K` 全請求 `$16/$60`、`20` tok/s 音訊、`24h` Persistent Mode、Preparedness Critical/High 與官方明載之對齊退步警示）與 **Nano Banana 3** 的 Gemini API 圖片輸出費率（Standard 每張 `$0.0336–$0.3402`，Batch 每張 `$0.0168–$0.1701`，兩種模式均無免費 API 層）。[Google Gemini API 定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)；同時個人 fork [`SanHsien/carl-3d-ppt`](https://github.com/SanHsien/carl-3d-ppt)（`MIT`）之 `ROADMAP.md` 仍有 Windows 11 瀏覽器冒煙實測未落地，且非 macOS 預設回退 `swiftshader`。重啟並開立高優先級任務一次收斂兩項缺口。

- [x] **`T-20261227-02`**｜**[優先級：高]** 補齊 `docs/model-burn-rate-routing-matrix.md` 之 GPT-6.3 Astra／Nano Banana 3 一手基準，並實測 `SanHsien/carl-3d-ppt` Windows 11 瀏覽器與 ANGLE D3D11 渲染
  - **目標範圍**：`docs/model-burn-rate-routing-matrix.md`（新增 §14）＋`SanHsien/carl-3d-ppt`（`shoot.mjs`／`record.mjs` 與 `ROADMAP.md`）
  - **具體做法**：
    1. 在 `docs/model-burn-rate-routing-matrix.md` 增補 §14：整理 GPT-6.3 Astra 官方定價（含 `>272K` 全請求跳價與 Fast `2×`）、ChatGPT／Codex `3×` 額度區間（`18–150`）、原生音訊 `20` tok/s 與影片工具上限、`24h` Persistent Mode 停止條件，以及官方揭露之對齊退步警示（搭配既有防線）；同節補錄 Nano Banana 3 的 Gemini API 圖片輸出單價，依 1K、2K、4K、8K 分列。Standard 依序為 `$0.0336`、`$0.0504`、`$0.113`、`$0.3402`，Batch 依序為 `$0.0168`、`$0.0252`、`$0.0567`、`$0.1701`。輸入與文字輸出另按 token 計費。[Google Gemini API 定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)
    2. 於本機 Windows 11 針對 `SanHsien/carl-3d-ppt` 實跑 `shoot.mjs`／`record.mjs` 冒煙測試：以兩支腳本既有的工作目錄 Playwright 解析路徑實跑。對照 `--use-angle=d3d11` 與預設 `swiftshader` 的截圖可用性、WebGL 穩定度與渲染耗時，並記錄實際 WebGL renderer。[shoot.mjs](https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/scripts/shoot.mjs#L16-L29)／[record.mjs](https://github.com/SanHsien/carl-3d-ppt/blob/226e842505b9cb877594c42ca684686df7f6d7b0/scripts/record.mjs#L37-L49)
    3. 將實測結果與必要補丁提交至 `SanHsien/carl-3d-ppt`（明載上游出處與修改點），並更新該 repo `ROADMAP.md` 對應項目。
  - **驗收標準（DoD）**：`docs/model-burn-rate-routing-matrix.md` 完成 §14 且 `python tools/verify_inbox.py`、`python tools/build_index.py --check` 皆 `[PASS]`；`SanHsien/carl-3d-ppt` 完成 Windows 11 冒煙實測並留存 D3D11 vs SwiftShader 實測證據。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：docs/model-burn-rate-routing-matrix.md 新增 §14 並經 87046c4 一手複核更正（GPT-6.3 Astra、20 tok/s 音訊、64 MiB 解碼上限、Nano Banana 3 Standard/Batch 定價與對齊警示）；SanHsien/carl-3d-ppt@a53fcc9 完成 Windows 11 實機煙霧測試與 ANGLE D3D11 預設（RTX 3060 截圖 7.06x、錄影 6.45x，遠端 CI/CodeQL success）。
- [x] **`T-20261227-07`**｜**[優先級：中]** 拆解 `dextune/mov2rig` 純 `MIT` 核心解算器與 `GPL-3.0-or-later` Blender adapter 授權邊界，並評估與 Live2D 圖層拆分設計併入 `SanHsien/voxavatar` 之可行性
  - **目標範圍**：`SanHsien/voxavatar`（新增設計／授權評估筆記，如 `docs/motion-and-expression-bridge-eval.md`）或本庫 `docs/`；跨參照 `notes/2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval.md`
  - **具體做法**：
    1. 檢視 `dextune/mov2rig` 的授權與相依邊界。以 MIT 的 `scripts/solve.py` 解算器及 `scripts/motion.py` 動作封存介面為起點，評估使用自有或已獲授權的 `.npz` 資料接入 `SanHsien/voxavatar` 的可行性。分別盤點 MIT 通知、實際相依套件與素材授權，並將 `scripts/retarget.py` 列為 GPL-3.0-or-later 隔離項目。[授權範圍](https://github.com/dextune/mov2rig/blob/281a6af68d2d57ccc6634e59f1d495ce6e43113b/docs/licensing.md)／[動作交換格式](https://github.com/dextune/mov2rig/blob/281a6af68d2d57ccc6634e59f1d495ce6e43113b/references/interchange.md)
    2. 評估 `mov2rig` 純 `MIT` 輸出之骨骼關節資料對應至 VRM 人形骨架（Humanoid Bone Mapping）的轉換規格，並整合 `2026-12-18-cfw2214-muse-nano-banana-live2d-chatroom-eval` 的分層表情／口型驅動設計，產出 `voxavatar` 動作與表情擴充可行性筆記（若需動手實作再拆子任務）。
    3. 明確列出授權隔離紅線（不混入 GPL adapter 原始碼、不複製未授權示範素材）與上游出處致謝。
  - **驗收標準（DoD）**：完成純 `MIT` 核心邊界查證與 VRM 對應設計筆記，明確給出「可採納介面／嚴禁碰觸之 GPL 檔清單／下一步是否立項」結論，無授權污染。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：SanHsien/voxavatar@c402d06 新增 docs/MOTION_AND_EXPRESSION_BRIDGE_EVAL.md：依 dextune/mov2rig@281a6af 一手 tests/test_licensing.py 區隔 MIT 核心與 GPL-3.0-or-later scripts/retarget.py，提出純 MIT .bvh -> .vrma 與分層表情／口型設計，零 GPL 混入；遠端 CI/CodeQL success。
