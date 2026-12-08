# 獨立審查報告：2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 79d4066f4dd687b7159d4b9c7887f3ecd1aae060e7667d7d68fdd2cebb6d4f3a
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval

- 審查範圍：facts、evidence、task_impact
- 筆記內容雜湊（review_ledger.content_hash 實算）：`79d4066f4dd687b7159d4b9c7887f3ecd1aae060e7667d7d68fdd2cebb6d4f3a`，與派工一致。
- 一手來源：GitHub API `repos/firecrawl/firecrawl`、`apps/local/README.md`、`apps/local/Cargo.toml`、`apps/local/Cargo.lock`、commit 紀錄；Firecrawl 官方 Changelog 兩篇；aws-lc-rs 官方 Windows 需求頁。

## 1. 原始資料讀完度（source）

不在本次範圍（Threads 貼文與留言本審查讀不到）。source_review 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 主張 | 一手來源核對結果 |
|---|---|
| `firecrawl/firecrawl`、AGPL-3.0、含 `apps/local` | 正確（https://api.github.com/repos/firecrawl/firecrawl；`apps/local/Cargo.toml` license = "AGPL-3.0"，crate 版本 0.1.1） |
| 217,072 stars、11,634 forks | 2026-12-08 實查 218,261 stars、11,553 forks；時間快照，minor |
| Crawl 比自架快 20×、100 頁 550ms、峰值記憶體少 9× | 正確（https://www.firecrawl.dev/changelog/firecrawl-local-crawl，2026-12-02；100 頁實測 0.53–0.56 秒，測的是本機架設的 Python 文件站） |
| 首版 scrape 快 37×、記憶體少 230×、閒置約 11 MB | 正確（https://www.firecrawl.dev/changelog/firecrawl-local，2026-11-18；「11 MB idle」） |
| 單一二進位、無 DB／佇列／容器、localhost 提供 v2 API 與 MCP | 正確（apps/local/README.md 開頭兩段、`serve` 預設 3002） |
| Search、拒絕本機的頁面、Alexandria 預設走 Firecrawl Cloud，可關閉 | 正確（README「What runs where」；`FIRECRAWL_CLOUD=off` 全部不上雲） |
| 無預編譯 exe；Quickstart 只列 macOS 與 Debian/Ubuntu；`cargo install firecrawl-local` | 正確（README「Install」；Changelog 未提預編譯檔或 Windows） |
| 近期 `apps/local` 將 rustls 換成 aws-lc-rs；Windows 常需 VS C++ Build Tools + NASM | 實際是把 rustls 的加密後端從 ring 換成 aws-lc-rs（commit a9e0c92，2026-12-03，#6203），rustls 仍在。Windows 需求與官方頁大致相符：需 MSVC C/C++ 編譯器；NASM 在 x86-64 為建議、可用預編譯物件替代；預設建置不需 CMake（https://aws.github.io/aws-lc-rs/requirements/windows.html）。見下方 minor |
| MCP 支援 scrape/crawl/map | 正確；補充：`mcp` 模式需 Node.js 22+ 經 npx 跑 `firecrawl-mcp`，非 scrape/crawl/map/batch 的工具走 Cloud（README） |

## 3. 證據分級（evidence）

- 一手已確認：上表各項；Key Metrics 已標「官方 Changelog 自測基準」，分級正確。
- Minor（不計入 corrections）：
  - §0 第 3 點「將 `rustls` 換成 `aws-lc-rs`」措辭不精確，建議改為「rustls 加密後端由 ring 換成 aws-lc-rs」，並把 NASM 寫成「建議，可用預編譯 NASM 物件替代」。
  - §1 How 圖「單一 Rust 二進位，~11 MB」容易讀成檔案大小；官方數字是閒置記憶體 11 MB（§0 寫法正確）。
  - 可補充 README 寫明爬取會讀 `robots.txt` 並以 `FirecrawlLocal` User-Agent 自我識別，與 IP 封鎖風險討論相關。
  - `mcp` 模式需 Node.js 22+，Windows 實測任務可一併記錄。
  - stars/forks 為快照。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-09`：README.md 第 68 行狀態為「🔴 未做」，產出檔 `docs/firecrawl-local-windows-eval.md` 不存在，無受影響產出檔。任務前提（需自行編譯、aws-lc-rs 依賴、`FIRECRAWL_CLOUD` 可關閉雲端回退）經一手來源核對成立；實作時關閉方式可直接用 `FIRECRAWL_CLOUD=off`。

## 結論

沒有 blocking 錯誤。verdict：`pass`。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1,
 "corrections": 0, "scope": ["facts", "evidence", "task_impact"],
 "findings": [],
 "task_impact": []}
```
