---
id: "2026-11-29-claude-mem-three-tier-retrieval-and-nightly-cron"
title: "LINE 舊筆記精選：Claude-Mem 三層遞進檢索、夜間 Cron 壓縮與語義記憶分類設計覆盤"
source_url: "https://github.com/thedotmack/claude-mem"
source_platform: "LINE 歷史筆記 / GitHub"
author: "社群分享（對照 thedotmack/claude-mem）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
source_review: partial
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 0
source_review_note: "來源為使用者 2026-05-12 LINE 歷史筆記全文轉貼；已透過 GitHub API 核對 thedotmack/claude-mem 現況（120,517 stars、Apache-2.0），並確認文末 zycaskevin/Vault-for-LLM 倉庫已不存在（404）。"
tags:
  - claude-mem
  - agent-memory
  - progressive-disclosure
  - taxonomy
status: archived
cluster: 3
cluster_role: "三層記憶檢索法"
short_title: "三層遞進記憶檢索"
---

# LINE 舊筆記精選：Claude-Mem 三層遞進檢索、夜間 Cron 壓縮與語義記憶分類設計覆盤

- **來源連結**：[`thedotmack/claude-mem`](https://github.com/thedotmack/claude-mem)（`Apache-2.0` / `120,517` stars；原筆記另附 `zycaskevin/Vault-for-LLM` 經查已 404）
- **既有相關筆記**：[`2026-10-17-claude-mem-autocompact-context.md`](2026-10-17-claude-mem-autocompact-context.md)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（`2026-05-12` 條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`📦 已歸檔 (Archived)`

---

## 0. 原始資料盤點

- **官方倉庫現況核對（`2026-11-29`）**：`thedotmack/claude-mem` 已成長至 **`120,517` stars**（`Apache-2.0`，跨 Claude Code / Codex / Gemini / Hermes / Copilot）；原貼文末提及之 `zycaskevin/Vault-for-LLM` 經 `gh repo view` 查證已無法解析（不存在或已轉私）。
- **與既有筆記差異**：[`2026-10-17-claude-mem-autocompact-context.md`](2026-10-17-claude-mem-autocompact-context.md) 已介紹 `claude-mem` 基本功能，本篇聚焦收錄作者「**只學設計、不裝外掛**」的三項可遷移架構模式。

---

## 1. 核心內容摘要（5W1H 初篩）

- **三項高價值設計模式（把 Context Window 當錢包，不要把整個超市搬回家）**：
  1. **三層遞進檢索（索引層 → 摘要層 → 原文層）**：先給 ~800 tokens 的索引表（ID、時間、類型、標題、token 數），由模型自行判斷相關項目再 fetch 細節，將 35,000 tokens 壓縮至 920 tokens（~38× 壓縮比）。
  2. **以單一夜間 Cron 取代 5 個付費 Hook**：與其掛 5 支 lifecycle hook 呼叫付費 API 壓縮每個 tool call，不如於夜間排程掃描當日 session 記錄，提煉高價值決策寫入知識庫（對齊本機 `daily-debrief` / `mission-log` 思路）。
  3. **細粒度語義分類與 `<private>` 隱私標籤**：特別區分 **`🔴 gotcha（關鍵陷阱）`**、**`⚖️ trade-off（刻意妥協）`**、**`🟤 decision（架構決策）`** 與 **`🟡 problem-solution`**，避免最有價值的踩坑與權衡被淹沒在平鋪清單裡。

---

## 2. 啟發與適用性評估

- **結論**：認同原文「**學習設計思路，不直接安裝 `claude-mem` 外掛**」的判斷；三層遞進檢索、夜間提煉與 `gotcha`/`trade-off` 分類已可於現行 `agent-assets`、`daily-debrief` 與 `ai-inbox` 索引架構中自然落實，無須重複建立安裝或開發任務，歸檔至集群 3 備查。

---

## 3. 拆解待辦事項（Action Items）

- **待辦事項**：無（歸檔至集群 3 備查）。
