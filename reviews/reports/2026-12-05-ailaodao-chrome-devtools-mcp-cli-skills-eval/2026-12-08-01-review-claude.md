# 獨立審查報告：2026-12-05-ailaodao-chrome-devtools-mcp-cli-skills-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 9197c91a71bbe5af376838fd259363c9375fd89b1195a909d1dc60d543782066
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-ailaodao-chrome-devtools-mcp-cli-skills-eval

- 審查範圍：facts, evidence, task_impact
- 內容雜湊核對：`tools/review_ledger.py --hash` 算出 `9197c91a…782066`，與派工一致。

## 1. 原始資料讀完度（source）

不在本次範圍。Threads 貼文審查者讀不到，照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 主張 | 結果 | 出處 |
|---|---|---|
| `ChromeDevTools/chrome-devtools-mcp`，Apache-2.0；60,791 stars／4,965 forks | 授權已確認；今日 62,077／5,270（時間點快照差異） | `gh api repos/ChromeDevTools/chrome-devtools-mcp` |
| v1.15.0 於 2026-12-02 發布 | 一手已確認 | https://github.com/ChromeDevTools/chrome-devtools-mcp/releases |
| `package.json` 兩個 bin：`chrome-devtools-mcp`、`chrome-devtools` | 一手已確認 | `package.json` 第 6–9 行 |
| `skills/` 共 8 支（名稱逐一相符） | 一手已確認 | `skills/` 目錄 |
| Usage statistics 預設開啟；`--no-usage-statistics` 或 `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS` 關閉 | 一手已確認 | README 第 41–55 行；`src/config/mcp-options.ts` 第 197–201 行 |
| 效能工具會送 trace URL 到 CrUX API，`--no-performance-crux` 關閉 | 一手已確認 | README 第 35–39 行；`src/config/mcp-options.ts` 第 190–195 行 |
| **獨立 CLI「可不掛常駐 MCP Server」、路線 B「按需執行」** | **錯誤（blocking，見 findings）** | https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/cli.md 第 41–46 行 |

### Blocking 說明

官方 CLI 指南寫明：`chrome-devtools` CLI 是背景 `chrome-devtools-mcp` daemon 的用戶端（Windows 用 named pipe）。第一次呼叫工具就自動在背景啟動 MCP server 與瀏覽器，**預設一直跑到 `stop`**，除非給 `--idleTimeout`。

所以「不在 agent 設定檔註冊 MCP、零 schema token」成立，但「不掛常駐 MCP Server」不成立：背景會有常駐 MCP 行程與瀏覽器。

這也直接影響 `T-20261205-03` 的隱私設計：
- 自動啟動走 `start([])`，只套預設值與自動找到的設定檔（`src/daemon/chrome-devtools-cli.ts` 第 296–297 行）。
- 官方文件也寫明，idle 結束後下一次指令會用預設旗標重開 daemon（`docs/cli.md` 第 46 行）。
- 因此只在某次 `start` 加 `--no-usage-statistics --no-performance-crux`，**之後自動重啟的 daemon 會回到遙測與 CrUX 開啟**。

要持續生效，得用環境變數 `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS`，或在設定檔寫 `usageStatistics:false`／`performanceCrux:false`。Windows 設定檔位置是 `%LOCALAPPDATA%/Google/cd4a/config.json`（`docs/configuration.md` 第 300–324 行）。待辦目前只寫「驗證旗標實際行為」，沒有點出這個前提。

### Minor（不計入 corrections）

1. 「嚴禁在掛載敏感個資或已登入帳號的瀏覽器視窗下使用」比官方原意強。README Disclaimers（第 24–28 行）只說工具會把瀏覽器內容暴露給 MCP client，請避免分享不想給出的敏感資訊。「嚴禁」是本庫自己的安全政策，可保留，但應標明不是官方用語。
2. CLI 預設就是 headless 且 isolated，給 `--userDataDir` 才不是（`docs/cli.md` 第 45 行）。待辦的「隔離 Profile」可改為「確認未傳 `--userDataDir`／`--autoConnect`」。
3. 待辦第 1 步寫「`npx -y chrome-devtools-mcp@latest` 隨附的 CLI」。官方 CLI 指南的做法是全域安裝套件，再用 `chrome-devtools status/start`（`docs/cli.md` 第 7–21 行）。實作時照官方路徑即可。

## 3. 證據分級（evidence）

- 一手已確認：倉庫中繼資料、版本與日期、bin、8 支 skills、遙測與 CrUX 預設與關閉方式。
- 二手（貼文自述）：當日熱榜 +158★、4 讚／3 轉發／393 瀏覽（審查者未能重查）。
- 推算寫成事實：「路線 B 不掛常駐 MCP Server」（已列 blocking）。「常駐 MCP 會持續佔 tool schema context」方向正確，但沒附量測，屬推論。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-03`：README 狀態 🔴 未做，`docs/chrome-devtools-cli-eval.md` 不存在，沒有產出檔受影響。待辦第 1–2 步與 DoD 的「CLI 加 `--no-usage-statistics --no-performance-crux`」前提不完整（見 blocking），建議修筆記時一併改。這是待辦前提問題，不是已完成產出，所以不列入 task_impact 陣列。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "bin 已拆出獨立 chrome-devtools CLI（搭配 chrome-devtools-cli skill），可不掛常駐 MCP Server；路線 B 按需執行 CLI（加註 --no-usage-statistics --no-performance-crux）", "problem": "官方 CLI 是背景 chrome-devtools-mcp daemon 的用戶端，首次呼叫即自動啟動 MCP server 與瀏覽器並預設常駐到 stop；自動啟動或 idle 後重啟的 daemon 只用預設旗標，遙測與 CrUX 會回到開啟，只在單次 start 加旗標無法持續關閉", "evidence": "https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/cli.md (第 41-46 行)；https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/src/daemon/chrome-devtools-cli.ts (第 296-297 行 start([]))；https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/configuration.md (第 300-324 行)", "fix": "改寫為『不在 agent 設定註冊 MCP、無 schema token 成本，但會在背景常駐 chrome-devtools-mcp daemon 直到 stop 或 idleTimeout』；待辦改以 CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS 環境變數或設定檔 usageStatistics/performanceCrux=false 確保每次自動啟動都關閉，並驗收 idle 重啟後仍關閉"}], "task_impact": []}
```
