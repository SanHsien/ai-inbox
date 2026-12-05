---
id: "2026-12-05-ailaodao-chrome-devtools-mcp-cli-skills-eval"
title: "ailaodao《Chrome DevTools MCP》評估：v1.15.0 雙模態（MCP vs 獨立 CLI + 8 官方 Skills）、隱私遙測預設與本機除錯隔離邊界"
source_url: "https://www.threads.com/@ailaodao/post/DgkPlHYlZWM"
source_platform: "Threads / GitHub"
author: "ailaodao / Google ChromeDevTools"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-chromedevtools"
status: pending
cluster: 3
cluster_role: "瀏覽器除錯CLI"
short_title: "ChromeDevToolsMCP評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 0
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@ailaodao/post/DgkPlHYlZWM，計 4 讚、3 轉發、393 瀏覽；無附圖與無留言回覆），並直連官方 GitHub 倉庫 ChromeDevTools/chrome-devtools-mcp（60,791 stars，v1.15.0 README.md、package.json、releases、skills/ 目錄）完成一手事實、CLI 雙模態與遙測開關查證。"
tags:
  - chrome-devtools
  - mcp
  - cli
  - puppeteer
  - web-performance
  - debugging
  - agent-skills
---

# ailaodao《Chrome DevTools MCP》評估：v1.15.0 雙模態（MCP vs 獨立 CLI + 8 官方 Skills）、隱私遙測預設與本機除錯隔離邊界

