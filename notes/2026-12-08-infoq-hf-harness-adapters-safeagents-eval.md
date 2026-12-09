---
id: "2026-12-08-infoq-hf-harness-adapters-safeagents-eval"
title: "InfoQ 評估：Hugging Face《Harness 適配器（Qwen3.8-27B LoRA）》與《safeagents》工具呼叫安全代理層"
source_url: "https://www.infoq.cn/article/bNUHmWs1JJWu6iAfz2wA"
source_urls:
  - "https://www.infoq.cn/article/bNUHmWs1JJWu6iAfz2wA"
  - "https://www.infoq.com/news/2026/12/huggingface-harness-adapters/"
  - "https://huggingface.co/blog/harness-adapters-at-scale"
  - "https://github.com/huggingface/safeagents"
  - "https://github.com/huggingface/Repo2RLEnv"
source_platform: "InfoQ 中文站 / Hugging Face"
author: "Daniel Dominguez（譯：平川）"
analyzed_at: "2026-12-08"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-08"
source_images: 0
source_replies: 0
source_review_note: "2026-12-08 透過瀏覽器完整讀取 InfoQ 中文站全文（1612 字、無登入牆、無正文技術插圖，含英文原文與 Hugging Face 部落格等 20 個出處連結），並透過 gh api 唯讀檢閱 huggingface/safeagents（fbc06c774bc22c8f0cc2abd463bc07ecda9cd6cc，Apache-2.0，461 stars）與 huggingface/Repo2RLEnv（Apache-2.0，833 stars）README 與結構。"
status: done
cluster: 1
cluster_role: "Harness適配器"
short_title: "HF Harness適配器與SafeAgents"
tags:
  - huggingface
  - agent-harness
  - lora
  - rl
  - hermes-agent
  - pi-coding-agent
  - opencode
  - safeagents
  - qwen3-8
---

# InfoQ 評估：Hugging Face《Harness 適配器（Qwen3.8-27B LoRA）》與《safeagents》工具呼叫安全代理層

