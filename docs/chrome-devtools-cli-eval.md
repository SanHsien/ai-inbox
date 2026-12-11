# Chrome DevTools CLI：唯讀選型備忘

日期：2026-12-11；任務 T-20261205-03。依本次任務信，原隔離實測改為唯讀檢閱。未安裝、未實測，未改全域 MCP 或使用個人 Chrome Profile。

## 官方查核與版本差異

[CLI 文件](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/cli.md) 明示 CLI 是背景 MCP daemon 的用戶端；Windows 用 named pipe。CLI 預設 headless、isolated，與一般 MCP server 旗標預設不同。status 只查狀態，不算延長 idle 的 tool call；start 的旗標只適用當次 daemon，idle 後自動啟動只套預設值與發現的設定檔。

本次新增風險：CLI 文件明示檔案工具預設 unrestricted，需用 `--workspace` 限定目錄。隔離瀏覽器資料不等於檔案系統隔離。不得與 `--allow-unrestricted-paths` 混用。

[設定文件](https://raw.githubusercontent.com/ChromeDevTools/chrome-devtools-mcp/main/docs/configuration.md)：Windows 發現路徑為 `%LOCALAPPDATA%/Google/cd4a/config.json`。`CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS=1` 只關使用統計；CrUX 必須另外設 `performanceCrux: false`。本文未寫入此路徑。

```json
{"usageStatistics":false,"performanceCrux":false,"idleTimeout":"90s"}
```

這是待另行授權驗收的設定內容，不是已生效證據。必須讓每次 daemon 都發現同一設定；只在一次 start 傳旗標不能證明重啟後仍關閉。

## Windows 11 待驗收清冊

以下指令僅記錄操作方法，本次全部未執行；前提是另獲隔離環境授權、已固定並安檢版本，設定檔位於測試帳號而非個人設定。

```powershell
$env:CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS = '1'
chrome-devtools status
chrome-devtools start --workspace=. --idleTimeout=90s
chrome-devtools list_pages
chrome-devtools stop
```

| 驗收項 | 最小權威證據 | 本次結果 |
| --- | --- | --- |
| 啟動與 named pipe | daemon PID／版本與 status，同一假資料頁 | 未實測 |
| Console／Network | 靜態頁製造一筆 console 與一筆本地資源請求，核對 tool 輸出 | 未實測 |
| LCP／trace | 固定 viewport、冷啟動條件與原始 trace | 未實測 |
| 自動啟動及 idle 重啟 | 前後不同 daemon PID；有效設定與外連監測皆證明統計／CrUX 關閉 | 未實測，不能以設定檔存在代替 |
| Profile／路徑 | 未傳 --userDataDir／--autoConnect／外部 browser endpoint；workspace 外讀寫遭拒 | 未實測 |

## 分工與停止條件

| 工作 | 建議路線（本庫分析） |
| --- | --- |
| 可重複表單／導覽／跨頁斷言 | Playwright，測試流程易保存 |
| Console、Network 與 LCP 根因分析 | DevTools CLI，需背景 daemon 與權限管理 |
| skill 精簡借鏡 | chrome-devtools-cli、debug-optimize-lcp、memory-leak-debugging、a11y-debugging 只列候選；未安檢前不採納 |

流程：`固定版本 -> 靜態安檢 -> 隔離授權 -> 單頁取證 -> idle 重啟取證 -> stop`。若連到個人登入、發現外部檔案存取或遙測未關，立即停止；本次停在唯讀文件階段。外部安檢工具未執行（worktree 邊界），無掃描通過結論。
