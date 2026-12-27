# LINE 摘要 MCP 唯讀安全評估

對應任務：`T-20261212-01`。查核日期：2026-12-18。來源筆記：[任務與原始分析](../notes/2026-12-12-yung13yubabie-line-summary-mcp-eval.md)。

結論：可借鏡伺服器端授權、分頁與錯誤遮罩的設計；本次不採納或安裝套件、不搬運原始碼，也不宣稱 Windows 11／Python 3.14 相容性已通過。**依安全規則未執行第三方程式碼**；原工單的第三方測試要求依此次任務信改為靜態閱讀。

## 查核範圍與來源

作者／倉庫以 [yung13yubabie/line-summary](https://github.com/yung13yubabie/line-summary) 為準。以下原始碼與設定均讀取固定版本 [`52bbec984b04ab30973d67e16ab0a4615bf736e1`](https://github.com/yung13yubabie/line-summary/tree/52bbec984b04ab30973d67e16ab0a4615bf736e1)，不把目前 main 的內容混入該版本結論。

GitHub 網頁與 raw 讀取失敗後，改以 GitHub 唯讀連線取得該版本文字及目錄。未 clone、匯入模組、執行安裝腳本、安裝依賴或觸發遠端 workflow。沒有讀取真實 LINE 行程記憶體、聊天資料庫、金鑰或任何本機帳號設定，也未改動全域 Claude／Codex MCP 設定。

一手來源索引：

- [伺服器授權與錯誤邊界](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/line_mcp_server.py)
- [游標與 byte 預算](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/safety.py)、[資料讀取與查詢 scope](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/db_reader.py)
- [公開設定範本](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/settings.example.json)、[README](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/README.md)
- [測試目錄](https://github.com/yung13yubabie/line-summary/tree/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests)、[離線 CI 設定](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/.github/workflows/offline-tests.yml)

## 四項安全模式與本庫治理對照

下表的「治理對照」是本次設計判斷，對照本庫 [MCP 擴充治理準則](mcp-skills-tasks-elicitation-governance.md) 第 2 節與第 3 節；不代表上游已實作該文件全部要求。

| 安全模式 | 固定版本的靜態證據 | 治理對照與限制 |
| --- | --- | --- |
| 不可變白名單 | `line_mcp_server.py` 的 `_load_settings` 將聊天室 ID 轉成 `frozenset`，`_get_policy` 快取 `MappingProxyType`；首次載入後改設定檔不會直接擴權。`_authorize` 在取得 reader 前檢查權限；`db_path` 必須明確指定。來源：[伺服器](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/line_mcp_server.py)。 | 對應本機硬閘門、最小權限與具名目標。聊天探索權與訊息讀取權分開。這是進程內設定凍結，無法防止有 shell／檔案權限的 host 改檔後重啟，也不是 OS 沙箱或內容雜湊防漂移機制。 |
| HMAC Scope Cursor（綁查詢的防改游標） | `CursorCodec` 使用進程內隨機 secret、scope 雜湊與位置的 HMAC-SHA256，解碼時比對簽章及 scope；`db_reader.py` 的歷史 scope 含聊天室與起訖時間。來源：[safety.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/safety.py)、[db_reader.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/db_reader.py)。 | 類似將授權綁定具體參數；不能跨查詢任意改位置。游標不取代每次權限檢查；同 scope 重放仍可能，沒有時間到期或一次性語意。資料庫即時修改仍會影響分頁，不等於不可變快照。 |
| 有界輸出、不靜默跳項 | `page` 過大時從尾端移除項目，游標跟隨最後實際回傳的位置；首項也放不下時，回空 items、`content_complete: false`、`item_exceeds_byte_budget`，且不給可前進的游標。來源：[safety.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/safety.py)。 | 對應資料最小化與禁止無限重試。host 應停止並交付不完整摘要，不能跳過超大項目假裝完整。預算計算 JSON payload，不含 MCP 傳輸封裝，也不是模型 token 或費用上限。 |
| `_SafeCoreMCP` 錯誤遮罩 | 包裝工具、prompt 與 resource 的例外；一般錯誤轉固定診斷，停用狀態只保留安全提示。`_MCPDiagnosticFilter` 清除 SDK 日誌的動態參數、例外與 stack 資訊。來源：[伺服器](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/line_mcp_server.py)。 | 對應外送前避免洩漏敏感輸入。不是完整稽核鏈；也不保證其他 logger、啟動警告、host 紀錄或 OS 傾印無資料。固定錯誤會減少診斷細節，排錯不能回退到公開原始例外。 |

[設定範本與伺服器驗證](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/line_mcp_server.py) 顯示：預設停用，聊天室清單為空，探索／通訊錄／全本機上下文權限關閉；白名單最多 100 個 ID。單次最多 500 則、262144 bytes（256 KiB），歷史區間最多 31 天。程序預設 5000 則／2097152 bytes（2 MiB），但本機擁有者可提高兩個 `max_session_*` 值或設為 `null` 取消總額度；單次限制仍保留。不可把預設總額度描述為不可變硬上限。

## 離線測試靜態盤點與相容性

**本次第三方測試結果：未執行；通過數、skip 數、coverage 均未產生。** 以下記錄的是測試程式預期檢查的行為，不是實測成功證據。

| 閱讀項目 | 靜態可確認的覆蓋 | 本次結果／缺口 |
| --- | --- | --- |
| [pytest.ini](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/pytest.ini) 與 [conftest.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/conftest.py) | integration 標記與明確 live opt-in 分開；沒給 `--run-live-line` 就在 collection 為 integration 加 skip。一般測試自動指向暫存的不存在設定檔，並清除 reader、policy 與額度快取。 | 僅確認閘門與隔離程式存在；未實際收集或執行 pytest。 |
| [test_live_opt_in.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/test_live_opt_in.py) | 用受控 import 檢查 integration 定義載入與未 opt-in fixture 不碰 live 模組；合成子程序驗證普通 pytest 及只選 `-m integration` 仍 skip；另有純合成 opt-in 案例與設定隔離 assertion。 | 已靜態閱讀並保留本項；沒有把該檔內的 `exec(compile(...))` 當成純文字安全保證，也未執行它。 |
| [test_integration.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/test_integration.py) | fixture 在 OS／LINE 偵測與 live import 前先檢查 opt-in；允許後才掃描程序與開資料庫。 | 未 opt-in、未執行。live fixture 仍用 `_find_edb_path` 自動挑資料庫；不能把 MCP 明確 `db_path` 的保護套用到此獨立測試入口。 |
| [test_safety_pagination.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/test_safety_pagination.py) | 合成資料測跨聊天室／時間 scope、游標竄改與重建 reader、超大項目、設定凍結、預設拒絕、日期界線與程序預算；也測注入聊天文字不能藉工具擴權。 | 靜態覆蓋對應四模式中的前三項；不能據此宣稱模型不會受提示注入影響。 |
| [test_core_diagnostics.py](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/tests/test_core_diagnostics.py) | 涵蓋 SDK 驗證、未知工具／prompt／resource、backend 例外、日誌動態欄位清除，以及成功回應契約。 | 錯誤遮罩有對應測試程式；執行結果未查證。 |
| [offline-tests.yml](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/.github/workflows/offline-tests.yml) | 設定 Linux／Windows runner 與 Python 3.11／3.12 合成測試，排除 integration，使用 hash 鎖定且只接受 binary 的安裝。 | 設定不涵蓋 Python 3.14，也不是 Windows 11 真實 LINE 測試；遠端執行結果未查證。 |

Python 3.14／Windows 11：**未查證實際相容性**。[requirements.txt](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/requirements.txt) 有依 Python 版本區分 Windows 依賴的條件，但鎖檔存在不證明所有 wheel 可取得、cipher 引擎可載入或真實 LINE 可解密。本次沒有安裝、解析依賴或跑相容性測試；不能用本庫的 unittest 結果代替第三方執行證據。

## 授權與資料隱私邊界

[固定版本根目錄](https://github.com/yung13yubabie/line-summary/tree/52bbec984b04ab30973d67e16ab0a4615bf736e1) 未列出 LICENSE；其他明確授權授予未查證。這不等於開源授權或可自由商業散布。本次只寫設計摘要與來源連結，不複製實作；若後續要搬用或散布，先取得明確授權。未將先前筆記的 `license: null` 當成本次重新取得的 API 欄位值。

依 [README 的資料流與隱私說明](https://github.com/yung13yubabie/line-summary/blob/52bbec984b04ab30973d67e16ab0a4615bf736e1/README.md)，實際啟用後的流程如下；本次只讀原始碼，未啟動此流程：

```text
LINE 記憶體 -> 本機金鑰 -> 唯讀解密資料庫
                              |
                              v
                         MCP 工具結果
                              |
                              v
                     host 上下文 -> 模型供應商
```

本機唯讀不等於離線，也不等於資料不出境。聊天室名稱、發言者與訊息仍可能送往供應商並保留於 host／服務紀錄；實際儲存地與保留條件未查證，須依選用服務另行確認。能存取群組不代表獲准上傳其他人的內容。記憶體中的金鑰仍可能進入 OS 分頁、休眠或傾印；錯誤遮罩無法保證整個流程沒有落地資料。

若未來設計自有 MCP，應在本機權限外加上版本釘選、變更審查、必要的單次授權、傳送前去識別化與有期限的紀錄管理。這些是本庫治理建議，不是此專案已具備的功能。本次評估不授權後續真實帳號測試、安裝或註冊。

## DoD 與合併交接

- 文件：已產出本檔，含四項安全模式對照、離線測試靜態盤點、相容性缺口及授權／資料隱私聲明。
- 安全邊界：未碰真實 LINE 資料或全域 MCP 設定；未執行第三方程式碼。
- 原第三方測試 DoD：依任務信改採靜態閱讀，未宣稱實測通過。
- 筆記、索引、ROADMAP、claim／complete 與提交：交 commander 合併後統一處理。本庫驗證以工人回報的實際輸出為準；本檔不預先宣稱全部 gate 通過。

建議 complete evidence：`docs/line-summary-mcp-readonly-eval.md：已完成指定 SHA 的四項安全模式對照、離線測試靜態盤點及授權／隱私邊界；依安全規則未執行第三方程式碼，Windows 11／Python 3.14 實測未查證；本庫驗證另附合併後結果。`

---

## LINE 整合四路線選型矩陣與 Webhook／防呆檢查清單（2026-12-27 增補）

> 對應任務 `T-20261227-09`。彙整 4 篇 LINE 整合評估筆記：[`2026-12-21-chiachengh-linebridge-4-ways-eval.md`](../notes/2026-12-21-chiachengh-linebridge-4-ways-eval.md)、[`2026-12-13-sung-tsan-line-desktop-mcp-eval.md`](../notes/2026-12-13-sung-tsan-line-desktop-mcp-eval.md)、[`2026-12-26-chixun-muse-line-webhook-longpoll-eval.md`](../notes/2026-12-26-chixun-muse-line-webhook-longpoll-eval.md)、[`2026-12-25-lifehacker-julia-line-bp-bot-eval.md`](../notes/2026-12-25-lifehacker-julia-line-bp-bot-eval.md)。

### 1. 四路線選型對照

| 路線 | 代表方案／對應 repo | 優點 | 核心風險與限制 |
| --- | --- | --- | --- |
| **A. 官方 Messaging API Webhook（無伺服器／自架）** | `SanHsien/gpt-ai-assistant`、Cloudflare Worker 方案 | [LINE 訊息計數規則](https://developers.line.biz/en/docs/messaging-api/pricing/)將回覆排除於訊息額度外，推播則計入 | 須驗簽、依 `webhookEventId` 去重並設獨立告警。使用官方介面仍須依實際用途檢查平台條款 |
| **B. 本機 Webhook＋零 LLM 主機長輪詢等待層** | `chixun` SSH `520s` 等待迴圈思路 | NAT 後免公開 Agent 端點、無事件時 LLM 空轉為 `0` | 非 OS 推播（仍有 5s 掃描間隔）；若缺 SSH `restrict,command=` 即交出整機 shell |
| **C. 桌面無障礙／截圖 OCR 唯讀橋接** | `SanHsien/line-desktop-mcp`、`sung-tsan` 分支 | 可讀取個人既有聊天室（免 OA），支援只讀脈絡整理 | 依賴本機視窗焦點與 UI 改版；截圖前後必過 `screen_privacy.py` 隱私閘門 |
| **D. 本機加密媒體／資料庫唯讀保存** | `SanHsien/line-vault`、`line-summary` 設計參考 | 離線保存防過期媒體與 FTS5 搜尋，減少重複送雲端 | 本機唯讀不等於不出境；送入雲端模型前必做白名單範圍限制與去識別化 |

### 2. LINE Webhook 與 AI Bot 上線前必查 6 項防線

1. **常數時間簽章驗證**：對 **raw request body** 以 `channel secret` 計算 `HMAC-SHA256`＋`Base64`，並用 `hmac.compare_digest`／`timingSafeEqual` 比對 `X-Line-Signature`（於 JSON 解析前完成）。
2. **以 `webhookEventId` 去重**　[Webhook redelivery](https://developers.line.biz/en/docs/messaging-api/receiving-messages/#webhook-redelivery) 預設關閉，需另行啟用，仍不保證送達。`isRedelivery` 只用來標示重送，不能當唯一鍵。不可僅靠 append-only 行數推進；須記錄已處理 `webhookEventId`（含 TTL），防止 LINE 逾時重送觸發重複扣款或重複寫入。
3. **限制收件人與推播額度**　只接受已授權的 `userId`，優先使用 `replyToken`。回覆逾時且結果不明時先查紀錄，避免重複發送。若已確認無法回覆，須先確認推播授權、收件資格和剩餘配額，才可改用 `push`。
4. **SSH 最小權限強制命令**：若採遠端等待腳本，主機 `authorized_keys` 必設 `restrict,command="..."` 與專用唯讀帳號；暫存媒體檔不可置於可猜測之公開靜態目錄。
5. **異質通道死人開關**：斷線告警不可只走同一條 LINE 通道（通道斷裂即失明），須配置外部健康檢查或第二通知路徑。
6. **數值與欄位「不亂猜防呆」**（取自 `julia-line-bp-bot`）：AI 解析圖片／訊息抽取數值（如醫療／帳務數字）遇模糊或欄位不齊時，一律回報「無法確認請重傳」，嚴禁靜默腦補填值；且需控制 reasoning／thinking token 上限避免吃光回覆額度。
