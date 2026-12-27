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
revised_by: "codex/gpt-6.2-sol@01a2b5d7-0c6e-7d63-b588-4b23bd83100e"
revised_at: "2026-12-27"
source_review: partial
source_reviewed_at: "2026-12-26"
source_images: 1
source_replies: 5
source_review_note: "2026-12-26 透過未登入瀏覽器讀取主貼文（DhW9_oyEkAy，2.6 萬瀏覽／190 讚／6 回覆／19 轉發／381 分享）、YouTube 連結預覽縮圖與 5/6 則回覆（捲動查看第 6 則時遇無關閉鈕登入彈窗而停止）；並透過 yt-dlp 擷取 YouTube SMQQuLLRCVw（6:31，官方中文字幕 538 行，畫面未逐幀觀看）、直連 GitHub API 查驗 google-gemini/demolab@19edd06、執行 verify_agent_skill_pack_safety.py --pack 靜態掃描（PASS）與腳本審閱，以及核對 aistudio.google.com/docs/pricing 官方價格。"
status: done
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
- **當前狀態**：`🟡 待評估 (Pending)`（`2026-12-27` 跨 repo 重評重啟：維持不全域混裝前端 Skill，但將 `demolab` 與 `immersive-web-skills` 的零 API 金鑰實渲染視覺 QA 閘門抽成獨立檢核工具，開立 `T-20261227-03`）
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

