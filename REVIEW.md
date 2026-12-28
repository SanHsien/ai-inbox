# REVIEW — 全庫覆核紀錄

- 2026-12-28（`194be67`）維護者指定的 23 篇差異複審已由 Sol Max 逐篇核對事實、證據與任務影響，保留原作者的社群閱讀範圍。修正 8 篇狀態顯示、研究數據口徑、權限裁決、PHP 服務版本驗收、Muse 用詞與授權等問題，並補做 [Open Slide 五頁中文匯出實測](docs/open-slide-windows-export-eval.md)。350 篇筆記與 356 項任務通過契約及索引驗證，待審與未結任務皆為 0。單元測試 1,033 項，跳過 9 項，無失敗。

- 2026-12-25（第四批）：經維護者授權關閉 GitHub `main` 分支保護 `allow_force_pushes`（`true → false`，其餘保護欄位讀回比對皆不變）；並以 `dd62671` 將 `notes/2026-11-15-audio-first-greenscreen-ai-commercial-pipeline.md:58` 之失效連結 `minimax-official/MiniMax` 修正為 `https://github.com/MiniMax-AI`（`CI Contract Verification` 與 `CodeQL` 皆 success）。隨後執行 `python tools/review_pipeline.py review 2026-11-15-audio-first-greenscreen-ai-commercial-pipeline --commit`，因 Codex 額度上限中止（提示 `Dec 27th, 2026 6:01 AM` 恢復），未擅自改派他道；重審要求已保留於本機佇列並同步更新 `ROADMAP.md`。

- 2026-12-25（第三批）：同步 3 份核心彙整文件以涵蓋 2026-12 中下旬筆記：`docs/code-as-video-creative-patterns.md` 補 §5（`hyperframes` vs `Remotion` 實測與 `MarketingAgent` 確定性 `video.json`／英文限定邊界）、`docs/agent-skills-curation-and-context-budget-spec.md` 補 §14（`awesome-hub-gh` Schema v3 與 `haruka-ai-skills` Scope Audit）、`docs/agent-memory-and-prompting-best-practices.md` 補 §5（目標導向防 Reward Hacking 護欄與 Harness 三分桶瘦身，含 2026-12-23 補讀對照表勘誤）。另確認遠端 15 條 `origin/relay/*` 與本地 41 條 `relay/*` 均已刪除（遠端僅留 `main`），外部 worktree `codeql-4397` 屬進行中跨 repo 升版批次、`whiteboardy-memo` 建於今日 `17:51` 且非本對話建立、`codex-work/ai-inbox-review/{repo,repo-chrome}` 為審查管線專用工作樹，皆保留未動。

- 2026-12-25（第二批）：`tools/check_external_refs.py` 新增 `--workers`（預設 `6`，上限 `16`）平行查詢並維持排序輸出，快取改為每 25 筆與 `finally` 原子寫入（補 3 項測試，19/19 通過）；實跑全庫 369 條外部連結（首輪 109.1s、同快取補查 6 條逾時 23s），結果 `365` OK（GitHub `355`／arXiv `10`）、`4` HTTP 404（3 筆刻意記錄、1 筆非預期失效連結 `minimax-official/MiniMax` 已核實官方組織為 `MiniMax-AI` 並登記 `ROADMAP.md` 中期待重審一併修正）、`14` WARNING（9 改名、5 封存），證據見 [`docs/evidence/external-refs-check-2026-12.md`](docs/evidence/external-refs-check-2026-12.md)。同步調整本檔標題（移除與 23 段歷史不符的 `latest-only`）、`tools/verify_inbox.py` 的 `session_texts` 改以 `templates/**/*.md` 遞迴涵蓋子目錄、`docs/source-review-sop.md` 更正 `AGENTS.md` 第 3 節標題引用與第 5 節跨 Agent 瀏覽器敘述，並修正 `zhtw-vocab-guard` 檢出之 3 處非台灣用語（`x-post-reader-fxembed-eval.md:36` 及 2 篇免審封存筆記）。另核對 `65c7ded` 首次 CodeQL 失敗係 GitHub Actions API 暫時性 404（`workflow-runs#get-a-workflow-run`），`gh run rerun --failed` 重跑後 `Analyze (python)` 與 `Analyze (actions)` 皆 success（`code-scanning/alerts` 0 open）。

- 2026-12-25：全庫健檢與優化（見本批 commit）：`tools/verify_inbox.py` 補驗 `docs/ARCHIVE_INDEX.md` 同步、根目錄治理文件相對連結與異常 ASCII 控制字元（`0x00–0x08/0x0b/0x0c/0x0e–0x1f`）；`tools/check_external_refs.py` 修復 Python 3.14 `HTTPError` 未關閉產生的 `ResourceWarning` 並整理目錄摘要（同步修正 `verify_tool_fallback_matrix.py`、`verify_agent_lean_rules.py` 檔頭）；`assets/target-story-editor/index.html` 伏筆跨度對齊為 `2–4` 剛好、`≥5` 太鬆；修復本檔第 409、417 行未跳脫反斜線導致的控制字元損毀與補註 `8c0963f`；清理 4 份文件與 1 篇免審封存筆記之簡體殘字；更新 `ROADMAP.md` 現況快照與 4 份彙整文件（`ai-monetization-playbook-and-index.md`、`ego-lite-security-eval.md`、`agent-dispatch.md`、`model-burn-rate-routing-matrix.md`）。

- 2026-12-17：審修隔離副本以唯一暫存目錄取代秒級名稱，避免同一秒重跑撞名；審修只回寫指定筆記，驗證失敗還原且不入帳。修復 commit：`8c0963f`（2026-12-17）。

- 2026-12-05：`86ec121` 修正剩餘七篇退修。Will 保哥區分台灣化檢查與電子書發布。DocHUB 區分滾動擷取和一般截圖，限縮替代範圍。Polycam 改為人物名稱標籤。長對話意圖漂移同步封存狀態。GPT-6 Astra 拆分整合權限與操作核准。地端模型短標題改為六種模型、十組量化配置。Charlie Hills 釐清既有任務未含效能量測。七篇各有一份獨立複審通過紀錄。
- 2026-12-05：`bc56991` 套用六篇的實質更正。JioHotstar 修正 Sourcebot 授權、評測對照與未公布的重跑數據。Windows SSH 修正演算法版本、Git 呼叫來源與設定／協商證據。Anthropic Trust Center 更新 BAA 適用條件與資料保留起算點。NiceKate 兩篇釐清定價與評測範圍。Gemini 4 Neon 更正對照配置及其因果解讀。後續複審均通過：JioHotstar `daf5dd4`、Windows SSH `c63703e`、Trust Center `b004c4c`。
- 2026-12-05：`bc9dfc3` 修正 Ubuntu 契約 CI 的 README 順序差異。目錄以明確的大小寫排序規則產生。使用 CI 同版 Python 3.11 核對排序、整合驗證及全庫契約，皆以結束碼 0 完成；Ubuntu 實跑待下一次 CI。

- 2026-12-05：`1799f45` 更正 Jev 筆記的 MCP 委派歸因及 Choice／Noul 衍生文件。複審已通過（`c38cf41`，2026-12-05）。`77c3805` 修正契約整合測試複本。保留筆記交叉連結與任務依賴，實跑對照組與缺任務 ID 的用例通過。

- 2026-12-05：依 14 天實測數據（Codex 329 次執行 237.7M tokens，三方合計估 265M～300M tokens，76.1% 為重複審查、41.8% 審於無待辦筆記）精簡獨立審查管線（詳見 [`docs/review-pipeline-postmortem.md`](docs/review-pipeline-postmortem.md)）：(1) 僅含有效待辦任務之筆記納管，無待辦／`archived` 免審；(2) 必審範圍改為 `REQUIRED_SCOPES = (facts, evidence, task_impact)` 單道收斂，取消強制雙道 Chrome 捲留言乒乓；(3) 區分 Blocking vs Minor（minor 記正文直接 pass），複審只核對前次清單與 diff；(4) 取消 `≥2` 處更正與下修 `full` 強制觸發 `audit`，抽查降為 1/10；(5) 超過 7 天改 warning 不鎖全庫 CI；(6) 重設 `reviews/legacy-baseline.json`（涵蓋 223 篇，`LEGACY_BASELINE_SHA256 = 8a4ebca7232f9dd4b8ec03251eeabb07ebaf0e3d1c90a37d79fbf631d8cb6f69`）止血 73 篇舊債，並停用本機自動補審排程；(7) `build_index.py` 將已完成／已關閉任務明細與全庫索引拆至 `docs/ARCHIVE_INDEX.md`，瘦身 `README.md` 與 `AGENTS.md`。
- 2026-11-25：已修復 CodeQL alert #9（`py/incomplete-url-substring-sanitization`）；`validate_result()` 改用 `urlsplit(url).hostname`，只比對 `github.com` 或真正的子網域，避免查詢參數、路徑及偽造網域誤判。修復 commit：`c9d747cdf79d8e2ce39ae2fb41ddd6ffc6d9f447`。反例測試 `test_validate_result_ignores_github_text_outside_hostname` 在舊邏輯失敗，修後通過；合法網域與 metadata 驗證亦有測試。驗收：`python -m unittest discover -s tests`（951 項、跳過 4 項）及 `python tools/verify_inbox.py` 均 exit 0。測試暫存目錄限於工作樹，程序環境的 `GIT_CEILING_DIRECTORIES` 設為該暫存目錄，避免非 Git repo 案例找到上層工作樹。

- **覆核日期**：2026-10-25
- **範圍**：`tools/`、`tests/`、`docs/`、`templates/`、`assets/`、`notes/` 全部已提交內容（約 2.7 萬行），以及 75 項「已做」任務的證據
- **方式**：分 5 批獨立覆核（核心工具、外部裁判驗證器、功能型工具、文件範本成品、筆記證據），逐項造反例或實跑驗證；互動頁面以瀏覽器實際開啟檢查主控台
- **修復 commit**：`a13c7408`（2026-10-30，外部事實重驗）、`650f260`（2026-10-25，五批覆核修正）、`5593eb4`（2026-10-25，獨立審查回饋：標「覆核後補修」的項目）、`eee506d`（2026-10-25，依 DoD 退回 4 項任務）、`05254c2`（2026-10-25，標「後續修正」的項目：DoD 產出檔檢查、Windows CI、移除假指標）
- **修後驗證**：`python -m unittest discover -s tests`（不加 `PYTHONUTF8`）全綠；`python tools/verify_inbox.py` 與所有 `tools/verify_*.py` exit 0

狀態：✅ 已修｜⏸ 待維護者決定｜➖ 確認無問題

---

## 1. 核心工具（task_cli / build_index / verify_inbox）

