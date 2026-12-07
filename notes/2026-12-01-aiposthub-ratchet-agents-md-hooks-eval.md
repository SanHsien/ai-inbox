---
id: "2026-12-01-aiposthub-ratchet-agents-md-hooks-eval"
title: "Threads 評估：AI郵報介紹 Ratchet（itsthecsguy/ratchet）把 CLAUDE.md／AGENTS.md 規則轉為強制 Hooks——預設 fail-open、直讀指令繞過邊界與 Windows 編譯評估"
source_url: "https://www.threads.com/@aiposthub/post/DgZE3_ngS6I"
source_platform: "threads"
author: "@aiposthub (AI郵報)"
analyzed_at: "2026-12-01"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-04"
source_review: full
source_reviewed_at: "2026-12-01"
source_images: 1
source_replies: 5
source_review_note: "2026-12-01 透過未登入瀏覽器讀取完整貼文（含 share/_1jootk5O 跳轉後 canonical 頁）、連結預覽縮圖 1 張與全部 5/5 則可見回覆（含作者 2 則續串與 3 則網友技術反駁／評論）。另透過 GitHub API 唯讀核對 itsthecsguy/ratchet（v0.1.2 / 286 stars / MIT）之 README.md、CHANGELOG.md 與 SECURITY.md。"
status: done
cluster: 1
cluster_role: "規則轉Hook護欄"
short_title: "Ratchet規則轉Hook"
tags:
  - ratchet
  - agents-md
  - claude-md
  - hooks
  - fail-open
  - rust
  - antigravity
---

# Threads 評估：AI郵報介紹 Ratchet（itsthecsguy/ratchet）把 CLAUDE.md／AGENTS.md 規則轉為強制 Hooks——預設 fail-open、直讀指令繞過邊界與 Windows 編譯評估

