# Cinematic Deck：3D 簡報工程模式唯讀評估

- 任務：T-20261210-01；日期：2026-12-12。
- 固定版本：[romanticamaj/cinematic-deck，5d65edc07b3a1e2ea449d02d4630d390892fc738](https://github.com/romanticamaj/cinematic-deck/tree/5d65edc07b3a1e2ea449d02d4630d390892fc738)。
- **未實測，僅唯讀檢閱** GitHub README／原始碼與本庫文件；未安裝、未 clone、未執行第三方腳本或安檢工具，未修改全域外掛／MCP 設定。

## 結論與分工

可借鏡摘要頁結構、接觸表審圖、分設備效能預算。一般報告沿用本庫單檔 HTML；有角色、場景與講課節奏需求時，再考慮另案 fork 3D 模板。本次只摘要工程模式。

| 路線 | 適用情境 | 成本與邊界 |
| --- | --- | --- |
| 本庫 [render_artifact_html.py](../tools/render_artifact_html.py) | 文字、表格、流程與互動問答報告 | Python 標準庫、固定輸入產生固定輸出；文字跳脫、不支援原始 HTML／連結、資源內嵌並有 CSP；不是 3D 或講者節奏引擎 |
| 輕量單檔 HTML／React 簡報（選型建議） | 重點條列、教學摘要與少量互動 | HTML 可單檔交付；React 需另處理建置與資源內嵌，不會自動離線；借鏡摘要與導覽契約即可 |
| [OpenDesign 唯讀評估](open-design-readonly-eval.md)的選擇性資產 | 設計變數、版面規範、分項視覺批評 | 借鏡 DESIGN.md／tokens.css／manifest.json 概念；既有評估指出 daemon 與附屬腳本風險，不為此整包安裝 |
| Cinematic Deck 模板 fork（未執行） | 主角、場景推進、3D 紙藝與手動／自動播放的故事型課程 | 需維護場景、素材、GPU 相容性與多層驗證；不能由單次量測保證各設備流暢 |

本庫工具描述取自當前 worktree；React 與後續 fork 是本評估建議，並非本次已完成能力。

## 一、簡報形狀與操作驗證

固定版本 [lint-deck.mjs](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/tools/lint-deck.mjs) 的主要契約：

- 每個非 finale 場景必有摘要頁，phone beat 位於最後；全片恰有一個 finale 且最後，片頭需有 card.title。
- 每場景 2–4 個故事節拍；摘要標題最多 20 個計數單位、2–4 個重點、每點最多 22 個單位。中日韓字元逐字算、拉丁連續字串算一單位，不等於所有語言的字元數。
- 每節拍需有標題、字幕、備註、來源與插圖欄位；引用索引需存在且標為 verified。欄位驗證不能取代事實查核。

[scene-cookbook.md](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/plugins/cinematic-deck/skills/cinematic-deck/references/scene-cookbook.md) 規定場景由節拍狀態決定畫面；手動模式停在完整摘要頁，自動模式停留 max(3, 1.5 × 重點數) 秒，K 可暫停。

[e2e-slides.py](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/tools/e2e-slides.py) 用真實瀏覽器檢查順序、目錄落點、摘要停留、K 暫停、上一頁回跳與轉場中按 S。案例固定取 slides[2]、slides[4]、slides[5]，小型簡報不能直接照搬。

**可遷移檢查 1**：用自己的資料格式約定「每章最後有摘要、結尾總覽唯一且最後」，另驗證不跳頁、摘要可停留與回跳。一般 HTML 報告無須搬入 phone beat 或照抄秒數。

## 二、接觸表與五大差異

[quality-loop.md](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/plugins/cinematic-deck/skills/cinematic-deck/references/quality-loop.md) 提醒建置失敗會留下舊 HTML，截圖前先核對建置退出碼與輸出時間。

~~~text
新建置成功 -> 每節拍與轉場截圖 -> 接觸表
                                    |
                                    v
參考圖與新圖並排 -> 五大差異 -> 只修這五項 -> 重建重拍
~~~

先看輪廓比例，再看材質與細節；逐場確認接地、文字清晰、細線不閃爍、字幕不碰主體、節拍結束可當講解靜止畫面。接觸表用來定位，細節要放大至原尺寸。

[engine/tools/verify.py](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/engine/tools/verify.py) 複製 HTML 至暫存目錄，以 Chromium 檢查啟動、hash 導覽及重載，擷取場景／節拍與轉場中間幀，產生 report.json 與 contact_sheet.jpg。非 file/data/blob/about 請求、console error、頁面錯誤與 shader 錯誤會影響退出碼；部分 UI checks 只是記錄欄位，退出碼 0 不等於所有導覽斷言通過，仍需搭配 e2e。

**可遷移檢查 2**：固定擷取各章摘要與代表互動畫面，接觸表逐項編號；每輪只列五個最大差異與修正結果。本機截圖另依既有隱私規範執行。本次未截圖、未審圖。

## 三、單檔離線與效能預算

[performance.md](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/plugins/cinematic-deck/skills/cinematic-deck/references/performance.md) 與 [perf.py](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/tools/perf.py) 分獨立 GPU、低功耗 GPU（igpu）與四倍 CPU 降速（cpu4）。CPU 降速不是手機硬體實測；GPU 選擇須核對實際 renderer。

- 全片逐幀記 CPU／GPU，frame cost = max(CPU, GPU)，16.7 ms 為 60 Hz 參考；另記 p50／p95／p99／max、場景、轉場與最低畫質縮放值。
- 掉幀指間隔超過實測顯示間隔的 1.5 倍，另看最長幀間隔及播放後超過 50 ms 的主執行緒長工作；載入與播放成本分開。
- **perf.py 量測，不單獨放行預算**。[perf-budget.mjs](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/tools/perf-budget.mjs) 讀 deck/deck.json 的指定 profile 預算；超標或缺預算退出碼 1。整體、場景、轉場與播放長工作各有上限；少於 30 幀的場景略過場景檢查。
- GPU timer 若包含顯示等待，判定器略過成本檢查並標示 cost not judged，仍判掉幀與播放長工作；略過不能寫成成本通過。
- 離線與流暢度分開驗：verify.py 的請求紀錄可檢查資源自足，效能報告只對指定設備、解析度、播放速度與畫質有效。README 示範數字是作者測量，本次沒有重驗。

**可遷移檢查 3**：HTML 交付先確認資源內嵌且無外部請求，再依目標設備建立具名預算；保留 renderer、解析度、播放速度、長工作、最差場景與畫質。沒有數值門檻或實測結果時標為「未判定」，不自動放行。本次不新增驗證器。

## 四、安檢摘要與限制

- [來源筆記](../notes/2026-12-10-romanticamaj-cinematic-deck-3d-skill-eval.md)記錄 2026-12-10 對 plugins/cinematic-deck（13 檔）、engine/tools（4 檔）掃描退出碼 0、FAIL 0、REVIEW 0。這是既有作者紀錄，本次未重跑、未獨立驗證計數。
- [最新複審](../reviews/reports/2026-12-10-romanticamaj-cinematic-deck-3d-skill-eval/2026-12-12-02-review-claude.md)確認 docs/v1.html 第 130 行 fetch 與 RegExp.exec 同行，以及 art-src/ref/alishan 三個 Markdown 的 codex exec 生圖紀錄標題。本次沿用該報告的人工判讀，未自行重查這些檔案。
- 整包掃描「4 筆 REVIEW」與列出的三檔不一致，複審已列 minor；本次未查明第四筆，不將此計數當成已確認事實。
- **靜態掃描通過或未命中不代表安全，不能排除惡意行為或憑證竊取。** 本次沒有完成整包安全審計或採納審批。
- [README](https://github.com/romanticamaj/cinematic-deck/blob/5d65edc07b3a1e2ea449d02d4630d390892fc738/README.md)標示 MIT；後續搬運程式碼或素材須另查 LICENSE／NOTICE 與素材權利。本次只摘要模式。
- 未驗證建置、離線請求、導覽、畫面、音訊、效能、Windows 相容性、手機或投影機；不能視為已安裝、已驗收或跨設備效能保證。

## 2026-12-28 補驗

重新檢出上述固定版，只執行本機掃描器。verify_agent_skill_pack_safety.py --pack 分別掃描 plugins/cinematic-deck（13 檔）及 engine/tools（4 檔），均退出 0，無 FAIL、REVIEW 或未掃描檔。

整個暫存工作樹退出 1，已掃 203、FAIL 1、REVIEW 4、未掃描 95。docs/v1.html:130 命中下載執行規則，片段中的 .exec 是正規表示式方法，僅憑同一行不能證明執行下載內容。三筆 REVIEW 為 art-src/ref/alishan 下 cypress、handcar、station 的 Markdown 標題，第四筆來自本機 git init 產生的 .git/hooks/pre-receive.sample，並非上游追蹤檔。這解釋本次計數，無法追溯舊掃描環境。SkillSpector scan --no-llm 整包退出 1（HIGH 51，DO_NOT_INSTALL）。維持不安裝、不執行，局部結果不適用於整包。

## 2026-12-29 落實

單檔離線檢查已自行撰寫為 `tools/verify_visual_qa.py --offline`。理由與驗證見[落實結果](evidence/written-evals-implemented-20261229.md)。
