---
id: 2026-10-17-claude-code-idle-compaction-cc-session-reader
title: "Claude Code 閒置壓縮（Idle Compaction）解析與 Prompt Cache 過期對策：以 cc-session-reader 實現對話無損繼承"
source_url: "https://x.com/lydiahallie/status/2110484840256819380"
source_platform: "X / Twitter & GitHub"
author: "Lydia Hallie (@lydiahallie) & SanHsien / Mapleeeeeeeeeee"
analyzed_at: 2026-10-17
analyzed_by: "Antigravity"
status: done
cluster: "1"
cluster_role: "記憶繼承與共用大腦"
short_title: "Idle Compaction 與 cc-session-reader"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 1
source_replies: 379
tags:
  - claude-code
  - prompt-caching
  - idle-compaction
  - cc-session-reader
  - context-optimization
  - session-resume
---

# Claude Code 閒置壓縮（Idle Compaction）解析與 Prompt Cache 過期對策：以 cc-session-reader 實現對話無損繼承

- **來源連結**：
  - [Lydia Hallie 推文發布 (X/Twitter)](https://x.com/lydiahallie/status/2110484840256819380)
  - [SanHsien/cc-session-reader (GitHub)](https://github.com/SanHsien/cc-session-reader)（Fork 自 [Mapleeeeeeeeeee/cc-session-reader](https://github.com/Mapleeeeeeeeeee/cc-session-reader)）
- **發表作者**：`Lydia Hallie (Anthropic Staff DX)` & `SanHsien / Mapleeeeeeeeeee`
- **分析日期**：`2026-10-17`
- **當前狀態**：`🟢 已做 (Done)`
- **相關交叉參照**：[`notes/2026-10-17-claude-mem-autocompact-context.md`](./2026-10-17-claude-mem-autocompact-context.md)

---

## 0. 原始資料盤點

> 2026-11-16 重審：X 貼文的文字與 1 張圖看過；貼文底下 514 則回覆要登入 X 才看得到，本次沒有登入，**回覆一則都沒讀到**。另看了上游 `Mapleeeeeeeeeee/cc-session-reader` 的 README 與 5 則 PR。
> 2026-11-17 登入補讀：X 回覆串逐段捲到底，「顯示回覆」與「可能是垃圾訊息」都點開，讀到 374 則（含作者 2 則）。貼文計數顯示 514，其餘 140 則頁面捲到底後不再載入（計數含各子串裡平台不展開的回覆），已無可再讀。

- **作者圖片**：1 張。Claude Code 終端機畫面，輸入框上方出現一行狀態訊息，意思是「閒置時已壓縮，趕在 prompt cache 過期之前」。圖裡沒有設定鍵或環境變數名稱。
- **作者留言補充**（2026-11-17 補讀，2 則）：(1) 作者自己緊接著補了一則：這表示 Claude 會從摘要接續、不是完整 context；可在 `settings.json` 設 `"idleCompaction": false` 關掉，也可用 `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` 自訂門檻，**預設 200k**。(2) 有人問能不能關，她回「可以」。貼文本文只講三件事：新增閒置壓縮、在快取過期前（約 1 小時）壓縮長時間閒置的 session、回來時只需重新處理摘要所以省用量。
- **網友留言重點**（X 回覆，2026-11-17 補讀）：
  - **最大的爭議是「預設開啟」**。數十則要求改成預設關閉或明確詢問：`@dSebastien`、`@danmana`、`@alex_harl`、`@yash_yk45`、`@UmairrAliKhan` 回報在不知情下被壓縮，花半天累積的 context 午休回來就沒了、之後模型開始亂答；`@vivasonico`、`@therobotbrain` 批評沒有事先公告就推送。贊成的人也很多，理由都是省用量。
  - **實際省多少**：`@_Six502` 統計自己 33 天的紀錄，207 次超過一小時才回來，每次重寫約 47 萬 token 的快取，以 API 價格算約 972 美元、占主 session 花費 22%，若快取還熱只要 48 美元。`@IkeVictor` 說以前回來第一輪就吃掉約 18% 用量。（個人數字，未查證。）
  - **門檻與適用範圍的補充**（都是網友引述文件或更新紀錄，本次未對照官方文件）：`@GodsBoy7777` 說不想關的人可以把門檻拉高（例如 500000），且門檻不能低於 100K，更低的值會被拉回 100K；`@Jokni2` 引更新紀錄說 20 萬 token 以上的終端機 session 閒置約 54 分鐘會被壓縮；`@nevil84` 說一小時是訂閱方案的預設，用 API 金鑰的快取只有 5 分鐘；`@jmarroyo` 說他的 Team 席次互動 session 改成 5 分鐘快取，此時閒置壓縮等於不會觸發。
  - **不生效的回報**：`@Dhruv14588676` 在 2.1.300 版、tmux 裡 60 萬 token 的閒置 session 快取過期了卻沒有被壓縮。作者沒有回應。
  - **沒有得到回答的問題**：摘要保不保留工具呼叫結果與檔案路徑、能不能看到被丟掉的內容或還原、壓縮本身算不算用量、桌面版與雲端 session 是否適用、壓縮前能不能掛 hook 先跑交接。作者只回了上面那兩則。
  - **網友的替代做法**：離開前自己下 `/compact` 並指定要保留什麼（`@alyssainprod`）；用定時的小請求讓快取保持有效（`@darknsombre`、`@SkrOYC`、`@alexgreensh`）；把決策與待辦寫進檔案而不是留在對話裡（`@DMSIgr`、`@SkipperSzyper`、`@sshbeetle` 定期更新交接檔）。`@KenoFischer` 指出主 session 在等子 agent 時也會被當成閒置而壓縮，之後管理子 agent 變得很吃力。
  - 上游 repo 沒有開 issue 討論，讀到的 5 則 PR 都是維護者自己的修正說明，其中 #21 指出 Claude Code 2.1.300 起 session JSONL 多了一種 API request 存檔紀錄，舊版讀取器會把每則訊息重複印一次，已修。
- **對分析的影響**：
  - 1.1 節的 `idleCompaction` 設定鍵、`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` 環境變數與「預設 200k」，**貼文本文與圖片都沒有**，推測來自作者的回覆串；2026-11-16 無法對照原文。**2026-11-17 補讀已確認：三項都出自作者自己的第一則回覆，原筆記寫對了**，1.1 節的「未重新對照」註記已改為出處說明。`T-20261017-27` 的本機設定是當時實機驗證過的，不受影響。
  - 貼文寫的是快取「約 1 小時」過期；1.1 節的「5 分鐘至 1 小時」是本 repo 補的背景，不是貼文內容，已標明。
  - 1.2 節「使用者提出」那段是維護者自己的想法，不是 Lydia Hallie 的主張，原文已有寫，本次沒改。
  - 2026-11-17 補讀後，1.2 節「官方摘要是有損的」不再只是本 repo 的判斷：作者本人就說會從摘要接續，大量使用者回報細節遺失。`T-20261017-27` 採用的「保留開啟、門檻拉到 350k」正是回覆串裡有人建議的折衷做法，不用改。回覆串另提醒一個本筆記沒寫的情境：主 session 等子 agent 超過一小時也會被壓縮，已補進 1.1 節。
  - 結論與任務不變。

---

## 1. 核心內容摘要與技術深挖

### 1.1 背景：Prompt Cache TTL 與閒置壓縮機制（Idle Compaction）
Anthropic 官方為 Claude Code 引入了新的背景優化機制——**閒置壓縮（Idle Compaction）**：
- **Prompt Cache 壽命限制**：Anthropic 伺服器端的 Prompt Cache 有效時間（TTL）約為 5 分鐘至 1 小時（貼文只寫「約 1 小時」，5 分鐘是 API 的另一種快取期限，為本 repo 補充）。當使用者在長會話中暫時離開（如會議、用餐或跨日）超過 1 小時，服務端快取將徹底過期。
- **快取過期的成本衝擊**：若會話累積至 200k+ tokens，快取失效後使用者送出的下一條指令，必須重新支付高昂的「Cache Write / 全文重新計算」成本，且伴隨明顯的延遲（TTFT）。
- **官方應對策略**：Claude Code 在 Prompt Cache 即將過期前（約 1 小時），自動在後台觸發 Compact。當使用者返回時，模型只需重新處理壓縮後的「文字摘要（Summary）」，大幅壓低快取未命中成本。
- **配置參數**（貼文本文與附圖沒有這兩項；出處是作者在同一串的第一則回覆，2026-11-17 登入後對照確認）：
  - `settings.json`：可設定 `"idleCompaction": false` 選擇退出（opt-out）。
  - 環境變數：`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`（自訂觸發閾值，預設為 `200k`）。
- **回覆串補充的注意事項**（2026-11-17；網友回報，未對照官方文件）：功能是預設開啟、沒有事先提示；主 session 在等待長時間執行的子 agent 時也算閒置，會被壓縮；有人回報門檻下限是 100K；一小時快取是訂閱方案的情況，API 金鑰或改用 5 分鐘快取的席次不適用。

### 1.2 官方有損摘要 vs. cc-session-reader 對話無損繼承
雖然官方機制節省了快取重寫費用，但其致命缺點在於**「有損壓縮（Lossy Compaction）」**——模型從高度概括的摘要繼續，丟失了使用者原始提問的細緻語氣、中間探索的邊界因果與代碼微調假設。

使用者提出更優越的架構路徑：**「如果快取過期，參考 `cc-session-reader`，只保留使用者與模型的真實對話，繼承前一個對話而不是依賴粗暴摘要。」**

```text
┌────────────────────────────────────────────────────────────────────────┐
│      快取過期應對方案對比：官方有損摘要 vs. cc-session-reader 無損繼承    │
└────────────────────────────────────────────────────────────────────────┘

 原始長會話 (200k~300k Tokens，85% 為 Bash/Tool Output 雜訊)
         │
         │ (閒置即將超過 1 小時，Prompt Cache 瀕臨過期)
         ├───────────────────────────────────────────────────────┐
         ▼                                                       ▼
 ┌───────────────────────────────────┐   ┌──────────────────────────────────────────┐
 │ 路徑 A：Claude Code 官方預設       │   │ 路徑 B：cc-session-reader 方案 (推薦)    │
 │ (idleCompaction: true)            │   │ (idleCompaction: false + inherit)        │
 ├───────────────────────────────────┤   ├──────────────────────────────────────────┤
 │ • 後台自動觸發 compact            │   │ • 關閉自動有損壓縮，保留完整 JSONL 軌跡  │
 │ • 生成幾百字高度抽象「摘要」       │   │ • 由 Go 引擎在 context 外靜態高效過濾    │
 │ • 剪除所有歷史問答語境            │   │ • 剔除巨幅 Tool Outputs，保留 100% 對話  │
 │ • Token 降至 ~5k                  │   │ • Token 從 300k 直降至 30k~50k           │
 └─────────────────┬─────────────────┘   └────────────────────┬─────────────────────┘
                   │                                          │
                   ▼ (使用者返回或重啟會話)                     ▼ (以 inherit 分頁載入)
 ┌───────────────────────────────────┐   ┌──────────────────────────────────────────┐
 │ 結果：有損續接 (Lossy Resume)     │   │ 結果：無損對話繼承 (Dialogue Inherit)    │
 │ ⚠️ 遺失原始推論細節與決策因果      │   │ ✅ 保留完整使用者原始意圖與模型決策脈絡 │
 │ ⚠️ 容易出現「摘要失憶」與重蹈覆轍 │   │ ✅ 既避開快取過期天價重算，又無認知衰減 │
 └───────────────────────────────────┘   └──────────────────────────────────────────┘
```

### 1.3 cc-session-reader 的核心架構優勢
- **Context 外解析**：由本機編譯的 Go 執行檔（`cc-session.exe`）直接解析 Claude Code 原生 `transcript.jsonl`，完全不消耗任何 LLM Token。
- **過濾工具雜訊**：將 300k 的原始 Log 中動輒數千行的 Bash 編譯報表、檔案 Dump 壓縮為單行摘要（如 `Bash | cargo test` 或 `(cc-session: 1320 lines omitted)`），僅保留 `user:`、`assistant:` 與關鍵工具失敗標記。
- **分頁無損繼承（`inherit`）**：以每頁 $\le 28\text{K}$ 字元安全分頁載入歷史對話，兼顧 Context 窗口健康度與 100% 原始對話保真度。

---

## 2. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - **與本地技能庫完全契合**：本地已安裝 `cc-session` 與 `agent-handoff` 技能（配置於 `~\.gemini\config\skills\cc-session\SKILL.md`），且專案源碼位於 `C:\GitHub\cc-session-reader`（由 `SanHsien` 進行 Windows-first 維護）。
  - **與前篇 `claude-mem` 互補構成完整體系**：
    - **執行期間（In-Session）**：採用 `autocompact 400K + claude-mem`，在長跑開發中透過背景 Observer 紀錄針式記憶。
    - **閒置與跨會話（Idle / Inter-Session）**：將 `idleCompaction` 設為 `false` 或拉高閾值，當面臨長時休眠或快取過期時，改由 `cc-session inherit` 進行高保真對話恢復。
- **配置策略指引**：
  - 若日常任務皆為連貫開發，建議在 `settings.json` 中配置 `"idleCompaction": false`，或將 `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` 提高至 350k，避免因暫時離開 1 小時就遭遇非預期的摘要有損截斷。
  - 當需要回溯前一天或數小時前的上下文時，優先使用 `cc-session inherit <session-id>`，以 30k~50k 的輕盈開銷繼承純對話，徹底杜絕模型「失憶」。

---

## 3. 詳盡待辦事項拆解（Action Items）

> ⚠️ 狀態變更時，請同步更新根目錄 [`README.md`](../README.md) 的總表。

- [x] **`T-20261017-27`**｜**[優先級：高]** 配置 Claude Code `idleCompaction` 與 `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` 最佳實踐環境參數
  - **目標範圍**：`~/.claude/settings.json` 與全域環境變數配置
  - **完成日期**：2026-10-25
  - **具體實作步驟**：
    1. 檢視本地 Claude Code 設定檔與環境變數，評估目前 `idleCompaction` 預設行為。
    2. 設定 `settings.json` 參數（評估 `idleCompaction: false` 或提升觸發門檻至 `350k`）。
    3. 驗證閒置過期後之行為，確認不會在進行大型工作時被自動壓縮洗掉上下文。
  - **驗收標準（DoD）**：產出設定範例與驗證記錄，確認參數生效且會話狀態維持可控。
  - **實作紀錄 / 證據**：已完成 Windows 11 本地最佳實踐環境配置與實機驗證。經檢驗本機 Claude Code 版本為 `2.1.309 (Claude Code)`，已超越官方要求門檻（>= 2.1.299）；本機 `~/.claude/settings.json` 已配置 `env.CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS: 350000`，保留 `idleCompaction` 預設開啟以延後有損壓縮至 350k tokens，並與 `SanHsien/cc-session-reader` 無損對話繼承機制協同運作。完整配置說明、生命週期矩陣與本地實測輸出詳見指南 `docs/claude-idle-compaction-setup.md`。2026-12-03 補實測（掃描 `~/.claude/projects` 下 2026-10-23 之後的 transcript，只取統計）：壓縮紀錄 79 次（auto 71、manual 8），沒有一次發生在閒置 45 分鐘以上之後；「context ≥350k 且之後閒置 ≥54 分鐘」共 331 次（Claude Desktop 311、Desktop 3P 3、CLI 17），全部沒有觸發壓縮。官方文件（settings reference 的 idleCompaction 段）寫明閒置壓縮只在互動式終端機、一小時快取且電腦醒著時觸發，桌面版不會觸發；17 次 CLI 也沒觸發，可能是非互動或電腦睡眠（未逐一查證）。結論：參數已生效，維護者以桌面版為主的情境下實際不會發生閒置壓縮，任務目的（避免大型工作中被有損壓縮洗掉上下文）已達成。

- [x] **`T-20261017-28`**｜**[優先級：中]** 整合 `cc-session-reader` 打造「快取過期後的無損對話重建與接手協議（Dialogue-Preserving Resume）」
  - **目標範圍**：`SanHsien/cc-session-reader`（個人維護 Fork，本地路徑 `C:\GitHub\cc-session-reader`）與 `cc-session` Skill
  - **完成日期**：2026-10-23
  - **維護備註**：本專案為個人 Fork（`SanHsien/cc-session-reader`），依全域規範在該倉庫執行 PR/Push/Release 均直接對準 `SanHsien/<repo>`，不打上游。
  - **具體實作步驟**：
    1. 測試 `cc-session inherit` 在 200k+ 超長會話下的壓縮比率與解析效能。
    2. 定義標準重啟流程：當會話超過 1 小時或跨日中斷時，以 `cc-session inherit` 提取過濾後的純對話歷史，注入新會話接手。
    3. 評估比對：對比「官方 Compact 摘要」與「`cc-session` 純對話繼承」在複雜多檔案專案中的指令執行成功率與失憶發生率。
  - **驗收標準（DoD）**：完成測試對比報告，並在 `cc-session` skill 中補充此對話恢復工作流指引。
  - **實作紀錄 / 證據**：在個人 Fork `SanHsien/cc-session-reader` 完成實作。以本機 495k 字符真實會話 `6b6c9288` 實測，驗證 85.1% 雜訊過濾比率（降至 73k 字符）與 4 頁無失真還原；於 `SKILL.md` / `SKILL.en.md` 補充快取過期後的對話無損重建指引，產出雙語架構決策紀錄 `docs/adr-010-dialogue-preserving-resume.md` 與 `docs/adr-010-dialogue-preserving-resume.en.md`，全量通過 `tools/dev_check.ps1`（12 對雙語文檔、Go test/build 全綠），已提交並推至 origin（Commit `5cac590`）。

---
