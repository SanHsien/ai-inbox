# `JuliusBrussee/caveman` 工具輸出壓縮與 `affaan-m/ECC` MCP 上下文治理唯讀評估

> **對應任務**：`T-20261129-05`
> **來源筆記**：`notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md`
> **檢閱日期**：`2026-12-07`（全程透過 GitHub API 唯讀檢閱，未安裝、未執行任何 CLI 或 Proxy）
> **驗證範圍聲明**：本文件通過 `python tools/verify_inbox.py` 僅代表符合本倉庫契約，**不證明外部工具無資料外傳、亦不證明其壓縮還原於執行期完全正確**。

---

## 1. 檢閱版本與檔案清單

| 倉庫 | 授權 | 固定 Commit SHA（2026-12-07） | 星數 | 檢閱檔案與目錄路徑 |
| :--- | :--- | :--- | ---: | :--- |
| [`JuliusBrussee/caveman`](https://github.com/JuliusBrussee/caveman) | Apache-2.0（部分目錄另含 `LICENSE-MIT`、`BINARY_LICENSE.md`、`LICENSING.md`） | `c1b12c1771c2314a7f2ea0ec7d503f50e323f6c4` | 125,324 | `README.md`、`SECURITY.md`、`shrink/README.md`、`proxy/README.md`、根目錄及 `skills/` 清單（含 `install.ps1`、`caveman-compress` 等） |
| [`affaan-m/ECC`](https://github.com/affaan-m/ECC) | MIT | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | 317,930 | `README.md`、根目錄、`mcp-configs/mcp-servers.json`、`hooks/` 清單（含 `antigravity-hooks.json`、`codex-hooks.json`、`install.ps1`） |

---

## 2. `JuliusBrussee/caveman` 唯讀檢閱：壓縮／還原機制與資料流分級

### 2.1 壓縮與還原機制核實（區分工具目錄 vs 記憶檔 vs 對話輸出）
1. **工具目錄壓縮（`shrink/` — `caveman-shrink` Go 二進位）**：
   - 壓縮對象為 **MCP / OpenAI 工具定義目錄（`tools.json`）**，移除註解、標題與範例膨脹、縮減長描述，同時逐位元組保留結構選擇面與參數預設值（`default`、`const`、`$ref`）。
   - **明確存在還原介面但為有損語意壓縮**：執行壓縮後於 stderr 印出 handle（`ccr_...`），可透過 `caveman-shrink recover ccr_... > tools.original.json` 還原原始位元組；但上游明言**描述縮減對模型可見且有損，不保證模型會選到相同工具**，所有節省數字皆標記為 `inferred`（非 `verified`）。保存期限與跨機失效條件未見保證文件。
2. **記憶檔壓縮（`skills/caveman-compress`）**：
   - 針對 `CLAUDE.md` 等記憶檔做精簡壓縮並保留備份（README 舉例 5 檔由 6,198 壓至 4,138 tokens）。
3. **對話輸出與 Proxy 壓縮**：
   - 純 Skill 模式靠提示詞精簡回覆文字（無還原概念）；`caveman-proxy`（Go 反向代理，監聽 `127.0.0.1:8787`）採 BYOK 透傳，轉換異常時回退原始位元組並記錄花費至 `~/.caveman/caveman.db`。

### 2.2 五種模式資料流與外傳安全評估

| 模式 | 運作方式 | 網路與外傳風險評估（靜態檢閱） | 本機安全判定 |
| :--- | :--- | :--- | :--- |
| **1. Skill 純提示詞模式** | 僅掛載精簡回覆 `SKILL.md` | 無額外外部網路請求；但本機全域規範已採「冷靜極簡輸出」，高度重疊 | 不需額外安裝 |
| **2. CLI / Launcher（`@caveman-ai/cli` / `shrink`）** | 首次執行自動下載對應平台二進位並驗簽；CLI 含使用統計（telemetry） | 存在首次自動拉取預編譯二進位與預設遙測外傳風險 | 不直接安裝 |
| **3. Local Proxy（`caveman-proxy`）** | 本機 `127.0.0.1:8787` 攔截並改寫全部 LLM API 流量（需託管 API Key） | 雖稱 BYOK 零雲端依賴，但所有對話與金鑰皆經過第三方中介代理，擴大攻擊面 | **不採納**（不讓第三方 proxy 攔截金鑰與工作區原始碼） |
| **4. Auto / Autopilot** | 依實錄流量與 OpenTelemetry 日誌自動提案並測試更便宜配置 | 涉及記錄真實工作流量與自動調整提示／路由 | 不採納 |
| **5. Caveman Cloud** | 雲端託管服務 | 對話與遙測外傳至第三方雲端 | **明確排除** |

### 2.3 Windows 11 原生 vs WSL 支援紀錄
- 上游提供 `install.ps1` 與 Node.js `22.13+` 跨平台安裝入口（README 明確宣稱支援 Mac、Linux、Windows，未要求 WSL）；`shrink` 與 `proxy` 以 Go 撰寫具備跨平台編譯潛力。惟因上述安全與資料流邊界，未於 Windows 11 實裝實測。

---

## 3. `affaan-m/ECC` MCP 上下文治理與 `instincts` 檢閱

### 3.1 MCP 上下文治理（經驗建議 vs 硬性限制）
- **來源核對**：原筆記查核 `affaan-m/ECC` 官方 README 提出每專案維持 **`< 10` 個啟用 MCP、`< 80` 個啟用工具**，並透過 `mcp-configs/mcp-servers.json` 按需選擇性載入。
- **三維度拆解（重要區分）**：
  1. **操作經驗建議，非平台硬性上限**：此為社群經驗基準，實際上限取決於模型上下文視窗與各工具 JSON Schema 肥大程度。
  2. **伺服器數 ≠ 工具數 ≠ 實際 Token 成本**：1 個提供 40 個複雜工具的 MCP 伺服器，其 Schema 成本遠高於 5 個各提供 2 個精簡工具的伺服器；應優先採「**工具延遲載入（Lazy MCP）＋按專案隔離啟用清單**」（本機 Antigravity MCP 架構已採用 Lazy tool schema 載入）。
- **`instincts`（持續學習）與 `AgentShield`**：
  - `ECC` 透過 `hooks/memory-persistence` 與 `instincts` 在背景彙整會話摘要與操作習慣，並附 `AgentShield` 掃描提示詞、hooks 與 MCP 設定。
  - **Windows 11 支援**：README 提供 Windows PowerShell 首次設定流程（`install.ps1`，需 Node.js `18+`、Git、Claude Code），並已提供 `hooks/antigravity-hooks.json` 與 `hooks/codex-hooks.json`；但全倉體量龐大（跨 20+ 平台設定檔、大量自動 hook 與腳本），整包安裝會與本機既有 `agent-assets`、`agent-safety-checks` 及 `token-optimizer` 產生嚴重規則衝突。

---

## 4. 與本機 `token-optimizer` 對照及整合建議

| 項目 | 決定 | 具體整合建議 |
| :--- | :---: | :--- |
| **`caveman` 整包（CLI / Proxy / Cloud）** | **不採納** | 本機全域規則已內建極簡輸出；不引入攔截 API 流量之第三方 Proxy 或自動下載二進位之 Launcher |
| **`caveman-shrink` 概念（工具 Schema 精簡）** | **僅借鏡設計** | 自建 MCP Server 時直接撰寫精簡 Schema（移除冗長範例與重複註解），不依賴執行期有損壓縮與事後 `recover` |
| **`ECC` 整包與 `instincts` 背景記憶** | **不採納** | 避免與本機 `agent-assets` / `agent-handoff` / 既有 hooks 衝突，亦不放行未經人工審查的背景自動記憶寫入 |
| **`ECC` MCP 上下文預算治理** | **採納原則** | 納入 `token-optimizer` 盤點準則：單一專案僅啟用必要 MCP（參考 `< 10` 伺服器／`< 80` 工具之經驗警戒線），定期以工具 Schema 實際位元組數而非僅看伺服器個數做清查 |
