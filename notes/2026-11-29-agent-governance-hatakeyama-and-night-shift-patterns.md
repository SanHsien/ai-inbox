---
id: "2026-11-29-agent-governance-hatakeyama-and-night-shift-patterns"
title: "LINE 舊筆記精選：AI 權責紅線與資料遮罩（畠山謙人）、扁平多 Agent 架構、夜班提案制與 Skill 撰寫心法"
source_url: "https://judyailab.com/en/posts/ai-night-shift-setup-guide/"
source_platform: "LINE 歷史筆記 / Blog"
author: "社群分享（畠山謙人 / Judy AI Lab / Google / 社群架構師）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-carbon@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-12-23"
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
source_reviewed_at: "2026-12-23"
source_images: 0
source_replies: 12
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 12 則／平台顯示 111，其餘未繼續讀。先前紀錄：來源為使用者 2026-03-24、04-19 與 05-01 LINE 歷史筆記全文轉貼（含畠山謙人 CLAUDE.md、多 Agent 扁平化反思、Judy AI Lab 夜班指南、Agent Skills 深度文及數位時代 Google 5 大 Skill 設計模式）；未逐一開啟原社群貼文留言區。"
tags:
  - claude-md
  - agent-skills
  - multi-agent
  - data-privacy
  - night-shift
status: archived
cluster: 1
cluster_role: "權責邊界與夜班"
short_title: "權責紅線與夜班治理"
---

# LINE 舊筆記精選：AI 權責紅線與資料遮罩（畠山謙人）、扁平多 Agent 架構、夜班提案制與 Skill 撰寫心法

