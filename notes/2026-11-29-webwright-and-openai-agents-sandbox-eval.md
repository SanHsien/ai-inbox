---
id: "2026-11-29-webwright-and-openai-agents-sandbox-eval"
title: "LINE 舊筆記精選：微軟 Webwright、OpenAI Agents SDK（SandboxAgent）與 Hermes 自進化框架評估"
source_url: "https://github.com/openai/openai-agents-python"
source_platform: "LINE 歷史筆記 / GitHub / IT之家"
author: "社群分享（Microsoft Research / OpenAI / NousResearch）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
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

- **來源連結**：[`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) ｜ [`NousResearch/hermes-agent-self-evolution`](https://github.com/NousResearch/hermes-agent-self-evolution) ｜ [IT之家：微軟 Webwright 介紹](https://www.ithome.com/0/955/251.htm) ｜ [電腦王阿達：Hermes 自進化介紹](https://www.koc.com.tw/archives/639404)
- **發布平台 / 作者**：`LINE 歷史筆記` / `社群分享`（整理 `2026-05-14`、`06-06`、`06-17` 條目）
- **分析日期**：`2026-11-29`
- **當前狀態**：`📦 已歸檔 (Archived)`

---

## 0. 原始資料盤點

- **官方倉庫與來源核對（`2026-11-29`）**：
  | 專案 | 倉庫 / 來源 | 授權 / 星數 | 核心定位 |
  | :--- | :--- | :--- | :--- |
  | `OpenAI Agents SDK` | [`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) | `MIT` / `30,925` stars | 輕量 Python 多代理框架，內建標準化交接、歷史管理與 `SandboxAgent`（支援隔離容器檔案與指令操作） |
  | `Hermes Self-Evolution` | [`NousResearch/hermes-agent-self-evolution`](https://github.com/NousResearch/hermes-agent-self-evolution) | 無明確授權 / `5,797` stars | 以 `DSPy + GEPA` 演化式自動優化 Hermes Agent 的 Skills、Prompts 與程式碼 |
  | `Webwright` | [IT之家 #955251](https://www.ithome.com/0/955/251.htm) | 微軟研究院開源框架 | 約 1,000 行程式碼的 Code-first 網頁代理：直接寫 Playwright 腳本＋跑 bash＋查 log 自修，在 Online-Mind2Web 讓 GPT-5.4 跑分大幅躍升 |

---

## 1. 核心內容摘要（5W1H 初篩）

- **1. 微軟研究院 `Webwright`（約 1,000 行 Code-first 網頁代理）**：
  - 跳脫傳統「截圖／DOM → 預測單步點擊」模式，改讓模型在終端機直接撰寫 Playwright 腳本、執行、讀報錯與迭代修正（Runner ~150 行、模型介面 ~550 行、環境 ~300 行，無複雜多代理編排）。
  - 兩項核心機制：**自檢門控步驟（在全新環境重跑最終腳本確認成功，防 AI 過早宣告完成）**，以及**每 20 步自動壓縮歷史軌跡防上下文爆掉**。
- **2. `openai/openai-agents-python`（回應筆記原提問「能否用上、有無安裝價值」）**：
  - **評估結論：無須於本機全域安裝**。`openai-agents` 是給**開發者寫自建 Python 應用程式**呼叫的 SDK 函式庫（`uv add openai-agents`），不是給 Antigravity / Claude Code / Codex 本身掛載的插件；且其 `SandboxAgent` 涉及真實檔案與指令執行，官方與資安實務皆建議放進 Docker 隔離環境。未來僅在要開發獨立 Python 多代理後端服務時，於該專案虛擬環境按需引入即可。
- **3. `NousResearch/hermes-agent-self-evolution`**：
  - 透過 `DSPy + GEPA` 自動演化優化 Skills 與 Prompts；因倉庫未標示明確開源授權且會自動反覆呼叫模型跑演化評測（消耗大量額度），暫不建議在本機直接啟用。

---

## 2. 啟發與適用性評估

- **值得吸收的設計原則**：
  - `Webwright` 的「**全新環境重跑自檢門控**」與「**每 20 步壓縮長軌跡**」與本機 `verify_inbox.py` / `DIRECTOR-WORK` Git objects 乾淨重跑測試思路完全一致。
- **不需安裝／不建任務**：三者皆無須於本機全域安裝，歸檔至集群 1 備查。

---

## 3. 拆解待辦事項（Action Items）

- **待辦事項**：無（已明確回覆 `openai-agents` 無須全域安裝，歸檔至集群 1 備查）。
