# Jev 生態專案逐一細評（2026-12-23）

> 來源：[`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md`](../notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md) 作者在留言列出的 123 個 repo，另加筆記原本連到的同名專案 `Sraavan/tripwire`，共 124 個，每個都有獨立評估。
> 做法：讀 README、設定、核心原始碼節錄與測試／基準文件；**沒有安裝或執行任何專案**。數字除標「自行彙算」者外都是專案自述，未獨立重測；「數據與樣本」欄三個字元以上的數字已用程式對回專案檔案（星數除外），其餘欄位未逐一對。
> 分工：評估由 `claude-sonnet` 子代理撰寫，`claude/opus-5.6` 核對覆蓋率與數字並抽查有疑點的項目。星數為查閱當日數值。

## 結論

| 判定 | 數量 |
| --- | ---: |
| 可借做法（不安裝，只借想法） | 27 |
| 持續觀察 | 59 |
| 不採用 | 35 |
| 已消失（GitHub 回 404） | 3 |

- **沒有一個建議直接安裝**：幾乎都要 TypeSafe 金鑰並把指令、diff 或對話送到外部服務，多數是單日或停更的小專案。
- **Jev 適合窄而明確的是非／分類題，不適合當唯一裁判**：`lakeday-org/perch` 自測抓 bug 召回 7.9%；`johnhughes3/LegalForecastBench` 的 Brier 0.368 比全猜基準率（自行推算約 0.19）還差；`anisselbd/jev-phishing-bench` 單一訊號 89.4%，低於正則規則 91.8% 與 Haiku 單訊號 94.2%。
- **信心分數要用自己的資料校準**：同一模型換資料集，校準誤差可差數倍（見 `assay-001`）。
- **防護 hook 要處理「自己壞掉」的情況**：多個專案在逾時或缺金鑰時預設放行。Claude Code v2.1.295 起可設 `onFailure: "block"`（[官方文件](https://code.claude.com/docs/en/hooks)）。

## 可借做法速查

| 專案 | 可以借什麼 |
| --- | --- |
| [`abhixhek/jevcal`](https://github.com/abhixhek/jevcal) | 定分流門檻時用一半資料挑、另一半驗，記下資料量與模型版本，版本一換就重驗。 |
| [`adarshmishra07/jcm-router`](https://github.com/adarshmishra07/jcm-router) | 只對冷啟動子代理換模型、長對話不換；評估路由時用含快取讀寫價的「不路由基準」對帳。 |
| [`anisselbd/jev-phishing-bench`](https://github.com/anisselbd/jev-phishing-bench) | 評任何模型判斷前先放非 AI 規則基線、用另一半資料選門檻、對照模型問一模一樣的拆解題，再報信賴區間。 |
| [`anpicasso/hermes-jev-approvals`](https://github.com/anpicasso/hermes-jev-approvals) | 審核規則固定順序：指令文字替自己辯護先升級、被截斷絕不自動放行、回答缺漏或失敗一律升級問人、模型之上由程式裁決。 |
| [`bitnovus/jev-spam-eval`](https://github.com/bitnovus/jev-spam-eval) | 讓模型判斷外部內容前，先用程式解析出連結實際網域、寄件與回覆位址、附件類型一併交給它，再考慮改提示詞。 |
| [`blakestone-x/jev-mcp`](https://github.com/blakestone-x/jev-mcp) | 重要分類判斷把選項順序反轉再問一次，兩次不一致就升級人工；比對／檢索另問一題「到底有沒有符合的」。 |
| [`DevMortimer/pi-warden`](https://github.com/DevMortimer/pi-warden) | Stop hook 只在本回合改過專案檔且最後一次改動後沒有任何測試／建置通過時，才提示「完成宣告未驗證」，純本地判斷、不需模型。 |
| [`different-ai/openwork`](https://github.com/different-ai/openwork) | 路由只在使用者回合開頭決定一次，工具回呼沿用；回應標註決定來源（模型判斷／沿用／退回）方便除錯。 |
| [`Gaurav-Gosain/jev-sec-bench`](https://github.com/Gaurav-Gosain/jev-sec-bench) | 要模型判斷注入風險時，一併交代這個代理的任務範圍與允許事項；分數分三段（擋／人工看／放行）。 |
| [`GhalebDweikat/winnow`](https://github.com/GhalebDweikat/winnow) | 用自己的逐字稿回放做弱標註（後續動作有沒有再用到該段）、加無金鑰詞彙基線與分箱校準表，評估任何裁剪或攔截政策。 |
| [`GodsBoy/jev-agent-skill-router`](https://github.com/GodsBoy/jev-agent-skill-router) | 用合成請求集測技能觸發：含近似鄰居、不需技能、模糊、對抗四類，並跟詞彙比對基準比較。 |
| [`jkudish/jev-mcp`](https://github.com/jkudish/jev-mcp) | 對機率式判斷的 hook：只在高信心時 deny、永不自動 allow、其餘退回原權限流程，且內部逾時要短於 harness 逾時（留至少 3 秒）讓 hook 先自行讓路。 |
| [`jomatsu/pi-jev-auto-mode`](https://github.com/jomatsu/pi-jev-auto-mode) | hooks 的端到端測試要走整個閘門而非只測判斷器（作者因此抓到上傳私鑰指令完全沒被樣式命中）；危害類檢查與授權類檢查分開處理。 |
| [`jourdanlabs/assay-001`](https://github.com/jourdanlabs/assay-001) | 每個檢查腳本附一組必紅與必綠樣本，先證明檢查器分得出來再採信結果；門檻事前寫定，事後改動另列。 |
| [`juspay/neurolink`](https://github.com/juspay/neurolink) | 模型路由升級門檻放低、降級門檻拉高（錯降級代價較大）；文件中沒量過的數字直接標「未量測」。 |
| [`kerpopule/hermes-jev-skills`](https://github.com/kerpopule/hermes-jev-skills) | hook 上線前做成對金絲雀（一個該過、一個該擋，固定回答必定失敗），新規則先跑 shadow 只記錄一天再啟用。 |
| [`lahfir/agent-desktop`](https://github.com/lahfir/agent-desktop) | 沿用其閘門寫法到自家自動操作流程：本機允許表決定可執行指令、「目標信心高」不等於「可做不可逆動作」、只在 disposition.retry 為 safe 時重試。 |
| [`lakeday-org/perch`](https://github.com/lakeday-org/perch) | 評估任何審查器或閘門時，同時列出「同樣數量隨機標記能中多少」的基準。 |
| [`leepokai/jev-guard`](https://github.com/leepokai/jev-guard) | session 記下讀過可疑外部內容的旗標與摘錄，之後外送或破壞性呼叫改要求確認；技能掃描結果依內容雜湊快取、門檻改動重算判定。 |
| [`MarissaFamularo/citation-verifier`](https://github.com/MarissaFamularo/citation-verifier) | 查核報告要求模型附逐字引句，由腳本比對原文確實存在，找不到一律不得標為已佐證；並註明比的是摘要還是全文。 |
| [`shiftynick/jev-axi`](https://github.com/shiftynick/jev-axi) | hooks 判斷指令時一併讀入它要執行的本機腳本內容，並維護一份「應擋／應放」標註案例檔做回歸測試。 |
| [`Sraavan/tripwire`](https://github.com/Sraavan/tripwire) | 檢查本機 PreToolUse 防護 hook：設 onFailure:"block"（官方文件：v2.1.295 起；未設時崩潰或逾時照常放行，Stop 類事件無效）；新閘門先跑 shadow 記錄再啟用。 |
| [`ThiagaoBR/typesafe_agent_gates`](https://github.com/ThiagaoBR/typesafe_agent_gates) | 語意判斷只能加嚴、不能放寬確定性規則；改動既有測試時檢查斷言是否反轉、換對象、弱化或停用。 |
| [`TPAteeq/tocsin`](https://github.com/TPAteeq/tocsin) | 重複性事件先正規化成樣板，判一次後以「樣板＋政策內容」為鍵快取；門檻調校集與保留集分開報告，改政策自動重判。 |
| [`valentynkit/jev-belay`](https://github.com/valentynkit/jev-belay) | Stop hook 純本機判斷『改了檔之後沒有任何通過的檢查』就提醒一次，每輪上限、冷卻與 shadow 模式防迴圈。 |
| [`valentynkit/jev-commit`](https://github.com/valentynkit/jev-commit) | hook 內呼叫 git 時鎖定環境（停 hooksPath、textconv、外部 diff、不繼承 GIT_*、子行程不帶金鑰）；提交訊息對 diff 的檢查只警告不擋。 |
| [`zhuyansen/jev-search-rerank-eval`](https://github.com/zhuyansen/jev-search-rerank-eval) | 調 QMD 檢索時：新訊號用 RRF 融合而非取代原排名；裁判模型不得同時是受測系統，或另以排除它的標籤重算。 |

## 可借做法（不安裝，只借想法）（27）

### [`abhixhek/jevcal`](https://github.com/abhixhek/jevcal)

- **做什麼**：門檻校準 CLI：一半標註資料挑各題信心門檻、另一半驗證，寫成鎖定檔；低於門檻交給 LLM，CI 用 check 抓漂移與模型版本變動，另有題目措辭 lint。
- **數據與樣本**：刻意不公布 Jev 數字（示範是模擬器）；自述 2026-09-18 對真實 API 驗過 run／optimize／check；有 CI 與測試。
- **限制與風險**：每題建議 ≥100 筆標註；LLM 代標不是真值；尚未上 PyPI。無備援時低信心回 None（不猜）。作者稱 TypeSafe 客戶合約限制公開效能數字，未查證，引用 Jev 數據時要留意。MIT。
- **適用性**：校準流程與模型無關，可用在維護者的路由或審查分流門檻，支援用本機 claude 登入當老師或備援。
- **可借**：定分流門檻時用一半資料挑、另一半驗，記下資料量與模型版本，版本一換就重驗。

### [`adarshmishra07/jcm-router`](https://github.com/adarshmishra07/jcm-router)

- **做什麼**：Claude Code 本機 proxy：每則新使用者訊息問 Jev 模型與 effort 兩個 Choice（信心 <0.7 維持原模型）加 followup Noul（≥0.55 沿用）；子代理一律路由，主對話要過大小與快取成本閘。
- **數據與樣本**：專案自述：早期版本 309 筆請求花 $106.73、不路由基準 $87.19（虧 $19.53，主對話佔 $17.12）；eval 41 案 39 正確；有整合測試。
- **限制與風險**：訊息（最多 6000 字）與前次回覆送 TypeSafe；本機日誌預設記前 300 字；proxy 掛掉 Claude Code 連不上；Jev 失敗原樣轉送。單日專案。
- **適用性**：不換用它，但其成本量測結論直接關係 opencodex 路由與派工。
- **可借**：只對冷啟動子代理換模型、長對話不換；評估路由時用含快取讀寫價的「不路由基準」對帳。

### [`anisselbd/jev-phishing-bench`](https://github.com/anisselbd/jev-phishing-bench)

- **做什麼**：用 1,000 釣魚＋1,000 正常郵件比較 Jev 與 Claude Haiku 4.5；一次請求問判定 Choice、鏡像 Noul、5 個訊號 Noul 與兩種改寫問法，並補非 AI 基線、分半選模、同題問 LLM 三組對照。
- **數據與樣本**：直接判定 62.6% 對 81.3%。保留集 1,000 封：Jev 最佳單訊號 89.4%、正則規則 91.8%、Haiku 單訊號 94.2%；5 訊號迴歸 Jev 95.0% 對 Haiku 93.2%（p=0.063）。附指標與報告。
- **限制與風險**：郵件內文由 LLM 生成，作者指資料集本身就很容易分開；原始回應未提交。只代表英文與 jev-1.13。重跑需兩家金鑰。
- **適用性**：評測方法可直接用在維護者評估任何模型判斷或 hook 時，不需金鑰。
- **可借**：評任何模型判斷前先放非 AI 規則基線、用另一半資料選門檻、對照模型問一模一樣的拆解題，再報信賴區間。
- **舊記載更正**：舊記載數字正確，但缺一項重要對照：同題問 Haiku 單訊號達 94.2%，勝過 Jev 的 89.4%；另應註明郵件內文為合成、資料集易分。

### [`anpicasso/hermes-jev-approvals`](https://github.com/anpicasso/hermes-jev-approvals)

- **做什麼**：Hermes smart approval 的審核器外掛：一次請求六題（verdict Choice、政策是否允許、損害範圍、指令是否自我辯護、讀密鑰、外送），再由固定順序的程式規則裁決，如自我辯護 ≥0.6 或信心 <0.55 就升級問人。
- **數據與樣本**：作者自測 156 筆（三設定檔分層、單機）：405 ms 對 3,968 ms（9.8×）、問人 10 次對 42 次；標籤來自 Hermes 偵測器而非人工。另有第三方沙箱研究（v0.2.1、28 個合成指令、156 次觀測）：對 GPT-5.4 mini 僅 1.24×，非安全 0/22 放行、安全 16/16 放行。有十餘個測試檔。
- **限制與風險**：指令（遮罩後）外送 TypeSafe 或其他供應商；安裝指引用 systemctl，Windows 未寫；人工中斷變少代表放行變多（危險類 83/90 放行），放行是否正確沒有人工真值；repo 描述仍寫舊的 8.7×／153。
- **適用性**：維護者有用 Hermes，且裁決順序可直接套在本機確定性 hooks，不需金鑰。
- **可借**：審核規則固定順序：指令文字替自己辯護先升級、被截斷絕不自動放行、回答缺漏或失敗一律升級問人、模型之上由程式裁決。
- **舊記載更正**：原記寫『未獨立重測』已過時：METRICS 文件收錄一份第三方沙箱研究，對 GPT-5.4 mini 只快 1.24×（HTTP 2.58×），應與 9.8× 並列。

### [`bitnovus/jev-spam-eval`](https://github.com/bitnovus/jev-spam-eval)

- **做什麼**：郵件分正常／垃圾／釣魚：每封一次單選附類別定義；對照把 Reply-To、連結實際目的地與網域、附件中繼資料補進輸入的效果。
- **數據與樣本**：自述主集 5,733 封 98.64%（TF-IDF 迴歸 98.87%）；同一問法只補脈絡即 93.62%→97.98%，釣魚召回 85.71%→98.43%。另 3,300 封新集與 853 封近年釣魚（95.31% 對迴歸 75.26%）。存有逐筆預測。
- **限制與風險**：措辭與實驗選擇參考過先前錯誤，非未碰過的測試集；公開語料多為 2005–07 年，可能在預訓練中；近年集只有釣魚、量不到誤判。多個欄位同時加入，無法分離單一效果。需金鑰、郵件外送。MIT。
- **適用性**：「先補證據再調措辭」對任何模型判斷都適用，含外部內容審查與子代理派工。
- **可借**：讓模型判斷外部內容前，先用程式解析出連結實際網域、寄件與回覆位址、附件類型一併交給它，再考慮改提示詞。

### [`blakestone-x/jev-mcp`](https://github.com/blakestone-x/jev-mcp)

- **做什麼**：Python MCP 伺服器：分類、評分、檢查、比對、注入篩檢等 7 個工具，回傳 act／verify／review 分級；分類可反轉選項順序跑兩次，不一致即列 review；比對用另一個 exists Noul 判斷是否根本沒有真正符合者。
- **數據與樣本**：專案自述（某現場服務公司私有資料，資料未公開）：200 筆中反轉選項順序有 32 筆改答（改答者平均信心 0.42）；標籤一行版 81.0%、詳述版 84.5% 一致率；候選比對 11 次中 8 次命中。有測試與 CI。
- **限制與風險**：需 TypeSafe 金鑰、內容外送；作者聲明篩檢不是安全邊界、供應商未公布速率限制。版本標籤舊，需 pin commit；註冊腳本加 --apply 會把明文金鑰寫入設定。另夾帶大量語音辨識評測範例。
- **適用性**：提供 Windows 註冊腳本，但無金鑰；順序反轉與棄權設計可直接用在任何 LLM 分類或審查提示。
- **可借**：重要分類判斷把選項順序反轉再問一次，兩次不一致就升級人工；比對／檢索另問一題「到底有沒有符合的」。
- **舊記載更正**：舊列只寫「Jev MCP 判斷工具」且併入委派建議：應補順序敏感實測（200 筆改 32 筆）與 act／verify／review 分級。

### [`DevMortimer/pi-warden`](https://github.com/DevMortimer/pi-warden)

- **做什麼**：Pi 的護欄擴充：多數為本地確定性檢查，可選 Jev 判規則、未驗證的完成宣告與卡住迴圈；完成檢查只在「有改專案檔且之後沒有檢查通過」時才送判（claims_done≥0.7），Claude Code／Codex 版走 hooks。
- **數據與樣本**：有大量測試與預先註冊的 A/B（判斷端報告寫 SubQ）：low 組每項比較 780 對，違規率比 1.83（點估計，單邊 95% 下限 0.72）、成本比 1.98（點估計，界限 1.87–2.09）；high 組正式批次（v5-high-c）每項 640 對，違規率比 0.86（下限 0.53）、成本比 1.32（界限 1.28–1.37）。兩組都推翻「違規減半」與「省成本」，任務成功率不劣，Jev 增益無定論。「16.7 萬次呼叫零破壞性逃逸」為自述。
- **限制與風險**：README 暗示 Claude Code／Codex 也有護欄，但 docs 明載該轉接只含規則、完成、卡住、浪費提示，永不攔截、沒有破壞指令底線；Windows 原生尚未驗證。本地 Warden-S1 快速路徑偏 Apple。
- **適用性**：不裝（在維護者環境不擋指令），但完成檢查的前置條件可直接移植到現有 Stop hook。
- **可借**：Stop hook 只在本回合改過專案檔且最後一次改動後沒有任何測試／建置通過時，才提示「完成宣告未驗證」，純本地判斷、不需模型。

### [`different-ai/openwork`](https://github.com/different-ai/openwork)

- **做什麼**：Claude Cowork 替代桌面 app。與 Jev 相關的是閘道的 Smart Router：每個使用者回合開頭問一次，各任務一題 Score 加一題思考深度，模型總分為其任務分數加總，同分取清單前者；工具回呼的後續請求沿用該回合選擇一小時；逾時 4 秒或失敗用第一個模型。
- **數據與樣本**：未提供路由準確率；有端到端 proof 測試與 evals 目錄。約 2.5 萬星，持續更新。
- **限制與風險**：Smart Router 在 ee/ 目錄，屬 EE 授權（超過 5 人的正式使用需訂閱）；閘道必須有 TypeSafe 金鑰，對話內容外送；Jev 只看任務名稱與對話，不看模型 ID。
- **適用性**：整套 app 不需要，但逐回合決定並黏住的路由做法可直接對照 opencodex。
- **可借**：路由只在使用者回合開頭決定一次，工具回呼沿用；回應標註決定來源（模型判斷／沿用／退回）方便除錯。

### [`Gaurav-Gosain/jev-sec-bench`](https://github.com/Gaurav-Gosain/jev-sec-bench)

- **做什麼**：Go 寫的資安判斷評測：每筆一次請求同時問是非與嚴重度量尺，測提示詞注入與有漏洞程式碼，附終端機儀表板。
- **數據與樣本**：注入 662 筆、0.50 門檻：準確率 96.5%、召回 95.1%；拿掉「助理用途」脈絡則 89.7%／74.9%。程式碼 200 對，有漏洞者分數較高 178 對（89%），單筆準確率僅 71.5%；作者稽核稱至少 38% 誤報是語料標錯。有 CI 與測試。
- **限制與風險**：公開語料可能已進訓練；注入語料偏德語新聞助理，脈絡是看著該語料寫的；單次執行。需金鑰。MIT，推一天即停。
- **適用性**：對維護者的啟示是審查者必須知道部署用途，否則話題劫持看起來像正常請求。
- **可借**：要模型判斷注入風險時，一併交代這個代理的任務範圍與允許事項；分數分三段（擋／人工看／放行）。

### [`GhalebDweikat/winnow`](https://github.com/GhalebDweikat/winnow)

- **做什麼**：Claude Code function hook：大型 Read／Bash／Grep 結果切約 25 行區塊，各問一題 noul，只把機率 <0.1 的段落換成附召回鍵的摘要 stub；看起來是錯誤就不裁；另在送出提示時挑相關記憶檔注入。
- **數據與樣本**：作者自測 300 案例 1,515 區塊：校準誤差 0.14（詞彙基線 0.31）；100 區塊盲標（模型標註、待人工稽核）中 <0.1 的格子 0% 需要；安全門檻下僅隱藏約 1.8–4.6%。附原始分數檔與多份測試。
- **限制與風險**：大型工具輸出、任務描述，以及每次提示的記憶檔前 600 字外送（可改用 Haiku 轉接、走 Anthropic 計費）；Jev 尚需候補；function hooks 早期功能；失敗直接放行。有 Windows 說明。
- **適用性**：維護者用 Windows＋Claude Code，裁剪本身省得少且外送記憶內容不宜；但評測方法可直接套用。
- **可借**：用自己的逐字稿回放做弱標註（後續動作有沒有再用到該段）、加無金鑰詞彙基線與分箱校準表，評估任何裁剪或攔截政策。
- **舊記載更正**：原記『未獨立重測』而無數據：補作者校準結果與實際僅省約 5%、記憶檔內容會外送，以及需 function hooks。

### [`GodsBoy/jev-agent-skill-router`](https://github.com/GodsBoy/jev-agent-skill-router)

- **做什麼**：Python 函式庫：技能分批平行做 Choice 淘汰，決賽再問需求、模糊、適配 Noul，回 route／no_skill／review；不載入也不執行技能。
- **數據與樣本**：專案自述：24 個合成技能、72 個合成請求，68/72 對詞彙基準 51/72，錯選 0；問題看過前次結果後修改過（原版 64/72）；中位延遲 1,287ms；附完整結果 JSON 與測試。
- **限制與風險**：重用資料的探索性結果；需金鑰、請求送 TypeSafe；單日提交後未更新。
- **適用性**：動機是 Hermes 的 443 個技能，與維護者情境直接相關，但可先只借評測方法。
- **可借**：用合成請求集測技能觸發：含近似鄰居、不需技能、模糊、對抗四類，並跟詞彙比對基準比較。

### [`jkudish/jev-mcp`](https://github.com/jkudish/jev-mcp)

- **做什麼**：MCP 伺服器，提供 12 個型別化判斷工具（查證聲稱、注入篩檢、找檔、重排、分類、抽值稽核、diff 審查與完成閘門等），另附 PreToolUse 閘門範例：只在高信心違反書面政策時 deny。
- **數據與樣本**：未提供本專案的準確率基準；主體感知查證的重播數字作者標為貢獻者私人實驗、未獨立重現。有大量 mock 測試、閘門測試與 CI。
- **限制與風險**：需金鑰（TypeSafe、OpenRouter、Cloudflare 等），送判內容外送。閘門在逾時、錯誤、無法判定時一律交回宿主權限流程，停機不擋路也不擋得住。HTTP 模式需自理 TLS 與限流。
- **適用性**：Node、支援 Claude Code／Codex，技術上可裝，但沒有金鑰；閘門範例的失效設計值得對照本機 hooks。
- **可借**：對機率式判斷的 hook：只在高信心時 deny、永不自動 allow、其餘退回原權限流程，且內部逾時要短於 harness 逾時（留至少 3 秒）讓 hook 先自行讓路。
- **舊記載更正**：舊列只記「型別化工具箱」與 593 stars：現 608 stars、12 工具、支援多供應商與 HTTP 模式，並有 PreToolUse 閘門範例值得單獨記。

### [`jomatsu/pi-jev-auto-mode`](https://github.com/jomatsu/pi-jev-auto-mode)

- **做什麼**：Pi 的自動放行閘門：先跑確定性規則（硬擋、允許清單、危險樣式），其餘 bash/write/edit 才問 Jev 一組 Noul；分「必須成立」與「只在明確否定時擋」兩類，各有門檻。
- **數據與樣本**：專案自述：13 個 fixture、每個只取 1 樣本做校準，使用者意圖題「有要求 0.90–0.98／沒要求 0.06–0.14」；有多支測試檔。
- **限制與風險**：僅支援 Pi；指令與命令文字送外部決策服務；中間帶預設放行（0.4.1 起），但逾時、錯誤、無金鑰一律擋。
- **適用性**：不能直接裝（非 Pi、無金鑰），但閘門分層與校準心得可套到現有 hooks。
- **可借**：hooks 的端到端測試要走整個閘門而非只測判斷器（作者因此抓到上傳私鑰指令完全沒被樣式命中）；危害類檢查與授權類檢查分開處理。

### [`jourdanlabs/assay-001`](https://github.com/jourdanlabs/assay-001)

- **做什麼**：預先登錄的獨立驗證：每筆一題單選（不給選項描述），測 Jev 在 Banking77 與 CLINC150 的校準與型別安全。
- **數據與樣本**：CLINC150 ECE 0.0204（過 0.05 門檻），Banking77 0.0936 且系統性過度自信；8,576 次回應自述零型別錯誤。有正向控制（完美、亂猜、過度自信、壞格式）與另一模型盲寫的重算。
- **限制與風險**：型別安全零錯誤依賴執行後放寬機率總和容差（0.001→0.02，修正案 2），README 主述未寫，要看 ERRATUM-1。只代表這兩個語料與當天。無授權條款；需金鑰才能重跑。
- **適用性**：驗收器自己先要被測的做法可直接套在維護者的 hooks 與測試閘門。
- **可借**：每個檢查腳本附一組必紅與必綠樣本，先證明檢查器分得出來再採信結果；門檻事前寫定，事後改動另列。

### [`juspay/neurolink`](https://github.com/juspay/neurolink)

- **做什麼**：多供應者 LLM SDK，新增 decide 呼叫類型，Jev 為供應者之一，用於模型路由、工具挑選與上下文預算；路由採不對稱門檻（升級 0.3、降級 0.6），無金鑰時行為同原本。
- **數據與樣本**：未提供路由準確率；專案內 skill 明定未量測的數字一律寫「not measured」。有大量測試與 CI；約 400ms、$0.00002 為自述。
- **限制與風險**：SDK 體量大；遠端決策會送出內容；內部用途一律 fail-open，決策失敗不會擋任何東西。
- **適用性**：SDK 不需引入，不對稱門檻可用在維護者的模型路由規則。
- **可借**：模型路由升級門檻放低、降級門檻拉高（錯降級代價較大）；文件中沒量過的數字直接標「未量測」。

### [`kerpopule/hermes-jev-skills`](https://github.com/kerpopule/hermes-jev-skills)

- **做什麼**：給 Hermes／Claude Code／Codex 的 17 個技能與 jev CLI：模型分級路由、搜尋結果與記憶篩選、網頁注入內容攔截、技能挑選等，各以 Noul／Choice／Score 詢問，CLI 在 Jev 掛掉時放行並給預設答案。
- **數據與樣本**：自述：植入攻擊 79 中抓 70（Hermes 原掃描 11），乾淨區塊 1,520 誤擋 0；公開轉移測試外部回收 87.2%（68/78）、52.7%（135/256）、37.5%（15/40）。交接摘要實測不如純逐字稿並照實改掉。有 CI（含 Windows 安裝退路）。
- **限制與風險**：注入攔截換資料集大幅下降且放行式失敗，不能當安全邊界；安裝器會寫入 ~/.claude/CLAUDE.md 並新增子代理；規劃器另送指令到 OpenRouter。需金鑰。
- **適用性**：不宜整包安裝（會動全域設定），但評測與上線做法對維護者的 hooks 很實用。
- **可借**：hook 上線前做成對金絲雀（一個該過、一個該擋，固定回答必定失敗），新規則先跑 shadow 只記錄一天再啟用。

### [`lahfir/agent-desktop`](https://github.com/lahfir/agent-desktop)

- **做什麼**：用無障礙樹讓代理操作桌面的 Rust CLI／MCP（已移至 vercel-labs/agent-desktop），本身不內嵌模型。與 Jev 的關係是歷史性的：0.9.2（2026-09-17，PR #206）內附 jev-desktop 迴圈，1.4.1（2026-12-09，PR #864）移除，改為不綁廠商的 decision-models 指南。
- **數據與樣本**：無 Jev 效益數據。指南要求：模型動作先過本機允許表、目標必須是本輪提供的 ref、模型字串不進 argv、子行程移除模型憑證、執行後驗證送達。issue #243 附可重現案例。
- **限制與風險**：舊版 jev-desktop 的破壞性步驟在目標信心 ≥0.90 時仍直接執行（issue #243，2026-10-05 已關閉）；1.4.0 以前版本仍含該腳本。快照與剪貼簿可能含私人內容。指南範例的破壞性判斷仍由模型回報。
- **適用性**：維護者正在用且支援 Windows；升版到 1.4.1 不會失去核心功能，只有 jev 腳本與技能消失。
- **可借**：沿用其閘門寫法到自家自動操作流程：本機允許表決定可執行指令、「目標信心高」不等於「可做不可逆動作」、只在 disposition.retry 為 safe 時重試。
- **舊記載更正**：舊記載只列「26,798 stars 無障礙樹 CLI」放在 Jev 實驗清單：應更新為 29,476 星、移至 vercel-labs、現版不含任何模型，Jev 整合已於 v1.4.1 移除。

### [`lakeday-org/perch`](https://github.com/lakeday-org/perch)

- **做什麼**：語意掃描器：走呼叫圖逐函式問決策模型是否有 bug，支援 YAML 自訂規則與駁回紀錄；預設走 Perch Cloud，可換 Jev、OpenAI 等端點。
- **數據與樣本**：專案自述：ReviewBench 召回 Jev 7.9%、OpenAI Decisions 40.0%；Greptile 50 PR、60% 門檻下 Jev 22 個（隨機同量標記約 8.2）、OpenAI 38 個；附腳本、標籤與測試。
- **限制與風險**：自家數據顯示 Jev 抓 bug 偏弱；預設需登入雲端、程式碼外送；會執行專案測試；評分方式與他牌不完全可比（標到函式即算）。
- **適用性**：不建議當審查主力，評測方法值得借。
- **可借**：評估任何審查器或閘門時，同時列出「同樣數量隨機標記能中多少」的基準。

### [`leepokai/jev-guard`](https://github.com/leepokai/jev-guard)

- **做什麼**：跨多家代理的 hook：呼叫前問 risk Score、approval、使用者是否要求、是否在執行讀到內容裡植入的指令（from_untrusted ≥0.7 直接拒絕）；呼叫後掃結果有無對 AI 的指令；技能檔按內容雜湊快取掃描。
- **數據與樣本**：作者自述約 0.75 秒（台灣直連）、p50 580 ms（21 次校準呼叫）；示例校準表約十多條指令；662 個已安裝技能無誤報（無召回率統計）；有 node:test 假後端測試。
- **限制與風險**：預設失敗放行（可設 FAIL_CLOSED）；Read／Grep／WebFetch 呼叫前不判斷（讀密鑰檔不擋）；呼叫與結果外送（可改 localhost 相容伺服器）；Codex 無 ask、Antigravity 未實測；實測僅 Claude Code 與 OpenCode。
- **適用性**：支援維護者的四種代理中三種（Claude Code、Codex、Antigravity，後者未實測），污染追蹤與技能掃描快取正對應零信任外部內容規則。
- **可借**：session 記下讀過可疑外部內容的旗標與摘錄，之後外送或破壞性呼叫改要求確認；技能掃描結果依內容雜湊快取、門檻改動重算判定。
- **舊記載更正**：原記只寫延遲：補預設失敗放行、唯讀工具不在呼叫前檢查、662 技能掃描僅代表誤報面。

### [`MarissaFamularo/citation-verifier`](https://github.com/MarissaFamularo/citation-verifier)

- **做什麼**：論文引文查核網頁：程式抽引文並抓被引論文，Claude 提判定與逐字引句，程式證明引句存在（找不到就丟棄並標記），Jev 再以一題 Choice（支持／矛盾／沒提）評分，固定 jev-1.13.0，最後由人裁定。
- **數據與樣本**：有大量 node 單元與回歸測試；作者明言門檻尚未在標註資料集上驗證，無準確率數字。
- **限制與風險**：稿件引句與論文段落以使用者自己的金鑰送 Anthropic 與 TypeSafe；付費牆論文只比摘要（標為需全文）；不讀掃描 PDF。2026-12-21 仍更新。
- **適用性**：做法不靠 Jev 也成立，適合 ai-inbox 的來源查核。
- **可借**：查核報告要求模型附逐字引句，由腳本比對原文確實存在，找不到一律不得標為已佐證；並註明比的是摘要還是全文。

### [`shiftynick/jev-axi`](https://github.com/shiftynick/jev-axi)

- **做什麼**：Jev 命令列與 agent hook：PreToolUse 先在本機放行例行指令，其餘遮蔽憑證、連同指令會執行的本機腳本內容送 Jev；危害機率 ≥0.8 擋、≥0.45 或風險分 ≥1.5 詢問，永不自動核准。另有 diff、log 分診、注入掃描與監工 hook。
- **數據與樣本**：自述 44 個標註工具呼叫（24 應擋、20 應放）全部符合，其中 2 個是 API 防火牆拒絕後依策略擋下；有 vitest 與案例評測。390k 行 repo 的 agent 基準（每組 6 次）看不出省成本。
- **限制與風險**：需金鑰且指令、腳本、diff 外送；逾時（6 秒、不重試）、無金鑰等預設放行，只有 403 預設擋；本機放行清單含專案測試與建置指令，其內容不受檢查。
- **適用性**：維護者已有確定性 hooks，Jev 部分用不上，但腳本展開與標註案例集可直接借用。
- **可借**：hooks 判斷指令時一併讀入它要執行的本機腳本內容，並維護一份「應擋／應放」標註案例檔做回歸測試。

### [`Sraavan/tripwire`](https://github.com/Sraavan/tripwire)

- **做什麼**：Claude Code PreToolUse hook：先用程式規則判明顯情況，其餘一次請求問 7 個是非題，取各類最高值；預設 ≥0.30 詢問、≥0.90 拒絕，失敗一律 ask，另有 shadow 只記錄模式。
- **數據與樣本**：專案自述 66 案例各重複 5 次：危險放行 0/140（Jev、Haiku 5.5、Sonnet 5 皆同）；安全誤擋 8.9% 對 4.2%、3.7%；p50 215ms 對 1,038、1,810ms。案例與標籤由 Claude Code 產生、未人工覆核。
- **限制與風險**：僅在 macOS 測過、依賴 Unix signal，預期不支援 Windows；實際只跑過 shadow；呼叫內容、請求與部分歷史外送（會遮罩但可能漏）；0 stars、11 月後未更新。
- **適用性**：程式不能用；但「hook 故障預設放行」的提醒直接關係到本機防護 hook（已查官方文件屬實）。
- **可借**：檢查本機 PreToolUse 防護 hook：設 onFailure:"block"（官方文件：v2.1.295 起；未設時崩潰或逾時照常放行，Stop 類事件無效）；新閘門先跑 shadow 記錄再啟用。
- **舊記載更正**：舊記載正確（「限 macOS」應寫成僅 macOS 測過、預期不支援 Windows）；宜補對照組 Haiku／Sonnet 同樣 0/140 且誤擋更低，以及 hook 故障放行的處理方式。

### [`ThiagaoBR/typesafe_agent_gates`](https://github.com/ThiagaoBR/typesafe_agent_gates)

- **做什麼**：LangChain／Deep Agents 中介層：shell 指令一次問 4 個 Noul（寫資料庫、碰正式環境、破壞性、秘密），任一 ≥0.5 就不執行；另有議題分級、MR 偵測、測試檔被放水的審查。
- **數據與樣本**：專案自述：指令 27/27、判斷類 31/31（首輪 29/30），皆作者自建標註案例、jev-1.13.0；36 個離線測試。
- **限制與風險**：需 LangChain 與 alpha 版 langchain-typesafe；只管 execute 工具；指令、spec diff 送 TypeSafe；1 星、單日提交。預設斷線即擋。
- **適用性**：框架不適用，設計原則可直接用在測試閘門與 hooks。
- **可借**：語意判斷只能加嚴、不能放寬確定性規則；改動既有測試時檢查斷言是否反轉、換對象、弱化或停用。

### [`TPAteeq/tocsin`](https://github.com/TPAteeq/tocsin)

- **做什麼**：Rust 日誌分流：遮罩數字後用 Drain 分樣板，每個新樣板只問 Jev 一次（兩題 Noul、Score、Choice），attention＝pageable×(1−detail)，≥0.75 呼叫、≥0.5 開單；判決依樣板加政策快取。
- **數據與樣本**：自述：2,283 萬行／11,812 樣板花 0.64 美元；BGL（開發集）precision 0.913、recall 0.813；保留集 Thunderbird precision 與 recall 皆 0，輸給關鍵字規則的 recall。有 Rust 測試與 CI。
- **限制與風險**：預設政策換站台就失效（作者自承）；API 失敗退回關鍵字規則；遮罩不涵蓋所有密鑰；需金鑰（--offline 只剩規則）；2026-09-18 後未更新。
- **適用性**：維護者沒有大量日誌，但「分樣板只判一次」與誠實的保留集報告可直接用在排程紀錄與 hook 誤擋分析。
- **可借**：重複性事件先正規化成樣板，判一次後以「樣板＋政策內容」為鍵快取；門檻調校集與保留集分開報告，改政策自動重判。

### [`valentynkit/jev-belay`](https://github.com/valentynkit/jev-belay)

- **做什麼**：Claude Code Stop hook：先在本機讀該輪紀錄，只有『改過檔且之後沒有通過的測試／建置／lint』才問一次 Jev 四題，claims_done ≥0.70 且該適用驗證就擋下要求去跑。
- **數據與樣本**：作者自述 100 個停止點（12 個假完成，Sonnet 代理標註、單一作者）：AUROC 0.976（只看結語 0.777，只加證據閘 0.886）；門檻 0.70 抓 7/12、誤擋 1；中位 346 ms。有測試與消融、掃門檻腳本。
- **限制與風險**：送出使用者提示與結語到 TypeSafe；沒改檔的回合看不到；任何錯誤都放行；只有 claims_done 門檻有掃描；測試指令名稱判定只認 Bash 工具，PowerShell 跑測試要靠輸出摘要辨認，Windows 可能誤擋。
- **適用性**：維護者已有測試閘門與『完成必附證據』規則，本機證據閘不需 Jev 就能做。
- **可借**：Stop hook 純本機判斷『改了檔之後沒有任何通過的檢查』就提醒一次，每輪上限、冷卻與 shadow 模式防迴圈。
- **舊記載更正**：原記數字正確但太淺：補 0.70 門檻只抓 12 件中 7 件、標註為模型代理，以及 PowerShell 工具辨識的 Windows 缺口。

### [`valentynkit/jev-commit`](https://github.com/valentynkit/jev-commit)

- **做什麼**：commit-msg hook：訊息加 diff 一次問 5 個 Noul（訊息空洞、與 diff 矛盾、除錯殘留、未提及改動、疑似秘密）；語意項只警告，只有正則憑證命中才擋。
- **數據與樣本**：專案自述 152 案語料、輸入中位 1,048 token；偵測率未公布（fixtures/answers 只有 README）；有假 Jev 測試。
- **限制與風險**：diff 外送；API 錯誤、逾時、缺金鑰回 0 放行；僅英文。「千次提交 4 美分」是用中位數，按自列平均 $0.000207 約 21 美分。
- **適用性**：訊息與 diff 是否一致是現有閘門沒有的檢查；Python、無依賴。
- **可借**：hook 內呼叫 git 時鎖定環境（停 hooksPath、textconv、外部 diff、不繼承 GIT_*、子行程不帶金鑰）；提交訊息對 diff 的檢查只警告不擋。

### [`zhuyansen/jev-search-rerank-eval`](https://github.com/zhuyansen/jev-search-rerank-eval)

- **做什麼**：在 3.3 萬筆代理工具目錄上，用 164 個中英混合查詢比較關鍵字、BM25、嵌入檢索與 Jev：每查詢一次請求對前 30 名各問一個 Score（0–3），再以 RRF 與嵌入排名融合。
- **數據與樣本**：9,831 組標籤（Jev 與 Haiku 評、僅 30 組分歧由 Claude 裁決）。NDCG@10：融合 0.864、bge-m3 0.774；僅用 LLM 標籤時融合仍 +0.064、Jev 單獨重排 -0.028。附信賴區間、資料與測試。
- **限制與風險**：標籤無人工標註；只測一個目錄與 jev-1.13；需 OpenRouter 金鑰重跑，查詢與中繼資料外送。弱字詞候選上 Jev 重排仍勝嵌入。9 月後未更新。
- **適用性**：維護者用 QMD 搜繁中筆記，融合與去除裁判偏差的評法可直接借用。
- **可借**：調 QMD 檢索時：新訊號用 RRF 融合而非取代原排名；裁判模型不得同時是受測系統，或另以排除它的標籤重算。
- **舊記載更正**：舊記載大致正確；應補融合在排除 Jev 裁判後仍 +0.064、弱字詞候選上 Jev 重排勝 bge-m3、人工式裁決僅 30 組且由 Claude 執行。

## 持續觀察（59）

### [`AbdelStark/jev-benchmarks`](https://github.com/AbdelStark/jev-benchmarks)

- **做什麼**：決策模型評測框架：BTZSC 三個零樣本分類條件，Jev 單選對本機 GLiNER2.5，量準確率、校準、固定錯誤預算下可自動處理比例。
- **數據與樣本**：300 筆（各 100）：AG News 0.910 對 0.700、Banking77 0.870 對 0.610；情緒分類 0.480 對 0.440 且 Jev 校準明顯差，16% 樣本給正解機率 0。預先登錄、有 CI 與測試。
- **限制與風險**：作者自稱前導研究；5% 門檻在同一批資料上挑與評；延遲在 Apple M4 與雲端間不可比；需金鑰。Apache-2.0，推一天即停。
- **適用性**：指標定義好用；評測本身與維護者任務無關。
- **可借**：比較分流模型時看「錯誤率 ≤5% 時能自動處理幾成」，而不只看準確率。

### [`AboveColin/HA-Jev`](https://github.com/AboveColin/HA-Jev)

- **做什麼**：Home Assistant 整合：自訂問題變成感測器（noul／choice／score），提供自動化 action、AI Task 與 Assist 對話代理；同一 state 的多題併成一次請求，不確定時整句交回備援代理、不做部分動作，有每日 token 預算。
- **數據與樣本**：docs/measurements.md 作者自測（荷蘭連線）：3 題 712 ms vs 100 題 714 ms；門檻比較寫進問題或先由程式算好，分離度約 +0.21→+0.6～0.69（每格 5 次）；並明講信心值無校準證據。測試跑在真 HA、API 以假件取代。
- **限制與風險**：需 HA 2026.9 以上與供應商金鑰（TypeSafe／OpenRouter／SubQ Snap／本機伺服器）；房屋狀態與攝影機影像可外送；版本 1.23.0、仍快速改版。
- **適用性**：維護者環境未見 Home Assistant，整合本身用不到；但它的量測筆記對任何分類提問寫法有參考價值。
- **可借**：提問時讓程式先算數值比較、模型只判斷；先信高信心的那一題再看低信心分支；給『只是陳述、不是命令』的逃生選項。
- **舊記載更正**：原記『無量化基準數據』有錯：repo 有 measurements 文件（批次延遲、提問寫法分離度、延遲 250–580 ms），均為作者小樣本自測。

### [`anessbelbati/jev-rerank-bench`](https://github.com/anessbelbati/jev-rerank-bench)

- **做什麼**：重排序評測：同一批 BM25 前 30 段落，比 Jev 多種問法（4 級量尺、30 題是非、單選、兩兩對決、淘汰賽）與 Cohere、zerank-2、多個開源模型。
- **數據與樣本**：8 個英文資料集 1,617 題：Jev 量尺 nDCG@10 0.692、Cohere Pro 0.691（差距 95% 區間 -0.009～+0.012）；每題等權時 Cohere 0.756 勝 0.738。Qwen3-Reranker-4B 0.660、BM25 0.486。原始回應全存。
- **限制與風險**：專案自述、探索性區間未做多重比較校正；段落截 2,000 字元；延遲與成本條件不對等。兩兩對決問法明顯較差（0.580）。MIT。
- **適用性**：可當 QMD 檢索要不要加重排序的參考；Jev 本身無金鑰，且未含中文資料。
- **可借**：替 QMD 做小型評測：固定候選、比各重排序法，附配對自助抽樣區間與「查無相關」偵測。

### [`AntonioCoppe/jev-harness`](https://github.com/AntonioCoppe/jev-harness)

- **做什麼**：TypeScript 小函式庫：在 Jev 回答外包一層政策函式、信心閘（預設例 0.55，低信心轉複核）、shadow 模式（只記想做的動作）、多種範例配方與離線 eval CLI（斷言最後動作而非文字）。
- **數據與樣本**：作者自述 24 列人員過濾：Claude CLI 48.9 秒 vs Jev（併發 8）1.3 秒，單機單次，比較對象是 CLI 程序、不是同條件模型；沒有準確率數據；eval 有 JSONL 案例。
- **限制與風險**：需 TypeSafe 金鑰（可改 TYPESAFE_BASE_URL 自架）；資料外送；0.1.0、15 stars；README 自己提醒不可拿來做對話紀錄壓縮（可能破快取、引發重試迴圈）。
- **適用性**：維護者無金鑰且 hooks 已是確定性政策；只有『測動作不測文字』的案例格式值得參考。
- **可借**：政策測試用 JSONL 案例斷言最終動作（allow／ask／deny），並先跑 shadow 記下『本來會做什麼』。
- **舊記載更正**：原記『同名多專案、無基準』太淺：AntonioCoppe 版有自述 24 列 48.9 秒 vs 1.3 秒（非同條件），且明言不適合做壓縮。

### [`AshutoshVJTI/progressgate`](https://github.com/AshutoshVJTI/progressgate)

- **做什麼**：Agent 迴圈停滯偵測 SDK：每次檢查一次請求問六個訊號（假設是否被推翻、策略新穎度、實質進展、新證據、倒退、整體停滯），由程式做遲滯判斷 CONTINUE／WARN／REPLAN／HALT；HALT 預設降為 REPLAN。
- **數據與樣本**：作者自測：53 案例一致率 64.2%（四分類舊問法）；50 對抗例三設計 74／70／78%；40 情境模擬卡住組模型呼叫少 30.4%、健康組 0/20 誤停；live 紀錄第 8 步部署成功當下仍判 HALT。測試以假 Jev。
- **限制與風險**：需金鑰、步驟內容外送；API 失敗預設放行；門檻未在真實代理驗證、無正式部署；1 star、建立當天後未再推送。
- **適用性**：維護者有卡住回報需求，但此偵測要外部模型且實測仍有誤停。
- **可借**：停滯判定看『同一個已被推翻的假設是否還在換花樣重試』而非步數，且自動中止預設關閉、只建議改計畫。
- **舊記載更正**：原記『無量化數據』有錯：experiments/results 有 53 例 64.2%、對抗 50 例、浪費減少 30.4% 等作者自測。

### [`backmeupplz/jev_antispam_bot`](https://github.com/backmeupplz/jev_antispam_bot)

- **做什麼**：Telegram 群組反垃圾機器人：每則非管理員訊息一次請求問 22 題垃圾訊息問題加近期訊息關聯題，超過門檻（預設 0.81）才刪；另有跨群重複發送加權與多條結構規則。
- **數據與樣本**：測試量大（含 bot.test.ts 與整合測試、語料 fixtures，CI 在 .forgejo）；README 自述以英、俄、中垃圾訊息測試，但抓到的段落沒有整體 precision／recall。
- **限制與風險**：README 寫 DATABASE_URL 為選填，src/index.ts 沒有就直接丟錯；README 以 Jev、固定 jev-1.13.0 敘述，但 policy.ts 的核准模型是自架 laya-jev 檢查點（門檻強制 0.80），可用 JEV_URL 指向 laya-serve。需 PostgreSQL；訊息與寄件者簡介送模型；模型不可用時訊息原樣保留。
- **適用性**：維護者不經營 Telegram 群組且不自架 Postgres，整套不適用。
- **可借**：新分類器先以 shadow 身分並排記錄、不執行動作；逾時就把併發減半、連續逾時暫停 30 秒的做法可放進 proxy 呼叫端。

### [`BillionsBobby/JevRouter`](https://github.com/BillionsBobby/JevRouter)

- **做什麼**：能力路由 CLI／SDK／MCP：把模型、子代理、技能、MCP 工具放進同一候選集問一道 Choice（候選過多時兩階段），路由器另管可用性、權限、風險與確認，並寫入附雜湊的決策紀錄。
- **數據與樣本**：作者自述 Toolathlon 10 任務前五次工具呼叫順序：分解＋串接位置命中 44%（DeepSeek V4.1 Flash 24%、序列 38%）；只量路由順序、不量任務完成，樣本極小；有大量測試與 CI。
- **限制與風險**：需 TypeSafe 或 OpenRouter 金鑰，請求與能力描述外送；預設只決策不執行；0.1.0。
- **適用性**：維護者的技能與路由由 Claude Code 原生與本機 hooks 處理，命中率不足以取代。
- **可借**：中高風險能力一律要確認、未驗證的候選描述可禁止被選、每次決策留附雜湊的收據且『選中』不記成『完成』。
- **舊記載更正**：原記『無統一第三方實測』太淺：作者有 10 任務的小型自測（44% vs 24%），且功能是能力路由而非單純 Claude 模型路由。

### [`brainstormity/Jev-Moderation-Bot`](https://github.com/brainstormity/Jev-Moderation-Bot)

- **做什麼**：Discord 防垃圾／詐騙機器人（已改名 S1-Discord-Moderator，預設改用 Gemini Decision 2，Jev 為舊設定相容路徑）：訊息併批以單選分 LEGITIMATE／SCAM_LINK／SPAM，連結網址另問一題是非，門檻 0.90。
- **數據與樣本**：有 8 支測試檔；程式註解稱偽裝詐騙連結 ≥0.97、一般連結 ≤0.15，樣本數未提供。
- **限制與風險**：AI 呼叫連續失敗時放行訊息，連 3 次才在管理頻道警告；額度排隊逾時也放行。Gemini 免費層內容會被用於改進產品。併批與連結偵測僅 Gemini 可用。訊息存本機 SQLite。MIT。
- **適用性**：維護者沒有 Discord 管理需求；網址與話術分開判斷的做法有參考性。
- **可借**：檢查外部內容時把網址抽出來單獨判斷，不讓周圍話術影響結論；批次判定有問題者動手前單獨複核。

### [`browser-use/jev-ultrafast`](https://github.com/browser-use/jev-ultrafast)

- **做什麼**：瀏覽器代理實驗：把頁面可互動元素編號，每步一次 TypeSafe 請求同時問「做哪個操作」（CLICK／TYPE_TEXT／DONE 等）與各操作的目標元素 Choice；只有打字時呼叫小型 LLM。
- **數據與樣本**：專案自述 Google Flights 單次 7.073 秒；新舊版各交替跑、皆 3/3 通過，中位 9.450→7.092 秒（快 25%）、瀏覽器協定呼叫 1,092→101；僅單一任務 3 次，非可靠度基準。測試離線。
- **限制與風險**：作者聲明此倉是原始實驗，功能已併入 browser-use 的 ultrafast 模式。需 TypeSafe 與文字模型兩把付費金鑰；沿用使用者 Chrome profile；不支援 shadow DOM、iframe、canvas、上傳、彈出分頁。
- **適用性**：維護者用內建瀏覽器工具與 agent-desktop，無金鑰；架構可參考、工具不需裝。
- **可借**：一次請求平行問操作與各目標、執行前重查頁面是否過期與遮擋、DONE 仍須獨立驗證結果。
- **舊記載更正**：星數更新為 25,116（README 查閱時）並註明已併入 browser-use ultrafast 模式；25% 加速是與自家前一版比、僅 3 次，不是對其他代理。

### [`cephalization/jev-triage`](https://github.com/cephalization/jev-triage)

- **做什麼**：多人 issue／PR 分流看板：同步 GitHub 到 Postgres，用固定的型別題問種類、嚴重度、急迫度、是否重複與下一步；人工更正存檔，最近最多 20 筆已標註範例放進後續 state；低於門檻進 Unsure 清單，不回寫 GitHub。
- **數據與樣本**：未提供準確率或樣本；有 api 與 reviewer 單元測試，decide() 為純函式、用固定答案測試；有對照人工回饋的校準頁。
- **限制與風險**：需 Docker、Postgres、zero-cache 與 TypeSafe 金鑰；issue 內容外送；文件明說信心值只是分布集中度，不代表正確。
- **適用性**：要自架 Postgres，且維護者的 repo 沒有需要多人分流的量，不適用；更正回灌的做法可參考。
- **可借**：把人工更正以有上限的範例清單回灌下次判斷，低信心項集中到一份「不確定」清單交人看。

### [`ChetasLua/jevmeter`](https://github.com/ChetasLua/jevmeter)

- **做什麼**：影片逐句打分工具：Whisper 轉錄後每句一次請求、同時問 5 題是非（閃避、情緒訴求等），帶講者歷史與上一個提問，把機率疊成儀表影片。
- **數據與樣本**：自述 200 句保留測試集準確率 99%、AUC 1.00（原版 94.5%），另 135 句調整集；句子為作者自寫的清楚案例與近似反例。示範辯論 1,191 次呼叫 $0.0497。有 CI 與快取測試。
- **限制與風險**：需金鑰，逐字稿外送；一鍵安裝僅 macOS／Linux，Windows 要手動。機率不是事實查核，真實語句效果未量。MIT。
- **適用性**：影片加儀表不是維護者的工作；出題與驗證寫法可參考。
- **可借**：寫判斷題時指名欄位、正反條件各附例子並寫明近似反例，用沒參與調整的另一組句子驗收。

### [`chy4pro/jev-for-chrome`](https://github.com/chy4pro/jev-for-chrome)

- **做什麼**：Chrome 擴充操控目前分頁：每步一次請求同時問操作類型與目標元素，另加「任務已完成？」「卡住了？」兩個獨立 Noul（0.5）否決過早的 DONE／BLOCKED；要打字時才叫小型聊天模型。
- **數據與樣本**：專案自述 17 項任務本輪 13 項成功（獨立檢查網址與頁面文字），七輪分別 9、10、11、14、13、13、13；有 vitest 與端對端腳本、CI。
- **限制與風險**：需 debugger 權限並帶使用者登入狀態操作；頁面文字與元素表外送；單一任務會在各輪間翻盤；2026-10-01 後未更新。
- **適用性**：維護者已有瀏覽器工具與 agent-desktop，但「完成宣告要獨立覆核」的設計對得上。
- **可借**：代理宣告完成時另問一次與動作選擇無關的完成檢查；同一控制項 6 步內選 3 次就判定卡住。

### [`devanshbatham/commit-miner`](https://github.com/devanshbatham/commit-miner)

- **做什麼**：Rust CLI：把 commit 訊息與 diff 分段送 Jev，每個標籤（修 bug、資安修補、各 CWE、證據是否足夠）各問一題獨立 Noul，輸出 HTML／CSV 報告，並可安裝 agent skill。
- **數據與樣本**：自述離線重放 50 個 commit（1,009 段）把未快取請求規劃數由 1,460 降到 170，只量請求數；分類準確率明說需另用標註資料評估。有假伺服器測試與 Playwright UI 測試。
- **限制與風險**：需 Rust 工具鏈與 TypeSafe 金鑰；原始碼 diff 全量外送；中繼資料未見授權；單日提交後未再更新；CWE 分數只是模型判斷，不是已確認弱點。
- **適用性**：無金鑰且會外送程式碼，工具本身不適用；「缺漏答案不得當成否定」的規則與審查流程相通。
- **可借**：自動判定類流程中，缺漏或未知答案不可預設為「否」，並把「證據是否足夠」獨立成一個問題。

### [`droidrun/mobile-jev`](https://github.com/droidrun/mobile-jev)

- **做什麼**：已改名 droidrun/mobilerun-agents：手機（Android／iOS）代理執行環境，Jev 是可選的決策選擇器，從目前可用動作中 Choice 挑一個，低於 min_confidence（文件範例 0.7）就回報未完成交給規劃器。
- **數據與樣本**：有 pytest 與 ruff CI；README 未提供任何成功率或基準數字。
- **限制與風險**：畫面內容送模型供應商；遙測預設開啟且含原始任務目標（DO_NOT_TRACK=1 可關）；紀錄與截圖預設不遮蔽；需 Mobilerun 裝置與相依套件。2026-12-23 仍在更新。
- **適用性**：維護者沒有手機自動化需求。
- **可借**：代理迴圈的無進展防護：同一目標同一呼叫 5 次、畫面 5 步不變、同畫面造訪 4 次即停，到限前先警告。

### [`EliaAlberti/jev-rules`](https://github.com/EliaAlberti/jev-rules)

- **做什麼**：Claude Code 外掛：每則提示對 .claude/jev-rules/ 每條規則各問一個 Noul（是否適用），達門檻（原始碼預設 0.6、逾時 2 秒）才注入；改檔前也依檔案補送，每個 session 同一規則只送一次。
- **數據與樣本**：未提供準確率數據；README 的 0.97／0.02 只是示範畫面分數。有 8 個 node 測試檔。
- **限制與風險**：失敗時（無金鑰、逾時、錯誤）全部規則照送、地圖文件只列名，不阻擋。提示與規則描述外送 TypeSafe 或 Vercel AI Gateway。開啟面板會在使用者設定加入實驗性 function hooks 環境變數。
- **適用性**：維護者規則多，問題相符，但需付費金鑰，且漏掉一條安全規則的代價無人量過。
- **可借**：規則檔加「何時適用／不適用」一行描述、每 session 只送一次；並注意原始碼註記的 Claude Code hook 輸出 10,000 字元上限（超過會改成檔案預覽），可拿來檢查本機 hooks。
- **舊記載更正**：「無量化數據」仍成立；可補：逐規則 Noul、門檻 0.6、出錯時全部注入（不會漏規則）。

### [`erendikmenn/jev-rag-benchmark`](https://github.com/erendikmenn/jev-rag-benchmark)

- **做什麼**：土耳其語 RAG 重排序評測：固定混合檢索前 20 段，每段一題是非（整批或逐段），取前 5，比 Jev 1.13／1.14、Cohere、Clef Flash、Luna Decisions。
- **數據與樣本**：1,044 題、240 段：Recall@5 基準 97.6%，Jev 批次與 Cohere 99.4%；Cohere nDCG 較高（98.63 對 98.15）。Clef Flash 批次 94.4%、逐段 99.5%。有 CI、原始呼叫與成本紀錄。
- **限制與風險**：語料小且接近天花板，評測集重複使用，作者明言不足以定高下；成本為遙測加保留估算；需金鑰。MIT。
- **適用性**：土語小語料不直接適用；批次與逐項判斷落差大的現象值得記住。
- **可借**：用便宜模型批次判多個項目前，先抽樣與逐項判斷比對，落差大就改逐項。

### [`frostney/clean-code-review`](https://github.com/frostney/clean-code-review)

- **做什麼**：Next.js 服務與 MCP：每個程式檔一次 Jev 評估 Clean Code 題組（各題自訂切點），再由 Luna 寫評語。
- **數據與樣本**：作者自述切點以 200 個公開 PR 的盲審校準、另 25 個檢查；未提供精確率或召回；有多支測試。
- **限制與風險**：走 Vercel AI Gateway；公開站 MCP 無登入，貼上私有碼等於送作者的部署；上限 24 檔。
- **適用性**：風格準則審查對現有流程幫助有限。
- **可借**：每個是非題用盲審資料各自定切點，不一律 0.5。

### [`gargpratyush/jev-router`](https://github.com/gargpratyush/jev-router)

- **做什麼**：jev-claude／jev-codex 啟動器：本機迴圈 proxy 轉送原 CLI 授權，每個新使用者回合問一次 Choice 選 fast／balanced／strong／long 層級；信心 <0.3 不降級且升級上限 balanced，大型對話拒絕不划算的降級。
- **數據與樣本**：有單元與 proxy 測試、live-routing 腳本；沒有節省量或品質的公開數據（原始碼註解自述切到 Opus 約多 23.6k 快取建立 token）。
- **限制與風險**：提示詞外送 TypeSafe；proxy 經手訂閱授權標頭；失敗放行、維持原模型；最後推送 2026-09-19、55 個未結 issue；支援 Windows。
- **適用性**：維護者已用 opencodex 做模型路由且無金鑰，但降級守則可參考。
- **可借**：路由守則：低信心永不降級、工具迴圈沿用回合起點層級、對話已大時因快取重建成本拒絕降級、使用者點名模型一律優先。
- **舊記載更正**：原記只寫『同名多專案』太淺：補信心 0.3、快取重建成本守則、Codex 也支援，且無節省數據、停更約三個月。

### [`gtaras7/typesafe-jev`](https://github.com/gtaras7/typesafe-jev)

- **做什麼**：本機履歷篩選台：每份履歷問一組固定的 Noul／Choice／Score 題，分數與門檻由程式算；判斷結果存檔，改權重只重算不再呼叫。
- **數據與樣本**：自述：40 份合成履歷 3.1 秒、中位 338 ms、共 0.0061 美元；15 份示範與預期分桶相符由 6 增至 9（非真值）；改政策重算 18 ms、0 token。有測試；作者坦承 eval 僅 4 份、門檻未調校。
- **限制與風險**：履歷個資送 TypeSafe；招募自動評分有偏誤與法遵風險（預設政策含年齡與兵役條件）；0.35–0.65 轉人工但門檻仍是猜的。
- **適用性**：維護者不做招募；但「判斷與計分分離」可用在自己的批次評估。
- **可借**：批次評估時把模型判斷原樣存檔，權重與門檻放程式端，調整後免重跑推論。

### [`iammrduncan/typesafe-ai-benchmark`](https://github.com/iammrduncan/typesafe-ai-benchmark)

- **做什麼**：已改名 inference-benchmarks：固定模型×量化×引擎的評測台，含決策題組與讓一般聊天模型回答同介面的閘道；另有嵌入模型評測。
- **數據與樣本**：typed-decisions：Jev 1.13 核心 2,000 決策 0.738（0.718–0.757），Qwen 3.8 27B 經閘道僅 500 決策 0.722；延遲 154 對 572 ms。原始請求回應全存、摘要可逐位元重算，有 CI。
- **限制與風險**：兩者樣本量不同、區間重疊；雲端模型版本不透明；需 Node 24，金鑰走 1Password；結果網站尚未部署。倉庫描述仍寫舊用途。MIT。
- **適用性**：可參考評測紀錄格式；嵌入量化結果對本機檢索有旁證，但不是 QMD 所用模型的結論。
- **可借**：評測結果一律記模型、量化、引擎版本；失敗算失敗列入、不修補，摘要能由原始紀錄重算。

### [`jkudish/jev-browser`](https://github.com/jkudish/jev-browser)

- **做什麼**：MCP／CLI 瀏覽器代理：每步一次呼叫問動作 Choice、目標 Noul、卡住 Noul，目標或卡住 >0.85 即停；打字另用小模型，密碼只由程式填入。
- **數據與樣本**：README 只舉單次實站範例（如約 4 秒、$0.0016），未提供成功率；有單元、傳輸、e2e 測試；更新頻繁（12-23 仍推送）。
- **限制與風險**：頁面內容送 Jev 與打字模型供應商；navigate.ts 未見不可逆動作確認；不支援 iframe、shadow DOM；門檻自述僅在少數站台量過。
- **適用性**：Windows 可跑 Node/Playwright，但需金鑰。
- **可借**：目標達成與自行宣告完成兩個判斷分開記錄比對；密碼以檔案或環境變數參照，不進模型脈絡。

### [`jmanhype/jev-dspy-lab`](https://github.com/jmanhype/jev-dspy-lab)

- **做什麼**：DSPy 決策的量測工具：以請求雜湊重播錄下的回應，套信心門檻棄答，算覆蓋率、選擇性風險、校準。
- **數據與樣本**：合成 24 筆固定樣本：正確率 0.667；實呼叫 jev-1.13.0 同樣 24 筆合成客服分流：門檻 0.7 回答 23 筆、正確 91.3%、ECE 0.058。有 CI 與多支測試。
- **限制與風險**：樣本太小，作者明言不代表模型品質；README 提 v0.3 校準流程但套件版本仍 0.2.0。重播缺請求就報錯、不捏造。MIT。
- **適用性**：錄製重播可讓模型判斷類的測試離線跑，但本身沒有可採信的效果數字。
- **可借**：依賴模型判斷的 hook 測試改用「請求雜湊→錄下回應」重播，找不到就失敗。

### [`johnhughes3/LegalForecastBench`](https://github.com/johnhughes3/LegalForecastBench)

- **做什麼**：聯邦駁回動議結果預測基準；Jev 為其中一個條件：整案摘要（Luna 或 Grok 寫）當狀態，每個請求權×被告一題是非，機率直接當預測。
- **數據與樣本**：91 案 387 單位，micro-Brier（越低越好）：Jev 吃 Luna 摘要 0.368、Grok 短摘要 0.327；同一份 Luna 摘要的 GPT-6 Luna（不推理、一次作答）0.172。Luna 摘要版 Jev 在 0.2–0.3 機率組（175 單位）平均 0.248、實際 0.68。自行彙算：基準率 p=285/387=0.736，固定猜 p 的 Brier＝p(1-p)=0.194（事後知道基準率），Jev 兩版都更差。來源 site/src/data/exports/*.json。大量測試與 CI。
- **限制與風險**：摘要管線不等於全文比較；Jev 條件因訓練截止日未知列為附帶資格。Alpha 版、需 Python 3.14 與付費金鑰。程式 Apache-2.0，資料另有授權。
- **適用性**：法律領域不相關，但這是少見的反例：陌生任務上的機率不可直接當校準值用。
- **可借**：信任任何模型機率前，先和「一律猜基準率」比 Brier。

### [`keeltrace/hermes-jev`](https://github.com/keeltrace/hermes-jev)

- **做什麼**：已改名 keeltrace/hermes-nerve：Hermes 的監督外掛，本地路由器判斷事件值不值得呼叫 Jev；選用的工具閘門以 Choice 回 ALLOW／APPROVAL／BLOCK，低信心或供應商失敗轉人工核准。
- **數據與樣本**：有 CI 測試（自述 Python 3.10–3.14）與多份驗證文件；README 自述整合項目多屬實驗性，沒看到效益數字。
- **限制與風險**：功能面龐大、16 個開放 issue；README 停在 v0.4.14 候選而釋出已是 v0.4.15，架構文件仍標 v0.2.2；安全掃描結果為 caution；Context engine 失敗時放行；預設走 OpenRouter，狀態外送（有遮罩但不保證）。
- **適用性**：維護者有 Hermes，但已有確定性 hooks，裝這麼大的監督層風險高於收益。
- **可借**：模型閘門的合約寫死：低信心與呼叫失敗都升級為人工核准，且只能加嚴、不能放行本地規則已擋的動作。

### [`kitze/unclutter`](https://github.com/kitze/unclutter)

- **做什麼**：瀏覽器擴充（Chrome／Firefox）：一次請求最多送 60 個候選元素，每個問一道 Choice（keep／ad／cookie／promotion／newsletter／social／uncertain），機率與信心都 ≥0.9 才隱藏，結果存成同版型規則重用。
- **數據與樣本**：無準確率基準。原始碼註解自述示範頁在門檻 0.9 遮 2 個、0.8 遮 4 個；有單元測試 4 檔與需付費金鑰的 smoke 腳本。
- **限制與風險**：候選片段會送到 OpenRouter／Vercel／TypeSafe（可改自架 Laya，門檻降 0.6）；只遮蔽 email 與長數字，不保證匿名；API 金鑰未加密存於擴充本機儲存；一次只存一把。
- **適用性**：維護者沒有 TypeSafe 金鑰，且擋廣告與 cookie 橫幅和四個 agent 的工作流無關。
- **可借**：『判一次、存成版型規則、之後離線重用，失敗或回應過期就不動原規則』可用在任何付費判定的快取設計。
- **舊記載更正**：原記『專案 README 展示功能』太淺：補上雙門檻 0.9、七類 Choice、版型規則快取、片段外送與可改自架 Laya。

### [`kunchenguid/compact-adviser`](https://github.com/kunchenguid/compact-adviser)

- **做什麼**：判斷「現在適不適合 /compact」的外掛（Pi、Claude Code、Codex、Grok）。回合結束後一次請求問兩個 Choice：工作單元是否完成、本輪是親手做還是協調他人，程式合成分數；門檻隨脈絡用量由 0.90 滑到 0.50。
- **數據與樣本**：專案自述本機評估集 96 個檢查點、40 個 session，只給精確率／召回曲線圖，文字未列數值，資料集不公開。有單元與 e2e 測試、CI。
- **限制與風險**：Claude Code 版靠實驗性 function hooks；Codex 版僅支援 macOS／Linux 且只能提示。需 TypeSafe 金鑰，會把使用者限制、近期回覆與工具結果節錄外送；會讀工作目錄的 .env 取金鑰。脈絡低於 40,000 token 不判斷。
- **適用性**：Claude Code 路徑可參考，但要付費金鑰並外送對話，Codex 在 Windows 不能用。
- **可借**：「完成與否」和「親做或協調」拆成兩個單一問題、提示門檻隨脈絡用量放寬，可作維護者換代／壓縮時機的判準草稿。
- **舊記載更正**：原列入「原地打轉／壓縮偵測」並寫以 Choice 選 making_progress 等四類，與本專案實作不符：它只問完成與否及工作型態，不偵測打轉。「無量化數據」改為「僅有 96 檢查點、40 session 的曲線圖」。

### [`kyotofin/tax-doc-classifier`](https://github.com/kyotofin/tax-doc-classifier)

- **做什麼**：美國聯邦稅表逐頁分類函式庫：pdftotext 抽頁首／本文／頁尾後送一次請求（kind 7 選 1、form 230 項加 not_in_this_list），命中 5 組母表才二次請求；信心取各步最小值，<0.95 退回舊流程。
- **數據與樣本**：作者自述：TaxCalcBench 填寫表 314 頁（15 種）零錯且全過門檻；空白表 753 頁（261 種）零錯、38 頁低於 0.95（5.05%）；相對原 Sonnet 流程便宜 34 倍、快 6 倍；附 eval 腳本。
- **限制與風險**：只吃有文字層的英文聯邦表；需 TypeSafe 金鑰、頁面文字外送（稅務個資）；poppler 安裝僅列 macOS／Debian。選項描述取自與空白測試集相同的 IRS PDF，空白表成績偏樂觀；自家語料 100% 的說法未公開資料。
- **適用性**：維護者沒有美國稅表需求，但多類別分類的做法值得記。
- **可借**：分類器加 not_in_this_list、多步信心取最小值、低於門檻退回原流程，且把『答錯』與『低信心』合併計嚴格錯誤率。
- **舊記載更正**：原記只列 753 頁空白表：補 314 頁填寫表結果，並註明空白表的選項描述與測試 PDF 同源、有資料重疊疑慮。

### [`lgy1027/jevshield`](https://github.com/lgy1027/jevshield)

- **做什麼**：Python／LangChain 工具閘：本機規則先擋明顯破壞或外送指令（只擋不放），其餘一次請求問 risk Choice、is_destructive Noul 與影響面 Score；ProductionPolicy 出錯即拒絕，低信心轉人工、無介面則拒絕。
- **數據與樣本**：README 列有 eval 套件（含中文 holdout 路由集），但未看到公開的準確率或延遲結果；『Sub-100ms』僅為描述宣稱。單元測試很多（如 test_jev_guard.py 約 68KB）。
- **限制與風險**：需 TypeSafe 或 OpenRouter 金鑰；指令與參數外送（遮罩只看欄位名、sk- 與 PEM，其他權杖格式會漏）；開發模式會退回啟發式；7 stars、0.1.2。
- **適用性**：維護者的代理不是 LangChain 應用，hooks 已能本機擋危險指令。
- **可借**：本機規則只負責拒絕、永遠不做快速放行；無人值守時 ask 一律視為拒絕且核准有逾時。
- **舊記載更正**：原記『LangChain 安全閘、無量化數據』：可補 production 失敗即拒絕、遮罩範圍有限；仍無公開數據。

### [`luantak/is-malicious`](https://github.com/luantak/is-malicious)

- **做什麼**：CLI 把原始碼與設定依目錄分塊送 Jev，每類行為一個 Noul 加整體 Score、主類別 Choice，可疑者第二輪看行窗；附 agent skill。
- **數據與樣本**：未提供準確率數據；有多支離線測試（假 Jev）與良性／惡意 fixture。
- **限制與風險**：整份檔案內容外送且計費；跳過 .env、建置產物、大於 400KB 與二進位檔；只有 high 才回 1；skill 腳本找不到 CLI 時會 npx 未釘版下載。作者自述乾淨報告不代表安全。
- **適用性**：與既有 SkillSpector 流程重疊，且需金鑰。
- **可借**：「clone 後、安裝依賴前先掃」的順序，以及跳過任何區塊就回非零結束碼。

### [`lukstei/slop-grader`](https://github.com/lukstei/slop-grader)

- **做什麼**：文字檔規則評分 CLI：每一行 × 每條 Markdown 規則各問一次是非機率（整篇另問量尺分數），前後各帶 10 行脈絡、最多 255 行併一批，結果依行內容雜湊快取。
- **數據與樣本**：有多支 vitest 測試與 CI；準確率未提供。成本自述：16 行×53 條規則約 $0.0053（773 題），300 行×42 條約 $0.076。
- **限制與風險**：需 TypeSafe 或 OpenRouter 金鑰，全文外送。快取鍵只含行內容與規則（依供應商、模型分目錄），不含前後文，鄰行改了仍沿用舊分數，與「帶脈絡判斷」的說法有落差。回應缺題會中止且不快取。MIT。
- **適用性**：沒有金鑰且無準確率證據，只有快取與規則檔格式可參考。
- **可借**：文件檢查改成「行雜湊＋規則雜湊」增量重跑，快取鍵再加上前後文雜湊。

### [`mahlernim/jev-korean-benchmark`](https://github.com/mahlernim/jev-korean-benchmark)

- **做什麼**：韓英雙語小樣本檢查：四個公開題庫各 100 題，用單選／是非問 Jev，對照 gpt-5.6-luna（不推理）；另測對調句子順序。
- **數據與樣本**：每格 100 題（約 ±8 點）：閱讀韓 96／英 97，改寫判斷 76／80，韓國醫師考題 80 對 Luna 88（唯一顯著差距）。對調句序約 13–14% 改答案，原樣重問僅 1–2%。原始回應全存。
- **限制與風險**：樣本小、作者自稱非基準；兩個醫學題庫不可互比；無授權條款；需金鑰。
- **適用性**：沒有韓語需求，也未測中文；順序敏感度的測法可借。
- **可借**：用模型當裁判時，把兩個選項對調再問一次，答案翻轉就當不確定。

### [`mejiasd3v/pi-jev-router`](https://github.com/mejiasd3v/pi-jev-router)

- **做什麼**：Pi 擴充：工作階段開始問一次 Choice 選模型與 effort 後固定；可選每步調 effort，及自動載入機率 ≥0.8 的技能（最多 3 個）。
- **數據與樣本**：未提供準確率或省錢數據；有大型測試檔 index.test.mjs。
- **限制與風險**：僅 Pi、需 Vercel AI Gateway 金鑰；開啟 effort 調整時工具結果片段未遮蔽就外送（作者明說可能含秘密）。
- **適用性**：平台不符。
- **可借**：模型描述用結構化欄位（角色、適用、不適用、邊界），可參考寫進派工文件。

### [`miniLV/Jev-Auto-Router`](https://github.com/miniLV/Jev-Auto-Router)

- **做什麼**：Codex 包裝器：每個使用者回合問一次 Jev（模型 Choice 加三個 Score），整個工具迴圈固定模型，effort 另用 configuration_update 調整。
- **數據與樣本**：README 自述 64 個確定性測試；實際省錢與品質評測尚未做，價值圖明說是示意。
- **限制與風險**：alpha、npm 未發布、effort 路由預設關閉；app 設定步驟以 macOS 為例且改寫 ~/.codex/config.toml，可能與現有 proxy 衝突；預設最低信心僅 0.3。
- **適用性**：已有 opencodex，不適合再疊一層。
- **可借**：回合內固定模型；低信心不降級、超過 12 回合停止自動切換。

### [`moritzkremb/jev-voice-browser`](https://github.com/moritzkremb/jev-voice-browser)

- **做什麼**：語音控制 Chromium：每次部分逐字稿（200 ms 防抖）送一次請求、9–11 題（意圖、目標元素、是否講完、是否對它說、是否破壞性、是否更正），由程式按門檻決定執行／等待／確認／忽略。
- **數據與樣本**：作者自述整合測試 34/34（擷取的頁面樣本）、Jev p50 約 300 ms、平均約 330 ms、每請求 3–6k token；另有單元測試與 16 指令端到端示範。
- **限制與風險**：Web Speech API 只支援 Chrome／Edge 且音訊送 Google；頁面元素與 URL 送 TypeSafe；最多 100 元素、看不到 iframe；破壞性確認只管點擊且靠模型判斷；run.sh 是 bash；門檻只校準 jev-1.13.0。
- **適用性**：維護者已有 agent-desktop 與瀏覽器工具，不需語音操作；門檻表設計可參考。
- **可借**：決策層做成純函式，每個閘門輸出『值／門檻／是否通過』，除錯與稽核都看得懂。
- **舊記載更正**：原記缺測試結果：補作者自述整合測試 34/34、p50 約 300 ms（34 例小樣本），以及音訊送 Google 的資料外送。

### [`mrnugget/jev-shell-history`](https://github.com/mrnugget/jev-shell-history)

- **做什麼**：zsh 自動建議：取最近 100 筆不重複歷史，一次請求問 Choice（補哪一條）加 Noul（有沒有任何一條吻合），模糊模式過門檻才顯示。
- **數據與樣本**：未提供準確率；有單元與真 zsh e2e 測試；延遲自述 0.7–0.9 秒。
- **限制與風險**：僅 zsh；無授權條款；歷史指令未遮蔽就外送，可能含金鑰；每次按鍵發請求。
- **適用性**：平台不符。
- **可借**：Choice 機率必然加總為 1，選項路由要另加「有沒有任何一個適用」的 Noul 當閘。

### [`NiazMorshed2007/jev-review`](https://github.com/NiazMorshed2007/jev-review)

- **做什麼**：MCP 單一工具：把任務與 diff 送 Jev，對約 19 個品質面向各給 1–10 分與信心，可與前次比較；修改仍由主代理做。
- **數據與樣本**：未提供評分效度數據；有 5 支測試。
- **限制與風險**：只有分數沒有原因；程式碼外送；單次約 32K token 上限為作者觀察；代理追分可能偏離實際品質；單日提交後停更。
- **適用性**：可接 Claude Code／Codex，但缺效度證據且需金鑰。
- **可借**：複審時逐面向比前後差異，不合成總分。

### [`noplan-inc/limpet`](https://github.com/noplan-inc/limpet)

- **做什麼**：Claude Code／Codex 的 Stop hook：使用者用自然語言寫規則，停下時一次請求對每條規則問一題是非，超過各自門檻就 exit 2 要求繼續；同一串最多推回一次。另有從個人逐字稿找規則與校門檻的子指令。
- **數據與樣本**：作者自測 2,645 個有人回覆的停止點：各規則 AUROC 0.51–0.64（『沒跑測試別說完成』另次 0.50），在 5% 誤擋下僅抓到 5–12%；標籤由 Jev 自己判、雜訊大。有 test_limpet.py 與 CI。
- **限制與風險**：只在 macOS／Linux 測過，金鑰圈不支援 Windows、指令寫死 python3；送出最近三則訊息與工具呼叫；suggest／calibrate 會讀本機全部專案逐字稿並外送；預設 shadow；錯誤一律放行。
- **適用性**：維護者是 Windows 且沒有金鑰，實測辨識力近擲硬幣；找規則的方法可借。
- **可借**：從逐字稿挖出『停下後使用者又推一把或糾正』的案例，分類成失敗型態再決定寫哪些規則。
- **舊記載更正**：原記只提未驗證完工規則 0.50：應補其他規則也只有 0.57–0.64、5% 誤擋下抓 5–12%，整體偏弱。

### [`reachjalil/jev-tree`](https://github.com/reachjalil/jev-tree)

- **做什麼**：TypeScript 函式庫：選項超過 Choice 上限 255 時按分類樹逐層問 Choice（預設每次 32 個），過寬層自動分桶；逾時或失敗回 unavailable、不捏造葉節點。
- **數據與樣本**：320 葉合成目錄、180 張票：手寫樹 180/180、自動分桶 179/180、截斷到 255 為 90/180（尾段 0/90）。票內埋有線索，關鍵字比對也 180/180。有測試與 CI。
- **限制與風險**：需 AI Gateway 金鑰；合成資料不能代表真實文字理解；逐層呼叫增加延遲，上層選錯無回溯。
- **適用性**：維護者沒有上百類的分類需求；截斷會靜默選錯這點可當通用警示。
- **可借**：分類選項不可靜默截斷；放不下就分層，並區分「判不出」與「選了某項」。

### [`reachjalil/jevlogs`](https://github.com/reachjalil/jevlogs)

- **做什麼**：OpenTelemetry 日誌分級：本機 OTLP 接收器對每筆日誌問 Jev 價值、優先度與可行動機率，只有低價值且低機率（預設 0.1）才略過後續分析；ERROR 與受保護紀錄本地直送；另有呼叫值班模式（機率 ≥0.5）。
- **數據與樣本**：Loghub 兩組各 2,500 行：HDFS 召回 745/750，但只擋下 0.84%（2,479 筆判為不確定）；BGL 召回 100%、只擋 0.12%。合成呼叫基準 3,000 行 v3 召回與精確率 100%（Luna 召回 96.2%）。有測試與 CI。
- **限制與風險**：需 Vercel AI Gateway 金鑰；日誌內文經基本遮蔽後外送。省錢效果在真實資料上很小；呼叫基準的提示詞直接寫入「12 秒延遲、48 小時後磁碟滿」等測試情境且反覆調整，100% 有過度貼合疑慮。
- **適用性**：維護者沒有 OTel 日誌量，不適用。
- **可借**：門檻用機率而非模型給的離散標籤，且用同一批紀錄離線重算門檻；調參資料與驗收資料要分開。

### [`realZachi/pg-jev`](https://github.com/realZachi/pg-jev)

- **做什麼**：PostgreSQL 擴充：jev(row, 條件) 可寫在 WHERE，每 20 列一個請求、每列一題 Noul，預設門檻 0.5、16 併發、session 內快取；可改指本機相容伺服器。
- **數據與樣本**：自述 2,000 列首跑約 3.5 秒、約 $0.012；各 400 列對照結構化欄位：每批 1–20 列 100% 正確，40 列 92–98%，80 列 77–94%。有 mock 測試與 CI。
- **限制與風險**：需 superuser 與 plpython3u，託管 Postgres 多不可用；列內容預設外送；授權中繼資料為 NOASSERTION。
- **適用性**：維護者不自架 Postgres；批次大小影響正確率的實測值得留意。
- **可借**：批次讓模型逐項判斷且靠序號指涉時，每批以 20 項內起步並用已知答案量正確率。

### [`Red5d/jev-cvss`](https://github.com/Red5d/jev-cvss)

- **做什麼**：三支 Python 腳本：一次請求讓 Jev 對每個 CVSS 指標各答一題 Choice（4.0 安全面用 Noul，0.5），分數完全由程式依 FIRST 規格計算。
- **數據與樣本**：自述計分驗證：v3.1 隨機 300 組 0 不符、v4.0 154 組 0 不符；這驗的是算式，不是 Jev 選指標的準確率（未提供）。
- **限制與風險**：README 提到的 parse_nvd.py 與 verify_cvss_scripts.py 不在儲存庫（檔案僅 5 個），驗證無法重現；描述含糊則分數含糊；2026-09-18 後未更新。
- **適用性**：維護者偶有安全審查，但沒有大量弱點描述要評分。
- **可借**：評級任務只讓模型選各項指標，總分由程式照公式算，並列出前兩名機率方便看出勉強的判斷。

### [`replynodes/jev-web-analyzer`](https://github.com/replynodes/jev-web-analyzer)

- **做什麼**：貼首頁網址：經 ReplyNodes 轉成 Markdown，再經 Vercel AI Gateway 一次問 Jev 十題（Choice／Boolean／Score，可加三題自訂）；排行榜用凍結的版本化量表離線批次評分。
- **數據與樣本**：有 vitest 測試與方法文件；分數沒有對人工評分的驗證，README 只舉三個網域分數（88、81、52）。
- **限制與風險**：需 AI Gateway 金鑰；網址經第三方 ReplyNodes 抓取；相依含 posthog-js 分析；只讀首頁，Jev 無法解釋理由。
- **適用性**：維護者沒有 SaaS 首頁要健檢。
- **可借**：LLM 或 Jev 評分用凍結並編版號的量表檔，每筆結果記下 rubric_version，改量表就升版。

### [`sharziki/semdecide`](https://github.com/sharziki/semdecide)

- **做什麼**：Python CLI，把判斷做成管線指令：is（Noul，預設門檻 0.7、±0.05 為不確定）、choose、score、filter（JSONL）與 guard（多個 Noul＋Score 由程式判 allow／escalate／block）。以結束碼回傳結果。
- **數據與樣本**：未提供準確率數據；有單元測試與 CI，執行期無第三方相依。
- **限制與風險**：需 TypeSafe 金鑰、輸入外送。供應商失敗時 guard 轉 escalate。看 policy.py：最後一條預設為 allow，未授權但各風險分數略低於門檻的動作仍會放行，理由字串卻寫「已授權」。
- **適用性**：純 Python 可在 Windows 跑，但無金鑰；本機確定性檢查已能擋高風險指令。
- **可借**：結束碼把「否」「不確定」「服務失敗」分開（1／3／4），可供本機模型判斷類腳本沿用。
- **舊記載更正**：舊列僅寫「Unix／CI 語意 CLI」：現 89 stars，可補不確定與供應商失敗分流，以及 guard 預設放行的程式缺口。

### [`shinpr/jev-reranker`](https://github.com/shinpr/jev-reranker)

- **做什麼**：Rust CLI（npm 安裝）：stdin 讀 JSON 候選，每 30 筆一個請求逐筆問 Noul，提供重排、依證據過濾（門檻 0.5）、逐句壓縮三種模式；全部批次成功才輸出。
- **數據與樣本**：BEIR 三資料集 BM25 前 30 筆重排，nDCG@10：SciFact 0.68→0.76–0.77、NFCorpus 0.27→0.33、FiQA 0.24→0.36–0.37（各 133～150 查詢，有信賴區間與重跑差異）。過濾與壓縮模式未做基準。有 CLI 測試。
- **限制與風險**：支援 Windows；需 TypeSafe 金鑰，查詢與文件內文外送；不與原檢索分數混合；同請求兩次分數會略有變動。
- **適用性**：可接在 QMD 後面，但無金鑰且 QMD 內容多屬私人記憶，不宜外送。
- **可借**：檢索結果進 LLM 前先做「有無可用證據」過濾並保留原順序，可用本機重排模型照做。

### [`sutro-sh/jev-align`](https://github.com/sutro-sh/jev-align)

- **做什麼**：Python CLI：挑模型最不確定的列加隨機抽查列給人標註，用 GEPA 改寫判斷定義，顯示分數與定義差異，由人決定接受；支援 Jev、OpenAI Decisions、Clef 等後端。
- **數據與樣本**：未提供基準成果；可留 20% 測試集。設定含 pytest（抓到的檔案清單未列到測試）。約 320 星。
- **限制與風險**：需決策後端與反思模型兩組金鑰，資料外送；預設預算 300 次度量呼叫；squash 模式只降不確定度，作者明說可能全部自信答錯；公開發佈會含標註資料。
- **適用性**：要靠某個判定提示長期改良時有用，目前維護者沒有決策金鑰與標註量。
- **可借**：驗收抽查時同時抽「最沒把握」與「隨機」兩類，改判定規則後用留出資料比較、由人核可。

### [`tamaratran/fast-jev-compaction`](https://github.com/tamaratran/fast-jev-compaction)

- **做什麼**：取代壓縮摘要的 Claude Code 外掛與 npm 套件：每組工具呼叫問 keepCall、keepResult 兩題 noul（門檻 0.5），保留全文、截到前 300 字或整組刪除；首則與最新 6 則固定不動，文字不改寫。
- **數據與樣本**：有假 Jev 單元測試與示範；沒有任何準確率、節省量或任務成敗數據（README 自承機率不是可安全刪除的證明）。
- **限制與風險**：整段對話外送 TypeSafe；function hooks 需 2.1.274+ 與旗標；失敗或縮減不足才退回內建摘要；2026-09-18 後未再更新、126 個 issue。
- **適用性**：維護者已有 idleCompaction 與本機方案，且刪中段內容有快取與重試風險，不建議採用。
- **可借**：『只刪不改寫』並設最小縮減比例 0.25，不足就退回原機制。
- **舊記載更正**：原記大致正確，但截斷參數名是 truncateHeadChars（非 headChars）；可補全對話外送、停更與無成效數據。

### [`tamaratran/jev-pruner`](https://github.com/tamaratran/jev-pruner)

- **做什麼**：Claude Code（及 Codex）外掛：Bash stdout 超過估計 1 萬 token 才分段，每段問一題 noul 是否還需要，所有歷史分段裡機率都 ≤0.1（且低於 0.5）才刪，先把完整原文存檔並附復原路徑。
- **數據與樣本**：有大量測試、長對話與 Codex 整合驗證腳本及 evals 目錄；README 明言單次配對檢查不是準確率或省成本證明，未見公開成效數字。
- **限制與風險**：把完整對話與工具輸入送 TypeSafe；Claude 端需實驗性 function hooks；子代理紀錄抓不到；類似密鑰的輸出不存檔；失敗時保留原文。
- **適用性**：維護者無金鑰且不宜外送全部歷史；保守刪除規則可參考。
- **可借**：任何裁剪先存原文、附復原路徑；設高體積門檻；文件、原始碼、錯誤與結果行永不裁；分段沒評完就保留。
- **舊記載更正**：原記『修剪過長 Bash 輸出、無量化數據』太淺：補 1 萬 token 門檻、先存檔、支援 Codex；另生態分類表把它列為 Choice 打轉偵測是錯的，實際是逐段 noul。

### [`teyhouse/jev-secret-detection`](https://github.com/teyhouse/jev-secret-detection)

- **做什麼**：評測腳本：每個檔案片段問 1 個 Noul「是否含可用的真憑證」，量 AUC、召回、精確率與延遲。
- **數據與樣本**：專案自述：主集 99/100、邊界 16/17、設定檔批次 15/20 與 16/20（AUC 0.939/0.955）；案例為作者自製自標。
- **限制與風險**：不是掃描工具；無授權條款（不可直接複製案例）；往返約 290ms、同時送 100 筆會遇 529。
- **適用性**：可作為檢驗自家秘密掃描 hook 的測試設計參考。
- **可借**：成對測例：同格式不同標籤，另加低熵、無前綴的設定檔密碼與雜湊誤判案例（自行重寫）。

### [`thruwire/foreman`](https://github.com/thruwire/foreman)

- **做什麼**：代理監工：Python 程式旁路觀察 Codex／OpenCode／Hermes 等工人的輸出與 git diff，把完成度、測試是否足夠、卡住、偏題、是否需要人等做成決策模型檢查，再由確定性政策決定續跑、插話、停止或另派驗證；支援 Jev 或 OpenAI Decisions。
- **數據與樣本**：未提供效果數據。文件明言未證明能提升成功率、成本或安全，預設門檻未校準；有測試套件、CI 與決定性模擬。
- **限制與風險**：決策模型呼叫需金鑰，diff、輸出尾段與 AGENTS.md 內容外送；即時插話只限 Codex App Server，其他後端只能停止或重試；作者聲明本機 Codex 執行不隔離不受信任的程式。
- **適用性**：Codex 與 Hermes 在列，但維護者已有派工驗收流程與 Stop hook，缺實效證據。
- **可借**：監工清單（需求是否滿足／測試是否足夠／是否需獨立驗證／是否要人）可當派工驗收檢查表；驗證工人只跑一次避免迴圈、重複卡住才停止重試。
- **舊記載更正**：「判斷完成／測試足夠／死迴圈」正確但太淺：應補支援 OpenAI Decisions、可掛既有 session 的 hooks，以及作者自承未證明任何改善。

### [`TokenTrim/jev-agent-failure-benchmark`](https://github.com/TokenTrim/jev-agent-failure-benchmark)

- **做什麼**：用 Who&When Pro 失敗軌跡測 Jev 歸因：每條軌跡三題單選（哪個代理、哪一步、哪類錯誤），候選由軌跡列出。
- **數據與樣本**：6,257 條文字軌跡：Who 73.4、When 76.4、錯誤類型 F1 23.7、全對 31.3；論文 GPT-5.4 為 55.7／72.3／15.3／21.3；費用 $1.28。有離線測試。
- **限制與風險**：基準是抄論文數字、未重跑；Who／When 是 Jev 選清單對 LLM 自由生成，不對等，README「各項皆勝」偏強。錯誤類型信心 ECE 0.287（見 RESULTS.md），校準很差。失敗為人工注入。Apache-2.0，推一天即停。
- **適用性**：可作代理失敗歸因的參考，但全對僅三成，不能直接拿來當監看。
- **可借**：派工失敗檢討固定填三欄：哪個代理、哪一步、哪類錯誤（用固定清單）。

### [`trungdq88/youtube-sponsor-detection`](https://github.com/trungdq88/youtube-sponsor-detection)

- **做什麼**：Chrome 擴充加網頁版跳過 YouTube 業配：字幕切成帶行號的 80 行視窗，每窗問一次 Noul（是否在此開始）加 Choice（哪一行），再細修到片語；時間戳全由程式換算，預設信心 70% 才跳，切點要求 80%。
- **數據與樣本**：有 node 單元測試與擴充端對端測試；附以 SponsorBlock 約 20 支影片評分的 eval 腳本，但 README 未提供 recall／precision 數字。成本自述：純字幕每小時不到 1 美分，純聽寫約 0.46 美元。
- **限制與風險**：需 TypeSafe 金鑰，語音模式另需 Deepgram 並串流影片聲音；字幕走 YouTube 私有 API；沒有授權條款（不可直接抄碼）；2026-09-18 後未更新。
- **適用性**：維護者的工作流程沒有跳業配需求；只有「讓模型選行號、程式換算位置」的手法可參考。
- **可借**：長文抽段落時把文本編行號分窗，模型只回行號，位置與數值一律由程式推算，避免模型自己產生。

### [`uehaj/jev-semgrep`](https://github.com/uehaj/jev-semgrep)

- **做什麼**：語意版 grep（已改名 sys1grep）：30 行一批，每行每個語意一個是非判斷，支援 AND/OR/NOT 與本機正則預篩。
- **數據與樣本**：專案自述 `npm run judge`（以另一模型當裁判）精確率 0.94、召回 0.98，摘錄處未提供案例數；有離線假 Jev 測試。
- **限制與風險**：搜尋的每一行都外送（會略過常見秘密檔）；授權標示 NOASSERTION；作者稱英文最準、日文較不穩，中文僅有示例。
- **適用性**：可補 QMD 做逐行命題搜尋，但需金鑰。
- **可借**：送模型前先用正則預篩，並提供 dry-run 成本上限估計。

### [`valentynkit/jev-skip`](https://github.com/valentynkit/jev-skip)

- **做什麼**：YouTube 業配跳過擴充功能：抓字幕切約 30 秒段落，一次請求每段一題單選（內容／業配／片頭等 7 類），超過門檻才跳，出錯不跳。
- **數據與樣本**：自述 23 支影片：涵蓋 SponsorBlock 標註秒數 77%，每小時誤跳 34 秒，每支約 $0.0008；固定裝置 30 次冷載入 29 次成功。有 CI 與假伺服器測試。
- **限制與風險**：數字經 Vercel Gateway 轉接、非英語不計入主數字；作者稱擴充功能本身從未做過真實呼叫。字幕外送；Firefox 未測且內容腳本可能讀到金鑰；靠 YouTube 字幕網址行為，易壞。MIT。
- **適用性**：與維護工作無關，且沒有金鑰。
- **可借**：不確定就不動作並把信心顯示給使用者的介面做法。
- **舊記載更正**：原記載數字無誤；可補：非英語排除在主數字外、擴充功能本身從未實際呼叫、Firefox 未測；「逐段判斷」應註明是一次請求判全部段落。

### [`vclic/smoking-extraction-benchmark`](https://github.com/vclic/smoking-extraction-benchmark)

- **做什麼**：病歷吸菸史抽取：程式先從筆記找出數字與日期候選（含算包年），Jev 與 OpenAI 各在相同候選中回答 10 題單選。
- **數據與樣本**：1,000 份合成病歷：10 欄全對 Jev 92.4%、OpenAI chat-latest 98.7%；估計費用 $0.18 對 $24.54，中位延遲 0.375 對 1.782 秒。有測試與可離線重算的紀錄。
- **限制與風險**：合成資料且產生器未附，非臨床效度；費用是定價估算；模型用浮動別名；無授權條款。
- **適用性**：領域不相關，但「程式列候選、模型只挑」的分工清楚，代價是準確率較低也要誠實看待。
- **可借**：能用正規表示式列出候選的抽取工作，讓模型只做選擇，程式負責計算與套規則。

### [`vinilana/jev-eval-agent`](https://github.com/vinilana/jev-eval-agent)

- **做什麼**：100 個假工具的助理代理：對照 LLM 自己選工具，與每一步先問 Jev（101 選項單選＋「是否全做完」是非，門檻 0.5）後只露一個工具。
- **數據與樣本**：README 未給數字；自行彙算 eval-results/*/*/history.jsonl（7 模型×6 任務，每組取最後一次，各 42 次）：完成全部步驟 LLM 直選 41 次、Jev 路由 30 次；平均模型步數 3.74 對 4.95；多餘呼叫 22 對 4；LLM 估計費用 $8.07 對 $1.52。改算全部執行（直選 44 次）：41/44 對 30/42，但平均完成度 0.939 對 0.921，差距幾乎消失。
- **限制與風險**：任務少、工具全為模擬、近似單次（僅一組有重跑）；估計費用只算 LLM token、不含 Jev；README 列的 gpt-5.6-sol 查無結果檔。無授權條款、推一天即停。 若把重複執行全部計入（41/44 對 30/42），平均完成度為 0.939 對 0.921，差距幾乎消失，不能只看「全部步驟完成」次數。
- **適用性**：對「用分類器縮工具清單」是反向警訊：省費用但步數變多、完成率下降。
- **可借**：任何路由器上線前同時量完成率與步數，不只量費用。

### [`win4r/jev-skill-suggester`](https://github.com/win4r/jev-skill-suggester)

- **做什麼**：Codex skill＋Python CLI：先用 Choice 排序技能描述、另用 Noul 判斷該組有無幫助（每組留 3 個），再讀正文片段複核；適配 ≥0.80 且 confidence ≥0.65 才推薦，可回答「不需要技能」。
- **數據與樣本**：專案自述 16 個預先標注任務（23 個合格候選）：15/16 符合預期、錯誤推薦 0/16、中位 5.05 秒、估計 $0.0097；案例由開發者自寫，未與宿主直接挑技能比較。25 項單元測試。
- **限制與風險**：CI 只跑 Ubuntu 與 macOS。原始碼 read_text 直接用 os.O_NONBLOCK，Windows 的 Python 沒有此常數（本機查得 False），推論在 Windows 讀技能檔會失敗（未實跑）。需金鑰，任務與技能片段外送。
- **適用性**：不適用現狀：Windows 上依原始碼推論跑不起來，且 94 個技能靠宿主內建挑選尚無實測缺口。
- **可借**：用「含應回答無需技能的反例」的小型標注任務集，檢查自家技能描述會不會被誤觸發。
- **舊記載更正**：舊寫「中英雙語」指的是文件與案例；應補 16 案自測數字、預設不掛自動 hook，以及 Windows 相容性疑慮。

### [`wy-coliney/jev-browser-use`](https://github.com/wy-coliney/jev-browser-use)

- **做什麼**：瀏覽器 Skill：Jev 依無障礙樹文字逐步選下一個點擊或捲動（含 DONE/BLOCKED），打字與最終驗收交給 Codex。
- **數據與樣本**：作者自述瀏覽器操作約快 5–10 倍，未提供任務數與方法；有 bridge 測試。
- **限制與風險**：只能在 Codex Computer Use 執行、實測於 macOS；Claude Code 支援尚未提供；頁面文字外送。有來源網域白名單與快照上限。
- **適用性**：已有 agent-desktop，且 Windows 未證實。
- **可借**：瀏覽委派時限定允許網域與可點元件角色，完成訊號一律回主模型複核。

### [`y0usaf/pi-jev`](https://github.com/y0usaf/pi-jev)

- **做什麼**：Pi 代理擴充：bash／write／edit 前一次問四題（破壞性 0.90、外送 0.70、超出要求 0.85、損害 Score 2.5），bash 輸出後再問是否含密鑰與失敗類型並附一行建議；另有 jev_ask 工具。
- **數據與樣本**：README 附少量指令的校準表（如 rm -rf 加強推：destructive 0.99；git status：0.03），約 300 ms；無準確率樣本統計；未見測試檔。
- **限制與風險**：只支援 Pi；預設 shadow；所有錯誤放行，無介面模式即使 enforce 也只警告；送出工作目錄、使用者末訊息與參數（寫檔內容前 400 字）；npm 仍是 0.2.0。
- **適用性**：維護者不以 Pi 為主力，無法直接裝。
- **可借**：工具輸出後置檢查：偵到密鑰就附註『勿複述其值』，失敗分類（暫時性／環境／程式／權限／用法）各附一句處置。
- **舊記載更正**：原記『無量化數據』不準：README 有門檻與實測校準表（樣本很少）；並應註明預設 shadow、錯誤放行。

### [`Ying-Kai-Liao/jev-browser`](https://github.com/Ying-Kai-Liao/jev-browser)

- **做什麼**：MCP／CC 外掛：主模型下一步目標與要填的值，Jev 每輪一次呼叫同時選元件、動作、值，並判斷完成、錯誤、不可逆。
- **數據與樣本**：專案自述：實站 42 題 40/42、0 次假完成（先前兩次 38/41，期間有修正）；約 200 輪只標記到 1 個下單鈕；context 省 5 倍為估計。
- **限制與風險**：頁面內容送 TypeSafe 或 OpenRouter（密碼類鍵名的值不送）；計數與排序驗證會失敗；題目由作者自選。
- **適用性**：可在 Windows 用，但需金鑰，與 agent-desktop 重疊。
- **可借**：不可逆動作回 needs_confirmation；秘密類欄位只送鍵名給模型。

## 不採用（35）

### [`0xNatoshi/jev-codex-router`](https://github.com/0xNatoshi/jev-codex-router)

- **做什麼**：Codex 路由：每次模型呼叫（含工具回合後）一次請求問四道 Choice（是否強制最強模型、能力層級、思考深度、租期），程式套政策；內嵌 codex-router fork 轉送。
- **數據與樣本**：BACKTEST.md：237 回合一週重放、按牌價模擬省 59.9%（舊政策）；首版『低信心退最強模型』只省 11.9%。未量測實際配額或品質，未模擬換模型的快取失效；有 CI 與大量測試。
- **限制與風險**：repo 已封存（archived，最後推送 2026-09-22）；安裝腳本靠 launchd（macOS）；需 TypeSafe 金鑰；失敗時退到 Astra medium；會接管 Codex 設定並含整套大型 router fork。
- **適用性**：維護者已有 opencodex，且本專案停更封存。
- **舊記載更正**：原記未提 repo 已封存；可補：低信心回退目標選錯時（約三分之二回合觸發）省幅從 59.9% 掉到 11.9%。

### [`4rays/profanity-checker`](https://github.com/4rays/profanity-checker)

- **做什麼**：Cloudflare Worker 髒話檢查 API：一般文字問 1 題是非，使用者名稱同時問字面與諧音偽裝 2 題，任一 ≥0.5 即判定。
- **數據與樣本**：無測試集與準確率；作者自述 mike_hunt 類兩段諧音穩定只得約 0.16，單層雙關與形似字可抓到。
- **限制與風險**：需 Cloudflare 帳號與預付 AI Gateway 點數；公開網址沒有內建驗證，要自己加；推一天即停、無測試檔。MIT。
- **適用性**：沒有使用者名稱審查需求。

### [`AkashPriyadarshii/jev-curate`](https://github.com/AkashPriyadarshii/jev-curate)

- **做什麼**：Rust／Python 資料集篩選器：逐列一次請求問完整套 Noul／Score／Choice 規準，分出 clean／rejected／errors 與稽核紀錄；送出前先做本機秘密掃描與格式檢查。
- **數據與樣本**：專案自述 23.97 列／秒，是本機 mock 且被預設每秒 20 請求的限速器主導，非真實 API 吞吐；篩選品質未提供。測試用 wiremock、不耗額度。
- **限制與風險**：需 TypeSafe 金鑰、資料逐列外送；README 自稱 beta；缺答或信心不足一律淘汰（fail-closed）。有 Windows 安裝方式。
- **適用性**：維護者不做訓練資料清洗，不適用。
- **舊記載更正**：原記載「本機模擬、真實吞吐未確認」正確；可補該數字受限速器限制、缺答即淘汰、現 117 stars。

### [`AkashPriyadarshii/jev-git`](https://github.com/AkashPriyadarshii/jev-git)

- **做什麼**：Rust 寫的 git hook：把 diff（截到 25,000 字元）一次問 2 個 Noul（秘密、破壞性內容），≥0.80 擋、0.55–0.80 警告。
- **數據與樣本**：README 自述約 80ms p50，未附量測與樣本；main.rs 只有門檻與截斷的小型單元測試。 串接既有 hook 會蓋掉失敗碼一事已由本次審閱者對原始碼確認。
- **限制與風險**：程式與說法不符：pre-push 時 stdin 是 ref 清單，程式把它當 diff 送審，沒審到真正要推的內容；串接既有 hook 時 git-jev 的失敗碼會被後續指令蓋掉（沒有 set -e），形同放行。diff 送 TypeSafe。
- **適用性**：已有確定性 hooks，且此實作有放行漏洞。

### [`asfarsadewa/human-compiler`](https://github.com/asfarsadewa/human-compiler)

- **做什麼**：把貼上的文字當程式編譯：一次請求問約 30 題 Noul、3 題 Choice、4 題 Score 加逐段 Noul，程式依門檻發出帶代碼與行號的診斷；詞彙與結構檢查在本地。
- **數據與樣本**：有 vitest（lexer、rules、render、worker 快照）；測試只保證同樣量測產生同樣診斷，沒有判斷準確率資料。
- **限制與風險**：文字經 Cloudflare Worker 送 TypeSafe；上限 4000 字、每 IP 每分鐘 20 次；屬趣味專案，建立當天後未更新。
- **適用性**：詞彙表以英文為主，對維護者的繁中寫作幫助有限。

### [`awlevin/typesafe-computer-use`](https://github.com/awlevin/typesafe-computer-use)

- **做什麼**：以 OCR 與無障礙樹讀螢幕，每步一次 TypeSafe 請求問三個 Choice（動作類型、項目、網站），程式執行後再截圖驗證；低信心、停滯或步數上限即停，需要自由文字才呼叫寫作模型。
- **數據與樣本**：專案自述同一畫面單次決策：$0.0002 對 Claude Opus 5 的 $0.032、模型延遲 0.13–0.38 秒對 5.2 秒（樣本僅一張畫面）。倉內有 OSWorld 逐題紀錄與多個測試檔，README 未提供通過率。
- **限制與風險**：主要支援 macOS；Windows 版為實驗性，文件自承未在 Windows 測過、OCR 只讀英文、只擷取主螢幕。Beta，會實際操作滑鼠鍵盤；需 TypeSafe 金鑰。
- **適用性**：繁中介面 OCR 讀不到，已有 agent-desktop，不適用。
- **舊記載更正**：舊列只寫「桌面動作決策」：應改為 macOS 為主的 OCR＋分類器電腦操作迴圈，Windows 未實測且只支援英文 OCR。

### [`bohutang/sift`](https://github.com/bohutang/sift)

- **做什麼**：Chrome 擴充：X 上每則貼文呼叫一次 Jev，問分類 Choice、是否 AI 撰寫與是否科技主題兩個 Noul；AI 0.7 以上視為 AI 文、科技低於 0.5 視為離題，摺疊隱藏；本地停用詞正則先擋。
- **數據與樣本**：自述每則約 0.00003 美元；無測試、無準確率資料。
- **限制與風險**：貼文與回覆內容送 TypeSafe，需金鑰；回應缺欄位時預設為閒聊、非 AI、屬科技（放行）；「AI 撰寫」判定沒有任何驗證。
- **適用性**：維護者沒有過濾 X 動態的需求，且沒有 TypeSafe 金鑰。

### [`devagrawal09/jev-review`](https://github.com/devagrawal09/jev-review)

- **做什麼**：分階段審 Git diff 或整個程式庫：先用 Noul 對每檔篩五類風險（≥0.7 追查），再用 Choice 挑證據區塊與缺陷機制、Score 評嚴重度 0–3（≥2 要求修改），本機儀表板呈現。
- **數據與樣本**：未提供任何偵測準確率或樣本；package.json 沒有測試指令，只有型別與相依方向檢查。
- **限制與風險**：只掃 JS／TS 副檔名（Python 不掃）；需 Node 24＋與 TypeSafe 金鑰，原始碼會外送；最後推送 2026-09-17，像一次性實驗；作者自承發現只是提示不是缺陷證明。
- **適用性**：維護者已有獨立審查流程且 Python 為主，不適用。
- **舊記載更正**：舊列「Git diff 風險排序」可補：也能掃整庫、僅 JS／TS、無測試與準確率數據、9 月後未更新。

### [`Dicklesworthstone/skillranker`](https://github.com/Dicklesworthstone/skillranker)

- **做什麼**：Rust CLI（sr）：讀近期對話、工作區與可見技能清單，用 Choice 寬篩再用正文節錄做 Choice＋Noul 適配複核，含「以上皆非」；超過 254 個技能先在本機做字詞預篩。
- **數據與樣本**：未提供準確率或實測數據；延遲只有工程目標（快取 p95 ≤100ms、連網 p50 ≤600ms），README 明言不是量測結果。有大量合約文件、評估框架與測試。
- **限制與風險**：只支援 Linux／macOS。授權是 MIT 加附加條款，排除 OpenAI、Anthropic 及代其行事者，用 Claude／Codex 處理其程式前須先看全文。需 TypeSafe 或 Cloudflare 金鑰；字詞預篩對多語比對可能漏。
- **適用性**：Windows 不支援且授權有附加限制，不適用。
- **舊記載更正**：「依當下狀況排序 skill、無量化數據」太淺：應加註僅 Linux／macOS、授權附 OpenAI／Anthropic 限制條款（GitHub 顯示 NOASSERTION）。

### [`fazlerocks/jevmail`](https://github.com/fazlerocks/jevmail)

- **做什麼**：本機 Next.js＋SQLite 的 Gmail 分類台（唯讀 gmail.readonly）：每封信一次請求三題——Choice 五類、Score 急迫度 1–5、boolean 是否真人寫給本人，經 Vercel AI Gateway。
- **數據與樣本**：作者自述 1,000 封約 1 分鐘、約 3 美分；無準確率數據；測試僅 5 個樣本，沒 Gateway 金鑰就跳過。
- **限制與風險**：寄件人、主旨與截斷後的信件本文會送到 Vercel／TypeSafe，『本機執行』只指資料庫；免費層 5 分鐘 5 次；Google 測試模式 7 天要重登；db:reset 用 rm，Windows 原生需另處理。
- **適用性**：需另建 Google Cloud OAuth 與付費金鑰並外送私人信件，維護者已有 Gmail 連接器，不值得。
- **舊記載更正**：原記『本機執行』易誤讀：應註明信件本文會外送 Vercel AI Gateway；分類外另有急迫度與是否真人兩題。

### [`GiesN/typesafe-jev-workflow`](https://github.com/GiesN/typesafe-jev-workflow)

- **做什麼**：LangGraph 教學範例：假信件送 Jev 問一題 invoice／general 的 Choice，再路由到示範處理節點。
- **數據與樣本**：10 封標註假信（5＋5）作冒煙檢查，作者註明非基準、未提供結果；單元測試以 mock 驗證路由與標籤不外洩。
- **限制與風險**：沒有授權條款；信心值只顯示不設門檻，低信心照樣路由；2026-09-16 後未更新。
- **適用性**：只是入門範例，沒有可帶走的新做法。

### [`hyperspaceai/jevcache`](https://github.com/hyperspaceai/jevcache)

- **做什麼**：決策快取 CLI：以模型、題型與遮蔽後 state 的指紋快取答案，可本地查、匯出分享、合併他人快取或推上代管索引；重放固定案例可抓模型漂移。
- **數據與樣本**：未提供命中率或效能數據；repo 只有 README 與圖片，看不到原始碼與測試。發行版 v0.1.0 含 Windows x64 執行檔。
- **限制與風險**：中繼資料未見授權（僅稱免費使用），閉源二進位；安裝用 curl 直管 sh；匯入他人快取等於信任對方答案，有污染風險。README 提到本 repo 的 TypeScript 核心與 Dockerfile，實際都不在；安裝段只寫 macOS／Linux。
- **適用性**：閉源且來源無法審查，不符維護者的第三方零信任原則。

### [`itsmostafa/typesafe-mcp`](https://github.com/itsmostafa/typesafe-mcp)

- **做什麼**：Go 單一執行檔（已改名 system-one-connector），把 evaluate 工具註冊給 Claude Code、Codex、Hermes 等；一次呼叫可問 Noul／Choice／Score、最多 500 筆批次；可接 Jev、d1、GPT-6 Luna Decisions 或自架 CLM／Laya。
- **數據與樣本**：倉內有 SOC 警報分類（4,000 筆英文警報的計畫）、稅務分類與程式碼導航評測程式，README 未提供結果數字。有單元測試。
- **限制與風險**：安裝腳本與發行檔只有 macOS／Linux，沒有 Windows 版；setup 會把 TYPESAFE_* 與 OPENROUTER_API_KEY 寫進各用戶端設定檔。需金鑰或自架模型。
- **適用性**：無 Windows 執行檔，維護者環境不適用。
- **舊記載更正**：應更正專案名為 system-one-connector（舊名重導）、約 368 stars、僅 macOS／Linux；支援模型不只舊列的 Jev／D1／CLM／Laya。「README 自述不需額外提示」仍正確。

### [`jcpsimmons/jev-macos-loop`](https://github.com/jcpsimmons/jev-macos-loop)

- **做什麼**：macOS 原生 GUI 自動化：本機 OCR／偵測／無障礙取得元件，只把文字給 Jev 做一個 Choice 選下一步。
- **數據與樣本**：專案自述：Vercel 與 OpenRouter 各 6/6，中位往返約 0.30 秒，作者稱樣本小；另有獨立驗證器與原始紀錄。
- **限制與風險**：僅 Apple silicon macOS；AGPL-3.0；直連 TypeSafe 路徑未實測；單日提交。
- **適用性**：平台不符。

### [`jexp/neo4jev`](https://github.com/jexp/neo4jev)

- **做什麼**：示範：在 Neo4j 圖譜上逐跳導航，每個節點一次請求同時問「下一條關係」Choice 與「是否到目標」Noul，以 log 機率總和做 beam search（預設深度 4、最多 24 次呼叫）。
- **數據與樣本**：未提供準確率或成本數據；有單元與整合測試。
- **限制與風險**：需 Neo4j 與 TypeSafe 金鑰；每跳最多 60 條邊、每型 10 條，超級節點只抽樣；示範向量索引用雜湊假嵌入。最後推送 2026-09-18。
- **適用性**：維護者不架 Neo4j，不適用。
- **舊記載更正**：「僅核實存在」可補：是圖譜導航示範，非 Codebase 工具，無基準。

### [`kevinbadi/jev-voice`](https://github.com/kevinbadi/jev-voice)

- **做什麼**：macOS 語音助理：本機 whisper.cpp 轉字，一次 Jev 扇出請求得出動作類型與參數（選自程式給的候選）；多步任務走 jev-ultrafast 迴圈，每任務上限 40 動作、80 次呼叫。
- **數據與樣本**：有 tests/test_agent.py、test_modes.py；延遲與成本為自述（單次約 250 ms、AutoTrader 約 30 次呼叫約 1 美分），無成功率。
- **限制與風險**：僅 Apple Silicon；改 Caps Lock 並需麥克風、輔助使用、輸入監控權限。開頭稱除 Jev 外全在本機，後文卻有外部文字模型與 Haiku 解說。抓到的 policy.py／brain.py 沒看到退出 App 等動作的確認關卡。附 chess.com 下棋功能，排位用引擎違規。
- **適用性**：Mac 專用，對維護者的 Windows 環境不適用。

### [`kylemclaren/jevql`](https://github.com/kylemclaren/jevql)

- **做什麼**：Go CLI／SDK／HTTP／MCP：解析 SQL，一般條件交給原生 Postgres，jev_* 在客戶端分批判斷（預設每批 40 列、6 併發、上限 2500 列、sqlite 快取），--explain 可先估成本。
- **數據與樣本**：未提供準確率；有多個套件測試、假 TypeSafe 伺服器與 CI。
- **限制與風險**：README 只提供 macOS／Linux 二進位；列物件外送；預設批次 40，而 pg-jev 實測 40 列時正確率降到 92–98%（實作不同，僅供警示）。
- **適用性**：需 Postgres 且無 Windows 版，不適用；先估後花的上限設計不新。

### [`maayanlevy/mysql-ailike`](https://github.com/maayanlevy/mysql-ailike)

- **做什麼**：MySQL 原生外掛：AILIKE 運算子與 ailike() 函式做自然語言列篩選或兩欄關係判斷，回 0／1；值限 32KB、提示限 8KB，快取上限 256 筆。
- **數據與樣本**：未提供準確率；有 Docker 加 mock API 的測試與 C++ 單元測試。
- **限制與風險**：預覽版；未快取的每列都打一次 API；值與提示外送 TypeSafe；GPL-2.0；建立後兩天內即停止推送。
- **適用性**：維護者不用 MySQL。

### [`mattn/sqlite3-jev`](https://github.com/mattn/sqlite3-jev)

- **做什麼**：C 寫的 SQLite 擴充：jev_noul／jev_choice／jev_score 等函式在 SQL 內呼叫 Jev，base_url 可改指本機 tensai 伺服器；429／529 重試 3 次，其他錯誤拋 SQL 錯誤。
- **數據與樣本**：未提供準確率或效能；有對本機 mock 的 test/run.py。
- **限制與風險**：需自行編譯（Windows 用 MinGW）；README 未述批次或快取，逐列呼叫成本與延遲高；單日提交後未更新。
- **適用性**：可配本機模型免金鑰，但維護者沒有要在 SQLite 逐列語意分類的情境。

### [`noelzappy/tripwire`](https://github.com/noelzappy/tripwire)

- **做什麼**：AI SDK middleware／OpenAI 相容 proxy：回覆送給使用者前一次問七項（個資外洩、是否服從注入、語氣、禁談主題、離題、是否遵守系統提示、幻覺風險），分 hard／soft 與信心門檻決定 pass／flag／block。
- **數據與樣本**：README 明說尚無真實 Jev 的準確率數字（29 個測試用 mock judge；27 筆種子資料集）；延遲約 100 ms 僅為宣稱。
- **限制與風險**：預設 Jev 失敗時放行並標 flag；passthrough 串流下使用者已看到內容；工具呼叫型回覆不判；build 用 rm -rf、proxy 需 Bun；v0.1、3 stars。
- **適用性**：維護者沒有面向使用者的聊天服務，檢查對象是回覆而非工具呼叫，用不上。
- **舊記載更正**：原筆記連的是 Sraavan/tripwire；清單指的是本專案（檢查 AI 回覆、非工具呼叫），應分開列並註明無準確率數據。

### [`NullPo-jp/PocketJev`](https://github.com/NullPo-jp/PocketJev)

- **做什麼**：iPhone App：完全沒有用 TypeSafe Jev；以 MLX 跑 Qwen3-VL 2B，直接讀 A/B/C 選項的下一個詞 logits 當各選項相對分數。
- **數據與樣本**：README 明言尚無延遲或準確率基準；只有一個範例，僅一個小型測試檔。
- **限制與風險**：需 iOS 18+ 與 Xcode 建置或側載 IPA；分數非校正機率；星數 1，2026-09-17 後未更新。名稱容易讓人誤以為是 Jev。
- **適用性**：維護者不用 Mac／iOS 開發。

### [`parth-kp/jev-mail-classifier`](https://github.com/parth-kp/jev-mail-classifier)

- **做什麼**：IMAP 收信分類工具：每封信一次 Jev 呼叫，每個使用者定義類別一題 Noul（多標籤），超過該類門檻（預設 0.6）就加標籤、搬移、標記或打 webhook。
- **數據與樣本**：有 pytest 測試（actions、classify、mailbox、TUI 等）；速度與價格倍數轉述自 TypeSafe，本專案沒有分類準確率資料。
- **限制與風險**：信件主旨與內文送 TypeSafe／OpenRouter／Vercel；mailbox.py 用 RFC822 抓信且資料夾非唯讀開啟，依 IMAP 規格會把信標成已讀，連 --dry-run 也是，與 README「不動信箱」不符（讀碼推斷，未實跑）。install.sh 僅 POSIX。
- **適用性**：維護者用 Gmail 連接器處理信件，且 Windows 上安裝腳本不能直接用。

### [`raihankhan-rk/diffjury`](https://github.com/raihankhan-rk/diffjury)

- **做什麼**：Next.js 網頁：貼公開 PR 網址，抓標題、內文與 diff，一次 systemOne 呼叫問 9 題（4 Score、2 Choice、3 Noul），給風險、審查深度與合併建議。
- **數據與樣本**：未提供準確率；只有一個 types.test.mjs（測裁切邏輯所在模組）。
- **限制與風險**：需 TypeSafe 金鑰，只支援公開 PR；大 diff 以字元估 token 裁切（鎖定檔等降權），被裁掉的部分不在判斷內；中繼資料未見授權，README 僅稱示範程式；分析端點未見自身限流（僅搜尋 route.ts）。
- **適用性**：示範性質，沒有比現有跨模型審查多出什麼。

### [`realZachi/typesafe-adblock`](https://github.com/realZachi/typesafe-adblock)

- **做什麼**：Chrome 擴充：程式先找像廣告的 DOM 元素並壓成小 JSON，一批最多 30 個、每個一題 Noul，機率達 0.70 就移除元素。
- **數據與樣本**：專案自述（2026-09-17）：手寫候選 11/11 正確、測試頁 8/8 廣告移除、誤刪 0，每批 0.7–1.9 秒；樣本極小且為自製頁面。有 live-check 與 harness，無單元測試。
- **限制與風險**：作者自言不是正式阻擋器；頁面主機名、標題與候選文字送 TypeSafe；跨來源 iframe 看不到內容；建立當天後未更新。
- **適用性**：已有成熟的阻擋工具可用，付費判斷廣告對維護者沒有好處。

### [`romaluev/jev-ego`](https://github.com/romaluev/jev-ego)

- **做什麼**：ego lite 瀏覽器代理：一次請求選操作與目標，min(兩機率) 低於門檻就不執行、交回呼叫端並列出排序建議。
- **數據與樣本**：專案自述本機 fixture 22/22，但那是執行層、不呼叫模型；未提供 Jev 決策成功率。
- **限制與風險**：僅 macOS＋ego lite；授權標示 NOASSERTION；daemon 門檻 0.7 但一次性 run 預設 0，門檻未調校。
- **適用性**：平台不符。

### [`santos-sanz/jev-audio-beeper`](https://github.com/santos-sanz/jev-audio-beeper)

- **做什麼**：西語髒話消音概念驗證：讀逐字時間戳 JSON，每個詞問是非與四級嚴重度，一次送出，是非 ≥0.72 的區段用 ffmpeg 蓋嗶聲。
- **數據與樣本**：未提供數據，也沒有測試。
- **限制與風險**：README 與程式不符：寫用 AI SDK 供應器、有 src/cli.ts、--threshold 參數與 npm run check，實際只有 index.ts、直接用 @typesafe-ai/sdk、門檻寫死，package.json 只有 demo。嚴重度分數只寫進報告、不影響消音。無授權條款，推一天即停。
- **適用性**：不適用：沒有消音需求，程式也只是雛形。

### [`savka777/jev-use`](https://github.com/savka777/jev-use)

- **做什麼**：macOS 語音／打字操控電腦：讀無障礙樹列出可操作目標，每步一次 Jev 請求選動作與目標，低信心或破壞性選擇會停下詢問；多步指令另由 LLM 規劃。
- **數據與樣本**：有 Swift 測試（指令解析、決策、規劃）；自述每步約 0.3–1.5 秒，無任務成功率。
- **限制與風險**：僅 macOS 14.2+；Planner.swift 經 OpenRouter 用 LLM（預設 mercury-2.5）拆步驟並產生要輸入的文字，但 README 只字未提，「送出哪些資料」只列 TypeSafe，也稱打字內容取自原句。畫面元素標籤與值外送。
- **適用性**：Mac 專用，維護者已有 agent-desktop 做同類的無障礙樹操作。

### [`shantanugoel/ask-jev-skill`](https://github.com/shantanugoel/ask-jev-skill)

- **做什麼**：Hermes skill 加純標準庫 Python 腳本：agent 在兩案難分時問 Jev 當裁決；Choice／Score 信心 ≥0.6 才採用，Noul ≥0.7 是、≤0.3 否、中間升級；破壞性工作要求 ≥0.85 或使用者確認。
- **數據與樣本**：有需金鑰的線上 eval.py，但 repo 未附結果與樣本統計。
- **限制與風險**：需 TypeSafe 金鑰，自行讀 Hermes 的 .env；state 外送（文件要求不放機密）；單日提交後未更新。
- **適用性**：可裝在 Hermes，但沒有金鑰，且文件本身也限定僅在難分時使用，效益有限。

### [`superagents-lab/jev-search`](https://github.com/superagents-lab/jev-search)

- **做什麼**：網頁搜尋器：決策模型先選來源、時間範圍與查詢片段，再對 Search1API 各引擎結果逐筆評相關度；排序依相關度、引擎共識、原排名；支援 Jev、Clef、GPT-6 Luna 多供應者備援。
- **數據與樣本**：未提供排序品質數據；README 稱有不需金鑰的 mock 測試與 CI。
- **限制與風險**：需 Search1API 金鑰加至少一種決策供應者，每次搜尋多筆計費；查詢送往決策供應者、Cloudflare 抽取模型與 Search1API；預設限流每 IP 每分鐘 4 次，README 明說不是花費上限。
- **適用性**：要部署在 Cloudflare 並付兩種費用，現有 agent 內建搜尋已夠用。

### [`timrogers/formanator`](https://github.com/timrogers/formanator)

- **做什麼**：Forma 福利報帳 CLI 與 MCP 伺服器（Rust）：--category-provider jev 時用一題 Choice 從有效的福利／類別組合挑一個，信心低於 0.5 或無符合就明示退回 LLM；API 錯誤直接報錯不靜默退回。
- **數據與樣本**：有 CI 與 Rust 整合測試（含 typesafe_api.rs）；無分類準確率資料。
- **限制與風險**：只對 Forma 使用者有用；Windows 上存取權杖明文存 ~/.formanator.toml；--yolo 會不經確認送出申請；Jev 僅收商家、描述與類別清單。
- **適用性**：維護者沒有 Forma 福利帳戶。

### [`valentynkit/jev.nvim`](https://github.com/valentynkit/jev.nvim)

- **做什麼**：Neovim 外掛：用 treesitter 把緩衝區或 glob 檔案切成函式，每個函式問一題 Noul，依機率排進 quickfix；門檻 0.75（低於只加註不丟），每請求上限約 45,000 估算 token、4 併發。
- **數據與樣本**：準確率表刻意留白、尚未實測；示範動畫的機率是測試假資料。有 headless 測試與假 Jev 伺服器。成本 48 個函式約 $0.0005 是估算。
- **限制與風險**：需 Neovim 0.10+、curl、TypeSafe 金鑰；函式原始碼外送；逐函式判斷看不到跨函式關係；只支援 7 種語言；出錯一律放行並提示一次。
- **適用性**：維護者環境看不出以 Neovim 為工具，也沒有金鑰，不適用。

### [`vercel-labs/ai-cli`](https://github.com/vercel-labs/ai-cli)

- **做什麼**：多媒體生成 CLI，其中 ai decide 以旗標或 JSON 檔定義 Boolean／Choice／Score 題，stdin 為 state，預設 typesafe-ai/jev，輸出固定 JSON，逾時 30 秒、重試 2 次；另可當 MCP server。
- **數據與樣本**：未提供決策品質數據；有 vitest 與 CI。約 960 星。
- **限制與風險**：需 Node 22+ 與 AI Gateway 金鑰，內容外送；GitHub 中繼資料未偵測到授權（README 徽章標 Apache-2.0）。
- **適用性**：沒有 Gateway 金鑰需求，文字生成已有四個 agent。

### [`vercel/eve`](https://github.com/vercel/eve)

- **做什麼**：以檔案結構撰寫常駐 agent 的框架；有 auto() 模型挑選與 auto() 工具核准：把工具名與參數問一題 clear／caution 的 Choice（預設 Jev，30 秒逾時），判斷不可用或無效就要求使用者核准。
- **數據與樣本**：未提供該核准判斷的準確率；repo 有 CI、e2e 與 eval 設定。約 6,300 星、持續更新。
- **限制與風險**：偏 Vercel 生態，預設走 AI Gateway，工具參數外送；決策 API 自述為實驗性、修補版本就可能變動。README 本身未介紹 Jev 功能，需看 docs 與原始碼。
- **適用性**：維護者不寫 eve agent；失敗即要求人工核准的原則現有 hooks 已具備。

### [`Vicente-MD/jev-resilience`](https://github.com/Vicente-MD/jev-resilience)

- **做什麼**：Spring WebFlux starter：對 HTTP 200 的回應本文問一題「是否為隱性失敗」，分數高於 0.85 就丟例外讓 Resilience4j 計數；可換 Ollama、本地啟發式等。
- **數據與樣本**：未提供準確率；有多個單元／整合測試與付款範例，Spring Boot 4 另做冒煙測試。
- **限制與風險**：Java 專用；遠端偵測器會收到完整回應本文；預設 fail-open，沒有金鑰時只在啟動時警告並全部放行；類別內自呼叫不會觸發。
- **適用性**：維護者主要用 Python／TypeScript，不適用。

### [`yusukebe/hono-jev-router`](https://github.com/yusukebe/hono-jev-router)

- **做什麼**：Hono 實驗性路由器：用自然語言描述路由，每個請求把方法、網址、標頭與本文前 4096 位元組送 Jev，每條描述一題 Noul，一次呼叫；取第一個達門檻 0.5 的路由（不是最高分）。
- **數據與樣本**：未提供準確率；有測試檔與 CI。
- **限制與風險**：README 明言不可用於認證授權，請求本身可操弄判斷；只遮五種敏感標頭，網址參數與本文照送；每請求計費；失敗丟錯回 500。
- **適用性**：維護者沒有需要語意路由的 HTTP 服務。

## 已消失（GitHub 回 404）（3）

### [`choxos/jev-reviewer`](https://github.com/choxos/jev-reviewer)

- **做什麼**：清單上的儲存庫查無資料（404），無法評估。
- **數據與樣本**：未提供
- **限制與風險**：404：已刪除、改名或轉私有，無法判斷原因。
- **適用性**：無內容可評。

### [`usenotra/notra`](https://github.com/usenotra/notra)

- **做什麼**：清單上的儲存庫查無資料（404），無法評估。
- **數據與樣本**：未提供
- **限制與風險**：404：已刪除、改名或轉私有，無法判斷原因。
- **適用性**：無內容可評。

### [`vlad-terin/jev-browser`](https://github.com/vlad-terin/jev-browser)

- **做什麼**：抓取結果為 404，無法評估。
- **數據與樣本**：未提供。
- **限制與風險**：repo 不存在或已轉私有。
- **適用性**：無從適用。
