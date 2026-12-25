---
id: "2026-12-26-google-gemini-demolab-4-skills-eval"
title: "Google Gemini DemoLab（google-gemini/demolab）評估：4 大官方 Demo 技能拆解、安全掃描、Nano Banana 3 官方定價與混裝衝突警示"
source_url: "https://www.threads.com/@poyuanhsiao/post/DhW9_oyEkAy"
source_urls:
  - "https://www.threads.com/@poyuanhsiao/post/DhW9_oyEkAy"
  - "https://www.threads.com/share/G6p1BFXpJ"
  - "https://github.com/google-gemini/demolab"
  - "https://www.youtube.com/watch?v=SMQQuLLRCVw"
  - "https://aistudio.google.com/docs/pricing"
source_platform: "Threads / YouTube / GitHub (google-gemini)"
author: "Po Yuan (@poyuanhsiao) / 菲莉 AI 快報 / Google Gemini"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 5
source_review_note: "2026-12-26 透過未登入瀏覽器讀取主貼文（DhW9_oyEkAy，2.6 萬瀏覽／190 讚／6 回覆／19 轉發／381 分享）、YouTube 連結預覽縮圖與 5/6 則回覆（捲動查看第 6 則時遇無關閉鈕登入彈窗而停止）；並透過 yt-dlp 擷取 YouTube SMQQuLLRCVw（6:31，官方中文字幕 538 行，畫面未逐幀觀看）、直連 GitHub API 查驗 google-gemini/demolab@19edd06、執行 verify_agent_skill_pack_safety.py --pack 靜態掃描（PASS）與腳本審閱，以及核對 aistudio.google.com/docs/pricing 官方價格。"
status: archived
cluster: 2
cluster_role: "官方Demo技能庫"
short_title: "Gemini DemoLab四技能評估"
tags:
  - google-gemini
  - demolab
  - agent-skills
  - frontend-design
  - deep-research
  - nano-banana-3
  - parallax
  - research-visuals
---

# Google Gemini DemoLab（`google-gemini/demolab`）評估

