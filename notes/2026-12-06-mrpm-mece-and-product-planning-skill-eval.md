---
id: "2026-12-06-mrpm-mece-and-product-planning-skill-eval"
title: "Mr. PM 下午先生雙文＋22 分鐘 YouTube 實作合併評估：MECE 框架百寶箱與 product-planning-skill（Double Diamond × CBT/ACT/EFT）"
source_url: "https://mrpm.cc/1818/"
companion_url: "https://mrpm.cc/1814/"
video_url: "https://www.youtube.com/watch?v=2HupdmYg_s0"
github_repo: "https://github.com/MrPM-Stanley/product-planning-skill"
source_platform: "mrpm.cc (Mr. PM 下午先生 / Stanley) ＋ YouTube ＋ GitHub"
author: "Stanley (Mr. PM 下午先生)"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 1
source_replies: 0
source_review_note: "2026-12-06 已完整讀取 mrpm.cc/1814/ 與 mrpm.cc/1818/ 兩篇全文（均無留言區）、視覺檢視 1/1 張非裝飾流程圖（最佳切入點邏輯推導鏈圖）、下載並全文讀取 1818 嵌入 YouTube 影片 2HupdmYg_s0（1,349 秒、官方 zh-Hant 字幕 545 行），並直接核對 MrPM-Stanley/product-planning-skill（43 stars、無 LICENSE 檔）534 行 SKILL.md 全文。"
status: done
cluster: 4
cluster_role: "MECE產品企劃框架"
short_title: "MECE×產品企劃Skill評估"
tags:
  - mece
  - product-planning
  - double-diamond
  - persona
  - user-journey
  - agent-skills
  - licensing-warning
---

# Mr. PM 下午先生雙文＋22 分鐘 YouTube 實作合併評估：MECE 框架百寶箱與 product-planning-skill（Double Diamond × CBT/ACT/EFT）

