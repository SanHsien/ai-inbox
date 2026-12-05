---
id: "2026-12-05-libknowsai-anthropic-8-agent-patterns-eval"
title: "libknowsai《Anthropic 8 種 Agent 設計模式》評估：Single-Loop 優先與固定流程 Hardcode 原則"
source_url: "https://www.threads.com/@libknowsai/post/DgkUjYEDUKA"
source_platform: "Threads / Anthropic Docs"
author: "libknowsai / Anthropic"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-agentpatterns"
status: archived
cluster: 1
cluster_role: "Agent架構節流規範"
short_title: "Anthropic 8模式評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 8
source_replies: 2
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@libknowsai/post/DgkUjYEDUKA，計 30 讚、2 留言、3,419 瀏覽）、作者置頂 3 個 Anthropic 官方連結、paragonaimag 回覆，並以視覺檢查圖卡 01/08 與 02/08 確認底註為「Claude agent guide · based on Anthropic docs」（基於 Anthropic Building Effective Agents 與 Tool Use 官方文件整理之 8 張圖卡）。因屬既有架構方法論整理且與本庫現行節流原則一致，直接歸檔備查。"
tags:
  - agent-architecture
  - anthropic
  - single-loop
  - prompt-chaining
  - token-optimization
---

# libknowsai《Anthropic 8 種 Agent 設計模式》評估：Single-Loop 優先與固定流程 Hardcode 原則

- **來源連結**：[libknowsai Threads 貼文（@libknowsai/post/DgkUjYEDUKA）](https://www.threads.com/@libknowsai/post/DgkUjYEDUKA)（短網址 `https://www.threads.com/share/BAYComDi8f`）
- **一手官方原文（貼文置頂）**：
  - [Building Effective Agents（Anthropic Research）](https://www.anthropic.com/research/building-effective-agents)
  - [Building Effective AI Agents Guide（Claude Resources）](https://claude.com/resources/guides/building-effective-ai-agents)
  - [Tool use with Claude（Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- **分析日期**：`2026-12-05`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（既有方法論整理，直接併入工程準則對照，不另開實作任務）

---

## 0. 來源查證與圖卡真相

- 貼文稱「Anthropic fresh agent patterns drop」，但檢視圖卡底註實為 **`Claude agent guide · based on Anthropic docs`**——亦即社群作者基於 Anthropic 既有 **Building Effective Agents** 與 **Tool Use** 文件重繪的 8 張架構圖卡，並非官方剛發布的新架構論文。
- 雖為重繪整理，但這組圖卡把每個模式的 **Pick it when / Skip it when** 與 **Anthropic Rule** 濃縮得非常乾淨，特別是與本庫剛檢討的「過度多 Agent 審核造成 token 浪費」完全相通。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`libknowsai` 整理；原始工程準則來自 Anthropic。
- **What**：以 8 張圖卡概括從單一代理到工作流、編排的邊界原則（前兩張為 `01 Single agent`、`02 Prompt chaining`，對應官方 Building Effective Agents 的 Single-loop、Prompt Chaining、Routing、Parallelization、Orchestrator-Workers、Evaluator-Optimizer 等經典結構）。
- **Why**：多數人一開始就堆疊複雜的多 Agent 編排，導致 token 帳單暴增與除錯困難；實際上應從「單一模型 + 單一迴圈」起手，直到能明確指認單次呼叫為何失敗，才升級為特定結構。
- **How（兩條最關鍵的節流鐵律）**：
  1. **Single Agent First (`01`)**：`Start here. Most agents stop here.`——一個模型 + 少量工具 + 清楚的系統提示詞與步數上限（`think → act → observe`，以 `tool output` 回傳而非偽裝成 `user turn`），已能解決多數任務。
  2. **固定順序寫死在程式 (`02 Prompt chaining`)**：`If the order is fixed, hardcode it. Don't make the model re-plan every run; spend tokens on the work, not on re-deciding the path.`——在固定流水線階段之間設低成本 Gate（確定性檢查），錯誤及早攔截，別讓 LLM 每輪重規劃。

---

## 2. 落差核對與歸檔結論

- **對應現有系統 / 專案**：
  - 本庫在 `tools/verify_inbox.py` 與 `tools/review_ledger.py` 已落實「確定性規則寫死在 Python Gate、有實際待辦才進人工/跨模型審查」，與本篇原則一致。
  - Hermes / Claude 派工治理亦預設 `solo` 模式，僅在風險或專業需求明確時才升級 `delegate` / `audit`。
- **歸檔結論**：核心觀念已內化於現行工作流且無新增工具缺口，歸檔（`archived`）備查，不再佔用獨立審查與任務佇列。
