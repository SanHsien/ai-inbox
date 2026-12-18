---
id: "2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval"
title: "Micko（@michaelng_2001）《Gemini 網頁版支援自訂遠端 HTTPS MCP（含 shino369/gemini-local-mcp）》評估：OAuth 2.1＋Tailscale Funnel 備援架構與安全邊界"
source_url: "https://www.threads.com/@michaelng_2001/post/Dg4jOycDulf"
source_urls:
  - "https://www.threads.com/@michaelng_2001/post/Dg4jOycDulf"
  - "https://github.com/shino369/gemini-local-mcp"
  - "http://gemini.google.com/"
source_platform: "Threads (@michaelng_2001)"
author: "Micko(☞ﾟ∀ﾟ)☞ (@michaelng_2001)"
analyzed_at: "2026-12-14"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-14"
source_images: 0
source_replies: 12
source_review_note: "2026-12-14 透過未登入瀏覽器完整讀取主貼文（Dg4jOycDulf，2026-12-13 17:24 +08:00，1.9 萬瀏覽、116 讚、12 則回覆、4 轉發、62 分享）及全部 12 則留言；無附圖。另對留言區 @tokami1919 推薦之 shino369/gemini-local-mcp（main@13062cd）完成唯讀 shallow clone、原始碼檢閱與安全掃描。"
status: done
cluster: 3
cluster_role: "Gemini自訂MCP"
short_title: "Gemini網頁MCP與gemini-local-mcp"
tags:
  - gemini-web
  - mcp
  - oauth2
  - tailscale-funnel
  - windows-security
  - antigravity
  - threads
---

# Micko（@michaelng_2001）《Gemini 網頁版支援自訂遠端 HTTPS MCP（含 shino369/gemini-local-mcp）》評估：OAuth 2.1＋Tailscale Funnel 備援架構與安全邊界

