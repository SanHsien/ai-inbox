---
id: "2026-12-06-raymondhouch-newsletter-171-agent-experiment-eval"
title: "雷蒙週報 #171《個人 AI 代理人開發實驗：三合一 IDE Symlink 與日常收集寫作迴圈》（含 4 張工作台截圖與讀者留言）歸檔備查"
source_url: "https://raymondhouch.com/newsletter/171/"
source_platform: "raymondhouch.com (雷蒙週報 #171)"
author: "侯智薰（雷蒙 / Raymond Hou）"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 4
source_replies: 1
source_review_note: "2026-12-06 已完整讀取雷蒙週報 #171 原文全文（2026-01-19 發布），視覺檢視全部 4 張配圖（其中 nl_2.webp 完整呈現 Raymond-Agent Obsidian/Antigravity IDE 目錄與多欄工作台細節，nl_3.webp 為去識別打碼之 300_People CRM Markdown 筆記），並透過 WordPress REST API（post=36771）擷取唯一 1 則讀者留言（Elik）。核心跨 IDE 規則同步已於作者 2026-06 後續長文筆記收錄並建立任務 T-20261204-02，本篇作為早期原型實錄歸檔備查。"
status: archived
cluster: 1
cluster_role: "個人代理週報實驗"
short_title: "雷蒙週報171個人代理實驗"
tags:
  - personal-agent
  - obsidian
  - symlink
  - antigravity
  - claude-code
  - cursor
  - daily-journal
  - archived-eval
---

# 雷蒙週報 #171《個人 AI 代理人開發實驗：三合一 IDE Symlink 與日常收集寫作迴圈》（含 4 張工作台截圖與讀者留言）歸檔備查

