---
id: "2026-12-21-janestreet-socratic-tutor-skill-eval"
title: "Jane Street 開源《socratic-tutor》Skill 評估：數位時代（93554）實測核對、純 Markdown 掃描通過與幻覺提醒"
source_url: "https://www.bnext.com.tw/article/93554/jane-street-socratic-tutor-ai-learning-skill"
source_urls:
  - "https://www.bnext.com.tw/article/93554/jane-street-socratic-tutor-ai-learning-skill"
  - "https://github.com/janestreet/agent_skills/tree/master/socratic-tutor"
  - "https://raw.githubusercontent.com/janestreet/agent_skills/master/socratic-tutor/SKILL.md"
  - "https://x.com/deedydas/status/2133234052027342865"
source_platform: "數位時代 BusinessNext"
author: "李先泰（AI 初稿編撰）／Jane Street"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 0
source_replies: 0
source_review_note: "2026-12-21 透過瀏覽器完整讀取數位時代 93554 全文（2026-12-17 18:30 UTC+8，無留言區）；以 gh api 查驗 janestreet/agent_skills 中繼資料，shallow clone（-c core.hooksPath=NUL -c core.symlinks=false）後完整閱讀 socratic-tutor/SKILL.md（102 行）並執行 verify_agent_skill_pack_safety.py --pack 靜態掃描，完成後刪除暫存目錄。"
status: archived
cluster: 2
cluster_role: "蘇格拉底教學Skill"
short_title: "Jane Street蘇格拉底Skill"
tags:
  - agent-skills
  - learning
  - socratic-method
  - prompt-engineering
  - security-audit
  - bnext
---

# Jane Street 開源《`socratic-tutor`》Skill 評估

- **新聞來源**：[數位時代 BusinessNext《讓ChatGPT、Claude變嚴格家教！Jane Street開源「蘇格拉底指令」，3步驟貼上就能用》](https://www.bnext.com.tw/article/93554/jane-street-socratic-tutor-ai-learning-skill)（`2026-12-17 18:30 UTC+8`，整理編輯：`李先泰`，AI 初稿編撰）
- **官方倉庫**：[`janestreet/agent_skills`](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor)（`21,006` stars、`1,456` forks、`MIT`、HEAD `45a7e47`、`pushed_at: 2026-11-30`）
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（純 Markdown 單檔教學 Skill，靜態掃描通過，尚未主動要求安裝至本機，僅歸檔存參）

---

## 0. 倉庫實查與安全掃描結果

- **內容結構**：全倉庫僅含 1 個純文字 Skill 檔 `socratic-tutor/SKILL.md`（`102` 行，無任何腳本、執行檔或外部網路呼叫）。
- **`verify_agent_skill_pack_safety.py --pack` 結果**：**`EXIT=0` `[PASS]`（`FAIL 0`、`REVIEW 1`、`UNSCANNED 0`，掃 21 檔）**
  - 唯一 `REVIEW` 為 Git 預設範本 `.git/hooks/pre-receive.sample`。

---

## 1. 規則設計核對（數位時代文章 vs `SKILL.md` 原文完全一致）

1. **意圖守門員（`Guard`）**：一般查詢（`explain X` / `what is X`）直接正常作答，不誤觸發蘇格拉底問答；意圖模糊時先問一句確認。
2. **拆解與摸底（`Session start`）**：將主題拆為 4–10 個子技能，先出 3–5 題由淺入深的診斷題（完成前不教學），產出 `0–5` 級 ASCII 進度圖（使用 `U+2588` / `U+2591` 方塊）。
3. **單題迴圈與反詰（`Teaching loop`）**：
   - 一次只問一題且立即停住等待回答；禁止提示、禁止拍馬屁（如 `Great try!`）。
   - 答錯時改以更窄的追問揭露矛盾，連錯 2–3 次才短講並立刻換角度重測。
   - 答對時偶爾扮演魔鬼代言人（`"are you sure? what about X?"`）測試邊界防禦。
4. **嚴格升等與抽考降級（`Evaluation rules`）**：每個子技能須經 `2` 次以上獨立驗證（至少 1 次非剛教完即問）才升等；穿插無預警複習，答錯直接降級；預設目標 `4/5`（精通 `5/5`），全達標後跑跨單元綜合測驗。
5. **5 個內建口令**：`show progress`、`harder` / `easier`、`just tell me`（僅破例單題）、`save state`、`resume from:`。

---

## 2. 使用方式與 3 項實務限制

- **3 步驟使用**：複製 `SKILL.md` → 貼入 ChatGPT / Claude Project / Gemini Gem 系統指示（繁中環境建議前置「全程繁體中文、維持 0–5 進度條格式、勿因語言切換放寬標準」三行），或存為本機 `skills/socratic-tutor/SKILL.md` → 輸入「請用蘇格拉底家教模式教我『主題』，先從摸底診斷開始」。
- **限制與風險**：
  1. 刻意製造認知阻力、節奏慢，不適合急查參數或趕時間產出。
  2. **無法消除 AI 幻覺**：冷門或新領域中 AI 提問前提本身可能錯誤，反覆追問反而強化錯概念，須交叉核對官方文件或教材。
  3. 純文字檔無持久化記憶，跨對話須手動呼叫 `save state` / `resume from:`。

---

## 3. 歸檔決議

- **維持 `archived`**：屬低風險、高品質、MIT 授權的純文字學習型 Skill；本輪不未經指示自行寫入本機全域 Skill 目錄，日後若有系統性自學需求可直接單檔取用。