- **來源連結**：[ailaodao Threads 貼文（@ailaodao/post/DgkPlHYlZWM）](https://www.threads.com/@ailaodao/post/DgkPlHYlZWM)（短網址 `https://www.threads.com/share/BAUIMxputU`）
- **官方一手倉庫實查（`2026-12-05`）**：
  - GitHub 倉庫：[`ChromeDevTools/chrome-devtools-mcp`](https://github.com/ChromeDevTools/chrome-devtools-mcp)（`60,791` stars、`4,965` forks、`Apache-2.0` 授權、最近推送 `2026-12-03`）
  - 最新版本：`chrome-devtools-mcp-v1.15.0`（`2026-12-02` 發布）；`package.json` 同時提供兩個執行檔：`chrome-devtools-mcp`（MCP Server）與 `chrome-devtools`（獨立 CLI）
  - 官方內建 `skills/`（共 8 支）：`a11y-debugging`、`chrome-devtools-cli`、`chrome-devtools`、`cookie-debugging`、`debug-optimize-lcp`、`inspect-in-devtools`、`memory-leak-debugging`、`troubleshooting`
- **分析日期**：`2026-12-05`
- **當前狀態**：`🔴 未做 (Pending)`
- **相關交叉參照**：
  - [`notes/2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md`](./2026-11-08-claude-code-domain-skill-packs-media-design-social-claudex.md)（先前僅於設計工具清單略提名字，未做單獨實務評估）
  - [`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md)（全端部署與瀏覽器檢查規格）

---

## 0. 原始資料盤點（Threads 貼文與 GitHub 一手倉庫）

- **貼文正文**：介紹 `ChromeDevTools/chrome-devtools-mcp`（當日 GitHub 熱榜 `+158★`），主打用 `npx -y chrome-devtools-mcp@latest` 即可讓 Claude／Cursor／Copilot 控制與檢查執行中的 Chrome：讀取 DevTools performance trace、網路請求、截圖與帶 source map 的 Console 錯誤、走 Puppeteer 自動等待、支援終端 CLI，並內建無障礙／LCP／記憶體洩漏／Cookie 等技能。該串文無附圖、無留言回覆（`0` 則）。
- **GitHub 一手實查補充（貼文未提及的關鍵細節）**：
  1. **已達 `60,791` stars 的成熟官方專案**（`v1.15.0`），且 **`bin` 已拆出獨立 `chrome-devtools` CLI**（搭配 `chrome-devtools-cli` skill），可不掛常駐 MCP Server。
  2. **預設遙測與外部 API 呼叫**：官方 README 明載 **Usage statistics 預設開啟**（需加 `--no-usage-statistics` 或設環境變數 `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS=1` 關閉），且效能工具預設會將 trace URL 送往 Google **CrUX API**（需加 `--no-performance-crux` 關閉）。
  3. **明確免責安全警告**：工具會將瀏覽器與 DevTools 內的頁面內容與資料完全暴露給 MCP Client，**嚴禁在掛載敏感個資或已登入帳號的瀏覽器視窗下使用**。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Google Chrome DevTools 團隊官方維護，社群帳號 `ailaodao` 轉介。
- **What**：專為 Coding Agent 打造的 Chrome DevTools 自動化與診斷工具套件（支援 MCP Server 與獨立 CLI 雙模式 + 8 個領域除錯 Skills）。
- **Why**：單靠靜態程式碼閱讀或簡易無頭截圖，難以診斷執行期 LCP 效能瓶頸、Memory Leak、Console source-map 堆疊、Cookie/Auth 狀態與 A11y 樹問題。
- **How**：

```text
Coding Agent (Claude Code / Codex / Cursor / Hermes)
   ├── 路線 A：常駐 MCP Server (chrome-devtools-mcp) ── 會持續佔用 tool schema context
   └── 路線 B：按需執行 CLI (chrome-devtools + skill) ── 僅在需要抓 trace/LCP/heap 時呼叫（省 token）
          │
          ▼  (加註 --no-usage-statistics --no-performance-crux + 隔離 Chrome Profile)
     本機測試中 Chrome / Chrome for Testing ──▶ 輸出 trace / console / network / a11y 診斷
```

- **When & Where**：前端開發、LCP 效能調校、記憶體洩漏排查、或 `localhost`／Staging 網頁 UI 自動化除錯。
- **Key Metrics / Numbers**：`60,791` stars、`4,965` forks、發布至 `v1.15.0`、內建 `8` 個官方除錯技能。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 維護者環境已有 Hermes `browser_exec`（含 CDP / `Accessibility.getFullAXTree`）與 Playwright e2e 測試（`AI_INBOX_BROWSER_TESTS=1`），但對於**效能 Trace 分析（LCP）、Memory Leak Heap Snapshot 與帶 Source Map 的 Console 除錯**目前缺少標準化 CLI 腳本與診斷 Skill。
- **落差與採納判斷**：
  - **值得採納的方向（CLI-first，不裝常駐 MCP）**：
    - 不建議把 `chrome-devtools-mcp` 寫進全域 `~/.claude.json` 或 `~/.codex/config.toml` 當常駐 MCP（會增加每次對話的 schema token 消耗，且與維護者現有「減法原則」背道而馳）。
    - **改採 `chrome-devtools` 獨立 CLI ＋ 挑選對應技能（如 `debug-optimize-lcp`、`memory-leak-debugging`、`a11y-debugging`）按需呼叫**，零常駐 token 開銷，又能補齊 DevTools 深度診斷能力。
  - **安全與隱私硬底線**：
    - 必須明確封裝 **`--no-usage-statistics`、`--no-performance-crux`**（避免把本機測試 URL 或使用遙測外傳）以及**強制隔離測試 Profile（不可連上已登入帳號的預設 Chrome）**。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20261205-03`**｜**[優先級：低]** 在隔離測試環境實測 `chrome-devtools` 獨立 CLI 模式（含 `--no-usage-statistics --no-performance-crux`）於 Windows 11 的運作與除錯實用性，產出選型備忘 `docs/chrome-devtools-cli-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\chrome-devtools-cli-eval.md`（收錄於集群 3；**不寫入全域 `~/.claude.json`／`~/.codex/config.toml` MCP 清單，測試時嚴禁連接含真實登入 Session 的個人 Chrome Profile**）
  - **具體做法**：
    1. 在乾淨隔離瀏覽器實例測試 `npx -y chrome-devtools-mcp@latest` 隨附的 `chrome-devtools` CLI 指令，確認 Windows 11 下能否正常對本機靜態頁（如 `assets/anti-slop-demo/index.html`）抓取 Console、Network 與 LCP／Performance Trace。
    2. 驗證 `--no-usage-statistics`、`--no-performance-crux` 與隔離 Profile 旗標的實際行為，並評估 `skills/`（`chrome-devtools-cli`、`debug-optimize-lcp`、`memory-leak-debugging`、`a11y-debugging`）是否值得擷取精簡指引（先過 `agent-safety-checks` 靜態檢查才考慮參考）。
    3. 將實測結果與「何時用 Playwright／何時用 `chrome-devtools` CLI」分工整理進 `docs/chrome-devtools-cli-eval.md`。
  - **驗收標準（DoD）**：`docs/chrome-devtools-cli-eval.md` 建立完成，內含 Windows 11 實測指令與結果、隱私／遙測關閉參數核對與工具分工表，未修改任何全域 MCP 設定，且 `python tools/verify_inbox.py` 驗證通過。