倉庫內含 `.agents/`、`.claude-plugin/`、`.codex-plugin/`、`.cursor-plugin/` 多平台外掛設定（亦支援 `agy plugin install` 與 `npx skills add`／`npx ctx7 skills install` 單裝）。靜態安全掃描的結論限於該版受掃檔案。Parallax 安裝會下載 npm 相依套件與 Chromium。Research Visuals 的渲染範例使用 `--no-sandbox`，採用時須保留瀏覽器沙盒。[Parallax 安裝說明](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/SKILL.md#L172-L179)、[Research Visuals 渲染規則](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/SKILL.md#L19-L20)

| Skill | 行數／附帶腳本 | 核心機制與工程亮點 | 外部依賴與費用 |
| --- | --- | --- | --- |
| **`deep-research`** | `SKILL.md` 21 行（純規則） | 拆 3–5 子題平行派 `research`（或 `browser`）子代理，限 8–12 步、卡住即取消防拖延、要求核對一手來源、強制輸出 `Unresolved` 段；`9bef797`（12/21）已改為配合使用者語言輸出（英文維持 STE） | 無額外依賴，僅消耗原本模型 Token |
| **`gemini-frontend-design`** | `SKILL.md` 245 行（純規則） | 針對 Gemini 4 調校的反「紫藍漸層＋米色陶土」規範：最多 2 種字型（數字用 `tabular-nums` 禁第 3 種等寬字）、內文最多 3 級字級、禁 eyebrow／無互動標籤徽章／巢狀卡片／`transition: all`／em-dash；工具／文件／儀表板直開內容免 Hero 橫幅；強制桌機＋`390×844` 手機實截圖複核 | 無額外依賴，僅消耗原本模型 Token |
| **`nano-banana-parallax`** | `SKILL.md` 459 行 + `layer_pipeline.mjs`（743 行）+ `qa_capture.mjs`（358 行） | 5–6 幕 4K（`3840×2160`）三層（`z-scene`／`z-mid`／`z-near`）2.5D 視差敘事靜態站：利用原生透明 RGBA、Z 序夾層封面大標、`clip-path` 單向轉場；Playwright 截 `1440×900`、`1366×768`、`390×844`，並於 `1440×900` 追加轉場及減少動態影格。自動對比檢核限兩種桌機視窗的章節影格，使用 WCAG 2.1 門檻作像素抽樣（一般文字 `≥4.5:1`／大字 `≥3.0:1`），另依低分位、底部 `30%` 及背景亮度變異判定。[截圖與檢核範圍](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs#L263-L334)、[像素抽樣](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/layer_pipeline.mjs#L527-L579) | **Node ≥ 22**、`@google/genai ^3.8.0`、`playwright ^1.52.0`、`sharp ^0.35.6`。素材生成使用付費層 `GEMINI_API_KEY` 或 `GOOGLE_API_KEY`。QA 可用本機素材，交付的靜態站在執行期零 API 呼叫。[生成入口](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/layer_pipeline.mjs#L97-L119) |
| **`research-visuals`** | `SKILL.md` 30 行 + `nb3.py`（161 行 stdlib）+ `nano-banana-3.md` | 搭配 `deep-research` 的減法視覺化路由：表格留原生 Markdown/HTML；數據圖／流程圖強制獨立 HTML/SVG 2x 渲染（禁 matplotlib 與 AI 亂寫數字）；剖面與解剖圖可用無字透明圖層加 HTML 標註，平面示意可用 Nano Banana 3 起草，地圖與科學插畫可直接生圖。內建生圖工具與 `GEMINI_API_KEY` 皆未設定時才改用 HTML/SVG。[圖像路由](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/SKILL.md#L15-L24)、[呼叫參考](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/references/nano-banana-3.md#L5-L14) | `nb3.py` 僅需 Python 3 stdlib；呼叫 `gemini-nano-banana-3` 時需**付費版 `GEMINI_API_KEY`** |

---

## 2. 安全掃描與官方價格／論證核驗（CQR）

- **靜態安全掃描（`verify_agent_skill_pack_safety.py --pack`）**：**`PASS`（掃 37 檔，`FAIL 0`、`REVIEW 1`、`UNSCANNED 0`）**；唯一 `REVIEW [DYNAMIC-EXEC]` 為 `.git/hooks/pre-receive.sample` 預設範本。另對全部 `.mjs`／`.py` 檢索 `child_process`、`subprocess`、`eval(`、`new Function` 皆為 **0 筆**，僅透過環境變數讀取 `GEMINI_API_KEY`／`GOOGLE_API_KEY`。
- **Nano Banana 3 官方定價一手核對（`aistudio.google.com/docs/pricing`）**：
  - 免費層：**`Not available`**（確認須付費層 API Key，與影片提醒一致）。
  - **Standard 付費費率**以美元計。每百萬 tokens 的文字、圖片與影片輸入均為 `$1.50`，文字／思考輸出為 `$7.50`，圖片輸出為 `$30.00`。單張圖片的輸出費約為 **`$0.0336`（1K）**、**`$0.0504`（2K）**、**`$0.113`（4K）**、**`$0.3402`（8K）**。影片所稱 1K 約 3 美分、4K 約 11 美分，與圖片輸出費的概數相符。完整請求費用另依輸入、其他輸出與適用的工具用量計算。[Google 官方定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)
  - 官方定價表另列 **Batch 付費費率**。每百萬 tokens 的輸入為 `$0.75`，文字／思考輸出為 `$3.75`，圖片輸出為 `$15.00`。[Google 官方定價](https://ai.google.dev/gemini-api/docs/pricing?hl=en#gemini-nano-banana-3)
- **CQR 證據邊界**：
  - **官方盲測勝率僅供參考**：README 所列 `deep-research` `>90%`、`gemini-frontend-design` `67%`（對無技能）／`75%`（對熱門第三方技能）、`research-visuals` `78/80 = 97.5%`（對 Mermaid）與 DeepSearchQA `5/5`，**皆為官方內部自測，未公開評測題集與完整 prompt**；影片提及的「五模型重設計 Google 文件」第三方實測亦未在 README 附連結，本次未獨立重現。
  - **影片引用之 Muzli 實戰個案**（搜尋核對確有 `muz.li` 文章）：柴燒酸種麵包坊 *Salt & Ember* 約 49 分鐘、18 張圖生圖費約 `$2.36`（未含 coding agent 本身 Token 費用）。

---

## 3. 啟發與適用性評估

- **值得採納的做法（按需取用，切忌全域混裝）**：
  1. **`qa_capture.mjs` ＋ `layer_pipeline.mjs check-contrast` 的像素級 QA 設計**：可借鏡兩種桌機視窗的章節文字對比抽樣與底部 `30%` 檢查，另複核手機、轉場及減少動態截圖。門檻取自 WCAG 2.1 SC 1.4.3，抽樣結果用於視覺回歸。[DemoLab QA](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs#L263-L334)、[W3C SC 1.4.3](https://www.w3.org/TR/WCAG21/#contrast-minimum)
  2. **`research-visuals` 的「減法＋純 HTML/SVG 降級」原則**：數字與表格不交給生圖模型，內建生圖工具與 `GEMINI_API_KEY` 皆未設定時改用 HTML/SVG。`nb3.py` 是純 stdlib 的 `v1beta/interactions` 呼叫範例（`Api-Revision: 2026-05-20`）。[呼叫順序](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/research-visuals/references/nano-banana-3.md#L5-L19)
  3. **`deep-research` 的 21 行極簡結構**：限制子代理步數（8–12）、卡住即砍、強制 `Unresolved` 段，極省 Level 2 context。
- **不適用 / 風險提醒**：
  - **切勿同時全域啟用多套前端設計 Skill**（如同時載入 `gemini-frontend-design`、`frontend-design`、`huashu-design` 或 `ui-ux-pro-max`），否則互相衝突的版面／留白／字級指令會使模型輸出劣化並浪費 Level 1 預算。
  - `nano-banana-parallax` 與 `research-visuals` 生圖模式會動用付費 API，依本機安全規範每次呼叫動到錢的金鑰皆須維護者當次同意（經 `agent_secrets.py run`）。
  - README 明載非 Google 正式支援產品，且不在漏洞獎勵計畫內。

---

## 4. 重評決議與拆解待辦事項（Action Items）

- **2026-12-27 跨 repo 重評決議（由 `archived` 重啟為 `pending`）**：本庫現有 `tools/verify_no_slop.py` 僅做靜態正則檢查（`SLOP-01..05`），對實際瀏覽器渲染後的對比度、手機版爆版與捲動錯位零防線；個人已 fork [`SanHsien/demolab`](https://github.com/SanHsien/demolab)（`Apache-2.0`）與 [`SanHsien/immersive-web-skills`](https://github.com/SanHsien/immersive-web-skills)（`MIT`，參見 [`notes/2026-12-26-kevintsai-immersive-web-skills-eval.md`](2026-12-26-kevintsai-immersive-web-skills-eval.md)）。維持「不全域混裝多套設計 Skill、不動用付費生圖 API」原則，僅抽取兩庫最硬核的**零 API 金鑰實渲染視覺 QA 閘門**落地成可選工具。

- [x] **`T-20261227-03`**｜**[優先級：中]** 抽取零 API 金鑰「實渲染前端視覺 QA 閘門」（整合 `demolab` 像素對比度與 `immersive-web-skills` 版面穩態斷言）
  - **目標範圍**：`ai-inbox/tools/`（新增可選 Playwright 視覺 QA 腳本與單元測試）或 `SanHsien/code-as-video-studio` 通用檢核模組
  - **具體做法**：
    1. 借鏡 `google-gemini/demolab`（`Apache-2.0`）`qa_capture.mjs`＋`layer_pipeline.mjs check-contrast` 與 `kevintsai1202/immersive-web-skills`（`MIT`）版面不變式，實作免付費 API 金鑰的輕量視覺 QA 腳本，擷取 `1440×900`、`1366×768`、`390×844` 與 `prefers-reduced-motion: reduce` 畫面。像素抽樣用於文字對比回歸，採 WCAG 2.1 SC 1.4.3 的一般文字 `≥4.5:1`／大字 `≥3.0:1` 門檻。檢查水平溢位（`scrollWidth <= innerWidth`），並量測指定元件在互動切換前後的尺寸與位置差異是否為 `0px`。[DemoLab QA](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs#L263-L334)、[W3C SC 1.4.3](https://www.w3.org/TR/WCAG21/#contrast-minimum)、[Immersive Web 互動驗收](https://github.com/kevintsai1202/immersive-web-skills/blob/d519fc274eeeea184e237dad7f85b6978e82f84e/skills/immersive-web-storytelling/references/qa-and-layout-guards.md#L17-L22)
    2. 設計為 CI 安全的可選旗標（例如透過 `AI_INBOX_BROWSER_TESTS=1` 或獨立 CLI 觸發），不破壞既有無瀏覽器預設測試流程；於程式碼與說明檔完整標註 `google-gemini/demolab`（`Apache-2.0`）與 `kevintsai1202/immersive-web-skills`（`MIT`）出處、授權與改寫範圍。
    3. 以本庫既有前端示範（如 `assets/shader-hero-demo/` 等靜態頁面）實跑一次端到端截圖與對比度檢核，並補上至少一組「刻意低對比／橫向溢位必攔」的負向測試。
  - **驗收標準（DoD）**：腳本於 Windows 11 本機實跑通過（含正向通過與負向必攔案例），授權致謝齊全，且既有 `python -m unittest discover -s tests` 與 `python tools/verify_inbox.py` 維持全綠。
  - **完成日期**：2026-12-27
  - **實作紀錄 / 證據**：tools/verify_visual_qa.py 與 tests/test_visual_qa.py：552dcfd 改純標準庫 PNG 解碼（CI 綠燈）、58810b5/40ad5d6 修正內距按鈕對比取樣／HTTP 400+ 錯誤頁判定／互動穩定幾何檢查；AI_INBOX_BROWSER_TESTS=1 實測 10 tests OK（含 video advisor 與視覺 QA）。