- **來源串文**：[Micko Threads 主文（`Dg4jOycDulf`）](https://www.threads.com/@michaelng_2001/post/Dg4jOycDulf)（`2026-12-13 17:24 +08:00` 發表；`1.9 萬` 瀏覽、`116` 讚、`12` 則留言、`4` 轉發、`62` 分享）
- **留言連動開源實作**：[`shino369/gemini-local-mcp`](https://github.com/shino369/gemini-local-mcp)（`MIT`、`8` stars、`main@13062cd`，由 `@tokami1919` 於留言區分享）
- **分析日期**：`2026-12-14`
- **當前狀態**：`🟡 待評估 (Pending)`（衍生任務 `T-20261214-01`，低優先級）
- **相關交叉參照**：
  - [`notes/2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md`](2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md)（早期 `729-chazi/web-ai-local-mcp` 基於 Python + `cloudflared` 之橋接評估）
  - [`notes/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md`](2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md)（Google AI Pro 額度池與 Antigravity 額度互補脈絡）

---

## 0. 貼文要點與留言區實務回饋（12/12 則全讀）

1. **Gemini 網頁版官方 Custom Apps 入口**：
   - 路徑：`gemini.google.com` →「設定（Settings）→ 已連結的應用程式（Connected Apps）→ 自訂應用程式（Custom Apps）」。
   - 使用方式：填入遠端 **HTTPS** MCP 伺服器網址，對話中以 `@` 呼叫（支援桌面網頁與手機版同步使用）。
   - 官方開放條件限制：需個人帳戶、英文介面、開啟活動記錄，且視地區與帳戶逐步開放；**禁止直接填入本機 `localhost`**，必須是 Gemini 雲端可連線的公網 HTTPS 端點。
2. **留言區關鍵共識與補充**：
   - `@tokami1919` 提供針對此架構強化的開源實作 [`shino369/gemini-local-mcp`](https://github.com/shino369/gemini-local-mcp)。
   - `@sapplex`、`@unicorn682688` 提醒提示注入與行動裝置同步擴散風險，寫入操作應保留確認與細粒度授權；`@ianchenyeets` 補充現行介面已提供「一律允許」選項。

---

## 1. `shino369/gemini-local-mcp` 技術架構與實碼審查（`main@13062cd`）

相較前代 [`729-chazi/web-ai-local-mcp`](2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md)（Python + `Starlette` + `cloudflared`，無標準 OAuth 2.1），`gemini-local-mcp` 針對 Gemini Custom Apps 與 Windows/macOS/Linux 本機安全做了顯著補強：

| 層面 | `shino369/gemini-local-mcp` 實作細節 |
| --- | --- |
| 執行環境與依賴 | 單一 **Node.js 22.12+**（`pnpm`）程序，僅依賴 `@modelcontextprotocol/sdk` 與 `zod`（免 Python / `supergateway`） |
| 網路與傳輸邊界 | 僅綁定 `127.0.0.1:8020`（非 loopback fail-closed），透過 **Tailscale Funnel**（`https://<machine>.<tailnet>.ts.net/mcp`）對外提供 HTTPS，並提供隨需啟動／結束自動關 Funnel 的 `scripts/session.ps1` |
| OAuth 2.1 驗證 | 內建 **OAuth 2.1 + PKCE (`S256`)**、RFC 9728 metadata、RFC 9207 `iss`、RFC 8707 `resource`、`owner_code` 授權確認、Refresh Token 重放偵測撤銷及 RFC 7009 `/oauth/revoke`；支援 Gemini redirect (`https://oauth-redirect.googleusercontent.com/r/*`) |
| 權限分級（`settings.json`） | `readonly`（`list_files` / `read_file` / `search_files`）、預設 `workspace`（加開 `allowedRoots` 內寫檔與白名單 `run_task`）、`power`（仍受硬編碼防護限制） |
| Windows 專屬防禦 | `src/security/pathGuard.ts` 封鎖 `realpath` 解析後之 symlink/junction 逃逸、Windows 保留裝置名（`CON`/`NUL`/`COM[0-9]`）、ADS、UNC 繞過與 `.git/` / `.env` / `.ssh/` / `.netrc` / `login data`；`src/security/permissions.ts` 封鎖 `powershell -ec`、`iex`、`curl\|bash`、`diskpart`、`reg add` |

---

## 2. 唯讀安全掃描（`verify_agent_skill_pack_safety.py`）

2026-12-14 於隔離暫存區執行 `verify_agent_skill_pack_safety.py --pack`（`53` 個檔案，結束碼 `1`：`FAIL 10`、`REVIEW 6`、`UNSCANNED 0`），逐項人工覆核後確認**全數為防禦性黑名單規則與安全單元測試觸發之誤報**：
- `src/security/pathGuard.ts`（L22）與 `src/mcp/tools.ts`（L55）：為禁止讀取 `.netrc` 等憑證檔之規則清單。
- `src/security/permissions.ts`（L33）：為攔截 `curl/iwr | bash/iex` 之正則黑名單。
- `tests/security.test.ts`、`tests/oauth-and-mcp.test.ts`：包含 `powershell -ec SQBFAFgA`、`curl ... | bash`、`iwr ... | iex` 等負向測試案例。
- `README.md`、`README.en.md`、`SECURITY.md`：為威脅模型文件說明文字（警告 `.aws/`、`bypassPermissions` 風險）。

---

## 3. 可執行待辦事項（Action Items）

- [x] **`T-20261214-01`**｜**[優先級：低]** 撰寫「Gemini 網頁版 Custom Apps 透過 `gemini-local-mcp`＋Tailscale Funnel 作為 Antigravity 額度備援之安全評估」至 `docs/gemini-web-custom-mcp-tailscale-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\gemini-web-custom-mcp-tailscale-eval.md`（收錄於集群 3；純唯讀規格與安全邊界評估，不在本機安裝背景排程或開啟常駐 Tailscale Funnel）
  - **具體做法**：
    1. 對照 [`notes/2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md`](2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md) 與 `shino369/gemini-local-mcp@13062cd`，整理 Gemini Custom Apps 條件（英文介面、個人帳號、OAuth 2.1 + PKCE）及 `cloudflared` vs Tailscale Funnel 差異。
    2. 評估本機 Windows 11 環境若需於 Antigravity 額度耗盡時暫時切換至 Gemini 網頁版接手之最小權限配置（僅限隨需 `session.ps1`、`workspace` profile、`shell.enabled: false`、`allowedRoots` 鎖定單一專案目錄、禁止在同對話瀏覽外部不可信網頁）。
    3. 記錄 `pathGuard.ts` 與 `permissions.ts` 在 Windows 11 的防禦邊界及未覆蓋風險（例如隨需開啟期間公網 Funnel 暴露面與 `run_task` 白名單設計規範）。
  - **驗收標準（DoD）**：完成 `docs/gemini-web-custom-mcp-tailscale-eval.md`，涵蓋前後代橋接方案對照、Windows 11 最小權限配置規範與風險控管清單，未修改全域設定或啟動常駐 Funnel，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-18
  - **實作紀錄 / 證據**：Codex 產出 `docs/gemini-web-custom-mcp-tailscale-eval.md`（relay 合併 05354f2）；依安全規則只讀第三方原始碼、未執行；verify_inbox 與單元測試通過
