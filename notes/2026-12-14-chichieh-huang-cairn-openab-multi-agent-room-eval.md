---
id: "2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval"
title: "Chichieh Huang《Cairn 共用大腦＋OpenAB Room 串聯雲端與本機 Agent》評估：Outbound Switchboard 閘道與跨代理記憶實查"
source_url: "https://www.facebook.com/groups/1224997379198346/permalink/1475567160808032/"
source_urls:
  - "https://www.facebook.com/groups/1224997379198346/permalink/1475567160808032/"
  - "https://github.com/openabdev/openab-sb"
  - "https://github.com/Cairn-ink/cairn-memory"
  - "https://cairn.ink/"
source_platform: "Facebook (Claude Taiwan / Chichieh Huang)"
author: "Chichieh Huang"
analyzed_at: "2026-12-14"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4; antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
revised_at: "2027-01-01"
source_review: full
source_reviewed_at: "2026-12-14"
source_images: 1
source_replies: 8
source_review_note: "2026-12-14 透過已登入瀏覽器完整讀取社團貼文全文（535 讚、48 留言、121 分享）、1 張架構圖與留言區關鍵討論串（含作者回覆 Orca/Cindy 差異、衝突處理原則與 3 個外連網址）；另對 Cairn-ink/cairn-memory（main@fdbdd7b）與 openabdev/openab-sb（main@09f7023）完成唯讀 shallow clone、README 核對與安全掃描。"
status: done
cluster: 3
cluster_role: "OpenAB共腦室"
short_title: "Cairn記憶與OpenAB多代理室"
tags:
  - multi-agent
  - mcp
  - openab
  - cairn-memory
  - muse-bot
  - agent-memory
  - switchboard
  - facebook
---

# Chichieh Huang《Cairn 共用大腦＋OpenAB Room 串聯雲端與本機 Agent》評估：Outbound Switchboard 閘道與跨代理記憶實查

