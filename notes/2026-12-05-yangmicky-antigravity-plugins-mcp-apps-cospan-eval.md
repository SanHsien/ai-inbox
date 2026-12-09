---
id: "2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval"
title: "yangmicky《Antigravity 4 外掛 + 2 自製側欄 Panel》評估：MCP Apps (ext-apps)、Context Mode 省額度與跨 AI 派工對照"
source_url: "https://www.threads.com/@yangmicky/post/DgiDNcLE51v"
source_platform: "Threads / GitHub"
author: "Micky Yang (@yangmicky)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-agyplugins"
status: done
cluster: 1
cluster_role: "AGY外掛與側欄UI"
short_title: "AGY外掛與側欄評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 8
source_replies: 8
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@yangmicky/post/DgiDNcLE51v，計 351 讚、10 留言、3.0 萬瀏覽）、作者置頂開源清單與互動回覆（含 yesolve.studio 對額度查詢 ToS 之質疑與 Meta AI 對 8 張附圖的文字整理），並直連 GitHub API 一手核對全部 4 個推薦專案（modelcontextprotocol/ext-apps、keli-wen/cospan、Domush/antigravity-plugin-context-mode、biTQ-m/awesome-antigravity-plugins）。"
tags:
  - antigravity
  - mcp-apps
  - context-mode
  - multi-agent
  - plugins
  - tos
---

# yangmicky《Antigravity 4 外掛 + 2 自製側欄 Panel》評估：MCP Apps (ext-apps)、Context Mode 省額度與跨 AI 派工對照

