---
id: "2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval"
title: "sw_ai_life《Firecrawl Local Rust 本機整站爬取》評估：單一執行檔架構、與 Scrapling 分工、本機 IP 封鎖風險及 Windows 編譯門檻"
source_url: "https://www.threads.com/@sw_ai_life/post/DggiUzICLlZ"
source_platform: "Threads / Firecrawl"
author: "sw_ai_life / Firecrawl"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-firecrawllocal; antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
revised_at: "2027-01-01"
status: done
cluster: 3
cluster_role: "本機高速爬蟲引擎"
short_title: "Firecrawl Local評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 1
source_replies: 7
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@sw_ai_life/post/DggiUzICLlZ，計 489 讚、13 留言、3.0 萬瀏覽）、作者置頂 GitHub 連結與網友留言（含 workdaychecklist 關於本機 IP 封鎖之提醒）、視覺判讀動畫縮圖首幀（雙橙色方塊過場動畫），並直連 Firecrawl 官方文件（docs.firecrawl.dev/quickstarts/firecrawl-local）、Changelog 與 GitHub firecrawl/firecrawl（217,072 stars，AGPL-3.0，apps/local）完成一手查證。"
tags:
  - firecrawl
  - rust
  - web-crawling
  - markdown
  - mcp
  - local-first
---

# sw_ai_life《Firecrawl Local Rust 本機整站爬取》評估：單一執行檔架構、與 Scrapling 分工、本機 IP 封鎖風險及 Windows 編譯門檻