- **來源貼文**：[Claude Taiwan 社團貼文（Chichieh Huang）](https://www.facebook.com/groups/1224997379198346/permalink/1475567160808032/)（`535` 讚、`48` 則留言、`121` 次分享）
- **連動開源專案**：
  - [`openabdev/openab-sb`](https://github.com/openabdev/openab-sb)（`MIT`、`32` stars、`main@09f7023`，OpenAB Switchboard）
  - [`Cairn-ink/cairn-memory`](https://github.com/Cairn-ink/cairn-memory)（`Apache-2.0`、`94` stars、`main@fdbdd7b`，[cairn.ink](https://cairn.ink/)）
- **分析日期**：`2026-12-14`
- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261214-02`，低優先級）
- **相關交叉參照**：
  - [`notes/2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md`](2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md)（`gemini-local-mcp` 單機 Tailscale Funnel 直連模式對照）
  - [`notes/2026-12-05-chichieh-huang-multi-session-desk-engineering-eval.md`](2026-12-05-chichieh-huang-multi-session-desk-engineering-eval.md)（同作者多 Session 協作工程規範評估）

---

## 0. 貼文核心主張與一手實碼查核差異

作者主張透過 **OpenAB Room** 串接純雲端 Agent（Meta Muse、OpenAI Dot、Anthropic Duet、xAI Grok Bot）與本機 Coding Agent（Codex、Claude Code），使其可在同一個 Room 內互 `@` 協作，並以 **Cairn** 作為跨工具共用記憶層；針對留言區對衝突寫入的疑問，作者回應系統採「保留多方記憶並標註關聯、檢索時一併調出」，而非強制覆寫單一真相。

核對兩座官方倉庫 README 後之關鍵差異與平台邊界如下：

| 專案 | 實碼架構與亮點 | 一手文件查核之限制／落差 |
| --- | --- | --- |
| `openabdev/openab-sb` (`09f7023`) | **Outbound WebSocket Switchboard**：NAT 後的本機電腦主動出站撥號至 `GET /vm/attach` 提供 MCP，雲端 Agent 帶獨立 Bearer token 呼叫 `POST /mcp/{computer}`，支援 `per-caller allowlist`（deny by default）與有上限之記憶體内 Agent-to-Agent Chat Room。明確警告應使用隔離專用瀏覽器 profile，勿暴露日常登入工作階段。 | `README.md` Callers 實測表僅標記 **Muse**（`2026-10-26` POC）與 **OpenAI Dots**（via OAuth bridge + room gateway）跑通；**`Grok Bot` 與 `Claude Duet` 明確標示 `not tested`**（貼文提及全串通應為作者自改或尚未回併上游之實驗串接）。 |
| `Cairn-ink/cairn-memory` (`fdbdd7b`) | `@cairn-ink/memory`（Node 22.16+）提供來源可追溯（receipts）的跨會話記憶，區分免費 Local 模式（SQLite）與付費 Cloud 模式（`cairn.ink` 帳號自動擷取＋跨機同步）。 | Local 模式自動儲存對話**僅支援 Linux 與 WSL**（macOS 僅支援 Claude Code），**不直接支援原生 Windows**；跨電腦同步與雲端自動記憶屬 `cairn.ink` 託管服務。 |

---

## 1. 唯讀安全掃描（`verify_agent_skill_pack_safety.py`）

2026-12-14 於隔離暫存區執行 `verify_agent_skill_pack_safety.py --pack`：

| 倉庫 | 掃描摘要 | 人工覆核結論 |
| --- | --- | --- |
| `openabdev/openab-sb` (`09f7023`) | `59` 檔：`FAIL 0`、`REVIEW 1`、未掃描 `1`（`EXIT=2`） | 唯一 `REVIEW` 為 `.git/hooks/pre-receive.sample`（Git 範例檔），未掃描為 `docs/dot-room-flow.png`；程式碼本身極為乾淨。 |
| `Cairn-ink/cairn-memory` (`fdbdd7b`) | `5,225` 檔：`FAIL 141`、`REVIEW 120`、未掃描 `27`（`EXIT=1`） | 大量 `FAIL` 集中於 `evaluation/codex-a7/`（無頭評測腳本設定 `approval_policy: never`、`--dangerously-bypass-hook-trust` 及測試 `.jsonl` fixtures）與 `integrations/codex/context.mjs` 防護正則；另含 `27` 個未掃描二進位／大型語料／打包 `.tgz` 與 `tiktoken_bg.wasm`，若擬採用核心套件需進一步拆檢實際執行路徑。 |

---

## 2. 可執行待辦事項（Action Items）

- [x] **`T-20261214-02`**｜**[優先級：低]** 撰寫「OpenAB Switchboard Outbound MCP 閘道與既有 `agent-relay`／`gemini-local-mcp` 架構對照」至 `docs/openab-switchboard-vs-local-bridge-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\openab-switchboard-vs-local-bridge-eval.md`（收錄於集群 3；純唯讀架構評估，不在本機安裝 `openab-sb` 或 `@cairn-ink/memory`）
  - **具體做法**：
    1. 分析 `openabdev/openab-sb@09f7023` 的「Outbound WebSocket（免開 Inbound Port）＋Per-Caller Allowlist＋Agent-to-Agent Room」模式，與 [`notes/2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md`](2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md)（`gemini-local-mcp` 單機 Tailscale Funnel 直連）比較網路曝險與多機擴展性。
    2. 評估該模式對維護者現有 `agent-relay`（跨 Antigravity／Claude／Codex／Hermes 協作）與未來串接雲端 Agent（Muse／Dots）時，如何借鏡其 `audit.jsonl` 與隔離瀏覽器 profile 規範。
    3. 記錄 `Cairn-ink/cairn-memory` 對比現行 `C:\GitHub\agent-assets` Git SSOT 的記憶衝突與原生 Windows 支援邊界，明確界定不重複導入的理由。
  - **驗收標準（DoD）**：完成 `docs/openab-switchboard-vs-local-bridge-eval.md`，完整對比 Outbound Switchboard、Tailscale Funnel 與現有 `agent-relay`／`agent-assets` 邊界，未跨倉改動或安裝外部套件，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-19
  - **實作紀錄 / 證據**：Codex 產出 `docs/openab-switchboard-vs-local-bridge-eval.md`（relay 897e815）；依安全規則只讀第三方原始碼、未執行；verify_inbox 與單元測試通過

---

## 3. 2027-01-01 追蹤更新：`cairn.ink` 託管版社團貼文與 `cairn-memory@9690beb` 實查

- **來源貼文**：[台灣 Muse AI 實戰社群 — Chichieh Huang](https://www.facebook.com/groups/1031031590084493/posts/1604531949401118/)（`2026-12-31`–`2027-01-01`，`197–199` 心情／`26` 留言讀得 `22` 則／`59` 分享／`2` 張附圖）。
- **核心進展**：
  - 主打免自架主機的 `cairn.ink` 託管服務，串接 `Muse`、`Claude Duet`、`Grok Bot`、`ChatGPT Dot` 與本機 `Claude Code`、`Codex`；Web UI 截圖（圖 2）另列出 `Grok Build (Cursor)`、`VS Code`、`Antigravity`、`Perplexity`、`Hermes`（尚未全數勾選）。
  - **官方定價核實（`cairn.ink`）**：Free（`$0`）含每月 `200` 次 AI 整理請求與每日 `200` 則 AI 互傳訊息；Pro（早鳥 `$7.50/月` 或 `$90/年`，原價 `$18`）為每月 `1,500` 次／每日 `1,000` 則；Team 客製報價。
  - **倉庫成長**：[`Cairn-ink/cairn-memory`](https://github.com/Cairn-ink/cairn-memory)（Apache-2.0，`2027-01-01` 最新 commit `9690beb`）stars 由 `94` 增至 **`188`**（`40` forks / `186` open issues）。
- **實讀 `README.md`（`9690beb`）新增／未解限制**：
  1. **原生 Windows 仍不支援自動記憶擷取**：Local 與 Cloud 模式之 Codex 自動儲存仍限 **Linux 與 WSL**（macOS 僅支援 Claude Code）。
  2. **npm `0.7.8` 隱私提醒**：在 Local 模式與 Cloud 模式的 Codex 下，執行「忘記／修正」的那一輪對話仍可能被存檔並保留原本想刪除的內容；須另以 `raw delete`（Local）或 `cairn.ink` 的 `Sources`（Cloud）刪除原始對話。
  3. **Node 效能回歸與模式隔離**：`Node.js 24.22.3`（SQLite `3.54`）檢索效能下降；同一台電腦僅能執行 Local 或 Cloud 其一，資料不互通。
- **留言區實戰補充**：
  - 作者承認雲端 bot 有休眠延遲（如 `Muse` 睡著須等醒來），且存取記憶與互傳會增加 Token。
  - 作者本人**少讓 AI 多輪自由討論**（「要他們討論出來就是一坨」），實際用於單向派工（例：`Codex` 開發 → `Grok Bot` 貼 X → `Muse` 貼 FB/Threads）。
  - 網友 `Gordon Chan` 點出交接資訊散失與跨模型理解偏差；`Huang Henry` 提另用 `crosswalk` 但像白板需手動提醒回覆。
- **結論不變**：維護者既有 `SanHsien/agent-relay` 與 `SanHsien/agent-assets`（私有）Git SSOT 已覆蓋原生 Windows 跨 Agent 協作與記憶，不建議將高敏程式或憑證脈絡放入第三方託管 `cairn.ink`。
