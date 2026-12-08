# 獨立審查報告：2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: c3d7818f6f19dbe33ab8b3219185620f8d9beee210353db488894fd1bb1a9722
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-06-infoq-anthropic-dynamic-workflows-managed-agents-eval

- 審查日期：2026-12-08
- 範圍：facts, evidence, task_impact（source 不在本次範圍）
- 內容雜湊：c3d7818f6f19dbe33ab8b3219185620f8d9beee210353db488894fd1bb1a9722

## 1. 原始資料讀完度（source）

不在本次範圍。順帶確認了 InfoQ 頁的基本資料：標題、作者「林绮蓓」、編輯「蔡芳芳」、日期 2026-10-13 都與筆記一致；文中也確實連到 latent.space 與 platform.claude.com 的四份文件。另外，頁面內文圖檔看起來有 3 個 URL（406111…、cc8439…、19db7d…），筆記寫 2/2 張。第一個是否只是題圖或廣告，本次沒有判讀。這屬於 source 範圍，不列入更正。

## 2. 事實查核（facts）

一手來源：
- M：https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration（beta，`managed-agents-2026-04-01`，`multiagent_20261001`）
- W：https://platform.claude.com/docs/en/managed-agents/workflow-runs
- 現場投影片：InfoQ 內文圖 https://static001.geekbang.org/infoq/19/19db7d2d972cb370c9f9a261eb3c1032.png（已下載判讀）

已確認正確：
- **Subagent 限制（M）**：subagent 每個 session 最多 25 個 child threads（含閒置）；可以追加訊息給 subagent。
- **Workflow run 的 threads（M）**：不能追加訊息，伺服器在 run 結束前歸檔。
- **共用環境（M）**：「All agents share the same sandbox, filesystem…」。
- **適用情境（M）**：audits、migrations、deep research、cross-checking。
- **predefined／inline 設定（M）**：`workflows.predefined_agents` 與 `subagents.predefined_agents` 是兩份獨立清單；`inline_agents` 可設為 disabled。
- **Run 上限（W）**：同時 64 threads（官方不保證這個數字）；一次 run 累計 1,000 個 agent；lifetime 預設 24 小時，agent 可自訂。
- **失敗重試（W）**：失敗的 agent 通常在新 thread 重跑一次；程式接住失敗時，run 仍可能以 `completed` 結束。`completed`「doesn't say whether the work passed」。
- **核准步驟（W）**：run 開始前沒有核准步驟，要靠系統提示叫 agent 先描述計畫、等核准。
- **預算（W）**：達到預算時 run 暫停，session `idle` / `budget_reached`；每條工作中的 thread 會做完已發出的請求，所以可能超出「每條 thread 一個請求」；暫停期間 lifetime 照樣倒數。
- **投影片**：「17 to 1」盲評（deep scan 對最強單 agent）、「88% vs 52%」（Flow 對單 agent）、「$33 to $46 vs $7 for 25 tickers in the October 7 runs」、starter 約 $4。筆記的轉述都正確。
- **InfoQ（二手）**：10-09 以 Beta 上線、AI Engineer New York 2026 工作坊 10-12、講者 CJ Avilla 與 Harrison Stall、Dreaming 是 research preview 並產出另一個 memory store 供審閱。這幾點與筆記一致。
- **本機 skill**：`~/.gemini/antigravity/builtin/skills/run-workflow/SKILL.md` 有 `phase`／`agent`／`parallel`／`pipeline`／`trajectory`、`schema` 必填、`workspace` 可設 `inherit|branch|share`，以及「If one fails, the rest are cancelled」。筆記的對照正確。

### Blocking 更正

無。

### Minor（不計入 corrections）

1. **成本倍數**：「約 5–6.5 倍成本」與待辦 1 的「~5–6.5x」，按投影片換算是 $33/$7≈4.7、$46/$7≈6.6，應寫「約 4.7–6.6 倍」。投影片也沒有明寫 $7 是單 agent，建議註明這是推定。
2. **`program_error` 的說法**：「只有未處理異常才回 `program_error`」說得太窄。W 的定義是程式碼失敗、違反 workflow 規則、或讓 thread 失敗結束 run；此外還有 `timeout_error`、`stopped` 等其他結束狀態。
3. **64 並發**：W 註明「The API doesn't guarantee this number」，寫進規格時建議保留這個但書。

## 3. 證據分級（evidence）

- **一手已確認**：上面所有平台限制、狀態語意、預算行為、設定名稱。
- **一手（現場投影片照片）**：17:1、88% vs 52%、$33–$46 vs $7、$4。筆記已標明這是工作坊的單一案例，等級標註恰當。
- **二手（InfoQ）**：發布日期、活動與講者、Dreaming 描述。這些都不是規格核心，語氣也算恰當。
- **推算**：「5–6.5 倍」是筆記自己的換算，數值有小誤差，見 Minor 1。

## 4. 已完成任務產出檔（task_impact）

`T-20261206-04` 狀態是 🔴 未做（README.md 第 59 行），`docs/dynamic-workflow-orchestration-spec.md` 還不存在，沒有已完成的產出檔受影響。實作時建議把成本係數改成 4.7–6.6x，並保留 64 並發的但書；這兩點不影響任務前提。

## 結論

核心事實都和官方一手文件與現場投影片一致，沒有 blocking 錯誤，判定 pass。

```json
{"verdict": "pass", "source_review": "full", "source_images": 2, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
