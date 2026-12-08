# `Firecrawl Local` Windows 11 編譯可行性、純離線設定與爬蟲分工評估

> **狀態**：**未實測，僅唯讀檢閱**（本文件於 Windows 11 環境彙整，基於安全與隔離規範，**未在本機執行 `cargo install firecrawl-local`、未編譯 `apps/local`、亦未對外部網站實測 `scrape`/`crawl`**；所有規格、依賴與設定均核對自 [`firecrawl/firecrawl`](https://github.com/firecrawl/firecrawl) `apps/local/README.md`、`apps/local/Cargo.toml` 與 `aws-lc-rs` 官方 Windows 需求文件）。  
> **定位**：收錄於知識圖譜集群 3，來源筆記 [`2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval.md`](../notes/2026-12-05-sw-ai-life-firecrawl-local-rust-crawl-eval.md)（`T-20261205-09`）。  
> **安全邊界**：不將 `firecrawl-local` 寫入全域 `~/.claude.json` 或 Hermes 預設設定；任何未來實測皆須設限速並僅針對少量公開靜態文件頁。

---

## 1. Windows 11 編譯與運行可行性評估（唯讀核對）

依 [`apps/local/README.md`](https://github.com/firecrawl/firecrawl/blob/HEAD/apps/local/README.md) 與 [`apps/local/Cargo.toml`](https://github.com/firecrawl/firecrawl/blob/HEAD/apps/local/Cargo.toml) 核對：

| 評估項目 | 一手查核結果 | Windows 11 影響與門檻 |
| --- | --- | --- |
| **預編譯執行檔** | 無官方預編譯 `.exe` Release（Quickstart 僅列 macOS Xcode CLI 與 Debian/Ubuntu `build-essential`）。 | Windows 11 必須自行具備 Rust toolchain 並從原始碼或 crates.io（`cargo install firecrawl-local`）編譯。 |
| **加密後端依賴（`aws-lc-rs`）** | 2026-12-03 PR `#6203`（`a9e0c92`）將 `rustls` 的加密後端從 `ring` 切換為 `aws-lc-rs`（`rustls` 仍在）。依 [aws-lc-rs Windows 官方需求](https://aws.github.io/aws-lc-rs/requirements/windows.html)，Windows 編譯需要 **MSVC C/C++ 編譯器（Visual Studio Build Tools）**；x86-64 下建議安裝 **NASM**（或由 crate 使用預編譯物件替代），預設建置不需 CMake。 | 若開發機未安裝 Visual Studio C++ Build Tools 與 LLVM/NASM 環境，Windows 原生 `cargo install` 高機率在建置 `aws-lc-rs` 或 `libmimalloc-sys` 時失敗；**本機未實際觸發編譯，列為待驗證卡關點**。 |
| **額外選配依賴** | (1) 本機已安裝的 **Chrome / Chromium**（供無頭渲染 JS 頁面，未裝時僅能抓靜態頁）；(2) **Node.js 22+**（執行 `firecrawl-local mcp` 時透過 `npx` 啟動 `firecrawl-mcp`）。 | 若只跑 `scrape` / `crawl` / `serve`（port `3002`）不強制要 Node.js 22+；若要接 MCP 則須具備 Node.js 22+。 |
| **授權條款** | `apps/local/Cargo.toml` 明列 `license = "AGPL-3.0"`。 | 若修改並以網路服務對外提供需履行 AGPL-3.0 原始碼揭露義務；純本機自用無影響。 |
| **替代路線** | 若 Windows 編譯受阻：可改於 WSL2（Ubuntu `build-essential`）編譯執行，或繼續使用既有本機 Python 工具 [`Scrapling`](../notes/2026-11-17-scrapling-python-mcp-crawler-eval.md)／`web_extract`。 | 避免為了單一爬蟲工具在宿主 Windows 強裝整套 C++ 建置鏈。 |

---

## 2. 純離線不回退雲端設定與安全防線

`apps/local/README.md` 明載：預設狀況下，`Search`、`拒絕本機/無頭瀏覽器連線的頁面`、以及 `Alexandria data providers` **會自動轉送 Firecrawl Cloud**（並夾帶隨機 install ID 與工具名稱）。為維持純本機隱私與安全：

1. **強制關閉雲端回退**：
   ```powershell
   # 設為 off（任何非 auto/search 的未知值亦視同 off）
   $env:FIRECRAWL_CLOUD = "off"
   ```
   - 設為 `off` 後，`/v2/scrape`、`/v2/map`、`/v2/crawl` 與 `/v2/batch/scrape` 僅在本機執行；Search 與 Cloud fallback 停止外送（註：`firecrawl-local login` 例外，仍會連向 Firecrawl 登入）。
2. **防範 Indirect Prompt Injection 引發之 SSRF**：
   - 當 Agent 透過 MCP 讀取不可信網頁時，必須啟用 `--public-only`（`firecrawl-local mcp --public-only` / `scrape --public-only`），防止網頁內隱藏指令誘導爬蟲存取 `localhost` 或內網位址（`serve` 模式預設即拒絕私人位址，除非顯式傳 `--allow-private`）。
3. **本機 IP 防封鎖守則**：
   - `firecrawl-local` 直接從**本機出口 IP** 發出請求，讀取目標站 `robots.txt` 並以 **`FirecrawlLocal`** User-Agent 自我識別。
   - 切勿拿官方 Changelog 基準的「100 頁 `550ms`」並發速度去打外部商業網站或受 WAF 保護之網域，極易導致自家寬頻 IP 被封鎖；實測與抓檔務必加上 `--limit`、`--max-depth`（例如先限 `<= 5` 頁）與合理間隔，並優先抓允許抓取的靜態技術文件站。

---

## 3. `web_extract` vs `Scrapling` vs `Firecrawl Local` 分工對照

| 工具 | 運行環境與依賴 | 核心強項 | 已知短板 | 適用情境分工 |
| --- | --- | --- | --- | --- |
| **`web_extract`**（Agent 內建） | 零本機建置、即時呼叫 | 單頁快速抽取正文與摘要，零設定成本 | 不支援整站 `map`／遞迴 `crawl`、遇嚴格 JS/WAF 易失效 | **首選日常單頁閱讀**（官方部落格、單篇文件、新聞） |
| **`Scrapling`**（Python + MCP，已實測） | Python 生態（見 [`2026-11-17` 筆記](../notes/2026-11-17-scrapling-python-mcp-crawler-eval.md)） | 模擬瀏覽器指紋與反爬突破能力強，Windows 原生可用 | 相對較重，非 Firecrawl v2 API 相容介面 | **單頁／小批高反爬目標**（需擬真指紋或 DOM 結構化萃取） |
| **`Firecrawl Local`**（**未實測，僅唯讀檢閱**） | 單一 Rust 二進位（閒置記憶體約 `11 MB`）＋選配 Chrome/Node 22+ | 高速整站 `map`/`crawl` 轉乾淨 Markdown、解析 PDF/Office、原生提供 Firecrawl v2 API（`:3002`）與 MCP | `AGPL-3.0`；Windows 無預編譯 `.exe` 且編譯 `aws-lc-rs` 門檻高；無反爬指紋對抗、預設 `FIRECRAWL_CLOUD=auto` 会部分上雲 | **整份公開技術文件站批次轉 Markdown**（必須設 `FIRECRAWL_CLOUD=off` ＋ `--limit` ＋ `--public-only`） |