> [!NOTE] 資料來源：已完整讀取 [`mrpm.cc/1814/`](https://mrpm.cc/1814/) 與 [`mrpm.cc/1818/`](https://mrpm.cc/1818/) 原文、GitHub [`MrPM-Stanley/product-planning-skill`](https://github.com/MrPM-Stanley/product-planning-skill) `534` 行 `SKILL.md` 全文，並透過 `yt-dlp --compat-options no-certifi` 取得文章嵌入 YouTube 影片 [`2HupdmYg_s0`](https://www.youtube.com/watch?v=2HupdmYg_s0)（`1,349` 秒）之官方 `zh-Hant` 字幕（`545` 行）；影片畫面未逐格檢視，案例表單由字幕與文章流程圖互補。

- **來源連結（同作者連貫方法論合併）**：
  - 前導方法論（`2026-02-21`，無留言區）：[Mr. PM《信手捻來皆 MECE：框架百寶箱》](https://mrpm.cc/1814/)
  - 開源實作發布（`2026-03-07`，無留言區）：[Mr. PM《產品企劃實作框架 skill 開源啦》](https://mrpm.cc/1818/)
  - 完整理論實戰影片：[`5-1 產品企劃實作框架範例：線上課程`](https://www.youtube.com/watch?v=2HupdmYg_s0)（`22:29`，`53` 次觀看，公式與表單實例完整講解）
  - 開源倉庫（`2026-12-06` 實查）：[`MrPM-Stanley/product-planning-skill`](https://github.com/MrPM-Stanley/product-planning-skill)（`43` stars，僅 `README.md` 與 `SKILL.md` 兩檔，**無開源授權條款 `license: None`**）
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/ai-agency-delivery-playbook.md`](../docs/ai-agency-delivery-playbook.md)（本庫 AI 接案／產品交付探索與驗收手冊）
  - [`docs/ai-monetization-playbook-and-index.md`](../docs/ai-monetization-playbook-and-index.md)（產品定義與變現索引）

---

## 0. 原始資料盤點（MECE 前置分類、影片實戰案例與 `SKILL.md` 獨創機制）

- **`1814` MECE 框架百寶箱（問題拆解「不重疊、無遺漏」四類工具箱）**：
  1. **萬用二分／N 分法**：質化 vs 量化、固定 vs 變動成本、主動 vs 被動、可控 vs 不可控、上/中/下、PR10–90。
  2. **流程時序切分**：事前／事中／事後、Input／Process／Output、Phase 1..N（連帶於 `1818` 使用之 `ACC` 購課決策模型：首次看到 → 評估猶豫 → 最終決策）。
  3. **嚴謹數學方程式**：營業額 = 流量 × 轉換率 × 客單價；漏斗結果 = 初始值 × 各步轉換率（文章原頁面第 5 節因排版重複了一次數學公式類）。
  4. **經典理論框架**：安索夫矩陣、BCG 矩陣、導入系統「人／流程／技術」、除錯「人／機／料／法／環」、AARRR 漏斗、品質／成本／交期、RFM 模型。
- **`2HupdmYg_s0` 22 分鐘影片案例補齊（《台南曾師傅線上甜點課程》完整推導）**：
  - 示範作為外行 PM 如何先爬討論區＋免費影音食譜補刺激資料，再**按「任務／動機」而非年齡性別切出 5 個 MECE Persona**（烘焙愛好者、斜槓甜點師、暖心人、DIY 甜點控、烤箱新手），搭配「主客群＋擴圈未購者」與 `<= 8` 題篩選問卷訪談、用故事文本進行非同步「下載（Download）」。
  - 進而通過 2×2（人數 × 重要度／滿足度）收斂出核心 TA（忙碌想學快速甜點）與次要 TA（IG 展示與稱讚），並對售價 `2,999` 元之低修改成本課程設定可量化 **Validation Table**：問卷收集單價上限＋`1–7` 量表平均購買意願 `>= 5` 作為早期 AB Test 驗證門檻。
- **`MrPM-Stanley/product-planning-skill`（`534` 行 `SKILL.md`）超越影片的三大亮點設計**：
  1. **強制「不靠年齡切 Persona」，改用任務動機＋MECE 自我檢查＋規模底色加權**。
  2. **引入心理學細粒度（CBT／EFT／ACT／Psychodynamic）驅動需求發掘與解法發散**：
     - User Journey Map 的 `Feeling` 強制採 **Barrett 情緒粒度**（至少 2 個具體情緒詞＋1–5 強度，禁寫籠統「焦慮」）。
     - 痛點分為**功能性（CBT）**、**情緒性（EFT）**、**意義性（ACT）**；若全為功能性，主動警覺遺漏深層情緒與「想成為那個人」的價值觀需求；解法發想表同樣強制填入 CBT（修正認知行為）、ACT（價值儀式）、EFT（不評分樹洞／同儕理解）三欄。
  3. **結論先行 HTML 企劃書與可讀性硬規約**：強制「最佳切入點分析（Executive Summary + 邏輯鏈圖）」置頂，且機會評估表禁止只寫 `P1`/`HMW1` 代號（必須寫出 Persona 全名與短標題讓管理層 30 秒看懂）。

---

## 1. 與本專案現有架構的對照與授權邊界

- **適用價值**：本庫接案／產品探索手冊（[`docs/ai-agency-delivery-playbook.md`](../docs/ai-agency-delivery-playbook.md)）偏工程交付與報價邊界，缺少系統化的「前期產品需求發現（Discover）→ 問題收斂（Define）→ 多心理維度解法（Develop）→ 假設驗證（Deliver）」標準檢核表；Stanley 這套 MECE + Double Diamond 流程能直接補上前期探索缺口（同時其「結論先行 HTML 報告結構」也與本庫 `render_artifact_html.py` 交付品質吻合）。
- **授權警示（硬邊界）**：[`MrPM-Stanley/product-planning-skill`](https://github.com/MrPM-Stanley/product-planning-skill) 倉庫目前**未附任何開源授權檔（`license: None`）**，因此**不得直接複製搬運其 `SKILL.md` 原文進本機技能庫或商業專案**；僅可依方法論概念重寫為本庫原創之產品探索檢核清單（保留引用出處說明）。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261206-10`**｜**[優先級：低]** 萃取 MECE 分類工具箱與 Double Diamond 四階段產品企劃方法論（任務切分 Persona、Barrett 情緒粒度、CBT/ACT/EFT 三軌解法與可量化 Validation 假設），補入 `docs/ai-agency-delivery-playbook.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\ai-agency-delivery-playbook.md`（收錄於集群 4；因上游倉庫無 `LICENSE`，嚴禁直接複製 `product-planning-skill/SKILL.md` 原文或大量模板段落，須改寫為原創方法論檢核清單並標明來源出處）
  - **具體做法**：
    1. 在 `docs/ai-agency-delivery-playbook.md` 新增「產品探索前期檢核：MECE 框架與雙鑽石推導清單」小節，整合 4 類 MECE 切法、按任務動機切 Persona、8 題內篩選訪綱與「需求類型（功能／情緒／意義）」盲點自檢。
    2. 加入可量化「低成本前置驗證表（Validation Table）」範例，確保進入開發報價前先驗證購買意願與目標客群假設。
  - **驗收標準（DoD）**：`docs/ai-agency-delivery-playbook.md` 完成上述增補且通過 `python tools/verify_inbox.py`。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：docs/ai-agency-delivery-playbook.md MECE & Double Diamond checklist