- **來源貼文**：[Threads `@poyuanhsiao`（`DhW9_oyEkAy`）](https://www.threads.com/@poyuanhsiao/post/DhW9_oyEkAy)（原短網址 [`threads.com/share/G6p1BFXpJ`](https://www.threads.com/share/G6p1BFXpJ)；`2.6 萬` 瀏覽／`190` 讚／`6` 回覆／`19` 轉發／`381` 分享）
- **伴隨影片**：[`菲莉 AI 快報` — `SMQQuLLRCVw`](https://www.youtube.com/watch?v=SMQQuLLRCVw)（`2026-12-25`，`6:31`，`1,256` 觀看；已擷取官方 `zh` 字幕 `538` 行）
- **官方倉庫**：[`google-gemini/demolab`](https://github.com/google-gemini/demolab)（`10,069` stars、`631` forks、`10` open issues、**`Apache-2.0`**、plugin `v1.3.0`、HEAD `19edd061dae1c4d792928177b7b8a16f0de8e7b6`、建倉 `2026-10-20`、最近推送 `2026-12-24`；官方聲明非正式支援產品）
- **定價核對**：[Google AI Studio 定價頁](https://aistudio.google.com/docs/pricing)（`2026-12-26` 直連核對）
- **分析日期**：`2026-12-26`
- **當前狀態**：`⚪ 已封存 (Archived)`（高品質官方開源技能庫、靜態掃描 `PASS`；但目前本機已有相近前端與研究流程且兩項視覺技能依賴付費 `GEMINI_API_KEY`，暫不全域混裝，僅歸檔留作按需選用參考）
- **相關交叉參照**：
  - [`docs/agent-skills-curation-and-context-budget-spec.md`](../docs/agent-skills-curation-and-context-budget-spec.md)（Level 1/2/3 上下文預算與避免多技能描述衝突）
  - [`docs/claude-code-domain-skill-packs-and-mcp-audit.md`](../docs/claude-code-domain-skill-packs-and-mcp-audit.md)（同類前端／領域技能包盤點）
  - [`notes/2026-12-19-kopp-7-ai-hero-section-patterns-eval.md`](2026-12-19-kopp-7-ai-hero-section-patterns-eval.md)（前端 Hero 區塊模式評估）

---

## 0. 原始資料盤點與星數時間差

- **貼文與 YouTube 影片逐字稿**：貼文導流至 `菲莉 AI 快報` 6 分半解說片（官方中文字幕全讀）。影片提及「兩個月破 9,300 星」（貼文標題寫 8,800 星、`@meta.ai` 寫 9,600+ 星，而 `2026-12-26` GitHub API 實查已達 **`10,069` stars**），屬短時間內快速爬升的正常時間差。
- **YouTube 預覽縮圖（`1/1` 張）**：左右對比舊版 AI 味模板（「賦能未來」紫藍卡片）與 Nano Banana 視覺化質感，標示「免費開源、Google 開源 4 大神級 Skill」。
- **社群留言（`5/6` 則已讀；第 6 則受登入彈窗阻擋）**：2 則 `@meta.ai` 問答（其中回覆內容與官方 README 基本吻合，但仍以 GitHub 一手檔為準）、1 則提問 `@afagaming.tw`：「視差效果支援手機嗎」（**註**：`nano-banana-parallax` 規範明確包含 `390x844` 手機截圖視覺檢查，並於 `pointer: coarse` 關閉游標視差）。

---

## 1. 四大核心 Skills 一手原始碼拆解（HEAD `19edd06`）

倉庫內含 `.agents/`、`.claude-plugin/`、`.codex-plugin/`、`.cursor-plugin/` 多平台外掛設定（亦支援 `agy plugin install` 與 `npx skills add`／`npx ctx7 skills install` 單裝），**無任何執行期後門或遠端安裝腳本**：

| Skill | 行數／附帶腳本 | 核心機制與工程亮點 | 外部依賴與費用 |
| --- | --- | --- | --- |
| **`deep-research`** | `SKILL.md` 21 行（純規則） | 拆 3–5 子題平行派 `research`（或 `browser`）子代理，限 8–12 步、卡住即取消防拖延、要求核對一手來源、強制輸出 `Unresolved` 段；`9bef797`（12/21）已改為配合使用者語言輸出（英文維持 STE） | 無額外依賴，僅消耗原本模型 Token |
| **`gemini-frontend-design`** | `SKILL.md` 245 行（純規則） | 針對 Gemini 4 調校的反「紫藍漸層＋米色陶土」規範：最多 2 種字型（數字用 `tabular-nums` 禁第 3 種等寬字）、內文最多 3 級字級、禁 eyebrow／無互動標籤徽章／巢狀卡片／`transition: all`／em-dash；工具／文件／儀表板直開內容免 Hero 橫幅；強制桌機＋`390×844` 手機實截圖複核 | 無額外依賴，僅消耗原本模型 Token |
| **`nano-banana-parallax`** | `SKILL.md` 459 行 + `layer_pipeline.mjs`（743 行）+ `qa_capture.mjs`（358 行） | 5–6 幕 4K（`3840×2160`）三層（`z-scene`／`z-mid`／`z-near`）2.5D 視差敘事靜態站：利用原生透明 RGBA、Z 序夾層封面大標、`clip-path` 單向轉場；內建 **Playwright 自動截 `1440×900`／`1366×768`／`390×844`／`reducedMotion=1`／轉場邊界** 並跑 **WCAG 2.1 像素級對比度 QA**（中位數 ≥4.5:1／大字 ≥3.0:1、底 30% 最後一行檢查、`bg_std` 雜亂背景警示） | **Node ≥ 22**、`@google/genai ^3.8.0`、`playwright ^1.52.0`、`sharp ^0.35.6`＋**付費版 `GEMINI_API_KEY`**（成品靜態站零執行期 API 呼叫） |
| **`research-visuals`** | `SKILL.md` 30 行 + `nb3.py`（161 行 stdlib）+ `nano-banana-3.md` | 搭配 `deep-research` 的減法視覺化路由：表格留原生 Markdown/HTML；數據圖／流程圖強制獨立 HTML/SVG 2x 渲染（禁 matplotlib 與 AI 亂寫數字）；僅剖面圖／科學插畫走無字透明 Nano Banana 3＋HTML 標註線。**無金鑰時自動全部退回純 HTML/SVG `code` 模式** | `nb3.py` 僅需 Python 3 stdlib；呼叫 `gemini-nano-banana-3` 時需**付費版 `GEMINI_API_KEY`** |

---

## 2. 安全掃描與官方價格／論證核驗（CQR）

- **靜態安全掃描（`verify_agent_skill_pack_safety.py --pack`）**：**`PASS`（掃 37 檔，`FAIL 0`、`REVIEW 1`、`UNSCANNED 0`）**；唯一 `REVIEW [DYNAMIC-EXEC]` 為 `.git/hooks/pre-receive.sample` 預設範本。另對全部 `.mjs`／`.py` 檢索 `child_process`、`subprocess`、`eval(`、`new Function` 皆為 **0 筆**，僅透過環境變數讀取 `GEMINI_API_KEY`／`GOOGLE_API_KEY`。
- **Nano Banana 3 官方定價一手核對（`aistudio.google.com/docs/pricing`）**：
  - 免費層：**`Not available`**（確認須付費層 API Key，與影片提醒一致）。
  - 付費層：文字／思考 `$7.50 / M` tokens、圖片 `$30.00 / M` tokens，官方換算每張約 **`$0.0336`（1K）**、**`$0.0504`（2K）**、**`$0.113`（4K）**、**`$0.3402`（8K）**（影片所稱「1K 約 3 美分、4K 約 11 美分」屬實）。
- **CQR 證據邊界**：
  - **官方盲測勝率僅供參考**：README 所列 `deep-research` `>90%`、`gemini-frontend-design` `67%`（對無技能）／`75%`（對熱門第三方技能）、`research-visuals` `78/80 = 97.5%`（對 Mermaid）與 DeepSearchQA `5/5`，**皆為官方內部自測，未公開評測題集與完整 prompt**；影片提及的「五模型重設計 Google 文件」第三方實測亦未在 README 附連結，本次未獨立重現。
  - **影片引用之 Muzli 實戰個案**（搜尋核對確有 `muz.li` 文章）：柴燒酸種麵包坊 *Salt & Ember* 約 49 分鐘、18 張圖生圖費約 `$2.36`（未含 coding agent 本身 Token 費用）。

---

## 3. 啟發與適用性評估

- **值得採納的做法（按需取用，切忌全域混裝）**：
  1. **`qa_capture.mjs` ＋ `layer_pipeline.mjs check-contrast` 的像素級 QA 設計**：可直接當作本機前端驗收標準參考——把「主觀好看」拆成 `1440×900`／`1366×768`／`390×844`／轉場邊界截圖與 WCAG 像素對比度／最後一行 clearance 數值閘門。
  2. **`research-visuals` 的「減法＋純 HTML/SVG 降級」原則**：數字與表格不交給生圖模型，無付費金鑰時全走零成本 HTML/SVG；且 `nb3.py` 展現了純 stdlib 呼叫 `v1beta/interactions`（`Api-Revision: 2026-05-20`）的乾淨範本。
  3. **`deep-research` 的 21 行極簡結構**：限制子代理步數（8–12）、卡住即砍、強制 `Unresolved` 段，極省 Level 2 context。
- **不適用 / 風險提醒**：
  - **切勿同時全域啟用多套前端設計 Skill**（如同時載入 `gemini-frontend-design`、`frontend-design`、`huashu-design` 或 `ui-ux-pro-max`），否則互相衝突的版面／留白／字級指令會使模型輸出劣化並浪費 Level 1 預算。
  - `nano-banana-parallax` 與 `research-visuals` 生圖模式會動用付費 API，依本機安全規範每次呼叫動到錢的金鑰皆須維護者當次同意（經 `agent_secrets.py run`）。
  - README 明載非 Google 正式支援產品，且不在漏洞獎勵計畫內。

---

## 4. 歸檔決議

- **維持 `archived`**：確認為安全乾淨且工程品質極高的 `Apache-2.0` 官方技能庫；惟是否導入 `deep-research`／`gemini-frontend-design`／`research-visuals`（或僅取用其 Playwright 像素對比 QA 腳本）屬維護者偏好與全域技能治理決策，不擅自修改本機設定或建立無授權待辦。若後續需於單一展示專案試用，建議採單獨專案安裝而非全域混裝。