- ✅ [高] `verify_inbox.py` 機密掃描只掃 README、notes、templates；`docs/`、`assets/*.html`、`tools/` 的金鑰抓不到 → 改為掃全部提交檔，副檔名補 `.html .js .ts .sh .ps1 .toml`
- ✅ [中] `verify_inbox.py` 私有 repo 別名登記檢查漏掃 `docs/`、`assets/`（`docs/zeabur-incident-credential-audit.md` 因此藏了 3 個未登記別名）→ 納入檢查（`tools/`、`tests/` 除外）
- ✅ [中] 私有 repo 別名機制（2026-10-26 廢除）：真名對照表只在本機，CI 抓不到真名；`agent-assets` 漏登記就外洩了 6 篇；讀者與 Agent 都要查表才知道是哪個 repo → 改寫真名加「（私有）」，刪除 `private-aliases.json` 與本機對照表；`verify_inbox.py` 改擋帶真實帳號的家目錄路徑（`C:\Users\<帳號>`、`/Users/<帳號>`、`/home/<帳號>`），既有 9 個檔案改成 `%USERPROFILE%`／`~`
- ✅ [低] `verify_inbox.py` 掃描清單改用 `git ls-files`（含未加入 git 的新檔、排除 .gitignore），不再掃到 `.pytest_cache`、`node_modules` 等（覆核後補修）
- ✅ [中] `build_index.py` 用子字串判斷「不做」，「🟡 進行中（等待關閉 PR）」會被誤判為不做而從佇列消失 → 只看狀態開頭
- ✅ [中] `task_cli.py complete` 對已完成任務不擋，會靜默覆寫完成日期與證據 → 拒絕
- ✅ [中] `task_cli.py` 查無 ID 時噴 traceback → 印 `[FAIL]` 訊息、exit 1
- ✅ [低] stdout 被替換（測試擷取）時 `reconfigure` 會 AttributeError → `ensure_utf8_stdout()` 防呆
- ✅ [低] 連結檢查不解碼 `%20`、不去 `?query` → 修正
- ✅ [低] 程式碼圍欄內長得像任務行的文字會被當任務 → `build_index.iter_outside_fences` 略過 ```` ``` ```` 與 `~~~` 圍欄，套用於 `parse_note`、`task_cli._locate_task_span` 與 `verify_inbox.check_task_ids`（補單元測試）
- ✅ [低] `task_cli.py` 寫回時 CRLF 會轉 LF → `task_cli._read_note` 偵測並保留原檔換行符號（`\r\n` 或 `\n`）（補單元測試）

## 2. 外部裁判驗證器（12 支 `tools/verify_*.py`）

- ✅ [高] 文件類驗證器：整份文件包進 `<!-- -->` 或程式碼區塊、或壓成一行仍判 PASS → 共用 `doc_guard`（先剝註解、要求可見標題）。套用在 academic、incident、motion、pstack、re_android 5 支共 19 個函式，加上 agent_reach 的 4 個函式（覆核後補上），3 種變異修後判失敗
- ✅ [中] `verify_compliance_and_matrix_docs.py` 的 4 個函式回傳型別不同，未套 `doc_guard`：整份包進程式碼區塊仍會過 → 各函式改呼叫 `structural_floor`，包進程式碼區塊或壓成一行皆判失敗（後續修正）
- ⏸ [低] 文件本身含程式碼區塊時，外面再包一層會讓內外顛倒，`doc_guard` 擋不住（agent_reach 有 3 份文件如此）
- ✅ [高] 3 支驗證器的段落／規則區塊放在 HTML 註解裡也能過 → 載入時剝註解
- ✅ [高] Windows cp950 終端印 emoji 會 UnicodeEncodeError（原本要 `PYTHONUTF8=1` 測試才過）→ 入口統一處理，加 cp950 strict 測試鎖住
- ✅ [高] `verify_story_structure.py` 零組伏筆、不足 3 組或張力不當仍 PASS → 至少 3 組且皆「剛好」
- ✅ [中] `verify_claude_security_config.py` 條款編號與名稱可散落各處 → 必須同一標題行
- ✅ [中] `verify_generative_ui_assets.py` 免責聲明或 `seek(` 放註解裡就過 → 先剝註解
- ✅ [中] `verify_re_and_android_specs.py` 33 個 Skills 可用重複編號或無 `SKILL.md` 的列灌水 → 編號須 1~33 不重複且含路徑
- ✅ [中] `verify_video_storyboard.py` 1 張影格就放行 → 依 `templates/video-studio-harness.md` 限 8~12 張
- ✅ [中] `verify_no_slop.py` 掃 0 個檔案仍 PASS；漏掉 delves、seamless 等詞形 → exit 2、補詞形
- ✅ [中] 7 支驗證器重複 `find_repo_root` 與報告輸出 → 抽到 `tools/_judge_common.py`
- ✅ [低] `docs/external-judge-audit.md` 沒列現有驗證器 → 補第 4 節
- ⏸ [中] 文件類驗證器仍不限定關鍵字所在段落（打亂行序約 14/19 仍過）。決定不再擴充這類驗證器，改做能攔真錯誤的檢查（見 `docs/external-judge-audit.md` 第 5 節）
- ✅ [低] `verify_video_storyboard.py` 的 `lighting_score` 恆為 9.0，是假指標 → 移除該欄位（無任何測試或文件引用）（後續修正）
- ⏸ [低] `verify_story_structure.py` 因果強弱靠關鍵字，`strength` 可自填「強」，等於自評
- ✅ [低] 三伏三冒間距：`docs/target-story-generative-ui-spec.md` 寫「太緊 <2、剛好 3-4、太鬆 >5」（2 與 5 未定義），程式為 2-4 剛好、≥5 太鬆 → 將規格文件對齊為「太緊 <2 節點、剛好 2-4 節點、太鬆 ≥5 節點」
- ✅ [低] `verify_no_slop.py` 掃描範圍擴展為 `assets/` 全目錄；修除既有違規（threejs-particle-galaxy 的 box-shadow 與 open-meteo 的 animate-pulse），全目錄 0 違規且 exit 0

## 3. 功能型工具

- ✅ [高] `health_bank_parser.py` 漢字緊鄰的西元生日（「出生1990-05-12」）沒遮 → 改用數字邊界
- ✅ [高] `health_bank_parser.py`「姓名｜王小明｜身分證｜…」左右對照的個資表會原樣輸出 → 整張丟棄。覆核後修正判斷：儲存格須「整格就是標籤」且右格有值，避免「出生24小時內接種」「通訊診療」整張誤丟；「通訊」移出整欄遮蔽清單
- ⏸ [低] `health_bank_parser.py` 首欄以「電話」等開頭的一般表格（如「電話諮詢費」）會被既有的標題表規則整張略過（main 原本就如此，寧可少收不外洩）
- ✅ [中] `health_bank_parser.py` 全形身分證、「病歷號：」後號碼、`(02)` 市話、`+886` 手機、`民國70/05/12` 漏遮 → 補齊，並測藥碼不誤殺
- ✅ [高] `video_transcript.py` 網址以 `-` 開頭會被 yt-dlp 當參數（如 `--exec`）；無逾時、無 `--no-playlist` → 只收 http(s)、加 `--`、逾時 3600 秒
- ✅ [中] `video_transcript.py` 會重用 `.part` 殘檔或別支影片的舊音訊；轉寫為空時覆蓋好檔 → 記錄來源網址、換網址時先移除舊音訊（避免 m4a→webm 時沿用舊檔，覆核後補修）、先寫暫存檔
- ✅ [低] `video_transcript.py`、`video_asset_capture.py` 的 `urlparse` 會默默去掉 tab、換行再判斷，驗過的字串與實際使用的不同 → 含空白或控制字元一律拒絕（覆核後補修）
- ✅ [高] `video_asset_capture.py` 網頁標題未跳脫塞進 `<title>`／`<script>`（XSS）；`file://` 可截本機檔 → 跳脫、只收 http(s)
- ✅ [高] `audit_fullstack_security.py` 專案放在 `build/`、`dist/` 底下時整個被略過；`.gitignore` 否定規則誤判 → 改相對路徑、fnmatch
- ✅ [中] `audit_fullstack_security.py` 漏掉 `BEGIN RSA PRIVATE KEY`／OpenSSH 私鑰、SQL 大小寫與引號識別字 → 補規則
- ✅ [高] `beat_grid.py` `bpm=inf` 無窮迴圈、多個參數為 0 時除以零；逐拍累加浮點漂移多算一拍 → 驗證參數、改乘法計算
- ✅ [中] `cli_to_skill.py` 描述含冒號、換行會破壞 YAML frontmatter（可注入鍵）→ 跳脫
- ✅ [中] `public_apis_indexer.py` 錨點把 `--` 併成 `-`；手冊固定寫「Auth: No」不論篩選條件；`|` 讓欄位錯位 → 修正
- ✅ [中] `health_bank_parser.py` 欄數對不上的列只做文字遮罩，無標籤的純姓名遮不到 → 表格有個資欄位時，對不上欄位的格子整格遮掉；沒有個資欄位時維持文字遮罩，保留醫療數值（搬移前定稿）
- ✅ [低] 舊式外僑居留證（2 英文＋8 數字）與醫令碼格式衝突 → 號碼前有「居留證」「統一證號」等標籤時才遮，醫令碼不受影響（搬移前定稿）
- ✅ [低] `write_outputs` 不清除上一輪舊輸出檔 → 本次沒有資料的類別，刪掉同名舊輸出；只動工具自己的固定檔名（搬移前定稿）

## 4. 文件、範本、互動成品

- ✅ [高] `docs/zeabur-incident-credential-audit.md` 把私有 repo 列為「公開專案」，並用 3 個未登記別名 → 移除、改用已登記別名。該名稱仍在 git 歷史中（`075f89e` 加入、`650f260` 移除）；維護者 2026-10-25 決定不改寫歷史：只外洩名稱、repo 本身仍私有、無 fork，強制推送的代價較大
- ✅ [中] 同檔「零風險／從未上傳」屬自述 → 改「低（自述）」並加證據說明
- ✅ [中] `docs/claude-security-guidance-windows-setup.md`「100% 準確、<5ms、無 Token」只有 2 個樣本且無量測；Layer 2/3 結論無實際輸出 → 改如實措辭、標「未實測」
- ✅ [中] `docs/free-public-apis.md` 7 個目錄錨點斷鏈 → 修正
- ✅ [中] `assets/target-story-editor/index.html`「導出標準 JSON」在無剪貼簿 API（`file://`）時拋 `TypeError ... reading 'writeText'` → 改為下載 `story.json`（瀏覽器實測修後零錯誤）
- ✅ [低] 永久寫入使用者環境變數、改登錄檔 PATH 的指令沒警示 → 補警示
- ✅ [低] `docs/android-cli-plugin-windows-validation.md` 用了清單外的 skill 名稱 → 對齊清單
- ✅ [低] `docs/claude-plugins-official-review.md`「實測指令」實為範例；`docs/reverse-engineering-pipeline-spec.md` 引用不存在的 `tools/media_watermark.py` → 標示
- ✅ [低] 3 個 HTML 與 1 個範本的 Tailwind CDN 沒固定版本 → 固定 `3.4.1`
- ➖ 6 個互動頁面皆以瀏覽器實跑，主控台零錯誤（修正後）；無真實個資或金鑰；Public APIs 462 筆／42 類、Cinetic 273、Motion Prompt 144、Android 33 個 Skills 數字一致
- ✅ [低] `docs/web-to-app-evaluation.md`、`docs/rea-sandbox-evaluation-evidence.md` 的 Stars、版本、雜湊等外部事實已重驗（每個外部數字標註 2026-10-30 重驗日期與來源 URL；2026-10-30 修復，`a13c7408`）

## 5. 筆記與已做任務證據（75 項）

- ✅ [高] 結案不檢查 DoD：這次退回的任務都是結案時沒擋住 → `build_index.missing_dod_artifacts`：DoD 用反引號標出的本 repo 產出檔必須存在；`task_cli.py complete` 不存在就拒絕結案，`verify_inbox.py` 對已做任務也檢查（後續修正）
- ✅ [中] CI 只跑 Ubuntu，Windows 才會發生的編碼錯誤抓不到 → 加 `windows-latest` 矩陣（後續修正）

- ➖ 61 項證據完整；8 項本機驗不了（`C:\GitHub\_sandbox` 已清除，或 SHA 在示範用暫存 repo）；全 repo 無私有 repo 真名
- ✅ [中] 標準：DoD 逐字未達成就不算已做，證據裡的「限制」若落在 DoD 之內即退回。依此退回 4 項（勾選改回未做、移除完成日期、已完成部分保留、寫明剩下要做什麼；皆已於 `6eb6edd` 補齊實測與整合結案）：
  - T-20261019-06：已於免改全域 PATH 之暫存沙盒實跑 `android skills list` 與 `android create empty-activity` 並寫入完整輸出（✅ 已完成）
  - T-20261023-03：已於本機 Android 34 模擬器（`wta_test_api34`）完成 `WebToApp v2.8.2` 靜態頁打包 APK、安裝啟動與 `aapt dump permissions` 實測（✅ 已完成）
  - T-20261017-32：已實測查詢 OpenRouter API 確認 `stealth/space-bunny-alpha` 與免費版 `minimax/minimax-m3.1-flash:free` 皆已下架，更新報告並依規範關閉（⚪ 已關閉）
  - T-20261018-18：已將 `agent-governance-toolkit` 運行期政策檢查整合至 `agent-relay/agent_relay/gates.py`（Commit `0d0655c`）並更新 `quality-loop` 技能（Commit `ae82874`）（✅ 已完成）
- ✅ [低] T-20261023-04 的 DoD 已達成，保留已做；隨著 T-20261023-03 完成 Android 34 模擬器打包與安裝實測，`docs/web-to-app-freelance-workflow.md` 開頭已同步更新為「前提已實測驗證」
- ➖ 以缺口字眼補篩其餘已做任務：T-20261017-31、T-20261018-16、T-20261019-01、T-20261019-07、T-20261019-08 的「限制」都在 DoD 範圍外，維持已做
- ⏸ [低] T-20261019-02：DoD「跨 Agent／機器／手機端門鈴」中，跨機器以同機雙 clone 模擬（跨 Agent 與手機為真實），目前保留已做
- ✅ [低] T-20261018-03、T-20261018-14：DoD 要瀏覽器實跑，原證據無紀錄 → 已實跑並補上紀錄（過程中修掉上述 JSON 導出錯誤）
- ⏸ [低] T-20261018-13 證據寫「38 項測試」，現為 50 項（歷史數字，不影響結論）

## 6. 抽出獨立 repo（2026-10-25）

- ✅ 評估標準：有獨立用途、自己的程式與測試、不依賴 inbox 筆記流程才抽出；屬於某篇文章分析成果的文件與範本留在原處。和待辦任務綁在一起的成果（pstack、Android、WebToApp、Mods、desktop-sense、Space Bunny）一律不動
- ✅ [`SanHsien/health-bank-toolkit`](https://github.com/SanHsien/health-bank-toolkit)：健保存摺解析器、格式規格、PDF 與儀表板提示詞、儀表板範例、測試與 1 篇筆記（T-20261018-13／14），保留 git 歷史；搬移前先修完第 3 節三項待判斷；Ubuntu 與 Windows CI 皆通過（55 項）
- ✅ [`SanHsien/code-as-video-studio`](https://github.com/SanHsien/code-as-video-studio)：節拍網格、網頁素材擷取、分鏡驗收閘門、動效與運鏡字典、Code-as-Video 規範、OpenLibrary 範例與 6 篇筆記（13 項任務），保留 git 歷史；Ubuntu 與 Windows CI 皆通過（31 項）
- ✅ [中] 搬移時實跑發現：`beat_grid.py` 沒有命令列參數（`--help` 會直接跑示範）、`video_asset_capture.py` 的 `--help` 在 Windows 管線輸出亂碼 → 已在新 repo 修正並補測試
- ✅ [中] 同一問題在本 repo 也有：`audit_fullstack_security.py`、`public_apis_indexer.py`、`video_transcript.py` 在參數解析之後才設 UTF-8，`--help` 輸出亂碼；`cli_to_skill.py` 沒有參數解析，把 `--help` 當檔名 → 一律在解析前設 UTF-8，`cli_to_skill` 改用 argparse；新增 `tests/test_cli_help_encoding.py`，每支工具在 cp950 下的 `--help` 必須是 UTF-8
- ✅ [中] `build_index.py --help` 不顯示說明，而是直接重寫 README；`verify_inbox.py --help` 直接跑完整驗證 → 兩支補上參數解析，`--help` 不再有副作用
- ✅ 外部裁判驗證器從 12 支變 10 支：`verify_motion_and_video_specs.py`、`verify_video_storyboard.py` 隨影片工具搬走；`verify_agent_reach_and_data_specs.py` 移除 3 項健保文件檢查（依第 2 節「不再擴充」政策，未帶到新 repo）；`verify_generative_ui_assets.py` 只檢查留下的 4 個 HTML
- ➖ 第 3 節健保工具、第 5 節 T-20261018-13／14 的條目保留作為歷史；後續修改請到 health-bank-toolkit
- ✅ [中] 獨立審查指出：搬移時一併刪掉的「健康存摺儀表板不得含未遮蔽身分證、必須有免責聲明」與「OpenLibrary 示範頁必須實作 `seek(t)`」兩項檢查，新 repo 原本沒有對應 → 已在新 repo 補成一般測試：health-bank-toolkit `tests/test_published_content.py`（公開內容無身分證與手機格式、保留免責聲明）、code-as-video-studio `tests/test_examples.py`（示範頁實作 `seek(t)` 且不用 `Math.random`／`Date.now`，分鏡範例能通過閘門）

## 7. 覆核 Antigravity 交付（`6eb6edd`、`d320a82`，2026-10-26）

標準同第 5 節：DoD 逐字沒達成就不算完成；宣稱「已實測」要能在本機找到痕跡。

修復 commit：ai-inbox `0272f15`（2026-10-26，第一輪）、`b00b93d`（2026-10-26，第二輪：screen_privacy 漏抓）；agent-relay `e298031`、`cc5eff1`（fail-closed 與 CI）、`ab3380c`（降級路徑補 `max_lines`、SPEC 矛盾）。

- ✅ [高] T-20261018-09（Mods）以「官方沒有這個 API、原貼文虛構」關閉，**結論錯誤** → 退回待辦。二進位掃描找的是 `~/.claude/mods/`、`defineMod`，但實際機制透過內建的 `plugin-authoring` 技能：外掛資料夾＋`hooks/hooks.json` 的 `modules`＋`register.tsx`，用 `ui.render` 畫 `AbovePrompt`、`$.state` 存值、支援熱重載（官方型別檔與 `examples/band.tsx` 可證）。掃描結果本身也顯示 `AbovePrompt` 76 筆、`$.state` 15 筆，且關鍵字清單列了 `plugin-authoring` 卻沒回報結果。`docs/claude-code-mods-windows-validation.md` 已加更正。之後依官方機制實作 mod `inbox-band`（`assets/inbox-band-mod/`），終端與桌面 app 皆實測渲染成功、熱重載即時生效且 `$.state` 保留（載入次數 1→2），2026-10-26 結案，紀錄見該文件第 6 節
- ✅ [高] T-20261018-06（截圖隱私規範）標為完成，但 DoD「確保任何 Agent 流程遵循」沒有落地、「測試套件」是呼叫未定義函式的範例碼 → 新增參考實作 `tools/screen_privacy.py` 與 50 項測試；修正正則（漏抓 `github_pat_`、`sk-ant-` 被 `sk-` 吃掉、連線字串漏抓含 s 的帳號、`clinic`／`.pem` 誤擋一般網頁、變數名誤判為密碼）；身分證（含 8／9 開頭居留證）與卡號改為丟棄整張截圖；在本 repo `AGENTS.md` 第 4 節與 Claude 全域路由表加入引用。跨 AI 規則已加入 `SanHsien/agent-assets`（私有） `rules/GLOBAL_RULES.md` 第 12 條（`6327397`，2026-10-26），任務結案
- ✅ [高] T-20261018-18（治理整合）部分達成：AGT 未載入時悄悄降級、危險指令掃描沒執行卻寫「通過」；`0d0655c` 在 GitHub CI 實際失敗 → agent-relay `e298031`／`cc5eff1` 改為 fail-closed 並修 CI（340 項、CI 綠）；Claude 全域 `verification-protocol` 技能補第 5 節（已備份）；文件更正「16 項治理測試」「無外部套件亦能安全運作」等。補齊後維持已做
- ✅ [中] T-20261019-06（Android CLI）：文件寫 44 個檔案，清單只有 42 個；宣稱「無任何殘留」，實際在 `C:\Android` 留下 `.sdk`、`build`、`licenses`（自動接受 SDK 授權）→ 文件與筆記如實更正。殘留未刪除，⏸ 由維護者決定
- ✅ [低] T-20261023-03（WebToApp）：SDK 版本與模擬器記錄時間對得上，實測可信；但 AVD 與 APK 產物事後已刪，無法重驗 → 文件補證據保存狀況，建議下次存 SHA-256 到 `docs/evidence/`
- ➖ T-20261017-32（Space Bunny）以「免費版已下架」關閉：重查 OpenRouter 公開清單（467 個模型）確認只剩付費版，agent-relay 報告也有更新，屬實
- ✅ [中] `d320a82` 圍欄判斷：同一行的 ```` ```x``` ```` 被當成圍欄開頭，後面任務整段消失；未關閉的圍欄也會靜默吞掉任務；引用檢查沒有略過圍欄 → 抽成共用 `fence_step`，依 CommonMark 排除行內反引號，`verify_inbox` 回報未關閉的圍欄，引用檢查也略過圍欄；原測試傳的是預先過濾的文字、測不到 `verify_inbox`，已改傳原文並補邊界測試
- ✅ [低] `task_cli` 換行：檔內只要有一行 CRLF 就整份轉 CRLF → 改為多數決
- ✅ [中] 獨立審查（第二輪）找到 `tools/screen_privacy.py` 仍會放過常見機密：私鑰區塊、Stripe `sk_live_`／`rk_live_`、Slack `xapp-` 沒有規則；規則開頭的 `\b` 在緊貼中文時不成立（Python 把中文算成字元），「金鑰sk-ant-…」「身分證A123456789號」會漏抓；卡號只認 4-4-4-4 加分隔，無分隔與 Amex 漏抓，格式相同的訂單編號反被丟圖；中文「密碼：」不觸發；丟棄原因寫成「敏感關鍵字達門檻」 → 補三條規則、邊界改為英數前後判斷、卡號改 13～19 位數並加 Luhn 檢查、加中文密碼標籤與全形冒號、原因改列命中類別；6 個回歸測試在修正前全部失敗，共 56 項
- ✅ [低] `verification-protocol` 第 5 節：`governance` 是收件端 `dispatch.verify` 的設定、不是寄件端參數；補上 `verification-failed` 與 `skipped`（relay 把 `skipped` 當通過，但那代表沒有閘門，不是證據）。全域路由表的工具路徑改為絕對路徑
- ➖ 審查另稱 `C:\Android\.android\` 是這次測試的殘留：查建立時間為 2024-01-31，只是修改時間被更新，不列入殘留

## 8. 批次實作 26 項待辦（2026-10-26）

標準同第 5 節。產出交 fresh-context 審查員逐條對照 DoD，抽查 12 項外部事實、9 項指令輸出。

- ✅ [中] T-20261026-06：第 5.3 節 MD5 無法重現 → 用第 3.4 節草稿重算更正（連跑兩次一致）
- ✅ [中] T-20261026-28：Antigravity 的 `--kind` 寫成 `antigravity`（合法值是 `agy`）；`herdr status`「真實輸出」少 4 行沒標省略；Grok 讀 AGENTS.md 的規則標「未查證」，官方其實有專頁 → 全部更正
- ✅ [高] T-20261026-30：引用了不存在的「AGENTS.md 互動 HTML 鐵律」當出處（派工說明裡的要求被寫成 repo 規則）→ 改標為文件自己的建議；錯誤章節互引改指 blender-mcp README
- ✅ [低] T-20261026-08：`git-sign-nostr/src/lib.rs` 行號 `:9` → `:6`
- ✅ T-20261026-09 原本不結案（本機缺 MSVC 連結器，`cargo check` exit 101）→ 補裝 C++ 工作負載後重跑：`cargo check` exit 0；`cargo test -p buzz-dev-mcp` 單執行緒 102/102 通過（含 `timeout_fires`）。平行跑的 2 項失敗查明是 buzz 測試搶 `BUZZ_SHELL` 環境變數（`shell::tests` 沒拿 `ENV_MUTEX`）→ buzz `e3561ee`（2026-10-26）改共用 `lock_shell_env()`，預設平行連跑 3 次 102/102

## 9. 第一波派工 12 項（2026-11-02）

共用守則要求事實查一手來源、工具要擋真錯誤；交付一律交未參與實作的審查員實跑。Claude 交付的 9 項審了兩輪、修三次；Antigravity 交付的 3 項（貼圖）修一輪後複審仍未過，改由 Claude 接手。最後一輪由整合者用重現腳本驗證。

- ✅ [高] T-20261028-14：路徑含中文時 icacls 輸出解碼錯誤，權限過寬漏報（假通過）→ 改用 OEM 碼頁，比對不再依賴路徑剝除
- ✅ [中] T-20261028-14：UTF-16 檔整份漏掉；修正後又造成 NUL 填充的 UTF-8 漏報 → 依 BOM 解碼、無 BOM 時去 NUL 後讀
- ✅ [中] T-20261028-02：`--` 註解抹除抓不到、子模組越界看不到、`main` 前進後誤報；修正 merge-base 後又出現參數寫反假綠 → 祖先情況 exit 2
- ✅ [中] T-20261028-06：盲測範本可讀到實驗組、對應表與裁判（實跑確認）→ 每次執行用獨立暫存目錄；路徑錯與空任務 exit 2
- ✅ [低] T-20261028-15：分類函式與表格矛盾、關鍵字用猜的 → 依官方文件的訊息前綴與錯誤碼
- ✅ [高] T-20261031-02：全實心、每格 1 像素的圖能通過 `--strict` 並打包；舊 ZIP 殘留 → 改算可見像素與覆蓋率，不合格不打包
- ✅ [中] T-20261031-01：ZIP 上限寫 20MB（官方 60MB）；無來源的文案與白框標「確認」 → 改正並標明範圍
- 尚未驗證：Linux 實體權限測試由 Ubuntu CI 跑；A/B 腳本只用假 Agent 跑過；非英文 Windows 主體名稱比對不到。

## 10. 判斷不必做而關閉的 49 項（2026-11-02）

維護者授權自行判斷。關閉條件：沒有真實環境可驗證、主題已被既有文件或工具涵蓋、針對未採用的產品。理由逐項寫在各筆記的任務上，筆記本身保留作參考；條件改變時可重開。

## 11. 第二、三波派工 29 項（2026-11-02）

20 項完成、9 項關閉（dan-koe 3 項審查退回後關閉；其餘 6 項是包內子項先前已判斷不做）。每包都交未參與實作的審查員實跑，修正後由整合者用重現腳本驗證才結案。Antigravity 交付的 dan-koe 又出現捏造（拼出的書名、標「已查證」的錯誤歸屬），之後需要查證的工作不再派給它；Codex 兩包因 Windows 沙箱帳戶被鎖定中斷，改由 Claude 完成。

- ✅ [高] T-20261031-27：Agent 與推送同一個 job，Agent 可寫 `.git/hooks` 偷走寫入權杖（實際重現）→ 拆成 agent／publish 兩個 job；之後再指出同 job 引用私鑰仍可能被讀取 → agent job 改用 `GITHUB_TOKEN`，完全不引用 App secret
- ✅ [高] T-20261102-02：hook 參數錯誤回 exit 2，會擋掉使用者每一則提問 → 一律回 1；`usage` 為空物件也算量不到
- ✅ [高] T-20261031-44：會建議擋掉上游刻意保護的 `ToolSearch` 等工具；重複傳同一檔會灌水證據；子 agent 用過的工具被建議擋掉 → 保護名單照上游、去重、自動併入 subagents
- ✅ [中] T-20261028-12：證據為 null 時 hook 放行並寫入「證據：None」→ 只收非空字串，改用 CLAUDE_PROJECT_DIR
- ✅ [中] T-20261031-41：`--min-facts 0` 除以零崩潰；決策因果全丟仍通過 → 量不到回 2，加決策類別門檻
- ✅ [中] T-20261101-10：自檢 grep 抓不到 Markdown 最常見的 `` `curl … | sh` `` 寫法，文件卻說能分辨語境 → 改寫 regex 並照實說明
- ✅ [中] T-20261028-17：前一版評分對空白頁給 8 分（Antigravity 交付）→ 改為真的量測，量不到的文字標未量測
- ✅ [低] T-20261028-08、T-20261028-11、T-20261102-06、T-20261102-03、T-20261028-16：誤判與漏判、結束碼與文件不符、Resolve 指向草稿、章節編號、FFmpeg tag 與 commit 混淆
- ✅ 既有文件 `docs/feedback-desk-vs-agent-relay.md` 的狀態名稱與「硬閘門」說法和上游不符，一併改正
- 尚未驗證：github-apps 的 workflow 未在真實 GitHub Actions 執行（actionlint 尚不認得 `copilot-requests`）；各瀏覽器測試只在本機 Edge 跑，CI 不跑。

## 12. 再移出三組成果（2026-11-02）

判斷標準照 2026-10-25 前例：可以脫離收件匣單獨使用、有自己的工具與測試，而且主題集中的成果才搬；只是研究筆記、外部裁判，或跟其他任務綁在一起的檔案留下。

- 動態設計影格審查（`audit_motion_storyboard.py`）、電影感 AI 影片提示詞與 3 篇筆記，併入既有的 `SanHsien/code-as-video-studio`。
- LINE 16 宮格切圖（`slice_line_stickers.py`）、規格、Skill 範本與筆記，併入既有的 `SanHsien/sticker-forge`。主程式已經能切任意格數，兩邊的差異（4x4 規格、空白與假透明檢查）列在該 repo 的 ROADMAP。
- 工具裁剪、記憶壓縮遺失率、token 哨兵、記憶索引健檢 4 支工具與對應文件、3 篇筆記，新建 `SanHsien/claude-context-audit`。
- 留下不搬：`screen_privacy.py`（全域規則與 agent-assets 第 12 條直接引用本 repo 路徑）；`audit_skills_context_budget.py`（team-dispatch 範本的測試會呼叫它）；shader-hero 與其他網頁展示。
- 引用修正：12 篇留下的筆記改連到新 repo 的網址，已搬走任務的引用比照前例改寫成「已隨筆記移至」；順手修正 openbot 筆記把 Cloudflare 筆記的任務寫成 T-20261031-01、-02 的錯誤（應為 -07～-09）。
- 都用 git-filter-repo 保留原檔歷史。

## 13. 重審 11-04～11-08 已結案任務與近期筆記（2026-11-14）

這 13 項任務由 Antigravity 實作，結案時沒有經過獨立審查。重審分兩組：Codex 兩組審查，加上 Sonnet 筆記審查。結果只有 T-20261107-04 通過；其餘 12 項退回重開（`5db9a75`），另外新增 2 項任務。

修正流程：
- 第一輪：5 包派 Codex，撞到用量上限後由 Claude Sonnet 接手；技能包審計器另交 Fable 重寫；筆記改寫交 Sonnet。
- Opus 最終驗收：原審查的反例全部修好，但它又構造出新的繞過，判「先修」。
- 第二輪：Sonnet 分 4 包修正，整合者重跑 Opus 的重現腳本，確認全部擋下後才結案。

- ✅ [高] T-20261108-04：全域規則第 15 條依賴的 `verify_agent_skill_pack_safety.py` 原本不讀技能包的實際檔案，只做固定子字串比對，`--permission-mode=bypassPermissions`、多一個空白、改用 Tab 都能繞過。→ 改為 `--pack` 實際掃描目錄，argv 等級解析；裸執行回 2，不再印 PASS。
- ✅ [高] T-20261107-01：防火牆採信呼叫自附的雜湊；digest 只綁定 4 個欄位，審批後把 command 換掉仍放行；換一個 receipt_id 就能重送；NTFS ADS 路徑放行。→ 改為綁定整個呼叫、各工具設欄位白名單、記錄已消費的 digest、拒絕含 `:` 的路徑。
- ✅ [高] T-20261104-03：「預算硬熔斷」範本不讀花費，花費 0 元也會解除計費。→ 改照官方範例比對門檻並處理冪等，附 14 項離線測試。
- ✅ [中] T-20261104-02、T-20261107-05：`roles/owner` 漏報；目錄不存在時回 PASS；env、url、X-API-Key 裡的 token 漏報。→ 明列高權限角色、判斷不了就判失敗、比對已知 token 樣式。
- ✅ [中] T-20261108-05：wrangler 檢查漏掉單行 JSON、inline TOML、子目錄、`TOKEN` 鍵、內嵌帳密，以及 `.dev.vars.*`。→ 改用真正的 TOML／JSON 解析器，並遞迴掃描。
- ✅ [中] T-20261108-02：漏檢 command 欄位；空 JSON 回 PASS；跳號、大寫鍵名、巢狀欄位、`max_hops:99`、未知來源都放行。→ 鍵名正規化並遞迴比對、來源改白名單、`max_hops` 上限 8。
- ✅ [中] T-20261107-02、-03：DoD 指令實跑 exit 1；零輸入回 PASS；修補沒有冪等；規格文件的反例被批次轉換改壞。
- ✅ [低] T-20261104-01、T-20261108-01、T-20261108-03：GCP Hard Cap 說法誇大；Threads 解析可能抓到推薦貼文的影片；百分點誤寫成百分比；把「可能取得 rubrics」寫成「答案已洩漏」。
- ✅ 新增 T-20261108-06 `check_external_refs.py`：實跑 94 個連結，沒有捏造或失效的連結。整合者實跑時另外抓到 gh 輸出被當成 cp950 解碼導致崩潰。
- ✅ 新增 T-20261114-04：`verify_inbox` 擋下沒有任務 ID 的待辦核取方塊。最近 7 篇筆記的處置清單原本不會進總表。
- ✅ 28 篇近期筆記依一手來源改寫，修正約 120 處。例如：
  - 404 網址改正
  - 把 Fable 5.2 的促銷誤植成 Duet
  - colibri 的模型 RAM 與延遲數字
  - claude-mem 的雲端同步其實是選用功能
  - 移除私有規則的原文引用和危險旗標範例碼
  - 改寫者另有 6 處與審查結論不同，以一手來源為準；Opus 判斷改寫者 5 處對、1 處錯，錯的那處已修。
- 已知限制（記錄在案，不修）：
  - 防火牆的收據沒有簽章；consumed_digests 只存在單次程序內。
  - 技能包審計器抓不到變數間接、`$(…)` 拼接、編碼混淆、提示詞注入。
  - 雲端稽核不檢查 tokenCreator、secretAccessor 和自訂角色。
  - autoloop 不檢查 `workdir`、`model` 欄位；跳數從 0 起算。
  - autoloop 來源白名單的 local、manual、cron 是本 repo 自訂，上游沒有明文。
- 尚未驗證：真實 Threads 下載與 GPU 轉寫、真實 winreg Run Keys 掃描、Terraform 實際部署。


## 14. agent 安全檢查工具搬出收件匣（2026-11-14）

**為什麼搬**：安全檢查關卡不該放在任何 agent 都會直接推送的收件匣 repo 裡；而且全域規則（第 15 條與 agent-assets 第 12 條）直接依賴這些工具，放在這裡等於讓被檢查的對象有機會改動檢查本身。獨立成 repo 後，改動要走該 repo 自己的審查與測試。

**搬了什麼**：5 支工具與對應測試（共 10 個檔案），加上一份規範文件，新建 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks)，保留原檔 git 歷史。
- `verify_agent_skill_pack_safety`（第三方 Skill／MCP 採納前靜態審計）
- `verify_tool_call_firewall`（工具呼叫防火牆與單次審批收據）
- `verify_cloud_persistence_audit`（持久化後門、MCP 靜態 token 與雲端 Service Account 稽核）
- `audit_oauth_credentials`（本機 OAuth 憑證檔安全審查）
- `screen_privacy`（截圖／OCR 隱私檢查）與 `docs/multimodal-screen-privacy-spec.md`

**留下什麼**：筆記全部留在 ai-inbox，任務勾選狀態不變。`audit_fullstack_security` 留下，因為它是網站專案稽核，不是 agent 本機安全關卡；`verify_autoloop_dispatch_guard` 留下，因為它驗證的是目前不在用的系統規格。

**引用怎麼改**（照 11-02 前例）：
- 筆記：連結改指新 repo 的 blob 網址；已做任務 DoD 欄帶反引號的搬走路徑改成純文字（`verify_inbox` 會檢查反引號路徑是否存在），並在「實作紀錄 / 證據」欄末尾加搬移註記，不改勾選狀態。
- `AGENTS.md`：本機截圖指令改為 `python C:\GitHub\agent-safety-checks\tools\screen_privacy.py ...`，規範改指新 repo；目錄樹刪除 `screen_privacy`；搬移說明補上本批。
- `README.md`：第 0 節表格新增一列，自動產生區塊重產。`ROADMAP.md`：刪除「抽成獨立 repo」那一列（本次已完成）。
- `docs/`、`templates/`：連到被搬走檔案的連結改成新 repo 絕對網址；指令範例改指 `C:\GitHub\agent-safety-checks`。
- 本文件第 1～13 節是歷史紀錄，不改。全域規則（`~/.claude/AGENTS.md`、agent-assets）的路徑由整合者另行處理。

## 15. 繁中詞彙檢查器搬出收件匣（2026-11-19）

**為什麼搬**：它能脫離收件匣單獨使用，有自己的工具與測試（工具 493 行、測試 463 行、39 項），主題集中；維護者其他 repo 也都寫繁中文件，放在收件匣裡別的 repo 用不到。符合第 6、12 節「能單獨用、有工具有測試、主題集中」的標準。

**搬了什麼**：3 個檔案，新建 [`SanHsien/zhtw-vocab-guard`](https://github.com/SanHsien/zhtw-vocab-guard)，保留原檔 git 歷史（9 個 commit）。
- `verify_zhtw_vocab`（工具與對應測試）
- `docs/zhtw-fork-idempotent-sync-spec.md`：主題是「OpenCC 轉換後用詞庫修補並驗冪等」的做法，第 3 節就是這支工具的契約，跟著工具走。

**留下什麼**：
- 筆記全部留下，任務勾選狀態不變。`2026-11-07-willh-doggy8088-answer-me-with-html-zhtw-fork` 的主體是分析第三方 Fork，且含留在本 repo 的 `T-20261107-04`（`render_artifact_html.py --zhtw`）。
- `docs/speak-human-tw-assessment.md` 留下：主體是評估第三方 Skill 的授權與詞表，檢查器只是對照對象；連結改指新 repo。
- `tools/render_artifact_html.py` 留下：`--zhtw` 原本延遲匯入同目錄的檢查器，改成從環境變數 `ZHTW_VOCAB_GUARD_HOME` 或與本 repo 同層的 `zhtw-vocab-guard` 目錄載入；找不到時印出取得方式並回結束碼 2。沒加 `--zhtw` 的輸出不受影響。對應測試在找不到時 skip（CI 沒有那個 repo），另加三項不依賴該 repo 的測試（錯誤訊息、CLI 結束碼、環境變數生效）。

**引用怎麼改**（照第 12、14 節前例）：
- 筆記：連結改指新 repo 的 blob 網址；已做任務「目標範圍」與 DoD 欄帶反引號的搬走路徑改成純文字，並在「實作紀錄 / 證據」欄末尾加搬移註記。未結案的 `T-20261115-17` 的 DoD 指令改成現行路徑。
- `docs/`：五份文件裡 2026-11-15 的驗收紀錄寫的是當時實際執行的指令，照舊保留並加註檢查器已搬走與現行指令；`speak-human-tw-assessment.md` 第 7 節同樣處理。
- `AGENTS.md`：第 1 節補上本批搬移說明與現行檢查指令。`README.md`：第 0 節表格新增一列，自動產生區塊重產。`ROADMAP.md`：「詞彙檢查器：專名保護、支持→支援」那一列移到新 repo 的 ROADMAP。
- 本文件第 1～14 節是歷史紀錄，不改。

**已知影響**：本 repo 的 CI 從來沒有跑過詞彙檢查（只跑單元測試與 `verify_inbox`），這次沒有變；`--zhtw` 的實際修補在 CI 上會 skip，只在本機有 `zhtw-vocab-guard` 時驗到。

## 16. 2026-11-14～11-20 結案任務稽核（2026-11-21）

**範圍**：完成日期落在 2026-11-14～11-20 的 44 項任務，扣除已由筆記與任務 session 當場驗收的 6 項（T-20261119-01～04、T-20261118-01、T-20261120-01），稽核 38 項。證據 commit 沒有 11-20 之後由 Claude Opus 5.5 共同撰寫者，不另外排除。

**方式**：標準同第 5 節，DoD 逐條對照產出檔與證據 commit。工具類實跑測試，並自己構造至少 2 個壞輸入（繞過寫法、空檔、格式錯誤）；文件類抽查關鍵事實對一手來源（GitHub API 讀固定 commit、官方文件頁）。搬到其他 repo 的工具（agent-safety-checks、zhtw-vocab-guard）與交付在其他 repo 的任務（agent-relay、agent-advisor、video-autopilot-kit、code-as-video-studio、`SanHsien/agent-assets`（私有））在該 repo 實跑。

**結果**：通過 31 項；輕缺陷 6 項（5 項本次修掉，1 項在別的 repo、記錄待修）；重缺陷 1 項，退回佔列（已於 `f02e7cc` 修復並重新結案）。

### 16.1 重缺陷（退回，已修復）

- ✅ [高] T-20261108-05（`tools/audit_fullstack_security.py` 的 Wrangler 檢查）：「`.gitignore` 是否忽略 `.dev.vars`」的判斷與 git 實際行為不一致，會把會被提交的機密檔判為已忽略（假綠）。單元測試全綠，三個反例都用 `git check-ignore` 對照：
  - 重現 1：根目錄 `.gitignore` 寫 `/.dev.vars`、`/.dev.vars.*`，專案在子目錄 `app/`（`app/wrangler.toml`、`app/.dev.vars`）。git 不忽略 `app/.dev.vars`（check-ignore exit 1），工具回 0 項。原因：`load_rules` 用 `lstrip("/")` 去掉錨點，錨定規則被當成任何層都適用。
  - 重現 2：根目錄 `.gitignore` 寫 `.dev.vars`，中間層 `a/.gitignore` 寫 `!.dev.vars`，專案在 `a/b/`。git 不忽略 `a/b/.dev.vars`，工具回 0 項。原因：只讀根目錄與專案目錄兩份 `.gitignore`，中間層的否定規則沒讀。
  - 重現 3：`wrangler.toml` 的 `[vars]` 寫 `DB_PASS = "hunter2-prod"`、`AUTH = "Basic …"`，工具回 0 項。鍵名只認 TOKEN／KEY／SECRET／PASSWORD／CREDENTIAL。
  - 建議修法：專案在 git 工作樹內時直接呼叫 `git check-ignore -q --no-index <路徑>` 判斷（探針檔用實際存在的檔名加 `.dev.vars`、`.dev.vars.production`），不在 git 內或 git 不可用時回「無法確認」（判失敗）；自行解析時要逐層讀從根目錄到專案目錄的每一份 `.gitignore`，並保留錨定語意（含 `/` 的規則相對於該 `.gitignore` 所在目錄）。鍵名清單補 `PASS`、`PWD`、`AUTH`、`PRIVATE`、`CERT`、`DSN`。三個重現都要寫成回歸測試，修正前須為紅燈。
  - 處置：任務改回未完成、狀態標「🟡 進行中（2026-11-21 稽核退回）」，原證據保留為「原結案證據（稽核前）」。
  - 修復：`f02e7cc`（2026-11-21）。忽略判定改為逐目錄呼叫 `git check-ignore -v -n --no-index`，不再自行解析 `.gitignore`；重現 1、2、3 都由 0 項變為有報，並寫成回歸測試（修正前紅燈）。修的過程另外補掉四個同類漏洞：檔案已被 git 追蹤（`git add -f` 或規則比檔案晚加）時 `.gitignore` 無效；只靠 `.git/info/exclude` 或個人全域忽略檔忽略，規則不跟著 repo 走；大小寫變體 `.DEV.VARS`（原本掃不到）；子目錄 `.dev.vars.local` 配根目錄錨定規則。不在 git 工作樹內或 git 無法執行時回報「無法確認，未完成稽核」（exit 1）。鍵名補 PASS／PASSWD／PWD／AUTH（依底線與駝峰切成單字後等於或以其結尾）、AUTHORIZATION、DSN、CERT、PRIVATE、PASSPHRASE，只報鍵名不輸出值。已知限制：`AUTH_URL` 這類含 AUTH 單字的一般變數會誤報；`.dev.vars.example` 的內容不掃。任務已重新結案。

### 16.2 輕缺陷

- ✅ [中] T-20261108-01：DoD 第二條要求「實際對本篇 Threads 網址執行並 exit 0」，但 11-14 重修後的證據寫「真實 Threads 下載本輪未重跑」，等於 DoD 未驗證。→ 本次以現行程式實跑 DoD 指令：exit 0、46 秒音訊、CUDA 轉寫，逐字稿內容是本篇影片；證據補在筆記。暫存檔已刪。
- ✅ [中] T-20261114-04（`verify_inbox` 缺 ID 待辦檢查）：只抓 `- [ ] ` 開頭，改用 `* [ ]`、`+ [ ]`、`1. [ ]` 或縮排 1～3 格，Markdown 一樣畫成待辦，總表卻讀不到，檢查也不報。「看起來像任務但格式不符」的檢查同樣只認 `- `。→ 兩項檢查改用同一個頂層核取方塊前綴（CommonMark 頂層清單、最多 3 格縮排）；現有筆記沒有這類寫法，不新增誤報；補 2 項測試。
- ✅ [低] T-20261108-02（`verify_autoloop_dispatch_guard.py`）：Worker 工具名正規化只去頭尾空白，`agent-autoloop  answer`（兩個空白）、`agent-autoloop<Tab>answer` 能繞過自審工具檢查，但 shell 會把它們當成同一個指令。→ `norm()` 把連續空白（含 Tab、全形空白）併成一格；補 3 個子測試。
- ✅ [低] T-20261018-19（`verify_pstack_and_fullstack_specs.py`）：未標註 SpaceX 的檢查只比對 `spacex` 子字串，寫成 `Space X`、`Space-X`、全形就放行。→ 先 NFKC 再用允許空白／連字號的樣式比對，英文字母邊界避免誤擋 `workspace X`；補測試。上游 playbook 清單 2026-11-21 以 GitHub API 重列，仍與工具內 22 個檔名一致。
- ✅ [低] T-20261108-06（`check_external_refs.py`）：只收 `https://github.com/`，`http://github.com/`、`https://www.github.com/` 的連結被靜默略過，失效也不報。→ 兩種寫法都收並正規化；補測試。現有筆記沒有這類連結，離線總數不變（146）。
- ✅ [中] T-20261107-05（MCP 設定憑證檢查，工具已移至 `SanHsien/agent-safety-checks`）：2026-11-21 已在該 repo 修好：實際檢查在 `verify_cloud_persistence_audit.py`，`--api-key=` 等寫法修在 `022d23f`（C-3），`--header X-Api-Key:…`、`-H`、`--header=名稱:值` 修在 `79b2788`（C-8），各附反例測試；詳見該 repo 的 REVIEW.md。原紀錄：DoD 範圍內的 Bearer 與 `ya29.` 都擋得住，但 args 裡的一般 API key 不報：`["mcp-remote", "https://…", "--header", "X-Api-Key:<32 位 hex>"]` 與 `["server.js", "--api-key=<32 位 hex>"]` 都回 exit 0。`mcp-remote --header` 是 Claude Desktop 傳標頭最常見的寫法。headers／env 的敏感鍵名檢查沒有套到 args。→ 不在本 repo 修（工具已搬走）；建議在該 repo 對 args 補「`--<敏感名>=值`、`--header <敏感名>:值`、旗標後一個參數為值」三種寫法，先補反例測試。不退回本任務。

### 16.3 通過（抽查重點）

- 工具：T-20261104-02、T-20261107-01、T-20261108-04（agent-safety-checks 335 項測試綠；自擬的跳出 ADS、反斜線穿越、換 receipt 重送、換內容、`--dangerously-skip-permissions`、`defaultMode: bypassPermissions`、`iwr | iex` 皆被擋，不存在的目錄回 2）；T-20261107-02、-06（zhtw-vocab-guard 39 項綠；行內反引號、圍欄、「數位轉型」反例不動，修補冪等，空檔與非 UTF-8 回 2）；T-20261104-03（範本內的熔斷函式由測試直接執行，bool、NaN、負值成本被拒）；T-20261115-20（2330 項斷言綠；自擬兩個改壞的腳本——查詢字串接 `Disable-ScheduledTask`、呼叫 `Registry::SetValue`——都被測試擋下）；T-20261114-05（agent-relay 487 項測試綠；重複代號、全形 `Ａ`、尾端空白的推薦、單一選項、含零寬字元的代號都被拒）；T-20261115-05（agent-advisor dev_check 通過；自擬兩個契約改壞——加一句「只剩 needs_validation 可回 ship」、把「blocks ship」改成「不擋 ship」——都讓測試變紅）；T-20261115-11（video-autopilot-kit 23 項含真實 ffmpeg 9.1 合成全綠；空音訊回錯、`--fps 0` 回錯、輸出已存在時回 1 且原檔不動。註：本機 PATH 仍指向已被升級移除的 ffmpeg 9.0.2 目錄，直接跑會 skip 8 項並標「DoD NOT verified」，屬環境問題）；T-20261115-12、-19（各 repo 測試綠；pr-demo 的隱私檢查只看 DOM 文字，canvas、`data:` 圖片內的字看不到，VALIDATION.md 已寫明）。
- 文件（每項抽查 1～3 個一手事實，全部相符）：T-20261026-35（block/buzz #2698、#2459、#2265、#2388 仍開啟，PR #2703 已關未合併）；T-20261026-36（四個 repo 星數量級、grill-me 157 bytes、VoltAgent 4 個檔案）；T-20261104-01；T-20261107-03（上游 sync.sh 在固定 SHA 的 `checkout -B`、`.base-sha`）；T-20261108-03（README 的 11.8 個百分點與 Web access 段落）；T-20261108-07（官方頁原文「Each advisor call processes the full transcript anew」、顧問模型費率、沒有限制次數的設定；agent-advisor `5ab3b22` 警語在）；T-20261114-01（官方頁 Terra 35–285、Sol 15–160、credits 25／1.25／125 對 50／2.5／250、Fast 2.5x／2x、「limits are unchanged」）；T-20261114-03（表格數字與 `results.json` 一致）；T-20261115-06（SKILL.md「`full`: exceptional only」）；T-20261115-10（plugin 規範只允許實體商品、不得加「Plugin」後綴）；T-20261115-04（SKILL.md 第 123 行 quick 6／standard 7 的保留數）；T-20261115-17（pii-guard 0.2.0、MIT、`enhanced_audit.py` win32 回 `LOCAL_MODEL_UNVERIFIED`、固定 127.0.0.1）；T-20261115-15（db52e28 為 1.0.6、Stop hook 註冊、CI 只有 ubuntu）；T-20261115-14（固定 commit 的 MIT）；T-20261115-01（Pi `prepare: husky`）；T-20261115-16（speak-human-tw MIT、claude-code-resources 為 CC BY-NC-SA 4.0）；T-20261115-03（LogoLoom `npx -y vtracer-cli` 備援與字串拼接 `execSync`）；T-20261115-18、-21（公開版只寫抽象結論，私有報告 `2955bab` 存在）。

修復 commit：`d4a14f6`（2026-11-21，16.2 的 5 項 ✅ 修正、T-20261108-05 退回、本節）。

## 2026-11-21 文件稽核後重做

2026-11-21 的文件稽核發現五個已結案任務沒達到 DoD（文件裡當天已加更正註記，但缺的東西沒補）。2026-11-22 逐項補做，本節共 5 項（T-20261019-05、T-20261017-07、T-20261020-01、T-20261025-09、T-20261019-10），都達成 DoD，任務維持 `[x]`，各筆記的證據已補重做紀錄；各項沒驗到的範圍寫在該項的「限制」。修復 commit：`d1d2293`（2026-11-22）。

- ✅ [高] T-20261019-05（`docs/android-official-skills-anti-hallucination.md`）：DoD 要「觸發情境與輸入輸出契約」，原文件只有職責摘要；Compose 一節不是官方內容。
  - 重做：以 GitHub API 讀 `android/skills` commit `c72942584fff970dac86ced78b367fce0c441e52`（2026-11-15）全部 37 個 skill 主檔的 frontmatter 與正文，新增 1.1 節契約表（37 列，三欄：觸發情境、輸入／前置條件、輸出／完成判準）。第 2 節改成 2.1 官方 `migrate-xml-views-to-jetpack-compose` 的 10 個步驟與參考檔路徑、2.2 其他官方 skill 的 Compose 遷移部分、2.3 本 repo 延伸（標明非官方）。文件引用的 11 個上游路徑都對過該 commit 的檔案樹。
  - 驗證器（只加強）：`tools/verify_re_and_android_specs.py` 新增契約表檢查：編號 C1～C37 不重複、逐一對上盤點表的 skill 名稱、三欄不可空、須註明上游 commit。先寫 4 個會紅的測試（2 失敗、2 錯誤）再實作；`tests/test_verify_re_and_android_specs.py` 17 項通過。
  - 限制：只讀各 skill 的主檔，`references/` 子檔沒有逐一讀；官方沒有統一的輸入／輸出欄位，契約表是從正文的前置條件、驗證、檢查清單段落整理的，文件已寫明。
  - 順帶發現：官方該 skill 主檔的摘要清單與詳細步驟，第 8、9 步順序相反（文件已註明以詳細步驟為準）。
- ✅ [高] T-20261017-07（`docs/claude-plugins-official-review.md`）：DoD 要「實測指令輸出」，原文件第 5 節寫「示意，未於本 repo 實測」。
  - 重做：把 `CLAUDE_CONFIG_DIR` 指到全新的暫存目錄，在 Claude Code 2.1.327（Windows 11 原生）實際執行 `claude plugin marketplace add anthropics/claude-plugins-official`、三個 `install`（`security-guidance` 2.0.21、`skill-creator`、`pr-review-toolkit` 1.0.1）、`list`、三個 `details`、兩個 `validate`，結束碼全為 0，輸出去識別後貼入第 5 節取代示意段。本機 `installed_plugins.json`、`known_marketplaces.json`、`settings.json` 的 SHA-256 前後相同。
  - 實測發現：`skill-creator` 的 `quick_validate.py` 在繁中 Windows（預設編碼 cp950）讀含非 ASCII 字元的 SKILL.md 會 `UnicodeDecodeError`，連外掛自己的 SKILL.md 都過不了，加 `python -X utf8` 才回 `Skill is valid!`；腳本需要 PyYAML，原文件寫的「stdlib 腳本」已更正。
  - 限制：沒有在互動 session 載入外掛，hook（`security-guidance` 的 SessionStart 會跑 `ensure_agent_sdk.py`）與 agent、`/review-pr` 的實際執行未測；其餘 5 個推薦外掛未安裝實測。文件第 5 節開頭已寫明。
- ✅ [中] T-20261020-01（`docs/free-public-apis.md`、`tools/public_apis_indexer.py`）：索引停在 2026-10 快照（462 筆／42 類），來源已變。
  - 重做：索引工具新增來源快照（自動查來源 README 所在 repo 的 HEAD commit 與日期，來源檔有未提交修改就不記；也可用 `--snapshot-commit`、`--snapshot-date` 指定），手冊開頭固定寫出快照 commit、日期與「三欄為投稿者自填」提醒。從 `SanHsien/public-apis` commit `a4ba55a58aad299676d06ae4c0bfbe7ca967df3c`（2026-11-21）重產：583 筆／43 類。重測 Open-Meteo、PokéAPI、Open Library 三個端點，皆 HTTP 200 且回傳有效 JSON。
  - 順帶修掉的兩個既有問題：預設輸出把篩選條件寫成小寫（`Auth: no`，與驗證器要的 `Auth: No` 不符，代表舊版產出後有人手改過）；Windows 上輸出 CRLF 換行。各補一個測試或改為固定 LF。
- ✅ [中] T-20261025-09（`tools/verify_agent_reach_and_data_specs.py`）：把 462／42 寫成固定值，索引一重產就紅。
  - 重做（只加強）：拿掉固定值，改成從文件內容對帳：宣告筆數＝表格列數、宣告分類數＝實際分類數、目錄每個分類的筆數＝該分類實際列數（舊版只比加總）、分類數不低於任務 DoD 的 10 類、須有來源快照行（40 位 commit 與兩個日期）。新增 `--public-apis-source <README>`，用索引工具同一套解析逐筆對帳。
  - 測試：先寫會紅的測試（新增 5 項、改 1 項；改前 6 失敗 2 錯誤），實作後 `tests/test_verify_agent_reach_and_data_specs.py` 12 項、`tests/test_public_apis_indexer.py` 14 項通過。舊的 462 筆索引餵給新驗證器會被擋（缺來源快照）；對新來源逐筆對帳報出 18 筆已不在來源、139 筆缺漏。
  - 註：第二批稽核者在索引檔寫的「驗證器把 462／42 寫成固定值，所以沒重產」註記已隨重產移除，檔頭改為現況（快照 commit、日期、583 筆／43 類）。兩則筆記的原結案證據仍寫 462／42（當時的事實，保留不改），後面接著 2026-11-22 的重做紀錄；README 任務表是 `build_index.py` 的產生區塊，由整合者重產。
- ✅ [高] T-20261019-10（`docs/reverse-engineering-pipeline-spec.md`）：DoD 要「選定一個開源應用，從操控→逆向→重造完整走通」，原文件第 3 節是虛構的封閉 Electron 轉檔軟體，用的 `cli-anything probe`、`asar_extract`、`js_beautify`、`rea_unpack_asar` 上游都沒有。
  - 重做（2026-11-22）：對象改為 MIT 授權的 Electron 預設應用（npm `electron@45.4.1` 發行檔裡上游自己打包的 `default_app.asar`），在隔離目錄實際走通。操控：應用自己的命令列旗標，加 `playwright-core@1.65.1` 的 `_electron` 讀視窗 DOM 文字（不截圖）。逆向：`@electron/asar@4.3.2` 的 `list`／`extract`，`rea-agents@6.8.0 analyze-javascript-application`（exit 0，62 節點／74 邊，視窗、preload、IPC 頻道與解包後程式相符），人工閱讀 `main.js` 整理出 11 條命令列分派規格。重造：Python 標準函式庫重寫分派邏輯，30 組參數各自實跑原版 `electron.exe` 逐案比對 stdout、stderr、結束碼，30/30 一致；把重寫版改壞一處，比對變紅（3/4，exit 1）。
  - 文件：第 1～3 節改寫成實測紀錄，不存在的指令與工具名、虛構範例與 `tools/media_watermark.py` 從正文移除；2026-11-21 的更正註記保留並補第 5 點。工具矩陣改成實際用到的工具，CLI-Anything 改標「選用（未使用、未實測）」。
  - 限制（文件 3.4 已寫明）：分析與重寫是同一個 agent，不是嚴格的無菌室；對象沒有壓縮、混淆與網路行為，這兩種能力沒驗到；只在 Windows 跑；載入網址／`.html`、錯誤對話框等會開視窗的分支只做分類沒有實跑；CLI-Anything 沒有用到，REA 用的是命令列不是 MCP。本機的 `C:\GitHub\rea` 沒有建置產物（`dist/` 不存在），改從 npm 裝同版號到沙盒。DoD 的「人工審閱責任劃分」需要維護者過目，agent 無法代為宣稱。
  - 實測發現：`electron --help` 會印說明但不結束——`--help` 不是預設應用認得的旗標，被當成不認得的旗標略過後走到開預設視窗那一支。Electron 預設把使用者資料寫到沙盒外的 `%APPDATA%\Electron`，之後要加 `--user-data-dir`（已實測有效，文件 3.1 已寫）。
  - 驗證器：沒有改 `tools/verify_re_and_android_specs.py`，改寫後原有檢查照過。

## 17. 新筆記獨立審查管線（2026-11-21～22）

- **範圍**：`tools/review_ledger.py`、`tools/review_pipeline.py`、`tools/verify_inbox.py` 的審查檢查、`tools/task_cli.py` 的鎖、`reviews/`、`docs/review-pipeline-plan.md`、`docs/source-review-sop.md` 第 6 節、`AGENTS.md` 流程 C。
- **方式**：主 session 設計並驗收，Sonnet 子 agent 實作修正；三輪未參與的 Opus 以攻擊者角度覆核（在複本實跑，試著讓沒審過的筆記通過驗證器），另以 Codex（GPT-6.1 Sol）實跑一次審查驗證管線。

### 設計決策

- ✅ **審查紀錄放 `reviews/`，不放筆記 frontmatter**：內容雜湊才能涵蓋整篇筆記；任務狀態（勾選框、認領／結案寫的單行欄位）不算進雜湊，`task_cli` 操作不會讓審查失效。
- ✅ **舊筆記用內容雜湊凍結免審，不用日期切分**：檔名日期是作者自己填的，日期切分等於可以把新筆記寫成舊日期繞過。基準檔的雜湊釘在程式常數，不能悄悄加入新筆記。
- ✅ **新筆記可以先提交、狀態是待審**：README 標 ⏳、任務不能認領或結案、7 天內沒審完驗證失敗。直接擋提交會讓管線沒有東西可審。
- ✅ **審查清單只有一份**：審查指示從 `docs/source-review-sop.md` 的標記區段擷取，SOP 改了指示就跟著變。
- ✅ **審查者讀不到的不算筆記的錯**：實跑時 Codex 打不開原頁就把作者的 `full` 下修；改成審查者放棄該範圍，由 Chrome 道補審。
- ✅ **審查被驗收**：下修 `full`、一次 ≥2 處更正、審查者不是強模型、或抽查抽中（由第一位審查者的身分決定，作者選不了），都要強模型在現行內容上覆核全部範圍。
- ✅ **不重用 agent-relay 的 Codex 工人**：它關閉網路，做不了網頁查證；改用 SOP 已驗證的 `codex --search exec -s read-only`。
- ✅ **自動提交只在管線自己的專用工作樹**：不碰任何人的工作目錄，只提交這次的紀錄、報告與 README。
- ➖ **不做簽章**：能推 main 的 agent 都拿得到本機金鑰（見 ROADMAP 刻意不做）。

### 覆核發現與修復

- ✅ 第一輪 13 項（`e1b5508` 於 rebase 前的編號；合併後見 git log「round-1」）：只改紀錄的 verdict 就能翻成 pass、假身分一行指令自審、session 縮寫躲過自審比對、待審任務可手動結案、謊報作者聲明躲覆核、audit 只審一個範圍、補審被要求修改的舊筆記仍免審、逾期筆記讓審查結果提交不進去、`--commit` 會動到別人的工作目錄、雜湊正規化可藏內容等。
- ✅ 第二輪 8 項（git log「round-2」）：`human`／`hermes` 身分沒有檢查、雜湊算法改版讓既有紀錄靜默失效（加 `HASH_VERSION` 與固定測試釘住）、同名欄位行可重複藏內容、只追加檢查在 CI 不起作用、Chrome 道照文件操作會被擋等。
- ✅ 第三輪 9 項（git log「round-3」）：測試寫死日期（合併後第一篇新筆記就會讓 CI 變紅）、force-push 後 CI 基準抓不到被默默略過、兩道同時入帳後到的被丟掉、有紀錄的筆記無法移出、舊筆記補審結論被忽略等。
- ✅ 第四輪 5 項（git log「round-4」）：模擬合併後的日常操作，抓到 `task_cli complete` 會讓已審筆記默默失效又卡死收尾（任務帶非範本的證據行）、另一個測試對全部筆記斷言會讓任何人寫的非範本佔位擋住全 repo；另修 PR 事件的 CI 基準、報告必須恰好被一筆紀錄引用、cron 動工作樹前一律檢查。
- ✅ 第五輪（合併前）判 ship：沒有高／中嚴重度問題；模擬 85 個未完成任務的認領／結案／關閉，83 個照常放行，被擋的 `T-20261023-01`（之後已由別的 session 結案）與 `T-20261017-32` 理由合理。合併前順手補 3 條低嚴重度加固（git log「pre-merge hardening」）：已關閉任務的錯誤訊息改指向關閉理由、同一任務重複欄位報錯、受管筆記的狀態欄只收 task_cli 寫出的格式。
- ✅ 管線實跑：Codex 道 `run` 對一篇筆記實際派審、從事件紀錄取出報告並入帳（結論要求修改 5 處）。那筆紀錄是舊雜湊算法算的，算法定版前已從分支移除，合併後由管線重審。
- ⏸ `main` 沒有分支保護：force-push 現在會讓 CI 報錯而不是放行；要不要在 GitHub 開分支保護由維護者決定（ROADMAP）。

### 已知極限（照實記錄，見規劃第 4 節）

- 防的是疏忽與自我放行，不是蓄意偽造：手寫整份假報告與假紀錄、冒用別的 session UUID 仍做得到，會在 git 歷史留痕。
- Claude 的模型名是自報的。
- 關閉理由與已完成任務的單行證據不算進雜湊。
- `revised_at` 可以重置寬限；待審期間任務鎖住、README 標 ⏳、佇列持續派審。

## 18. 三篇筆記 fix 道修正（2026-11-25）

- **修復版本**：`48f9f93`（2026-11-25）。既有審查報告與紀錄未修改，本節只記修正結果，不代替獨立放行。
- **Gemini Skills**（[來源審查](reviews/reports/2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval/2026-11-25-04-review-claude.md)，3 處）：直連原文及 7 張公開圖片，確認原文只列 Gemini／Claude／ChatGPT；Antigravity 改註 repo 自行延伸，並同步 `docs/cross-platform-skill-spec.md` 的來源邊界。圖 5 改為成功回覆（失敗畫面在圖 4），圖 6 改為裝飾插畫，補計封面，圖片數改 7。
- **Gemini Tool Retrieval**（[覆核報告](reviews/reports/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval/2026-11-25-07-audit-claude.md)，1 處）：附圖改為 X 連結預覽卡，移除縮圖尺寸與傳輸格式；公開原圖已直連核對，Facebook 登入後頁面呈現與 0 則留言依報告，未自行核對。另修正「贴文／迁移」為「貼文／遷移」。`docs/gemini-tool-retrieval-and-mcp-spec.md` 沒有上述圖片敘述，未修改；未以檔案存在為由結案任務。
- **Polycam／Home Assistant**（[來源審查](reviews/reports/2026-11-24-gonzalomelov-polycam-threejs-home-assistant-3d-dashboard/2026-11-25-01-review-claude.md)，3 處）：依報告補 John Perrone 回饋，回覆數改 2、`source_review` 改 `full`、媒體計數依報告改 1（影片 1 部、靜態圖 0 張），更新來源備註。兩則登入後留言依報告，未自行核對。直連公開影片核對 00:01／00:04／00:26，修正 Overview → Home 空白載入時序與 `WiZ 824512`，省略區域網路 IP。報告列的 `Balcony` 不採用：00:01 實際顯示 `Barbecue`。
- 三篇皆追加本輪完整 session 身分與 `revised_at: 2026-11-25`；同步來源盤點日期及 `ROADMAP.md` 的補讀範圍。再審由 ROADMAP 既有審查項目追蹤。

## 19. 兩篇筆記 fix 道修正（2026-11-25，Codex 道審查）

- **修復版本**：`683d947`（2026-11-25）。既有審查報告與紀錄未修改，本節只記修正結果，不代替獨立放行。
- **Claude 17 招**（[審查報告](reviews/reports/2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts/2026-11-25-09-review-codex.md)，1 處）：「編輯原提問建立分支」補上介面限制，Chat／Cowork 新整合介面目前不支援從較早節點分支，改整理已確認資訊另開對話；同步修正 `docs/agent-memory-and-prompting-best-practices.md` 第 2 節流程與第 2.1 節策略表，不宣稱效果優於後續糾正。
- **Google AI Pro 八工具**（[審查報告](reviews/reports/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval/2026-11-25-05-review-codex.md)，1 處）：工具矩陣前註明操作難度星等是筆記作者主觀評估；`docs/google-ai-pro-ecosystem-and-credit-routing.md` 兩處 API 計費改為依模型與功能區分計價單位。

## 20. Craft Anything 與 Polycam 來源退修（2026-11-26）

- **修復版本**：`e69b9fc`（2026-11-26）。兩篇各自排入獨立再審。
- **Craft Anything**（[來源審查](reviews/reports/2026-11-25-aiposthub-craft-anything-rust-cleanroom-rebuild/2026-11-26-01-review-claude.md)，4 處）：移除 Meta AI 回覆所衍生的實測及官方政策聲稱，補上漏記的提問及兩則引用。貼文計數 7，登入後可見的 6 則串內回覆均由審查者讀完，引用另計。
- **Polycam／Home Assistant**（[來源再審](reviews/reports/2026-11-24-gonzalomelov-polycam-threejs-home-assistant-3d-dashboard/2026-11-26-02-review-claude.md)，1 處）：補記 Polycam 官方引用，註明該引用未提供技術驗證。登入後可見內容依各篇 Chrome 審查報告。

## 21. 二十六篇筆記 fix 道修正（2026-11-28～29，Codex 道審查）

- **修復版本**：`914ab4c`（2026-11-28～29）。既有審查報告與紀錄未修改，本節只記修正結果，不代替獨立放行；全數 26 篇內容雜湊更新後已排回獨立再審（`review_pipeline.py queue --lane fix` 清零）。
- **含待辦任務之 12 篇筆記（並同步修正關聯產出檔）**：
  - **UN System Data Commons**（1 處）：區分 `datacommons-mcp` 預設查詢 `datacommons.org`（須 `DC_API_KEY`）與自訂 UN 實例額外環境變數設定，標明 UN 端點尚未完成接入驗證。
  - **Papercuts 踩坑日誌**（1 處）：標題與正文移除「零常駐 Token」，改寫為日誌按需載入、常駐保留 2 行短指令（仍占上下文且屬提示約定），並提醒勿用 `@` 匯入以免隨規則展開載入。
  - **Google AQuA**（1 處）：明寫首輪與修正後之 32 次會話皆為四組腳本化旅客旅程的受控重放（1,583 個 spans），非真實線上生產流量採樣。
  - **CubeLV 交件卡**（1 處）：將 `欄位 + 比法 + 值` 零推論延遲改標為自建系統在固定已驗證 schema 下的設計建議；CubeLV 底層執行路徑、延遲與成本列為未查證。
  - **PR 意圖漂移提示詞**（2 處）：白話時序敘事標為設計推論／尚未實測（須核對程式碼與測試）；行內粗體改為方便定位已辨識偏離（不保證零漏報）。
  - **Claude Install as app**（2 處）：補列官方排除不可安裝類型（Docs／Slides／Sheets 等範本產物、舊版與 Cowork live artifacts）；補上外站動態載入程式碼變更不觸發重授權之例外。
  - **Claude Marketplace**（2 處）：補明 `Buy with your commit` 現為有限預覽且限合資格組織與產品；`verify_agent_skill_pack_safety.py` 改指 `SanHsien/agent-safety-checks`。
  - **Google Procedural Graphs**（5 處）：更正三個文字屬性配置於邊、配對失敗回退全圖、拆開最終測試集 85% 存活率與第 2 輪驗證集（80% 存活）月均全部工具呼叫 `17.23 → 3.08`、限縮與 `Harness²` 負向經驗比較、官方倉庫狀態改列截至查核日未見連結。
  - **李廠長 4 個 AI 員工**（3 處）：區分唯讀取信／對話擬稿與寫入草稿箱（`gmail.compose` 同時含寄信權限）；補 Meta Muse 官方免費日常額度更正；跨模型分歧改標為作者經驗建議（一致不作放行證據）。
  - **Polycam／Home Assistant**（3 處）：`wesbos/3d-model-anything` 改註程式碼與技能採 MIT、展示素材依 `ASSETS-LICENSE.md`；`Raycaster` 改列可能實作方案（未查證）；一頁規格書內容標為未公開／本筆記建議。
  - **Gemini Notebook 學術指南**（6 處）：單源上限改為 `500,000 words`；Samaan (2026) 標示預印本且 `165.1` 人時為基準推估；資料保障補入合資格 Google Cloud 方案；單本篇數標為作者經驗建議；無文字層掃描 PDF 標為作者回報待驗證；`13%` 幻覺率補齊 2025 年新聞語料 `2/15` 回答分母與實驗條件。
  - **Jev 六天開源生態**（5 處＋`task_impact` 2 處）：遊戲展示逐案區分模擬器 RAM、`jev-drone` 深度分割與 `OneVOneJev` 伺服器 JSON；`jev-trader` 區分 `chainId 143`、`dryRun` 模擬與實盤條件；`prism-liquidity-agent` 區分訊號層與 `paper`/`live` 執行層；`fast-jev-compaction` 改稱不改寫文字之選擇性剪枝（工具結果 300 字元截斷／整對刪除仍有流失風險）；`jev-curate` 補註 `23.9 rows/sec` 本機單節點模擬條件。同步修正 [`docs/system-one-decision-model-landscape.md`](docs/system-one-decision-model-landscape.md) 第 34、60、82 行之延遲與 `jev-voice-browser` 單次請求耗時表述。
- **已歸檔（`archived`）之 14 篇筆記**：逐篇依 Codex 審查報告完成證據分級、二手來源歸屬、實驗條件與範圍限縮（含 `darkschen` Google Drive 750GB 合併上傳／複製條款與本機模型僅完成完整性校驗尚未跑推論、`brayden-chen`、`cultiwise` 個人版 MCP 讀取能力與企業版音訊 API 區分、`lingdu`、`aiarttw` Suno 文字引導與 MIDI Create 方案條件、`charliermarsh` Pro 100 訂閱與 Claude Ultra 多元資格、`comfyui-seedance` 五時間點取樣範圍、`guijilab` 影片轉述費率與條件式試算、`lingtalkai`、`nicekate` 兩篇、`threads-animated-website` 移除不存在之 `inspect.mjs`、`vvsvs-cinematique` 歷史觀察標記、`ai-practitioners` 二手案例歸屬）。

## 22. 十篇筆記 fix 道修正（2026-11-29，Codex 道審查）

- **修復版本**：`178351e`（2026-11-29）。既有審查報告與紀錄未修改，本節只記修正結果，不代替獨立放行；全數 10 篇已排回獨立再審。
- **含待辦任務之 4 篇筆記**：
  - **GPT-6 Astra 規則調優**（2 處）：description 改為簡短交代技能用途與明確觸發條件；跨模型（含 Flash）跳步／越界風險改標為本庫風險評估（待實測），保留硬安全閘門列為本庫政策。
  - **四個 Claude 外掛與 SkillSpector**（1 處）：Cloudflare security-audit-skill #144 改標為第三方回報者認為可能誤報、本庫未執行 SkillSpector 重現。
  - **Anthropic 五大官方倉庫**（1 處）：分開列出 claude-code-playground（非最佳實踐標準、無支援保證）與 launch-your-agent（參考實作、不維護、教學模式較耗 Token）各自的 README 聲明，跨倉採納判斷另標分析者評估。
  - **Claude＋Blender＋Edimakor MV**（2 處）：區分歌曲 MV 與 Blender 兩條路徑，完整端到端耗時標為未量測；灰盒影片＋角色資料卡移植改標為待驗證方向（限支援影片與圖片共同參考之模型）。
- **已歸檔（`archived`）之 6 篇筆記**：
  - **Codex Plus 額度自動喚醒**（3 處）：區分 codex queue 排入與 --resume 續跑語義；既有元件標為候選整合方案（尚未串聯部署）；原工具送訊機制標為未查證。
  - **AstrBot 多平台 IM 框架**（2 處）：CLI 適配器支援度限縮為公開 README 未列、未掃全庫固定 commit 原始碼與市集插件；首選框架改標為作者建議候選。
  - **10 款無審查地端模型**（2 處）：測速標為社群二手實測、首選與品質排序標為貼文作者主觀意見；第 4 節結案限縮為權重下載與 SHA-256 校驗完成，本機引擎載入與推論尚未驗證。
  - **現代主義雜誌拼貼提示詞**（3 處）：穩定可複現性標為尚未受控驗證、油膩畫風標為個別網友主觀回饋、濁色成因標為分析者假說（原留言待 Chrome 道補讀）。
  - **Claude 四動畫框架對比**（1 處）：補齊 Motion Canvas、Three.js、Blender 官方來源、架構特點與安裝指引，第一欄 Python 具體套件標為未查證。
  - **AI 自動賺錢實況討論**（3 處）：限縮為可見 25/101 則樣本之分析者歸納；各案例改列網友自述／展示（實際獲利未查證）；社群海巡服務改為附官方條款之條件式風險評估。
- **Craft Anything 補充退修**（`044c8f9`，2026-11-29，[Codex 審查](reviews/reports/2026-11-25-aiposthub-craft-anything-rust-cleanroom-rebuild/2026-11-29-02-review-codex.md)，1 處）：對照 docs/reverse-engineering-pipeline-spec.md 第 3.4 節，將既有 REA 實測改述為「功能重寫與比對實測（同一 Agent／對話完成，未達嚴格 Cleanroom 角色與脈絡隔離）」。
- **PHP2Shell 與 XAMPP 加固退修**（`627268d`，2026-11-29，[Codex 審查](reviews/reports/2026-11-25-openai-php2shell-checker-xampp-hardening/2026-11-29-01-review-codex.md)，5 處＋`task_impact` 1 處）：更正 CVE-2026-109619 根因為跨請求殘留全域狀態生命週期（關閉上傳進度僅降單一路徑暴露）、CVE-2026-109618 取消記憶體上限仍存底層配置失敗觸及漏洞之殘餘風險、URL 三態與發行版回補之區別、`C:\xampp\phpMyAdmin` 預設本機限制路徑、以及 `allow_url_fopen` 屬遠端資源存取而非版本洩漏；同步更新 [docs/xampp-php2shell-hardening-checklist.md](docs/xampp-php2shell-hardening-checklist.md) 第 1.2、2.1、2.2 節。

## 23. 四篇筆記 fix 道修正（2026-12-01，Chrome 道審查）

- **修復方式**：由 Antigravity 修正，派工方對照審查報告驗收後提交。既有審查報告與紀錄未修改，本節只記修正結果，不代替獨立放行；4 篇都要再審。
- **Darkschen 開源模型備份**（`5481223`，2026-12-01，[來源複審](reviews/reports/2026-11-16-darkschen-open-weights-google-drive-backup/2026-12-01-05-review-claude.md)，3 處）：冷備份的說法改標為本筆記判斷；ModelScope 拿掉「鏡像」，標為網友說法、未查證；備份經驗改為迷你電腦空間不足，不再歸給尚未到貨的 Mac Studio。
- **Gemini Tool Retrieval**（`cd0ffde`，2026-12-01，[覆核報告](reviews/reports/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval/2026-11-30-10-audit-claude.md)，3 處＋task_impact 1 處）：更正貼文已提到預覽階段；區分伺服器端檢索（預設）與客戶端檢索，同步更新 `docs/gemini-tool-retrieval-and-mcp-spec.md`；刪除「目前多數既有串接」的無出處說法。
  - 修訂驗收時另外改了 3 點：「同名工具」改為「名稱相似的工具」；客戶端檢索只寫官方範例的 Schema 回傳方式，不推論之後各輪是否要重傳；「再次呼叫通常不必重新搜尋」改標為推論、尚未實測。
- **Polycam／Home Assistant**（`3256ec5`，2026-12-01，[來源複審](reviews/reports/2026-11-24-gonzalomelov-polycam-threejs-home-assistant-3d-dashboard/2026-12-01-06-review-claude.md)，3 處）：更正燈光狀態的先後順序；補上三個 `PLACEHOLDER` 佔位區；補上「每個物件都是真實裝置」的作者主張，並寫明影片能證明的範圍。
- **Cultiwise Gemini Notebook 短影音**（`21a1201`，2026-12-01，[來源審查](reviews/reports/2026-11-24-cultiwise-gemini-notebook-shorts-video-eval/2026-12-01-05-review-claude.md)，4 處）：分開寫兩支示範的主題設定；拼貼風格改為影片中的中文輸入，`"collage style"` 另列為留言建議；動態比較改標為本筆記判斷；旁白發音改為未評估。讀完度依報告改為 `full`，畫面依據註明來自審查報告。

## 2026-12-27｜第 5 代交接後的工具與任務審查

首輪修復版本 `58810b5`（2026-12-27）。本次查核涵蓋 12 項待辦、近期交付、視覺檢查與審查入口。11 篇筆記的獨立審查已於 `43008f6` 入帳，結案覆核見下節。

- **按鈕對比誤判**。離線剪輯診斷器的綠色按鈕曾被取到外側深色背景，誤報 1.02。改用文字行的範圍取樣後，兩種桌面尺寸分別通過 24 和 17 個檢查。新增有內距按鈕的瀏覽器回歸測試。這是畫面抽樣，漸層與複雜圖片仍需人工判讀。
- **錯誤頁判斷**。視覺檢查現在把主文件 HTTP 400 以上回應列為錯誤。正常離線頁面通過。以本機 HTTP 404 頁面驗證，四種畫面設定均記錄 HTTP 404 並判定失敗。
- **待辦提示**。`task_cli.py next` 曾列出 12 項待審任務，但預設審查清單為空。補上先認領以登記需求的提示，實際登記後查到 11 篇。路線圖移除 `9a65100` 已通過的重審項目，改連自動索引。
- **診斷器**。`T-20261226-01` 已有單頁工具與說明。離線瀏覽器跑過 96 組條件與異常網址，六條路線都可到達，無對外請求。另以 Node 測試決策規則。
- **驗收**。三批 Python 測試合計 1,031 項，略過 8 項，無失敗。首批曾因 Git 的空設定值在測試子程序遺失而失敗，重跑時只在測試程序隔離注入的 Git 設定。索引與內容契約檢查通過。

## 2026-12-27｜第五代結案覆核

`1d4c02f` 結案的 12 項任務對應 11 篇筆記。逐篇比對 `87046c4`、結案版本與修正後的分析雜湊，三者一致。每篇均取得 Sol Max 的事實、證據與任務影響三項通過紀錄，12 項均有完成日期、具體證據及歷史索引條目。這次未把部分讀取的來源改列為完整讀取。

| 問題 | 修正提交 | 驗收結果 |
| --- | --- | --- |
| 逐筆啟動 Git 讀取已提交的審查紀錄 | `89d69c4` | 批次讀取保留防刪改檢查，截斷時回退逐檔讀取。相同基準下單次歷史檢查從 36.83 秒縮短到 0.74 秒，此數字只涵蓋該步驟。 |
| 窄字元漏檢、複製順序、單檔連結及互動後的尺寸變動 | `40ad5d6` | 四種視窗切換時表單幾何差異與水平溢位均為 0px。自動捲動案例通過，寬度增加 1px 的反例被攔下。 |
| 交付文件與來源不符，結案時仍有舊描述 | `87046c4`、`f8c7867` | 修正巡檢到期條件、LINE 推播限制、Threads 的兩種產出及旁白錯誤庫寫入條件。個資矩陣以 14 組合成文字複測，區分文字遮蔽與原圖處置。第三方掃描仍有 47 個未掃檔案。 |

修正後的 `python -m unittest discover -s tests` 共 1,033 項，1,024 項通過、9 項略過，沒有失敗。索引同步、內容契約與修正差異的獨立複核均通過。

## 2026-12-28 任務交付覆核（b0846f5）

[28 項任務逐項證據](docs/evidence/task-audit-23-20261228.md)。補跑 Social Post 雙掃描、Cinematic Deck 分區與整包掃描，以及交接測驗反例。整包警示與未實測範圍保留，未變更全域技能。

## 2026-12-29 書面評估落實

逐份檢查只有書面評估的項目，值得做的已在 5 個 repo 實作。[清單、驗證與不做的理由](docs/evidence/written-evals-implemented-20261229.md)。本庫修正兩個檢查漏洞：Windows 放行大小寫錯誤的連結，以及非 UTF-8 檔案被略過部分內容後仍算通過機密掃描。
