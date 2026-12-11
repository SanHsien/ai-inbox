---
id: "2026-12-05-ryanchou0210-x-post-reader-fxembed-eval"
title: "ryanchou0210《x-post-reader 免登入免 Cookie 讀 X》評估：FxEmbed 公開鏡像原理與替代 agent-reach Twitter Cookie 方案分析"
source_url: "https://www.threads.com/@ryanchou0210/post/DgiHHAyDilf"
source_platform: "Threads / GitHub"
author: "ryanchou0210 / escape9th"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-xpostreader"
revised_at: "2026-12-09"
status: done
cluster: 3
cluster_role: "免Cookie讀X工具"
short_title: "x-post-reader免Cookie讀X"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 2
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@ryanchou0210/post/DgiHHAyDilf，計 10 讚、2 轉發、1,237 瀏覽；無附圖）與全部 2 則網友留言（ultralab.tw 談減少工具鏈攻擊面、lin___55688 談工具整合），並直連官方 GitHub 倉庫 escape9th/x-post-reader（168 stars，MIT，README.md、scripts/xpost.py）完成一手查證。"
tags:
  - x-twitter
  - fxembed
  - cli
  - mcp
  - agent-skills
  - agent-reach
  - zero-cookie
---

# ryanchou0210《x-post-reader 免登入免 Cookie 讀 X》評估：FxEmbed 公開鏡像原理與替代 agent-reach Twitter Cookie 方案分析