- **來源貼文**：[Threads @aiposthub (`DgZE3_ngS6I`)](https://www.threads.com/@aiposthub/post/DgZE3_ngS6I)（原分享連結 `https://www.threads.com/share/_1jootk5O`；發布時間 `2026-12-01T04:02:55Z` / `2026-12-01 12:02 UTC+8`；瀏覽 `5,702`、讚 `50`、轉發 `1`、分享 `67`、回覆 `5`；貼文另附導讀文章 `https://www.aiposthub.com/ratchet-agent-rules-first-launch/`）
- **官方 GitHub 核對（`2026-12-01`）**：[`itsthecsguy/ratchet`](https://github.com/itsthecsguy/ratchet)（`MIT` / `286` stars / 建倉日期 `2026-11-28` / 最新版 `v0.1.2` / `17` commits / Rust）
- **發布平台 / 作者**：`threads` / `@aiposthub (AI郵報)`
- **分析日期**：`2026-12-01`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-15-danyuchn-pii-guard-claude-mod-eval.md`](./2026-11-15-danyuchn-pii-guard-claude-mod-eval.md)（本機 Fail-Closed 護欄與 Hook 跳過分支邊界）
  - [`notes/2026-10-18-claude-code-mods-self-extending-runtime.md`](./2026-10-18-claude-code-mods-self-extending-runtime.md)（Claude Code `sec-default` fail-closed 保護傘）
  - [`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`](./2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md)（`Sraavan/tripwire` 與確定性 Hook 裁決邊界）

---

## 0. 原始資料盤點（貼文、預覽縮圖、5 則留言與官方倉庫實查）

- **主貼文與作者續串（`DgZE3_ngS6I`＋2 則續串）**：
  - 主張 `Ratchet` 可自動檢查 `CLAUDE.md`、`AGENTS.md`、`SKILL.md`、在執行期阻擋違規指令與改檔，單次檢查約 `1.8 ms`、工具約 `5 MB`、無須 API Key、支援離線與 `MIT` 授權，支援 9 種 AI 工具（含 Claude Code、Cursor、Codex CLI、Antigravity、Gemini CLI 等），並提供 `shadow` / `warn` / `ask` / `enforce` 四級管控（作者續串未直接放 GitHub URL，改採留言「Agent」引流）。
  - **預覽圖（1 張，連結卡片縮圖）**：展示 `ratchet list`（`W102` 未檢查聲明、`W105` 斷鏈）與 `ratchet try "npm install lodash"` 依 `pnpm-only` 規則攔截並建議 `fix: pnpm install lodash`。
- **留言區技術反駁（3 則網友回覆，共 5/5 則已讀）**：
  1. **`@17teamtaiwan`（技術反駁）**：指出該專案極新（17 commits、15 個為同一作者、約 65k 行 Rust），**設計上預設為 `fail-open`**（內部錯誤、stdin 格式不對、逾時都會 exit 0 放行），定位適合開發輔助而非 signoff 等級護欄；另指出文件 `CHANGELOG.md` 與 `GUIDE.md` 之間對 `check: {command}` 的描述矛盾。
  2. **`@0xforg`（繞過邊界反駁）**：指出 hooks 只讀指令文字、不會跟著路徑走，對萬用字元、先 `cd` 再改檔或 `python -c` 等方式存在繞過限制。
  3. **`@f.a.n.g.l.u.o`**：對粉專推文品質提出負評（無技術細節）。
- **官方倉庫一手查證（`2026-12-01` `itsthecsguy/ratchet` `README.md`、`CHANGELOG.md`、`SECURITY.md`）**：
  - **證實預設 `fail-open`**：`CHANGELOG.md`（`v0.1.2`，`2026-11-30`）明載 `on_opaque` 預設為 `allow`（可選 `allow|ask|deny`），`fail_closed` 預設為 `false`（可改設 `fail_closed: true` 讓 hook 逾時、panic 或損毀輸入時改採 fail-closed）。
  - **證實直讀指令繞過邊界**：`CHANGELOG.md`（`v0.1.2`）明文承認 hook 僅讀取單行指令文字、不執行 shell，因此**不追蹤萬用字元或大括號展開（如 `cat .e*`）、先前的 `cd`、管道傳參（`xargs`）、目錄遞迴搜尋、直譯器（`python -c`）、`git show`、或先前呼叫已匯出的變數／腳本**；`v0.1.2` 另已補上 symlink 解析目標檢查，且拒絕 Agent 透過 shell 呼叫 `ratchet wrong / off / demote / uninstall / approve`。
  - **證實支援 Antigravity `.agent/` 與 `.agents/`**：`v0.1.2`（`#3`）明確支援掃描 `.agent/rules/**/*.md`、`.agent/skills/**/SKILL.md` 與 `.agent/AGENTS.md`。
  - **Windows 11 安裝落差**：`README.md` 預編譯釋出檔僅提供 **Linux（`x86_64/arm64`）與 macOS（`arm64/x86_64`）**；依 [`v0.1.2` 官方指南 `Limits and what is not built`](https://raw.githubusercontent.com/itsthecsguy/ratchet/v0.1.2/docs/GUIDE.md#limits-and-what-is-not-built) 明載**原生 Windows 支援尚未完成**（`README.md` 的一般原始碼安裝說明無法證明 Windows 可成功編譯或正常運作），實際於 Windows 11 原生環境下的編譯、shell 解析與 symlink 執行可行性尚待 `T-20261201-01` 評估。

---

## 1. 對現有系統的啟發與落差評估

```text
[Ratchet 兩層價值與邊界]
  ├── 層 1：靜態 Linter (ratchet lint) ──► 價值高（無副作用）
  │     └── 抓 W102 未強制規則、W103 過時路徑/符號/環境變數、W105 斷鏈、W108 空 glob
  │         （可與本倉庫 verify_inbox.py 互補）
  └── 層 2：執行期 Hooks (PreToolUse / Stop) ──► 屬開發輔助，非硬隔離護欄
        ├── 預設 fail-open（須顯式設定 fail_closed: true 與 on_opaque: deny）
        └── 依「繞過方式就是規格」原則：仍存在 cd / 萬用字元 / xargs / python -c 繞過面
```

- **靜態 Linter 對本機 `AGENTS.md` 與 `SKILL.md` 治理具直接參考性**：本機全域規範強調「不要有讀不到就放行的靜默失效」，而 `ratchet lint` 的 `W102`（提示文字可轉確定性規則）、`W103`（過時路徑／環境變數）、`W105`（斷鏈）與 `W108`（零匹配 glob）正好是 `AGENTS.md`／`SKILL.md` 長期維護常出現的靜默腐化問題。
- **不可誤當作高安全等級護欄**：印證留言區兩位工程師指出的限制——即使開啟 `fail_closed: true`，由於 Hook 只解析單行指令字串且不取代 OS 沙盒，無法防堵蓄意繞過（如 `python -c`、先 `cd` 或預先匯出變數）。僅適合定位為「防呆提醒＋低延遲 lint」，高風險權限仍須仰賴本機沙盒與確定性白名單檢查。

---

## 2. 行動清單（Action Items）

- [x] **`T-20261201-01`**｜**[優先級：中]** 唯讀檢閱 `itsthecsguy/ratchet`（`v0.1.2`，MIT）原始碼與 `docs/GUIDE.md`，評估靜態規則 Linter（`W102`–`W108`）、`fail_closed: true` 與 Windows 11 原生編譯可行性，產出 `docs/ratchet-rule-linter-and-hook-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\ratchet-rule-linter-and-hook-eval.md`
  - **執行步驟**：
    1. 唯讀檢閱 `itsthecsguy/ratchet`（釘選 `v0.1.2` 或當時最新 commit SHA）之 `docs/GUIDE.md`、`crates/ratchet-shell` 與 `crates/ratchet-hook`，確認 `CHANGELOG.md` 與 `GUIDE.md` 對 `check: {command}` 等規格是否一致，以及是否支援 Windows 11 原生 `cargo build` 與路徑處理。
    2. 拆解 `ratchet lint`（`W102`/`W103`/`W105`/`W108`/`E005`/`E006`）規則檢查邏輯，評估哪些檢查項目可吸收進 `ai-inbox` 或 `agent-assets` 的 Markdown 規則靜態檢查腳本。
    3. 依「繞過方式就是規格」列出 `fail_closed: true` + `on_opaque: deny` 下的放行／阻擋測試矩陣（含引號、先 `cd`、萬用字元、`xargs`、`python -c` 等反例），明確界定其與 OS 沙盒／確定性 Hook 的職責邊界。
    4. 產出 `docs/ratchet-rule-linter-and-hook-eval.md`（引用非 legacy 筆記時須使用反引號路徑）。
  - **驗收標準（DoD）**：產出 `docs/ratchet-rule-linter-and-hook-eval.md`，含固定 commit SHA、Windows 11 相容性結論、Linter 規則評估與繞過矩陣分析，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-07
  - **實作紀錄 / 證據**：產出 docs/ratchet-rule-linter-and-hook-eval.md（含 commit 023d97f6 唯讀檢閱、W102-W108/E005-E006 評估、Windows 11 結論與繞過矩陣）；verify_inbox.py 通過
