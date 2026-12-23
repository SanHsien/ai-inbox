---
id: "2026-11-29-webwright-and-openai-agents-sandbox-eval"
title: "LINE 舊筆記精選：微軟 Webwright、OpenAI Agents SDK（SandboxAgent）與 Hermes 自進化框架評估"
source_url: "https://github.com/openai/openai-agents-python"
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_platform: "LINE 歷史筆記 / GitHub / IT之家"
author: "社群分享（Microsoft Research / OpenAI / NousResearch）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-carbon@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-12-23"
source_review: partial
source_reviewed_at: "2026-11-29"
source_images: 0
source_replies: 0
source_review_note: "來源為使用者 2026-05 至 2026-06 LINE 歷史筆記；已透過 GitHub API 核對 openai/openai-agents-python 與 NousResearch/hermes-agent-self-evolution 現況，並以公開檢索確認 ithome.com/0/955/251.htm 對應微軟研究院 Webwright。"
tags:
  - webwright
  - openai-agents-sdk
  - hermes-self-evolution
  - playwright
  - sandbox
status: archived
cluster: 1
cluster_role: "精簡代理框架評估"
short_title: "Webwright與AgentsSDK"
---

# LINE 舊筆記精選：微軟 Webwright、OpenAI Agents SDK（SandboxAgent）與 Hermes 自進化框架評估

- **來源連結**：[`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) ｜ [`NousResearch/hermes-agent-self-evolution`](https://github.com/NousResearch/hermes-agent-self-evolution) ｜ [IT之家：微軟 Webwright 介紹](https://www.ithome.com/0/955/251.htm) ｜ [電腦王阿達：Hermes 自進化介紹](https://www.kocpc.com.tw/archives/639404)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（整理 `2026-05-14`、`06-06`、`06-17` 條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`📦 已歸檔 (Archived)`

---

## 0. 原始資料盤點

- **官方倉庫與來源核對（`2026-11-29`）**：
  | 專案 | 倉庫 / 來源 | 授權 / 星數 | 核心定位 |
  | :--- | :--- | :--- | :--- |
  | `OpenAI Agents SDK` | [`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) | `MIT` / `30,925` stars | 輕量 Python 多代理框架，內建交接、歷史管理與 `SandboxAgent`（隔離能力取決於所選後端：官方文件於 Windows 提供 Docker 或 hosted sandbox 選項，可信 macOS/Linux 另有 Unix-local） |
  | `Hermes Self-Evolution` | [`NousResearch/hermes-agent-self-evolution`](https://github.com/NousResearch/hermes-agent-self-evolution) | `MIT`（README 聲明；外部規劃引擎 `Darwinian Evolver` 另為 `AGPL v3`） | 官方狀態表目前**僅實作 Skill 檔案優化**（`DSPy + GEPA`）；工具描述、系統提示詞、程式碼演化（規劃使用 `Darwinian Evolver`）與持續改進迴圈均仍屬**規劃中（Planned）** |
  | `Webwright`（現已改名 `CUAWright`） | [`microsoft/Webwright`](https://github.com/microsoft/Webwright) ／ [IT之家 #955251](https://www.ithome.com/0/955/251.htm) | 微軟研究院開源框架 | 官方 README 記載 `2026-05-04` 初版約 `1.5k` 行、`2026-09-01` 更新基準、`2026-10-03` 改名為 **CUAWright**；原 `2026-06` IT之家二手報導稱約 1,000 行且讓 GPT-5.4 在 Online-Mind2Web 跑分躍升（屬舊版二手轉述） |

---

## 1. 核心內容摘要（5W1H 初篩）

- **1. 微軟研究院 `Webwright`／`CUAWright`（Code-first 網頁代理，區分官方版本紀錄與二手報導）**：
  - **版本演進（官方 README）**：`2026-05-04` 初版約 `1.5k` 行、`2026-09-01` 更新基準、`2026-10-03` 正式改名為 **`CUAWright`**。
  - **二手報導轉述機制（待對照固定 commit 原始碼核實）**：`2026-06` IT之家與 LINE 筆記轉述稱其讓模型在終端機直接撰寫 Playwright 腳本、執行並讀報錯修正，並提及模組行數拆分（Runner ~150 行、模型介面 ~550 行、環境 ~300 行）、**在全新環境重跑最終腳本之自檢門控**，以及**每 20 步壓縮歷史軌跡**——這三項精確數字與機制未見於本次核對的官方 README 節錄，在未補齊對應 commit 原始碼前標為**二手轉述／未查證**。
- **2. `openai/openai-agents-python`（回應筆記原提問「能否用上、有無安裝價值」）**：
  - **作者評估結論：無須於本機全域安裝，按專案需求引入即可**。`openai-agents` 是給**開發者寫自建 Python 應用程式**呼叫的 SDK 函式庫（`uv add openai-agents`），不是給 Antigravity / Claude Code / Codex 本身掛載的插件；其 `SandboxAgent` 本身名稱不保證隔離強度，實際隔離取決於所選後端——依 [官方 Sandbox 文件](https://openai.github.io/openai-agents-python/sandbox/clients/)，Windows 環境可選 **Docker 或 hosted sandbox**（可信任的 macOS／Linux 本機開發另有 Unix-local）。未來僅在開發獨立 Python 多代理服務時，於專案虛擬環境按需設定對應後端即可。
- **3. `NousResearch/hermes-agent-self-evolution`**：
  - **官方現況與授權更正**：官方 README 明列專案本身採 **MIT** 授權（規劃用於程式碼演化的外部 `Darwinian Evolver` 另為 `AGPL v3`），且功能狀態表顯示**目前僅「Skill 檔案優化（`DSPy + GEPA`）」已實作**，其餘工具描述、系統提示詞、程式碼演化與持續自改進流程皆仍屬**規劃階段**。考量目前多數模組尚未實作，且演化評測需反覆呼叫模型（上游 README 列有費用估計，本機額度消耗未實測），作者評估暫不在本機啟用。

---

## 2. 啟發與適用性評估

- **設計理念類比（作者觀點）**：
  - 二手報導所描述的 `Webwright`「執行驗證門控」與「軌跡壓縮」在**高階設計理念**上，與本機強調外部驗證器把關（如 `verify_inbox.py`）的方向相近；惟兩者技術實作不同（`verify_inbox.py` 為靜態契約檢查，並非在全新環境重播最終瀏覽器腳本），不等同於相同驗證機制。
- **不需安裝／不建任務**：三者皆無須於本機全域安裝，歸檔至集群 1 備查。

---

## 3. 拆解待辦事項（Action Items）

- **待辦事項**：無（已明確回覆 `openai-agents` 無須全域安裝，歸檔至集群 1 備查）。