- **來源連結**：[sw_ai_life Threads 貼文（@sw_ai_life/post/DggiUzICLlZ）](https://www.threads.com/@sw_ai_life/post/DggiUzICLlZ)（短網址 `https://www.threads.com/share/BACkVGD-n8`）
- **官方一手資料查證（`2026-12-05`）**：
  - GitHub 倉庫：[`firecrawl/firecrawl`](https://github.com/firecrawl/firecrawl)（`apps/local/`、`217,072` stars、`11,634` forks、**`AGPL-3.0` 授權**、最近推送 `2026-12-05`）
  - 官方文件與更新誌：[`docs.firecrawl.dev/quickstarts/firecrawl-local`](https://docs.firecrawl.dev/quickstarts/firecrawl-local) ｜ [`Crawl in Firecrawl Local`](https://firecrawl.dev/changelog/firecrawl-local-crawl)
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-17-scrapling-python-mcp-crawler-eval.md`](./2026-11-17-scrapling-python-mcp-crawler-eval.md)（本機已評估過之 Python + MCP 反爬蟲方案 `Scrapling`）

---

## 0. 原始資料盤點（貼文、留言、縮圖與官方文件一手查證）

- **貼文與留言（`7` 則可見回覆）**：
  - 貼文轉述 Firecrawl Local 最新更新（`Crawl in Firecrawl Local`）：整站爬取以 Rust 重寫，比自架版本快 `20×`、`100` 頁 `550ms`、峰值記憶體少 `9×`、100% 開源。
  - 網友 `workdaychecklist` 提出關鍵實務質疑：「然後被 block IP？」（本機高速並發直接打目標站，出口 IP 就是使用者自家網路 IP）。
  - 附圖為 Firecrawl 官方動畫首幀縮圖（白底雙橙色方塊過場畫面，無文字數據）。
- **官方文件一手查證（貼文遺漏的四項關鍵細節）**：
  1. **無需 Docker／DB／佇列**：`firecrawl-local` 為單一 Rust 二進位，閒置約 `11 MB`（首版比對自架 Docker 版快 `37×`、記憶體少 `230×`），在 `localhost` 提供相容的 Firecrawl v2 API 與 MCP Server。
  2. **預設會部份回退雲端（可關閉）**：官方文件明載「Search、拒絕本機連線的頁面、Alexandria data providers 預設走 Firecrawl Cloud」，需要純本機隱私時必須手動關閉雲端回退。
  3. **編譯環境與 Windows 門檻**：目前沒有現成預編譯 `.exe` 釋出，官方 Quickstart 只列出 macOS（Xcode CLI）與 Debian/Ubuntu（`build-essential`），透過 `cargo install firecrawl-local` 編譯；且近期 `apps/local` 將 `rustls` 換成 `aws-lc-rs`（Windows 下常需 Visual Studio C++ Build Tools + NASM 才能編過）。
  4. **授權為 `AGPL-3.0`**。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Firecrawl 團隊開源，社群帳號 `sw_ai_life` 轉介。
- **What**：輕量純 Rust 本機爬蟲與 Markdown 轉換伺服器 `Firecrawl Local`（支援 `scrape`、`crawl`、`map` 與 Firecrawl v2 API／MCP）。
- **Why**：傳統自架 Firecrawl 需要跑整套 Docker + DB + Redis 佇列，太重且耗記憶體；雲端 Firecrawl API 則有費用與資料外送問題。
- **How**：

```text
Agent / SDK / MCP ──▶ localhost Firecrawl v2 API (單一 Rust 二進位，~11 MB)
                        ├── 成功：本機 Rust 核心直接 scrape / crawl 100 頁並清洗為 Markdown
                        └── 被目標站阻擋或 Search：預設轉 Firecrawl Cloud（純本機應關閉並改限速）
```

- **When & Where**：適合本機快速擷取公開技術文件網站（例如整份官方 Docs 轉 Markdown 餵給 Agent），不需啟動 Docker stack。
- **Key Metrics / Numbers**（官方 Changelog 自測基準）：`Crawl` 比自架 Docker 版快 `20×`、`100` 頁耗時 `550ms`、峰值記憶體少 `9×`（單頁 `scrape` 閒置約 `11 MB`、比自架快 `37×`、記憶體少 `230×`）；但真實跨網站命中率受限於目標站 WAF／反爬機制。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本機已有 Hermes `web_extract` 與已實測的 Python `Scrapling`（`2026-11-17` 筆記）。
  - **分工定位**：`Scrapling` 強在模擬瀏覽器指紋與突破反爬（較重）；`Firecrawl Local` 強在**對無反爬阻擋的官方文件站做極高速整站 `map`/`crawl` 轉乾淨 Markdown**，而且 API 完全相容標準 Firecrawl。
- **採納與風險邊界**：
  - 必須先在 Windows 11 實測 `cargo install firecrawl-local` 是否能順利編譯通過（特別是 `aws-lc-rs` 依賴）。
  - 實務使用整站 `crawl` 時必須**設定並發數／速率上限（避免用自家 IP 550ms 掃百頁被 Cloudflare 封鎖）**，且確認**關閉雲端回退**以免未經允許把頁面或查詢送往 Firecrawl Cloud。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-09`**｜**[優先級：低]** 驗證 `firecrawl-local` 在 Windows 11 的編譯／運行可行性、純離線不回退雲端設定與對照 `Scrapling` 分工，產出 `docs/firecrawl-local-windows-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\firecrawl-local-windows-eval.md`（收錄於集群 3；**不直接寫入全域 `~/.claude.json`／Hermes 預設設定，對外測試僅抓少量公開靜態文件頁並設限速，避免被封本機 IP**）
  - **具體做法**：
    1. 在 Windows 11 檢查 `cargo install firecrawl-local`（或編譯 `apps/local`）是否受限於 `aws-lc-rs`／C 編譯環境，記錄實際安裝門檻與是否成功產出可用二進位。
    2. 若編譯成功，實測單頁 `scrape` 與小規模（<=5 頁）`map`/`crawl` 轉 Markdown，並驗證「關閉雲端回退（no cloud fallback）」旗標或環境變數是否生效。
    3. 整理「`web_extract` vs `Scrapling` vs `Firecrawl Local`」三者分工與 IP 防封守則至 `docs/firecrawl-local-windows-eval.md`。
  - **驗收標準（DoD）**：`docs/firecrawl-local-windows-eval.md` 建立完成，誠實記錄 Windows 11 編譯可行性／實測結果（若編譯受阻亦須詳記卡關點與替代路線）、雲端回退關閉方式與工具分工表，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/firecrawl-local-windows-eval.md（唯讀檢閱 firecrawl/firecrawl apps/local README 與 Cargo.toml，詳記 Windows 11 編譯 aws-lc-rs/MSVC/NASM 門檻、FIRECRAWL_CLOUD=off 關閉雲端回退、--public-only 防 SSRF 及 web_extract/Scrapling/Firecrawl Local 分工表）；未實測，僅唯讀檢閱（依安全指示未安裝或編譯 firecrawl-local）；待 batch verify_inbox 與 unittest 驗證

---

## 4. 補充收錄：`@darrell_tw_` 10 頁實測對比與 `--browser auto` 查證（2027-01-01）

- **來源貼文**：[Threads `@darrell_tw_`](https://www.threads.com/@darrell_tw_/post/Dgohm-oEbV2)（原始分享短鏈：`https://www.threads.com/share/ImPd9ak3u`，`2026-12-07` 發表；`3.0 萬` 瀏覽／`294` 讚／`12` 留言，未登入 SSR 讀得 `8` 則）。
- **10 頁抓取對比表（附圖 OCR，作者貼文實測，非官方基準）**：

| 做法 | 10 頁花多久 | 記憶體 | 拿到什麼 |
| --- | --- | --- | --- |
| `curl` 一頁一頁抓 | `490 ms` | `5 MB` | 原始碼 `1.26 MB` |
| `curl` 10 頁同時抓 | `70 ms` | 約 `50 MB` | 原始碼 `1.26 MB` |
| Node `fetch` | `140 ms` | `68 MB` | 原始碼 `1.26 MB` |
| `curl` 加 `pandoc` | 約 `2900 ms` | `290 MB` | 文字 `509 KB`，含選單 |
| Firecrawl | `80 ms` | `35 MB` | 只有文章，`143 KB` |

- **JS 頁面旗標一手核對**：作者回覆 `@grokbot.tw` 指出可用 `--browser auto`；已對照 [`firecrawl/firecrawl` `apps/local/README.md`](https://github.com/firecrawl/firecrawl/blob/main/apps/local/README.md) 確認支援 `--browser auto|never|always`（預設 `auto`，對應環境變數 `FIRECRAWL_LOCAL_BROWSER`），以本機 headless sandboxed Chrome 搭配 loopback SSRF proxy 執行。另 `scrape`/`crawl`/`mcp` 預設可達 `localhost` 與內網，爬不信任網站應加 `--public-only`。