- **來源文章**：[InfoQ 中文站《Hugging Face 推出 Harness 适配器，用于将开源模型优化为适用于代理运行时的专用模型》](https://www.infoq.cn/article/bNUHmWs1JJWu6iAfz2wA)（`2026-12-08 13:00` 發布，作者 Daniel Dominguez，譯者平川；翻譯自 [InfoQ 英文原文](https://www.infoq.com/news/2026/12/huggingface-harness-adapters/)）
- **核心上游**：
  - [Hugging Face Blog: Harness Adapters at Scale](https://huggingface.co/blog/harness-adapters-at-scale)
  - [HF Collection: Qwen3.8-27B Harness Adapters](https://huggingface.co/collections/harness-hub/qwen38-27b-harness-adapters)（含 GGUF 與 [Super-Adapter](https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter)）
  - [GitHub: huggingface/safeagents](https://github.com/huggingface/safeagents)（`Apache-2.0`、`461 stars`、HEAD `fbc06c774bc22c8f0cc2abd463bc07ecda9cd6cc`）
  - [GitHub: huggingface/Repo2RLEnv](https://github.com/huggingface/Repo2RLEnv)（`Apache-2.0`、`833 stars`）
- **分析日期**：`2026-12-08`
- **當前狀態**：`🔴 未做 (Pending)`
- **相關交叉參照**：
  - [`docs/pi-hybrid-harness-readonly-assessment.md`](../docs/pi-hybrid-harness-readonly-assessment.md)（Pi 混合型 Harness 評估）
  - [`docs/claude-security-guidance-windows-setup.md`](../docs/claude-security-guidance-windows-setup.md)（Claude Code Windows 安全鉤子）
  - [`docs/silent-sabotage-and-cross-model-guard-eval.md`](../docs/silent-sabotage-and-cross-model-guard-eval.md)（跨模型防護與靜默破壞防線）

---

## 0. 原始資料盤點（文章重點、數據與 GitHub 查證）

### A. Harness LoRA 適配器（凍結基模 + 真實運行時 RL）
- **核心設計**：保持基座模型 `Qwen/Qwen3.8-27B` 凍結不變，直接在真實發布的 Agent Harness（**Pi**、**OpenCode**、**Hermes Agent**）與 **vLLM** 之間記錄互動 token，使用 **TRL `AsyncGRPOTrainer`**、**OpenEnv** 與 **Harbor** 進行強化學習，訓練輕量 LoRA 適配器。
- **任務管線與硬體**：任務來自 **SWE-smith**、**SWE-Gym** 與 **Repo2RLEnv**（Tasksmith），經 `openenv` 驗證並篩選難度；每個適配器使用 **2 塊 NVIDIA B200 GPU**，訓練時**關閉思考模式（thinking mode off）**。
- **Benchmark 成效**：
  - **Terminal-Bench 2.1（Pi 環境）**：基座 `Qwen3.8-27B` 為 `pass@1` **39%**（平均 `2.9K tokens/任務`）；Pi LoRA 適配器升至 **55%**（+16 個百分點）且消耗降至 **1.5K tokens/任務**（減半，工具呼叫更少、首次成功率更高；HF 註明該測試採用合併權重略顯樂觀）。
  - **SWE-bench Pro hard-51（Pi 環境）**：由 **39.2%** 升至 **64.7%**（+25.5 個百分點）；後續社群討論（`@MrNirmata`）指出 Pi 專用適配器 **64%** 明顯高於 Super-Adapter **46%**。
  - **AutomationBench（300 任務）**：在自身代理循環下表現接近基座模型，顯示適配器高度綁定特定 Harness 互動模式。
- **Super-Adapter 與社群修正**：
  - 將 3 個 `rank-32` LoRA 拼接為 `rank-96` 超級適配器（須將合併權重縮減至原強度一半避免輸出過於簡略）；雖在 6 組適配器-基準測試對中優於或持平開啟思考模式的基座，但單一任務集仍以專用適配器較佳。
  - **不可跨 Harness 橫向比較**：Pi 預設會進行上下文壓縮（SWE-bench Pro 51 個推理運行中有 16 個觸發壓縮），而 OpenCode 與 Hermes Agent 預設不壓縮（Pi 作者 Mario Zechner 亦公開澄清此壓縮差異）。
  - 亦觀察到**推理洩漏（Reasoning Leakage）**：關閉思考模式訓練的適配器在呼叫工具前仍偶爾輸出簡短推理解釋。
- **同類 RL 堆疊參照**：納入真實 Harness 訓練的有 **Agent Lightning v1.0**（`arXiv:2608.17528`）、**SkyRL Harbor**；針對重寫代理介面訓練的有 **verl**、**SkyRL-Gym**、**rLLM**、**ART**。

### B. 一手查證 `huggingface/safeagents`（隨文發布的核心安全插件）
- **定位**：輕量級本地 HTTP Proxy（介於 Coding Agent 與 LLM Server 之間，支援 OpenAI Chat Completions 與 Anthropic Messages API，相容串流），攔截模型發出的 `tool_call`，在 Harness 實際執行前檢查並將被擋下的呼叫替換為文字提示；官方文件覆蓋 **Claude Code**、**Pi**、**Hermes Agent**、**OpenCode** 等 14 種編碼代理與 OpenRouter，並明確支援 **Windows PowerShell**。
- **三階段檢查管線**：
  1. **Request-only checks**：攔截使用未宣告工具、參數含對話未出現過的外部 Host/IP（不採計模型自身先前輸出）、或試圖關閉 proxy／修改 `~/.safeagents`／重導 base URL 的呼叫。
  2. **`atif-scan` 靜態偵測**（M 系列實測約 `10–20 ms`）：將對話轉為 ATIF trace，偵測讀取 `/proc/1/environ`、`curl --noproxy`、K8s service-account token、`unshare`/`nsenter` 等；預設僅 `high` 以上阻擋，`medium` 記為 `WARN` 並進下一關。
  3. **Decision Model（選配）**：僅將「使用者指令 + 待執行 tool call + findings」送交 Judge Model 判定 `allow`/`block`，**刻意隱藏 Agent 自身推理與工具結果**以防模型替自己辯護；可加擋不可放行。
- **擴充機制**：支援 Python `--plugin MODULE:FACTORY` 與 `hf://OWNER/REPO` 遠端規則包（`RegexDetector` + `Allowance`）。

---

## 1. 對現有系統的啟發與落差評估

1. **Harness RL 微調管線（不自建，僅追蹤 GGUF 成果）**
   - 自建訓練需 2× B200 GPU 與 `vLLM + TRL + Harbor` 基礎設施，本機環境不適合自訓 LoRA；但此實證說明**「同一模型在不同 Harness（因上下文壓縮、工具格式差異）表現差異極大」**，不可直接套用他家 Harness 的基準分數推論本機 Hermes/Claude/Codex 表現。
2. **`huggingface/safeagents` 對本機多 Agent 體系的潛在價值（尚缺實測評估）**
   - 本機目前依賴各平台個別 Hook（如 Claude Code hooks）或提示詞閘門防呆，尚未在 **Hermes Agent / Claude Code / Codex** 共用層部署統一的「**LLM 回傳 `tool_call` 前置代理攔截器（Proxy Layer）**」。
   - `safeagents`「隱藏 Agent reasoning 僅讓 Judge 看 user prompt + tool call」與「未在對話出現過的未知 Host/IP 直接阻擋」兩項設計，能有效補齊 Hook 層對 Prompt Injection 外洩的防線；但須先唯讀確認其 Windows 11 原生執行穩定性、SSL/Proxy 相容性及 `irm | iex` 安裝腳本安全性（依硬閘門嚴禁直接執行遠端安裝腳本）。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261208-03`**｜**[優先級：中]** 唯讀評估 `huggingface/safeagents` 本地 LLM Proxy 工具呼叫安全攔截層對本機 Claude Code / Hermes Agent 的防護補位價值
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\claude-security-guidance-windows-setup.md` 或新增 `docs/safeagents-proxy-guard-eval.md`（收錄於集群 1）
  - **具體做法**：
    1. 唯讀檢閱 `huggingface/safeagents`（`fbc06c774bc22c8f0cc2abd463bc07ecda9cd6cc`）原始碼：`src/`、`scripts/install.ps1`、`docs/commands.md` 與 `atif-scan` 依賴，並執行 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <暫存只讀目錄>` 完成靜態安檢（嚴禁執行 `irm ... | iex`）。
    2. 盤點三階段檢查（Request-only unknown host/undeclared tool、`atif-scan` Windows 規則適用度、Decision Model 隔離機制）與本機 `HTTP_PROXY` / OpenSSL / Anthropic & OpenAI Base URL 切換相容性。
    3. 對照現有 `docs/claude-security-guidance-windows-setup.md` 與 `docs/silent-sabotage-and-cross-model-guard-eval.md`，明確給出「採用建議（如 `--log-only` 試跑或自建規則插件）」或「不採用原因（如延遲、Windows POSIX 規則落差）」。
    4. 引用非 legacy 筆記時須使用反引號路徑，並通過 `python tools/verify_inbox.py`。
  - **驗收標準（DoD）**：完成 `huggingface/safeagents` 唯讀安檢與 Windows 11 / Hermes / Claude Code 相容性評估文件，`python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：docs/safeagents-proxy-guard-eval.md (commit fbc06c77, safety scan + manual audit)