- **來源連結**：[`raymondhouch.com/newsletter/171/`](https://raymondhouch.com/newsletter/171/)（`2026-01-19` 發布，`1` 則讀者留言）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（本篇為作者 `2026-01` 早期三合一 AI IDE 規則共用＋週報寫作代理原型實錄；其後續成熟的跨代理規則同步、Windows `symlink` 碰撞風險與 `Claude Code / Codex` 遷移架構已收錄於 [`notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md`](./2026-12-04-raymondhouch-claude-code-codex-migration-eval.md) 並對應任務 `T-20261204-02`，不重複建立待辦任務）
- **相關交叉參照**：
  - [`notes/2026-12-04-raymondhouch-claude-code-codex-migration-eval.md`](./2026-12-04-raymondhouch-claude-code-codex-migration-eval.md)（同作者半年後之 SSOT ＋ MCP 遷移演進與 Windows symlink 踩坑紀錄）
  - [`notes/2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval.md`](./2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval.md)（同作者釋出資源之獨立核對）

---

## 0. 原始資料盤點（4 張工作台截圖與 1 則留言）

- **圖片盤點（`4/4` 張視覺檢視）**：
  - `nl_1.webp`：`2026-01-18` 全島大會直播舉杯慶祝《雷蒙三十》開播六週年片段（文中亦標註電子報超過 `30,000` 訂閱者與超過 `55%` 開信率，屬於作者自述業務背景）。
  - **`nl_2.webp`（核心架構實拍——Google Antigravity IDE 內的 `Raymond-Agent` 工作區）**：
    - **左側目錄樹**：`.agent/`、`.claude/`、`.obsidian/`、`.venv/`、`.vscode/`、`100_Todo/`（含 `Newsletter-171-草稿.md`、`Current_Task_T...`、`MCP-建議...`、`測試日記生成工...`）、`200_Journal/Dayflow/`（逐日記錄 `2026-01-04.md`–`18.md`、`Journal_READ...`）、`300_Notes/`，以及側欄底部的 `Codex`、`Whiteboard`、`Zeabur` 面板。
    - **中央編輯區（雙分頁對照）**：左側為 `100_Todo/Newsletter-171-草稿.md` 的五步收集寫作流程說明；右側為 `200_Journal/2026-01-18.md`（frontmatter 含 `tags: [Journal, IDE-Integration, Symlink, n8n, People-System, DevOps, Dayflow]`，記錄用 Symbolic Link 讓 `Cursor`、`Claude Code`、`Antigravity` 共用同一份 `CLAUDE.md` 與 `.agent/` 規則資料夾花了整個下午除錯）。
    - **右側對話側欄（`Open Agent Manager` / `Claude` 分頁）**：Agent 根據 `01/11–01/18` 素材主動列舉 5 個週報開場選項（水電工 AI 眼鏡、藍諾解散 10 人公司、Antigravity 心智心得、七年前微光筆記、Claude Opus 4.5 vs Gemini 道歉風格差異），左下角顯示 `Edit automatically`、`78% used`，狀態列顯示 `Gemini 3 Flash: 100% | Group 3: 100%`。
  - `nl_3.webp`：以馬賽克遮罩處理之 `300_People/` 個人人脈 Markdown 筆記（欄位分 `Basic Info`、`Contact`、`Work`、`背景故事`、`Personality`），展示雙欄讀取模式，但正文同時警示「不要為了跟風新工具就硬造複雜 CRM 系統」。
  - `nl_4.webp`：書本與知識衛星《卡片盒筆記思考術》（Sönke Ahrens 授課合作推薦，含優惠碼業配連結 `hi.sat.cool/qYOSR`，非技術評估重點）。
- **留言區（WordPress REST `post=36771`，`1` 則）**：`Elik`（`2026-01-20`）簡短肯定：「很有趣這個『個人化 AI 代理人系統』的過程。」

---

## 1. 個人代理系統原型設計重點提煉

```text
[每日被動軌跡＋社群記錄自動收集]
  ├─ Discord 訊息 ＋ Facebook 貼文
  ├─ Dayflow 電腦操作軌跡（螢幕/操作紀錄）
  └─ Markdown 筆記庫（200_Notes / 200_Journal）
         │
         ▼（觸發詞如「抓 FB」、「寫日記」：1 小時 → 30 秒）
[Agent 每日掃描產「日記草稿」 → 週末自動彙整題材 → 寫進 100_Todo/Newsletter-171-草稿.md]
         │
         ├──[高風險／體驗閘門：人類把關]──▶ 挑選題材、補體驗配圖、人工潤稿並於 WordPress 發布
         ▼
[Agent 自動抓回 WP 發布終版回存本地知識庫] ──▶ 形成語氣與偏好自學習迴圈
```

1. **主動型 AI 代理的分界（Proactive Collection vs Human Gate）**：
   - 把 AI 從「被動問一句答一句」推進到**自動收集原料（`Discord` + `FB` + `Dayflow` + 筆記）並預先產出草稿與選題菜單**，讓人類從空白頁編輯降為「挑選項＋最終體驗把關」。
2. **「觸發詞驅動流程」與個人語料錨點**：
   - 依託 `Claude Code` 等代理架構把重複操作縮成一句觸發詞（如 `抓 FB`、`寫日記`），並直接以作者自有文章＋尚未公開的個人書稿當作語氣與個人化基準（對照本庫現有 SSOT + 語氣規則機制）。
3. **跨三套 AI IDE 的 Symbolic Link 原型與半年後差異**：
   - 本期（`2026-01`）紀錄以單一 `Raymond-Agent` 為母資料夾，用 symlink 同步 `CLAUDE.md` 與 `.agent/` 給 `Cursor`、`Claude Code`、`Antigravity`（當時即耗去一整個下午排除路徑與權限問題）。對照半年後作者 `2026-06` 文章與本庫實戰紀錄，顯示**Windows 原生環境下 symlink／junction 若指向 `uv` 或外掛依賴路徑容易引發工具鏈衝突**，現有本庫已由 `C:\GitHub\agent-assets` 與 `T-20261204-02` 規格納管跨代理差異檢查。
4. **反「工具驅動偽需求」的自省準則**：
   - 即便實作了 `300_People/` CRM 原型（`nl_3.webp`），作者在同篇自省若本身一年沒有明確人脈回溯痛點，為了試 AI 而建重型 CRM 反成負擔——先看自身生活與行為軌跡是否已有痛點，才決定是否自動化。
5. **非技術專欄筆記備查（低相關略過細拆）**：
   - 另含藍諾解散 10 人公司移居紐西蘭之「最適規模」討論、勞基法換位思考隨筆、車用折疊桌與農曆年／樂透小工具推薦，與本庫 Agent 工程線無直接任務關聯，僅保留摘要備查。
