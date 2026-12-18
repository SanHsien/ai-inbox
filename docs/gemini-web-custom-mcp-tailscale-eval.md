# Gemini 網頁版 Custom Apps／Tailscale Funnel 安全評估

評估日期：2026-12-18。對應任務：`T-20261214-01`，集群 3。

結論：可保留為 Antigravity 額度不足時的候選備援設計，但目前不批准在主力 Windows 11 電腦部署。先採人工貼上已去敏的工作摘要；橋接必須先通過帳號資格、固定版本查核與隔離環境驗收。這份文件完成規格評估，不代表連線成功或安全測試通過。

## 1. 證據範圍與版本限制

- 任務來源：[本次筆記](../notes/2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md)；比較基線：[前代筆記](../notes/2026-12-05-mr-evildoer-web-ai-local-mcp-bridge-eval.md)。兩篇都是歷史分析，不替代當前一手證據。
- 指定基準為 [`shino369/gemini-local-mcp@13062cd`](https://github.com/shino369/gemini-local-mcp/commit/13062cd)。本次直查 commit、該版本 raw 與檔案頁均未能取得內容，完整 SHA、該版本實作與測試覆蓋**未查證**；不據此斷言 repo 或 commit 不存在。
- 可讀一手資料：[專案 README](https://github.com/shino369/gemini-local-mcp)、[main 的 SECURITY.md](https://github.com/shino369/gemini-local-mcp/blob/main/SECURITY.md)、[main 的 session.ps1](https://github.com/shino369/gemini-local-mcp/blob/main/scripts/session.ps1)。這些是可變分支頁面，不當作指定 commit 的等價證據。`pathGuard.ts`、`permissions.ts` 的內容頁未能讀取，以下把上游聲明與本評估要求分開。
- 前代以 [`729-chazi/web-ai-local-mcp` README](https://github.com/729-chazi/web-ai-local-mcp) 補查，未固定 commit；目前頁面已有 Windows 啟動腳本，因此不能沿用舊筆記「目前完全不支援 Windows」作為當前結論；Windows 實際相容性仍未查證。
- **依安全規則未執行第三方程式碼**。未 clone、安裝套件、執行上游測試、啟動 MCP 或 Funnel，也未修改全域設定。網路讀取不等於測試通過，第三方測試內容與結果均不宣稱已驗收。

## 2. Gemini Custom Apps 的進入條件

[Google 官方說明](https://support.google.com/gemini/answer/17209137)列出：使用個人 Google 帳號、成年且在美國、開啟 History，功能目前限英文；工作或學校帳號不適用。連接動作在網頁版設定的 Connected Apps／Custom apps 輸入 MCP URL，連接後可在網頁與行動版使用。不能只把介面切成英文就推論台灣帳號可用。本次未登入查帳號，不建議繞過地域限制。

該官方頁允許在不支援動態用戶端註冊時輸入憑證；不應據此推論每種無驗證端點都受官方保證。專案自述採 OAuth 2.1（授權流程）與 PKCE（授權碼防竊用），應要求固定版本核對 `S256`、redirect URI、issuer、resource、scope、撤銷與 refresh token 重放處理；本次只讀到其[安全設計聲明](https://github.com/shino369/gemini-local-mcp/blob/main/SECURITY.md)，未驗證實作。

Antigravity 額度耗盡只作為切換觸發情境。橋接器不增加、轉移或保證 Gemini 額度；當前帳號剩餘額度、計費與兩產品額度關係未查證，不把歷史貼文觀察升格成訂閱保證。

## 3. 前後代方案與隧道比較

兩個專案只是此處的比較基線，不主張彼此有官方繼承關係。

| 面向 | 前代比較基線 | 本次候選 |
| --- | --- | --- |
| 專案 | [729-chazi/web-ai-local-mcp](https://github.com/729-chazi/web-ai-local-mcp) | [shino369/gemini-local-mcp](https://github.com/shino369/gemini-local-mcp) |
| 橋接 | README 自述 Python／Streamable HTTP，支援本機檔案、skills 與背景命令 | README 自述單一 Node.js 程序，整合 MCP 與 OAuth |
| 外部入口 | README 自述 cloudflared 臨時 URL，路徑含隨機秘密，零 OAuth | README 自述 Tailscale Funnel，搭配 OAuth 與權限設定檔 |
| 本機權限 | 有讀寫、命令與 skills 讀取；不能照搬其「始終允許」建議 | 有 readonly／workspace／power；本任務僅評估 workspace 且關閉 shell |
| 判定 | 適合借鏡工作摘要與活動監看概念；不照搬自動批准或廣域讀取 | 驗證與權限分層較明確，仍須固定版本實查與隔離驗收 |

隧道與應用驗證是兩層，不能互相替代：

```text
Gemini 雲端
   |
   +-- HTTPS 公開入口（Funnel 或 Quick Tunnel）
           |
           +-- 應用驗證（OAuth／token；不是隧道自動提供）
                   |
                   +-- 工具授權與路徑限制
                           |
                           +-- 單一專案副本
```

[Cloudflare Quick Tunnels](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/)提供不需帳號或自有網域的臨時 URL；知道 URL 者可連線，停止程序後 URL 失效。官方定位是開發測試、沒有可用性保證、不支援 SSE。不能只憑「Streamable HTTP」就宣稱所有串流模式相容；須檢查實際傳輸需求。其互動式 email 驗證也不能直接當作 Gemini 機器呼叫的 OAuth 替代品。

[Tailscale Funnel](https://tailscale.com/docs/features/tailscale-funnel)把服務公開給網際網路，訪客不需加入 tailnet；Serve 才是 tailnet 內分享。Funnel 需要已啟用 MagicDNS、HTTPS 與相應節點政策，只能使用 tailnet 網域，且有頻寬限制。它縮小本機網路暴露方式，但不把呼叫者變成已授權使用者。OAuth、token 保護、速率限制與工具授權仍由應用負責。

## 4. Windows 11 最小權限規範

以下是部署前的要求，**不是已套用的設定或可直接執行的安裝步驟**。不提供未核實的完整 settings.json 範本，以免誤用欄位。

1. 僅在使用者明確要求後，於無憑證的獨立 Windows 帳號或隔離 VM，以單一專案副本評估；不讓服務繼承主力帳號的廣域檔案權限。
2. 指定 `profile: "workspace"`、`shell.enabled: false`，`allowedRoots` 僅含該專案的完整絕對路徑；拒絕磁碟根目錄、家目錄、跨專案與全域 skills 掃描。這些設定名稱來自[上游 README](https://github.com/shino369/gemini-local-mcp)；固定版本的 schema 與有效值仍須核對。
3. MCP 程序只綁本機回環介面，不允許非回環例外；不開防火牆入站、不裝排程或常駐服務。需要提升權限操作隧道時，與低權限 MCP 程序分開，不讓工具取得管理員權限。
4. `tasks` 初始不授權任何任務。若固定版本不能有效停用 `run_task`，workspace 試用直接停止，改用人工交接；不要因 shell 關閉就認為沒有命令執行能力。
5. 專案副本只留必要內容，移除秘密、瀏覽器資料、帳號設定、私有程式碼與不必要的版本歷史。工具不能修改自身設定、安裝目錄或授權資料。
6. Gemini 寫入動作保留逐次人工確認；同一個有本機寫入權限的對話禁止瀏覽外部不可信網頁。不可信內容也可能在 repo 檔案中，必須先人工檢視；禁止工具自動批准。
7. 僅評估隨需 `scripts/session.ps1`；不把「隨需」當成沒有背景狀態。原始碼會先執行背景 Funnel，再啟動服務，退出時才嘗試清理。正常退出與異常終止都需各自驗證。
8. 關閉後須確認 Funnel 狀態、MCP 程序與監聽均消失，再撤銷本次授權；機密疑似外洩即停用入口、撤銷 token、輪換秘密。上述處置本次皆未執行。

[session.ps1 原始碼](https://github.com/shino369/gemini-local-mcp/blob/main/scripts/session.ps1)可見：找不到建置產物時會觸發建置；Funnel 使用 `--bg`，`finally` 嘗試 `--https=443 off`，失敗只告警。本評估因此要求事前確認沒有其他服務共用相同 Funnel 設定，並預備人工恢復。程序被強制終止或主機斷電時，不能假設 `finally` 已跑完。

## 5. 路徑與命令防禦的邊界

### pathGuard.ts：文件聲明與待核對項目

[SECURITY.md 的工具邊界](https://github.com/shino369/gemini-local-mcp/blob/main/SECURITY.md)聲明使用 realpath 解析 symlink／junction 與既存父路徑，阻擋 UNC、ADS（替代資料流）、裝置名稱、前綴碰撞及敏感路徑；也保護服務自身目錄。這是設計聲明，`13062cd` 的實際實作未查證。

部署前應靜態確認每個列目錄、讀、搜尋、寫、編輯及 task 工作目錄入口都走相同檢查，並列出隔離驗收案例：大小寫與分隔符、相似目錄前綴、短檔名、保留裝置名稱、尾端點或空白、跨磁碟、UNC／ADS、新建路徑與 junction 指向根目錄之外。未逐項測過不能標示 Windows 防繞過成功。

realpath 檢查也不能單憑文件排除檢查後路徑被替換的競態（TOCTOU），或硬連結、外部程序改動等問題；這些是待驗風險，不是已證實漏洞。路徑白名單也不阻止把根目錄內的正常檔案上傳至雲端。

### permissions.ts：黑名單不是隔離

[上游安全文件](https://github.com/shino369/gemini-local-mcp/blob/main/SECURITY.md)明言 shell 的文字比對屬盡力防護，變數或萬用字元展開可能繞過；不能以攔截常見 PowerShell 編碼命令、下載管線等模式，推論可防任意程式執行。該版本正則、任務分派與測試內容未查證。

`run_task` 白名單另需符合以下規格；這些是本評估提出的限制：

- 以固定 task ID 映射可信執行檔與固定參數，不接受任意命令、shell 字串或模型提供的執行檔路徑；參數只允許有限列舉，不允許參數拼接。
- 固定工作目錄且落在允許根內；不能由輸入變更環境、載入外部設定或擴大檔案範圍。腳本本身不可由 Gemini 改寫後再執行。
- 不預設放行 PowerShell、CMD、Python、Node 或套件管理器。測試／建置指令也能執行 repo scripts、hooks、plugin 或載入原生模組，名稱看似安全不構成白名單依據。
- 每項任務先人工審核副作用、網路存取、秘密來源、逾時、輸出限制及子程序清理。清理環境變數不會阻止讀取磁碟憑證或存取網路。
- 需要任意執行能力時停止此最小權限方案，另立隔離環境驗收；不改用 power 或開啟 shell 來跨過限制。

## 6. 風險控管與停止條件

以下清單供未來驗收使用，本次未執行勾選項目所述的部署操作。

- 資格：官方帳號條件不符、看不到 Custom apps 就停止，維持人工摘要交接。
- 版本：取得指定 commit 完整 SHA，補讀 pathGuard／permissions／工具入口／OAuth／測試，不能用 main 替代；未取得前不部署。
- 採納：日後若要安裝第三方工具，另依既有安全規則完成靜態審計並人工處理 REVIEW 與未掃描項目；本次文件不是採納批准。
- 認證：沒有 token、錯誤 scope、撤銷後 token、refresh token 重放必須拒絕；不能只測成功授權。
- 暴露：Funnel 開啟期間即有公網攻擊面；需要請求大小、速率、逾時與稽核。公網 HTTPS 不消除拒絕服務或應用漏洞。
- 權限：根外讀寫、junction 逃逸、敏感檔、未知 task 與任意 shell 都必須拒絕；有一項越界即停止。
- 注入與資料：禁止同對話讀外部網頁，repo 內容仍按不可信資料處理；雲端讀取與合法寫入誤操作仍有殘餘風險。
- 收尾：正常退出與異常終止都檢查入口與程序；清理失敗立即人工關閉，不把腳本告警當成功。

```text
額度不足 -> 去敏工作摘要 -> 帳號資格合格？
                              | 否 -> 人工交接
                              v 是
                     固定版本與隔離驗收通過？
                              | 否 -> 停止部署
                              v 是
                     隨需開啟 -> 有界操作 -> 關閉並確認撤銷
```

## 7. 任務 DoD 對照

- 前後代橋接及 cloudflared／Funnel 差異：已完成，見第 2–3 節；不把歷史相容性當現況。
- Windows 11 最小權限配置規範：已完成，見第 4 節，含 workspace、關閉 shell、單一 allowedRoots、隨需 session 與禁止同對話瀏覽外部網頁。
- 防禦邊界與風險清單：已完成，見第 5–6 節；指定版本原始碼取得受阻，明確保留未查證項目。
- 不修改全域設定、不啟動常駐 Funnel：本次遵守；未安裝或執行第三方程式碼。
- Repo 驗證：由本次工人回報實際指令、最後輸出與退出碼；不以本文件代替檢查結果。認領、結案、提交與合併由 commander 處理。
