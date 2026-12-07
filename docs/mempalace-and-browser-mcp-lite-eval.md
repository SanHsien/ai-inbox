# `MemPalace/mempalace` 與 `notoriouslab/browser-mcp-lite` 唯讀原始碼與權限邊界評估

> **對應任務**：`T-20261129-04`
> **來源筆記**：`notes/2026-11-29-local-agent-memory-mempalace-honcho-eval.md`
> **檢閱日期**：`2026-12-07`
> **方法論與驗證聲明**：本報告所有採納／不採納建議**僅依據 GitHub API 靜態原始碼與設定檔唯讀檢閱**，未安裝、未執行任何程式碼，**不代表執行期權限隔離、資料流或安全性已經過實測驗證**。

---

## 1. 檢閱版本與檔案清單

| 倉庫 | 授權 | 分支與固定 Commit SHA（2026-12-07） | 星數 | 檢閱檔案與目錄路徑 |
| :--- | :--- | :--- | ---: | :--- |
| [`MemPalace/mempalace`](https://github.com/MemPalace/mempalace) | MIT | `develop` / `f7f28547de0d2ef8f4285b57adff113e3c9a9f23` | 60,858 | `README.md`、根目錄結構、`mempalace/` 模組清單（含 `backends`、`dialect.py`、`knowledge_graph.py`、`palace_graph.py`、`layers.py`、`mcp_server`、`mcp_proxy.py`、`hooks_cli.py`、`daemon.py` 等） |
| [`notoriouslab/browser-mcp-lite`](https://github.com/notoriouslab/browser-mcp-lite) | MIT | `main` / `2ba22cce8d25040591d2ffae0c8d92f445bbcc4e` | 42 | `README.md`、`extension/manifest.json`、`server/` 目錄（`index.js`、`setup.js`、`token.js`、`tools.js`） |

---

## 2. `MemPalace/mempalace` 唯讀檢閱結論

### 2.1 AAAK 壓縮與現行實際架構核對
1. **現行 `README.md` 已無 `AAAK`（計數為 `0`）**：
   - 2026-12-07 實查 `develop` 分支（`f7f28547`），現行官方定位為「**Local-first AI memory. Verbatim storage, pluggable backend, `96.6% R@5` raw on LongMemEval — zero API calls.**」，並無社群歷史貼文轉述的「AAAK 30× 無損壓縮至 120 tokens、LongMemEval 100%」宣稱。
   - 原始碼層採用原文儲存（`stored_text.py`、`wal.py`、`sqlite_salvage.py`）＋可替換向量後端（預設 ChromaDB）＋分層／圖譜模組（`layers.py`、`knowledge_graph.py`、`palace_graph.py`、`dialect.py`、`room_detector_local.py`）＋多套 CLI / Daemon / MCP Server（超過 80 個 Python 模組，外加 Rust `crates/` 與 Docker 配置）。
2. **供應鏈安全警訊**：
   - 官方 README 頂部明確貼出 `[!CAUTION]`，警告市面上出現多個仿冒網站（`.tech`、`.net` 及其他 `.com` 變體）散布惡意軟體，僅有 GitHub 官方倉庫、PyPI `mempalace` 與 `mempalaceofficial.com` 為官方來源。
3. **與 `agent-assets` / `ai-inbox` 索引層對照**：
   - 本庫與 `agent-assets` 目前以純 Markdown + Git 版控 + `tools/build_index.py` 確定性索引運作，總量僅數百篇筆記，搜尋與維護成本極低。
   - `MemPalace` 體系龐大（含背景 daemon、ChromaDB／向量嵌入、hooks、SQLite WAL、知識圖譜與仿冒供應鏈風險），套用於本庫屬於明顯過度工程化（疊床架屋）。

### 2.2 `MemPalace/mempalace` 採納建議
- **結論：不採納（不導入 `agent-assets` 或 `ai-inbox`）**。
- **理由**：(1) 社群轉述之 AAAK 30× / 100% 說法在現行官方 `README.md`（`f7f28547`）已不復存在，現行主軸為原文儲存＋ChromaDB 語意檢索（`96.6% R@5`）；(2) 本庫純 Markdown + 確定性索引已滿足需求，不需引入常駐 daemon 與向量資料庫維運負擔。

---

## 3. `notoriouslab/browser-mcp-lite` 權限邊界與零信任評估

### 3.1 `extension/manifest.json` 實際權限核對
實查 `2ba22cce` 之 `extension/manifest.json`：
```json
{
  "manifest_version": 3,
  "permissions": ["tabs", "activeTab", "scripting", "alarms", "storage"],
  "host_permissions": ["<all_urls>"]
}
```

### 3.2 與 `agent-safety-checks` 零信任原則之衝突分析
1. **雖未宣告 `"cookies"` 權限，但具備等效高危存取面**：
   - `host_permissions` 宣告了 **`"<all_urls>"`**，搭配 **`"scripting"`** 權限，代表擴充功能可在使用者日常已登入的**任何網站分頁**注入並執行任意 JavaScript。
   - 在已登入分頁執行腳本即可直接讀取完整 DOM（網銀餘額、信箱內容、後台金鑰頁）、`localStorage` / `sessionStorage`、非 `HttpOnly` 之 `document.cookie`，甚至以同源 `fetch()` 攜帶 `HttpOnly` Cookie 發起已授權操作。
2. **與本機全域安全規則衝突**：
   - 本機硬閘門嚴格禁止外部工具觸及使用者日常瀏覽器憑證、Cookie 與登入態（且本機已具備受沙盒與網域審批管控之內建瀏覽器子代理）。
   - `browser-mcp-lite` 最後推送日期為 `2026-04-02`（42 stars，已逾半年未更新），僅憑本地 Token 驗證無法解決「給予 Agent 存取日常登入 Chrome 全網域腳本注入權限」的根本風險。

### 3.3 `notoriouslab/browser-mcp-lite` 採納建議
- **結論：不採納（禁止安裝於日常瀏覽器）**。
- **理由**：`manifest.json` 實查確認具備 `"scripting"` + `"<all_urls>"` 全網域腳本注入權限，即便未宣告 `"cookies"` 仍足以讀取登入分頁與發起已授權請求，違反本機零信任瀏覽器隔離邊界。
