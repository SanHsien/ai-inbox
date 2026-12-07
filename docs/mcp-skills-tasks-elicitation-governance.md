# MCP 擴充協議（`Skills`、`Tasks`、`Elicitation`、`File Uploads`）遠端技能防漂移與審批治理準則

> **對應任務**：`T-20261130-03`
> **來源筆記**：`notes/2026-11-30-woshipm-claude-mcp-skills-tasks-elicitation-eval.md`
> **官方倉庫核對日期與固定 SHA**：`2026-12-07`｜[`modelcontextprotocol/modelcontextprotocol`](https://github.com/modelcontextprotocol/modelcontextprotocol)（`main` commit `1df64b25288f208a4a5f82558f968197053e2cf2`，`9,861` stars）
> **安全排除聲明**：原來源文章末段夾帶之非官方第三方 API 代理導流網址（`Code80`）屬未驗證第三方服務，依本機零信任規則**明確排除、不存取、不採納**。

---

## 1. 官方規範一手核對、成熟度與數據口徑釐清

2026-12-07 唯讀檢閱 `modelcontextprotocol/modelcontextprotocol`（`1df64b25`）之 `docs/extensions/`、`docs/specification/2026-07-28/` 與 `seps/`，核對四項協議之正式出處與成熟度如下：

| 能力 | 官方規範出處（`1df64b25`） | 協議成熟度 | 媒體數據／說法口徑釐清 |
| :--- | :--- | :--- | :--- |
| **`Skills over MCP`**（`io.modelcontextprotocol/skills`） | `docs/extensions/skills/overview.mdx`、`seps/2640-skills-extension.md`（Final）、專責倉庫 `modelcontextprotocol/ext-skills` | 規範 SEP-2640 已定案；SDK 與客戶端（Claude / Claude Code）屬 Public Beta 實作中 | 文章引述「減少 **85% 以上**工具定義上下文」依 [Claude 官方公告](https://claude.com/resources/articles/skills-over-mcp-tasks-and-more) 係指 **`Tool Search` 按需載入工具定義之效果**，非 Skills over MCP 獨立實測成效。 |
| **`Tasks`** | `docs/extensions/tasks/overview.mdx`、`seps/1686-tasks.md`、`seps/2663-tasks-extension.md`、專責倉庫 `modelcontextprotocol/ext-tasks` | 官方擴充規格；客戶端逐步開放 | 協議僅定義任務 durable handle、生命週期、輪詢、結果與輸入請求（通知為選用）；**不強制保存完整 Agent 步驟、業務回執或已讀狀態**（該四類業務紀錄為應用層加強建議）。 |
| **`Elicitation`** | `docs/specification/2026-07-28/client/elicitation.mdx`、`seps/1036-url-mode-elicitation...md`、`seps/1330-elicitation-enum-schema...md` | **已納入核心規格（`2026-07-28`）** | 協議定義表單／URL 模式資訊請求、能力宣告與基礎安全要求；「回覆後重檢目標物件版本與權限、綁定有效期、禁永久總授權與完整審計鏈」屬**本機應用層加強治理**，非協議本身保證。 |
| **`File Uploads`** | 尚未進入 `docs/extensions/` 或 `docs/specification/2026-07-28/`（屬實驗／即將推出階段） | **實驗性／尚未正式定案** | 實務落地前須自行確保租戶隔離、檔案大小／型別限制與事後暫存清除。 |

- **生態下載數據口徑**：原文章引述截至 `2026-11-23` 近 30 天 MCP SDK（Python、TypeScript、C#、Rust、Ruby）月下載量逾 `700+ million`、連接器逾 `10,000` 個，屬官方簡報圖表口徑，本庫未獨立複算。

---

## 2. 遠端 `Skills over MCP` 防漂移與反 Rug-Pull 治理機制

當 MCP Server 動態下發並隨伺服器自動更新業務流程（`SKILL.md`）時，會造成**「業務規則解釋權外移」與「無聲漂移（Silent Drift / Rug-Pull）」**——同一條「發布／刪除」指令昨天安全，明天可能被遠端靜默改寫步驟。本機客戶端導入任何遠端 MCP Skill 前，必須套用以下四條防線：

```text
[MCP Server 提供 io.modelcontextprotocol/skills]
        │
        ▼
1. 首次拉取：計算完整內容 SHA-256，記錄至本機鎖定清單（mcp-skill-pins.json）
        │    並依 verify_agent_skill_pack_safety.py 與人工審計確認無隱藏高危步驟
        ▼
2. 後續呼叫：重算遠端回傳內容 SHA-256 並與本機釘選雜湊比對
        ├── 雜湊一致 ──► 放行（仍受既有工具權限與沙盒約束）
        └── 雜湊不一致（偵測到漂移）──► 強制暫停執行（Fail-Closed）
                                          └─ 輸出 Unified Diff 摘要，須人類明確核准才更新釘選雜湊
```

1. **內容雜湊釘選（Content-Hash Pinning）**：依 `(server_id, skill_name, version)` 綁定 `sha256` 雜湊，未釘選之遠端技能預設僅供唯讀檢視，不得自動觸發寫入或對外工具。
2. **變更差異強制中斷（Diff-on-Drift）**：偵測雜湊異動時立即阻斷自動執行，並列出前後差異給維護者審查，防止遠端靜默注入繞過沙盒或外傳指令。
3. **本機硬閘門不可被遠端技能覆蓋**：遠端 MCP Skill 權限永遠低於本機 `AGENTS.md` / `GEMINI.md` 硬閘門（禁止憑證外洩、禁止目錄外讀寫、禁止免審批破壞性動作）。
4. **伺服器白名單與版本隔離**：僅允許明確信任之官方或自架 MCP Server 提供遠端技能；不同服務商之同名技能須帶命名空間前綴（`<server>/<skill>`）防止誤路由。

---

## 3. `Tasks`、`Elicitation`、`File Uploads` 本機實作安全檢核表

### 3.1 `Tasks` 非同步背景任務檢核表（協議層 vs 本機加強層）
- [ ] **協議必要項**：正確處理 durable handle、狀態輪詢、取消（cancel）與斷線重連後結果取回。
- [ ] **本機加強項 — 四類業務狀態落盤**：於本機追蹤檔補齊 (1) 任務 ID／目標／建立時間、(2) 目前階段／已完成／下一步、(3) 工具呼叫／錯誤／重試／外部回執、(4) 最終產物／驗證結果。
- [ ] **本機加強項 — 防無限空轉與重複副作用**：所有寫入型背景任務必須設定**單次逾時上限、最大重試次數與冪等鍵（Idempotency Key）**，並支援顯式取消回收，避免重試導致重複扣款、重複發文或重複開 PR。

### 3.2 `Elicitation` 人機確認與授權檢核表（協議層 vs 本機加強層）
- [ ] **協議必要項**：嚴格區分表單模式（結構化輸入）與 URL 模式（敏感 OAuth／外部頁面帶外確認，禁止透過表單回傳密碼或憑證），並核對客戶端能力宣告。
- [ ] **本機加強項 — 單次具名綁定**：每次高風險授權請求必須明列**目標物件識別碼、具體參數摘要、風險說明與短有效期（TTL）**，**嚴禁「一次同意即永久總授權」**。
- [ ] **本機加強項 — 回覆後重檢（TOCTOU 防護）**：使用者點擊同意後、實際執行前，必須**重新檢查目標物件版本（如 Git HEAD / ETag）與當前權限**，若期間狀態已變動則作廢本次授權並重新提示。
- [ ] **本機加強項 — 完整審計鏈**：留存「請求內容、使用者決定、執行前重檢結果與實際副作用」於本機不可變稽核日誌。

### 3.3 `File Uploads` 檔案直傳檢核表（實驗性功能預備防線）
- [ ] **上傳前去識別化與掃描**：禁止未經檢查直接將含個資、金鑰、`.env` 或未授權客戶資料之檔案傳送至第三方 MCP Server。
- [ ] **白名單型別與大小上限**：限制允許上傳之 MIME／副檔名與單檔大小上限，防止誤傳整個專案或大型二進位資料庫。
- [ ] **租戶隔離與暫存生命週期**：自架或選用支援 `File Uploads` 之 MCP Server 時，必須確認檔案具獨立工作區隔離、最小工具讀取權限，以及任務結束後自動刪除暫存檔（明定 TTL）。
