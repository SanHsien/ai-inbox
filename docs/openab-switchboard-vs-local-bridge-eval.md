# OpenAB Switchboard、Funnel 與本機 relay 的架構邊界

評估日期：2026-12-18。任務：T-20261214-02；集群 3。結論：維持現有任務信箱與 Git 共用規則；借鏡 Switchboard 的逐呼叫者授權、稽核與專用瀏覽器規範，不在本輪導入遠端工具閘道或第二套記憶庫。

## 查核範圍與證據限制

- 工單基準為 [openabdev/openab-sb@09f7023](https://github.com/openabdev/openab-sb/tree/09f7023)、[Cairn-ink/cairn-memory@fdbdd7b](https://github.com/Cairn-ink/cairn-memory/tree/fdbdd7b) 與 [shino369/gemini-local-mcp@13062cd](https://github.com/shino369/gemini-local-mcp/tree/13062cd)。這些短 commit 來自[原任務筆記](../notes/2026-12-14-chichieh-huang-cairn-openab-multi-agent-room-eval.md)與[橋接筆記](../notes/2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md)；本輪嘗試讀取固定版本網頁，連續兩次遭外部查核服務以 429／帳號額度封鎖，未取得內容；完整 SHA 及該版本逐行實作均為「未查證」。
- 以下沿用接手草稿所列一手來源連結與分析，並與本 repo 任務筆記及既有公開評估交叉比對；本輪未成功重讀外部來源。表內工具能力是待核對的上游文件描述，不是本輪確認的實作事實；目前分支、固定版本及最新遠端 SHA 均未查證。不引用星數、效能或未實測的互通率。
- **依安全規則未執行第三方程式碼**。未 clone、安裝套件、啟動 Funnel、登入、開放連線或執行外部測試。本 repo 的驗證另行回報。
- `SanHsien/agent-assets`（私有）僅依本任務授予的 Git SSOT（共用真相來源）定位及[既有公開評估](agent-assets-cross-machine-sync-assessment.md)討論抽象邊界；未讀取或公開私有實作。其他 checkout 也未修改。

一手來源：

| 代號 | 一手來源連結與待核對範圍 |
| --- | --- |
| S1 | [OpenAB README](https://github.com/openabdev/openab-sb/blob/main/README.md)：Outbound、Callers、Room、Trust、Audit redaction |
| S2 | [OpenAB 設定範例](https://github.com/openabdev/openab-sb/blob/main/openab-sb.toml.example)：computer、client、audit 與 chat_room 欄位；屬設定原文，非執行證據 |
| S3 | [gemini-local-mcp README](https://github.com/shino369/gemini-local-mcp)：Funnel、OAuth、權限設定與隨需啟動說明；防護實作未逐行複核 |
| S4 | [Tailscale Funnel 官方文件](https://tailscale.com/docs/features/tailscale-funnel)：公開入口、加密代理與本機服務邊界 |
| S5 | [agent-relay README](https://github.com/SanHsien/agent-relay)、[SPEC](https://github.com/SanHsien/agent-relay/blob/main/SPEC.md)：信箱、跨機 Git 與收件狀態 |
| S6 | [Cairn README／Status](https://github.com/Cairn-ink/cairn-memory#status)：Local／Cloud、來源記錄、修正與平台限制 |

## 網路、授權與多機比較

以下依交接草稿與既有筆記整理文件所述架構，外部實作仍未查證，不是本機部署圖。MCP 是代理呼叫工具的協定；箭頭表示資料流，Switchboard 到本機的請求沿既有 WebSocket 返回，不另開入站連線。

```text
Switchboard:
  local computer -- outbound WebSocket --> switchboard
  cloud caller   -- HTTPS + caller token -> switchboard
  switchboard    -- request on same socket -> local tools

Funnel bridge:
  cloud caller -- public HTTPS --> Funnel relay
  Funnel relay -- encrypted tunnel --> local Tailscale --> local MCP
  local MCP    -- OAuth + scope + allowedRoots --> files / approved tasks

Existing coordination:
  commander --> task mailbox --> worker --> result mailbox
                    |                        |
                    +------ Git sync --------+
  approved shared rules --> agent-assets (private Git SSOT)
```

| 比較面向 | Outbound Switchboard（S1、S2） | Funnel＋gemini-local-mcp（S3、S4） | agent-relay（S5） |
| --- | --- | --- | --- |
| 解決的需求 | 雲端呼叫者選擇多台機器上的工具 | 雲端應用使用單一本機 MCP 服務 | 跨代理派工、回報與交接 |
| 入口與曝險 | 本機主動連出，不需對家用路由器開 inbound port；雲端仍須能到達閘道 | 公開 HTTPS 透過加密代理到本機服務；不是只限 tailnet 成員的 Serve | 文件＋Git 信箱不要求公開工具入口；端點 Git 權限仍須保護 |
| 身分與授權 | caller token 與 computer secret 分開；caller 對 computer／tool 的 allowlist，預設拒絕 | OAuth＋PKCE（授權碼防竊用）、scope 與本機根目錄／工具設定 | 寄件、收件、任務授權及工人政策；不是遠端 MCP OAuth 授權伺服器 |
| 多機擴展 | 集中入口按 computer 路由；新增機器仍須營運者配置與憑證管理 | 可部署多台，但每台有自己的入口與設定；不能斷言只支援一台 | 跨機同步任務信；同步完成不代表工具呼叫即時完成 |
| 狀態與故障 | Room 是有界記憶體訊息，重啟清空；閘道故障影響多台可達性 | 本機服務或 Funnel 關閉即不可用 | 信件保留在 store，收件與回報可非同步進行；依賴 Git 與收件端運作 |
| 信任集中處 | 閘道轉送及授權、本機工具執行端 | 公開 HTTP／OAuth 邊界、本機檔案與任務工具 | 信箱與工人執行政策；不是以訊息文字直接取得任意本機工具權限 |

**判斷**：兩種遠端工具方案都不能把「免開路由器入站埠」解讀成「沒有外部操作面」。Switchboard 集中多機路由，Funnel 將服務公開到網際網路；呼叫者是否有權執行動作，仍由應用層決定。工具 allowlist 也不是作業系統隔離：S2 明示鍵盤與滑鼠能力可到達 shell。

現有 relay 的耐久任務紀錄不應搬到 Room。Room 適合即時協調訊息；任務 owner、DoD、狀態與交付證據仍留在原信箱／repo。也不把 Git 規則庫當成遠端工具代理。

## 對現有協作可借鏡的規範

本節都是建議，未修改 relay、私有規則庫或全域設定。

### 授權與雲端接入

- 為每個雲端 caller 分配獨立身分與可撤銷權限，精準限制目標 computer 與工具；不共用全機器萬用權限。Room 訊息不得直接變成工人可執行的指令。
- S2 的共享 Room secret 不等於成員身分證明，訊息 `from` 可自行宣告。若未來轉接到 relay，必須由可信入口完成驗證、授權與來源標示；不能只相信文字中的寄件者。
- S1 列出 Muse 的概念驗證與 Dots 經 OAuth bridge／room gateway 的交接；Dots 直接 Bearer 設定仍未驗證，Grok Bot／Claude Duet 未測。這是上游自述，非本輪互通測試，也不代表目前帳號已可使用。
- 只有出現「雲端代理確需即時使用本機工具，而且既有任務派工不足」時，才另立接入工單。單機檔案工作先評估隨需 Funnel；多機工具需求才比較集中閘道，不因 Room 方便而替換派工協定。

### audit.jsonl 與資料最小化

S1、S2 提供 JSON lines 稽核與參數遮蔽；自由格式命令、網址內資訊仍可能漏出。借鏡的是可追蹤事件，而非照抄預設記錄全部參數：

1. 建議記錄時間、caller、目標別名、工具、任務 ID、關聯呼叫 ID、允許／拒絕、結果狀態與失敗原因；以任務 ID 連回 relay 結果，不在 log 重複保存完整產物。
2. 預設關閉參數內容記錄；確需診斷時只留經核准欄位。不可記錄 token、Cookie、提示全文、私有文件或瀏覽器輸入。遮蔽規則不保證自由文字沒有秘密。
3. 稽核只存受控私有位置，另定讀取權限、輪替與保留期限；不提交到公開 ai-inbox。記錄遺失或寫入失敗不能宣稱「已完成可追溯稽核」。
4. 連線中斷／逾時不等於工具沒有執行。寫入或送出等動作先查原呼叫結果，無法確認就交回 owner，避免自動重試造成重複副作用。

### 專用瀏覽器 profile

S1 要求專用 profile，因工具繼承該 profile 的登入狀態。建議僅登入任務必要服務、使用最小權限帳號，與日常瀏覽器及密碼管理器分開；不同信任等級的工作分開使用。隔離 profile 仍不是 VM／OS 權限隔離，也不消除提示注入。

外部網頁與 Room 訊息都當資料，不能提高授權。截圖、OCR 與錄影仍先遵守既有隱私檢查；發訊、刪除、授權變更等動作仍走原確認政策。本輪未操作任何瀏覽器 profile。

## Cairn 與 Git SSOT：記憶衝突及 Windows 邊界

S6 所述 Cairn 是帶來源記錄的會話記憶，可修正與忘記；Local 使用本機 SQLite，Cloud 提供跨機共用。**來源可追溯不等於衝突自動解決**。貼文所說「保留多方記憶並關聯」沒有在本輪固定版本原始碼中獲證，合併規則與寫入競爭處理均為未查證。

| 邊界 | Cairn（S6） | 現行 Git SSOT 定位 |
| --- | --- | --- |
| 保存內容 | 對話與擷取記憶 | 經核准的共享事實、偏好與規則；私有內容不在此公開 |
| 衝突處理 | 可檢查來源與修正，但不能據此推定自動裁決哪份記憶有效 | 由 owner 看差異、審查並合併；Git 文字合併成功也不保證語意一致 |
| 跨機 | Local 不同步；Cloud 是另一服務與資料邊界 | 沿既有 Git 發布與更新流程；本輪未重驗其 runtime |
| Windows 原生 | README 說明 `setup --local` 拒絕原生 Windows，建議 WSL 或 PowerShell source-checkout 指南；不能推定所有手動路徑皆不可行 | 現有 Windows 工作方式依既有公開評估；無須為本工單增加 WSL／背景服務 |

平台限制須分清：S6 的自動保存支援 Linux／WSL，macOS 為 Claude Code；這不是「所有平台所有功能」的支援聲明，更不是已在維護者 Windows 驗收。舊 commit 的平台能力仍未查證。

不重複導入的理由：目前 DoD 需要架構評估，未提出 Git SSOT 無法滿足的記憶需求；新增資料庫、擷取 hooks 與可選雲端會增加來源優先序、隱私、刪除與故障維護負擔。若未來確需語意檢索，可另評估「只讀已核准內容的衍生索引」；索引不可反向改寫規則庫，記憶不可覆蓋現行授權，衝突交原 owner 決定。

## 驗收對照與交接

| 任務要求 | 本文件對應／結果 |
| --- | --- |
| Outbound、allowlist、Room 與 Funnel 的曝險及多機比較 | 已完成文件分析；外部來源及指定舊 commit 逐行行為未查證，沒有冒稱實測 |
| 對 relay 的稽核與隔離瀏覽器借鏡 | 已完成；列出事件、隱私、身分與重試邊界，未跨倉實作 |
| Cairn 對比私有 Git SSOT、衝突與 Windows 支援 | 已完成；區分來源記錄與衝突裁決，說明不重複導入理由 |
| 僅新增指定文件，不改筆記／索引、不安裝外部套件 | 依工單限制；實際 changed-file 範圍與本 repo 驗證由工人回報 |

本輪只交文件，不操作 claim／complete、不 commit／push。為遵守禁止修改索引的限制，工人使用 `python tools/build_index.py --check` 唯讀檢查；不執行會寫索引的無參數版本。由 commander 合併後更新索引與任務狀態，再跑 `python tools/build_index.py`、`python -X utf8 tools/verify_inbox.py`、`python -m unittest discover -s tests` 與 `git diff --check`。新增文件會影響 README 的文件目錄，因此「索引全綠」須在允許重建索引後判斷，不能靠略過檢查宣稱通過。

建議 complete evidence：`docs/openab-switchboard-vs-local-bridge-eval.md 已完成 Outbound／Funnel／relay／私有 Git SSOT 邊界比較、稽核與 profile 規範及 Cairn Windows／衝突限制；第三方僅靜態查核，本輪外部來源受額度阻擋、固定舊 commit 未查證；合併後附索引、契約、單元測試與 diff 驗證結果。`
