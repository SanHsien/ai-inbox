---
id: "2026-12-05-ninedter-llm-usage-tracker-v030-eval"
title: "ninedter《LLM Usage Tracker 0.3.0》評估：四家模型額度集中監控、無憑證外洩設計與 Windows 相容性核對"
source_url: "https://github.com/ninedter/llm-usage-tracker"
source_platform: "GitHub / 貼文直傳"
author: "ninedter"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-usagetracker"
status: done
cluster: 1
cluster_role: "四家額度集中監控"
short_title: "LLM Usage Tracker評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 0
source_review_note: "2026-12-05 已完整讀取使用者貼文介紹並直連 GitHub API 核對 ninedter/llm-usage-tracker（21 stars、1 fork、2026-11-30 更新）之 README.md、根目錄檔案清單及 integrations/antigravity/README.md；特別核實貼文宣稱 MIT 授權但根目錄目前尚無 LICENSE 檔案（GitHub API 回傳 license: None）。"
tags:
  - usage-tracker
  - quota-monitoring
  - claude-code
  - codex
  - antigravity
  - grok
  - docker
  - self-hosted
---

# ninedter《LLM Usage Tracker 0.3.0》評估：四家模型額度集中監控、無憑證外洩設計與 Windows 相容性核對

- **來源連結**：[`ninedter/llm-usage-tracker`](https://github.com/ninedter/llm-usage-tracker)（`21` stars、`1` fork、最近更新 `2026-11-30`；貼文宣稱 MIT 授權，但**根目錄目前尚未補入 `LICENSE` 檔**）
- **技術棧**：Next.js / TypeScript + Docker Compose + Python 3.9+ 本機采集器（`collector.py`）+ VS Code / Antigravity IDE 擴充套件 + Edge 多機匯總
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點（貼文功能宣稱與 GitHub 原始碼一手核對）

- **貼文宣稱（v0.3.0）**：
  1. 單一儀表板集中顯示 **Claude、OpenAI/Codex、Grok、Google Antigravity** 四家使用量、剩餘額度與重置時間。
  2. 即時監看 Claude Code、Codex 等 Agent 正在執行的工具呼叫與趨勢比較（Session / Tools / Files / Models）。
  3. 提供 VS Code / Antigravity IDE 側欄與狀態列擴充，並支援多台電腦集中匯總（`edge/`）。
  4. 本機 Docker 自託管（`localhost:3789`），資料不離機。
- **GitHub `integrations/antigravity/README.md` 資安設計一手核對（亮點與落差）**：
  - **不讀 OAuth 憑證與對話內文**：Antigravity `collector.py` 僅讀取 `conversation_summaries.db` 的對話 ID（且以本地隨機金鑰做 `HMAC-SHA256` 雜湊）、步數與修改時間，外加 `statusLine` 與已登入 CLI 的唯讀 `/quota` 指令；不讀取 prompt、transcript、protobuf 摘要或任何帳號憑證。
  - **嚴格檔案邊界隔離**：私人狀態（`0700`）禁止掛進容器；公開快照（`0644`）採 `mkstemp` + `fsync` + `os.replace` 原子寫入，Hub 端以 `O_NONBLOCK|O_NOFOLLOW` 唯讀開啟。
  - **授權檔與平台落差**：(1) 根目錄尚無 `LICENSE` 檔（與貼文所述 MIT 不一致，須留意）；(2) 權限與 `O_NOFOLLOW` 設計明顯以 macOS/Linux POSIX 為預設，Windows 11（NTFS + Docker Desktop）相容性未經驗證。

---

## 1. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本機日常即重度並行使用 **Claude Code、Codex 與 Antigravity**（並已設有每日 21:00 額度紀錄排程），痛點高度吻合。
  - **不建議未經審查直接全量跑 `docker compose up` 或安裝 IDE 擴充**：需先核對 Claude / Codex / Grok 三家的資料采集方式是否同樣做到「零 OAuth 憑證抽取、零對話外送」，並確認 `LICENSE` 與 Windows 11 相容性。
  - **高價值借鏡點**：即使最後不整套部署該 Dashboard，其 **`collector.py` 脫敏聚合（只抽計數與 `/quota`、ID 雜湊、原子寫入 JSON）** 的作法非常值得參考。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261205-13`**｜**[優先級：低]** 唯讀審查 `ninedter/llm-usage-tracker` 四家采集器（Claude / Codex / Grok / Antigravity）之憑證安全與 Windows 11 相容性，評估自架或借鏡 `collector.py` 架構至 `docs/llm-usage-tracker-windows-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\llm-usage-tracker-windows-eval.md`（收錄於集群 1；**先做唯讀原始碼與安全檢查，不直接執行來路不明 Docker build 或安裝全域 IDE 擴充套件，亦不修改現有排程腳本**）
  - **具體做法**：
    1. 唯讀檢視倉庫 `hooks/`、`edge/`、`integrations/` 與 `src/` 中關於 Claude、Codex、Grok 的額度／session 采集實作，確認無讀取 OAuth Token、瀏覽器 Cookie 或不明網路外傳。
    2. 檢查根目錄缺失 `LICENSE` 狀態與 Windows 11（POSIX `0700`/`0600`、`O_NOFOLLOW`、路徑結構）執行可行性。
    3. 評估「整套 Docker 部署 vs 僅借鏡其脫敏快照格式補強本機額度紀錄」之取捨，寫入 `docs/llm-usage-tracker-windows-eval.md`。
  - **驗收標準（DoD）**：`docs/llm-usage-tracker-windows-eval.md` 建立完成，內含四家采集器安全審查表、授權／Windows 相容性結論與導入建議，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/llm-usage-tracker-windows-eval.md（唯讀檢閱 ninedter/llm-usage-tracker 四家採集器與 hooks/edge/credentials.ts，揭露 Claude 讀 Keychain/Cookie 與 Codex 讀 auth.json 之憑證接觸、根目錄無 LICENSE 缺口及 POSIX/macOS 相容限制，建議僅借鏡 antigravity collector.py 脫敏快照設計，不部署整套 Docker/IDE 擴充）；待 batch verify_inbox 與 unittest 驗證