- **來源連結**：[ryanchou0210 Threads 貼文（@ryanchou0210/post/DgiHHAyDilf）](https://www.threads.com/@ryanchou0210/post/DgiHHAyDilf)（短網址 `https://www.threads.com/share/BAXJh9QAew`）
- **官方一手倉庫實查（`2026-12-05`）**：
  - GitHub 倉庫：[`escape9th/x-post-reader`](https://github.com/escape9th/x-post-reader)（`168` stars、`16` forks、`MIT` 授權、建立於 `2026-10-09`、最近推送 `2026-10-18`）
  - 檔案組成：單支零依賴 Python 3 標準庫腳本 `scripts/xpost.py`（12.1 KB）＋ 可選 MCP server（`mcp/server.py`）＋ `SKILL.md`
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`templates/agent-reach/SKILL.md`](../templates/agent-reach/SKILL.md)（維護者於 `2026-11-16` 加註警告：禁止 `configure --from-browser` 與在主帳號 Chrome 啟用需登入平台；讀 X 仍須使用者手動提供 `auth_token`/`ct0` Cookie）
  - [`notes/2026-10-17-agent-reach-social-intelligence.md`](./2026-10-17-agent-reach-social-intelligence.md)（`Agent-Reach` 全網免 Key 檢索層）

---

## 0. 原始資料盤點（Threads 貼文、留言與 GitHub 一手倉庫）

- **貼文正文**：介紹 `escape9th/x-post-reader`（Skill / MCP / CLI 三合一），不登入、不設 Cookie、不用官方付費 API Key，改走 `FxEmbed`（`fxtwitter`）公開鏡像 API 唯讀取得 X（Twitter）貼文、串文（thread）、回覆、帳號時間線與熱門話題；並明確說明為唯讀工具，不能發文、按讚或讀取非公開內容。無附圖。
- **網友留言（`2/2` 則）**：
  - `ultralab.tw`：認同免登入走公開鏡像繞過 API 限制最省事，可縮小工具鏈攻擊面。
  - `lin___55688`：強調實務上把工具整合進工作流的步驟最關鍵。
- **GitHub 一手實查補充**：
  - `scripts/xpost.py` 僅 12.1 KB、純 Python 3 標準庫（無第三方套件依賴），會自動讀取 `HTTP_PROXY`/`HTTPS_PROXY` 與 Windows 系統代理。
  - 透過 `api.fxtwitter.com/2/...` 與 v1 API 取得結構化 JSON 並轉為 Markdown／JSON 輸出；其中單則推文 `v1_tweet()` 會依序嘗試 **`api.fxtwitter.com` → `api.vxtwitter.com` → Twitter 官方 `cdn.syndication.twimg.com`**（`scripts/xpost.py` 第 40–42、76–79 行）。
  - 作者在 README「Limitations」誠實揭露：**免費搜尋（`search`）接口屬淺索引，經常回空或 `404`，鏡像 API 限流約 `1000` 次／分鐘，以「直接讀推文／串文／回覆連結」最穩定**。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`escape9th`（開源作者），由社群帳號 `ryanchou0210` 轉介。
- **What**：零依賴 Python 腳本 `xpost.py`（另包 MCP 與 Skill），透過 `api.fxtwitter.com` 公開鏡像免登入讀取 X/Twitter 公開內容。
- **Why**：直接抓 `x.com` 只會拿到需要登入的 JS 空殼，官方 X API 又須付費申請 Key，且傳統「匯入瀏覽器 Cookie」方案有外洩與封號風險（本庫 `agent-reach` 範本亦提及社群 issue #498 封號回報）。
- **How**：

```text
x.com / twitter.com 連結或貼文 ID
       │
       ▼  scripts/xpost.py（純 Python 3 stdlib，免 Cookie／免 API Key）
api.fxtwitter.com（為主）──失敗時依序 fallback──▶ api.vxtwitter.com ──▶ cdn.syndication.twimg.com
       │
       ▼
乾淨 Markdown / JSON（正文、X Article 長文、媒體、瀏覽數、回覆串、thread）
```

- **When & Where**：當 `ai-inbox` 分析或資料蒐集遇到公開 `x.com`／`twitter.com` 貼文與回覆串時，作為第一線免瀏覽器、免 Cookie 讀取工具。
- **Key Metrics / Numbers**：`168` stars、`16` forks（`2026-12-05` 快照）、`MIT` 授權；`xpost.py` 單檔 `12.1 KB`、Python 3 零依賴。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - **補齊 `agent-reach` 讀 X 免 Cookie 路由**：本庫 [`templates/agent-reach/SKILL.md`](../templates/agent-reach/SKILL.md) 在 `2026-11-16` 加註警告禁止 `configure --from-browser`（避免需登入平台複製主帳號 Chrome 登入狀態），同檔仍保留由使用者手動提供 Cookie 之 `configure twitter-cookies` 指令。`x-post-reader` 走 `api.fxtwitter.com`（fallback `api.vxtwitter.com` 與 `cdn.syndication.twimg.com`）完全**免 Cookie、免登入**，可免除提供 `auth_token`/`ct0` Cookie 的需求。
- **採納與風險邊界**：
  - **建議採納模式（純 CLI 優先，不掛常駐 MCP）**：維持「減法與省 token 原則」，不掛 `mcp/server.py` 常駐；先在隔離沙盒通過 `SanHsien/agent-safety-checks` 靜態安全檢驗後，實測 `xpost.py` 的 `tweet`／`replies`／`thread` 在 Windows 11 上的實際可用率與格式。
  - **風險留意**：(1) 依賴第三方公開鏡像 `api.fxtwitter.com`、`api.vxtwitter.com` 與 `cdn.syndication.twimg.com` 的長期穩定性與限流（README 稱約 `1000` 次／分鐘）；(2) `search` 功能不穩不可依賴；(3) 讀回來的推文與回覆文字仍屬於不可信外部輸入，不可直接當指令執行。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-04`**｜**[優先級：低]** 靜態安檢並隔離實測 `escape9th/x-post-reader`（`scripts/xpost.py`）於 Windows 11 免 Cookie 讀取 X 推文、串文與回覆，評估作為 `agent-reach` Twitter 替代路由
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\x-post-reader-fxembed-eval.md`（收錄於集群 3；**先以 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 掃描通過後再於暫存目錄執行，不寫入全域 `~/.claude/skills/` 亦不啟用 MCP server**）
  - **具體做法**：
    1. 檢視並以 `agent-safety-checks` 靜態掃描 `escape9th/x-post-reader`（確認無讀本機 Cookie、外連端點僅限 `api.fxtwitter.com`、`api.vxtwitter.com` 與 `cdn.syndication.twimg.com`，並將 `vxtwitter` 穩定性納入風險評估）。
    2. 於暫存目錄以公開 X 貼文 URL 實測 `python xpost.py tweet`、`replies`、`thread`、`user` 在 Windows 11（含代理與 UTF-8 輸出）之實際回傳完整度與延遲。
    3. 整理實測結果與「何時改 fallback 到公開閱讀／瀏覽器」對照表至 `docs/x-post-reader-fxembed-eval.md`。
  - **驗收標準（DoD）**：`docs/x-post-reader-fxembed-eval.md` 建立完成，內含靜態安全掃描結果、Windows 11 實測指令與限制紀錄，未修改全域 skill／MCP 設定，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-11
  - **實作紀錄 / 證據**：docs/x-post-reader-fxembed-eval.md；依任務信改為唯讀檢閱；未跑安檢／API／Windows 代理；main 未釘 SHA，回覆完整度與延遲未知；整批驗證見 docs/evidence/relay-20261211-readonly-tasks.md