- **來源連結**：[Micky Yang Threads 貼文（@yangmicky/post/DgiDNcLE51v）](https://www.threads.com/@yangmicky/post/DgiDNcLE51v)（短網址 `https://www.threads.com/share/_ow2EH30Z`）
- **官方與開源專案一手查證（`2026-12-05`）**：
  - [`modelcontextprotocol/ext-apps`](https://github.com/modelcontextprotocol/ext-apps)（`3,198` stars、官方 MCP Apps 協定與 SDK，用於在 AI 介面內嵌互動側欄 UI）
  - [`keli-wen/cospan`](https://github.com/keli-wen/cospan)（`190` stars、`MIT` 授權、純 Node 零依賴跨 Agent 異步派工與看板，支援 `/cospan-claude`、`/cospan-codex`）
  - [`Domush/antigravity-plugin-context-mode`](https://github.com/Domush/antigravity-plugin-context-mode)（`175` stars、`MIT` 授權、號稱壓縮工具輸出省下 `90%+` Context）
  - [`biTQ-m/awesome-antigravity-plugins`](https://github.com/biTQ-m/awesome-antigravity-plugins)（`149` stars、Antigravity 外掛與 UI Sidecars 精選目錄）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md`](./2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md)（Context 輸出壓縮技術對照）
  - [`notes/2026-12-03-yangmicky-anthropic-9-skill-categories-eval.md`](./2026-12-03-yangmicky-anthropic-9-skill-categories-eval.md)（同作者之 Skill 分類對照）

---

## 0. 原始資料盤點（貼文、8 張圖摘要、留言與 4 個倉庫核對）

- **貼文與附圖（`8/8` 張圖內容核對）**：
  - 作者分享在 Google Antigravity 整合 4 套開源功能與 2 個以 MCP Apps（`mcp-app-development`）生成的自製側欄 Panel（放進 `~/.gemini/config/plugins/`）：
    1. **Panel 01（全機額度 & 產線總台）**：在同一側欄顯示 Gemini 與 Claude/GPT 模型組的 5 小時／7 天額度、重置倒數、點數到期倒數與算圖排隊燈號（圖示為脫敏示意資料）。
    2. **Panel 02（審片、傳話、排程工作台）**：待傳審片一鍵播片與改標題、跨 AI 派工分頁、以及只放安全白名單開關且需二次確認的核心排程。
    3. **外掛實裝**：`cospan` 異步派工看板（`/cospan-claude`、`/cospan-codex`）、`antigravity-plugin-context-mode` 省額度。
- **留言區關鍵提醒（`8` 則可見回覆）**：
  - `yesolve.studio` 質疑「外部調用額度查詢，在條款裡好像不允許？」，作者回覆將再請 AGY 核查。對照 Antigravity 官方條款與負責人說明：**允許透過支援介面編排執行未修改的 AGY harness，但禁止把 AGY 的 OAuth 憑證抽取給第三方工具或改裝為 raw proxy**；因此自製額度查詢 Panel 不可抓取或外洩 OAuth Token。
  - `sunspotalgo` 提醒「排程開關全塞進一個視窗，容易忘記哪個還在背景跑」。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`Micky Yang (@yangmicky)`，Threads 實戰型創作者。
- **What**：展示以 Antigravity `plugins` + `ext-apps` 側欄 UI + 第三方外掛打造「單一視窗中控台（額度監看＋審片＋派工＋排程）」。
- **Why**：減少在 4、5 個網頁與終端視窗間來回切換的認知負荷，並透過 Context Mode 減少長輸出造成的 token 浪費。
- **How**：

```text
Antigravity 主視窗
  ├── 自製 MCP Apps 側欄 (modelcontextprotocol/ext-apps) ──▶ 額度監看 / 審片改標題 / 安全白名單排程
  ├── 跨 AI 派工 (keli-wen/cospan) ──▶ 背景呼叫 Claude Code / Codex / DeepSeek
  └── 輸出壓縮 (Domush/antigravity-plugin-context-mode) ──▶ 攔截大段輸出、減少 Context 消耗
```

- **When & Where**：重度使用 Antigravity 作為單一主控台，需要同時管理影音審片、排程與多模型協作的工作流。
- **Key Metrics / Numbers**：`ext-apps` `3,198` stars、`cospan` `190` stars、`antigravity-plugin-context-mode` `175` stars（宣稱減少 `90%+` Context size）；貼文附圖額度數據為脫敏示意。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - **跨 AI 派工（不採納 `cospan`）**：維護者本機已建置自有 `agent-relay`（含 Ed25519 簽章與 worktree 自動合併）及 Hermes Kanban，穩定度與安全邊界遠高於剛起步的 `cospan`，無須替換。
  - **額度監看與審片 Panel（維持合規底線）**：本機已有每日定時額度紀錄與 Hermes Desktop 控制台；若未來要為 Antigravity 製作輕量側欄（例如只讀本地待審清單或影片預覽），可參考官方 `modelcontextprotocol/ext-apps` 規格，但**嚴禁讀取或抽取 Google/Antigravity OAuth 憑證**。
  - **Context 壓縮（值得安檢評估）**：`Domush/antigravity-plugin-context-mode`（MIT）針對 Antigravity 插件體系做工具輸出壓縮，可與先前評估過的通用壓縮方案（`2026-11-29` 筆記）做比較；導入前必須先通過 `SanHsien/agent-safety-checks` 靜態安全掃描。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-08`**｜**[優先級：低]** 對 `Domush/antigravity-plugin-context-mode` 執行靜態安全掃描並評估其與本機 Context 壓縮規範的差異，同時整理 `modelcontextprotocol/ext-apps` 側欄開發邊界至 `docs/antigravity-context-mode-and-ext-apps-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\antigravity-context-mode-and-ext-apps-eval.md`（收錄於集群 1；**先經 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 檢驗後才可評估，不直接安裝進 `~/.gemini/config/plugins/`，亦不以 `cospan` 取代既有 `agent-relay`**）
  - **具體做法**：
    1. 唯讀檢視並對 `Domush/antigravity-plugin-context-mode` 執行靜態安全檢查（確認無不明網路外傳、無提權或讀取系統憑證）。
    2. 比對其輸出壓縮策略與本庫 `2026-11-29` 已收錄方案之異同，評估是否值得於 Antigravity 端採用。
    3. 摘錄 `modelcontextprotocol/ext-apps` 製作側欄 UI 的最小安全規格（明訂禁止讀取 OAuth 憑證、寫入／排程開關須白名單與人工確認）寫入 `docs/antigravity-context-mode-and-ext-apps-eval.md`。
  - **驗收標準（DoD）**：`docs/antigravity-context-mode-and-ext-apps-eval.md` 建立完成，內含 `antigravity-plugin-context-mode` 靜態掃描結論、與既有壓縮方案比較及 `ext-apps` ToS／憑證安全邊界，未改動全域 Antigravity plugins，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：docs/antigravity-context-mode-and-ext-apps-eval.md (commit 04c3bf62, safety scan EXIT=0)