- **來源連結**：[Judy AI Lab — AI Night Shift Setup Guide](https://judyailab.com/en/posts/ai-night-shift-setup-guide/) ｜ [AI Night Shift Free Time](https://judyailab.com/posts/ai-night-shift-free-time/) ｜ [數位時代：Google 5 大 Agent Skill 設計模式](https://www.bnext.com.tw/article/90356/ai-agent-skill-is-cool-due) ｜ [`ppcvote/free-tier-agent-fleet`](https://github.com/ppcvote/free-tier-agent-fleet)（README 節錄標示 `MIT`，未檢閱完整 `LICENSE`）
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（彙整 `2026-03-24`、`04-19`、`05-01` 治理與架構長文）
- **分析日期**：`2026-11-29`
- **當前狀態**：`📦 已歸檔 (Archived)`

---

## 0. 原始資料盤點

> 2026-12-23 補來源：畠山謙人段找到本人的[相關長文](https://x.com/kandmybike/status/2032817897119096855)（@kandmybike，〈スタッフ0人の税理士が、Claude Codeで顧問先60社を1人で回している全手法〉）。可證實 0 員工、60 家客戶、17 時下班（個人簡介）、關鍵字辭典先判斷、判不出來才問 Claude API，以及各客戶資料與 log 分開。文中**沒有**「四區塊」「Haiku」「`***` 遮罩」「從 3 行開始」，LINE 轉述的可能是他的另一篇文章，這幾點維持未查證。

- **收錄之四大非 OpenClaw 可遷移長文**：
  1. **日本稅務師 畠山謙人 `CLAUDE.md` 四區塊結構（`2026-03-24`，LINE 社群轉述、未提供直接來源）**：轉述稱其零程式背景管理 60 家客戶、0 員工、17:00 下班的實戰手冊（人物數據與實作細節均尚未獨立查證）。
  2. **Multi-Agent 扁平化架構反思（`2026-04-19 01:27`，LINE 社群經驗轉述）**：社群轉述「單一 CEO Agent 轉述」可能造成資訊層層衰減（`A → A' → B`，未附實驗紀錄，非實證），改採「對外統一路由入口（只判別派給誰、不轉述細節）＋對內 C-level 平行分工＋Day-1 Trace Log」。
  3. **Judy AI Lab 夜班制度（`2026-04-19 02:20–02:28`，作者公開文章描述）**：每小時分輪、做一步存一步（沒 commit 算沒做）、異步共享 Markdown 討論區、群組外洩事故後限制回報路徑、大改動一律走「晨報提案制」（註：該文同時使用 `--dangerously-skip-permissions` 跳過工具權限確認，屬作者操作規則與經驗，非工具層強制安全保證）。
  4. **Agent Skills 深度指南與數位時代整理（`2026-04-19 02:37`、`05-01 19:12`，社群轉述建議）**：社群轉述建議採用三層 Progressive Disclosure（轉述建議值為封面約 ~100 tokens → 指令 `<500` 行 → 附加腳本／參考按需讀；尚未核對對應官方一手文件出處，屬社群轉述之建議值而非已確認平台規格或硬性限制）、雙語觸發詞（原轉述稱模糊寫法僅 55% 觸發率，因未交代測試來源、模型、樣本與判準，列為未查證）與用「解釋為什麼」取代全大寫 `MUST/NEVER`（屬作者／社群建議，數位時代連結不等同 Google 或 Anthropic 官方一手文件）。
- **其餘同期條目處置**：`OpenClaw vs Hermes`（Gateway-first vs Loop-first、Atropos RL 模型層沉澱）與「AI 管理者三層視角（自動化層／焦點層／審核層）」、「模型 × 框架矩陣」一併併入本篇架構原則歸檔；純 OpenClaw 專屬套件（`clawpilot`、`clawra`、`qmd` bash 腳本、`ClawLibrary` 等）已依維護者指示濾除不建檔。

---

## 1. 核心內容摘要（5W1H 初篩）

- **畠山謙人 `CLAUDE.md` 的四條概念整理（LINE 社群轉述，尚未取得原文獨立查證，不將遮罩與隔離視為已驗證安全能力）**：
  1. **權責紅線（「這裡之前由 AI，這裡之後由人類」）**：固定模式分錄由 AI 直接執行，稅務判斷與最終發布全數列為「確認事項」交人類決策。
  2. **本地優先資料流（`SaaS → 本機程式處理 → SaaS`）**：明細資料留在本地，只回傳「已處理 10 件／跳過 3 件」摘要給 AI；轉述稱僅本地關鍵字辭典無法判定的新項目才送 Haiku API（未查證）。
  3. **送模型前 PII 遮罩＋多租戶隔離構想**：轉述稱將承認號、帳號、姓名替換為 `***` 再送出，並以獨立 ID 與 log 隔離客戶（未查核實作，不視為已驗證安全保證）。
  4. **從 3 行開始像寫日記一樣養規則**：真正難的不是格式，而是「把業務規則翻譯成 AI 可執行的條件」。
- **多 Agent 與夜班治理結構（整理者架構推論，含作者操作規則）**：
  ```text
  統一入口（僅路由，不重寫/轉述需求）
     ├──▶ C-level 平行分工（整理者建議最多再 spawn 1 層子代理，避免社群轉述之資訊衰減）
     ├──▶ 異步狀態檔＋Day-1 決策 Trace（禁止互等、每步必 commit）
     └──▶ 夜班提案制＋指定回報路徑（作者操作規則；原文使用 --dangerously-skip-permissions，遷移須另驗證權限與發送限制）
  ```

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - `C:\GitHub\agent-assets\rules\AGENTS.md` 與全域規則：本機現行規範已涵蓋「禁止敏感資料進對話／程式碼」、「不擅自對外發送／只推個人 fork」、「每條硬閘門附理由（解釋為什麼）」與「單一主線＋必要時薄層派工」。
  - `ai-inbox` 與 `daily-debrief`：現行流程已對應「晨報／日報彙整」與「重大決策交維護者批示」的提案制精神。
- **評估結論**：本篇四組概念（文字層面的權責分界、多 Agent 扁平化反思、夜班提案制與 Skill 撰寫建議）屬治理與設計方法論參考，與本機規劃方向相近（註：夜班原文採跳過權限確認模式，遷移任何自動化流程仍須另行驗證工具層權限與防外洩機制），無須為概念文章強開程式任務，歸檔至集群 1 備查。

---

## 3. 拆解待辦事項（Action Items）

- **待辦事項**：無（純架構與治理方法論參考，已對照現有全域規則，歸檔至集群 1 備查）。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 12 則／平台顯示 111，其餘未繼續讀。
- 影響：補強原結論，未推翻。
- @kandmybike 長文全文已讀：另可證實「摘要與金額只寫 log，畫面只顯示件數與狀態」（對應筆記本地優先摘要那條）
- 長文的 CLAUDE.md 內容列了五類：仕訳分類、稅區分、安全政策、輸出位置、判斷邊界；沒有遮罩，判不出的交易直接問 Claude API
- 長文另有 7 類不可仕訳的除外規則，先排除再判科目；信心 low 就跳過交人確認
- @hatyibei7 建議用 .claude/rules 按任務分檔管理，@kandmybike 回覆認同
- 以上留言內容為個人說法，未另行查證。
