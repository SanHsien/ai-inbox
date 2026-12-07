# 獨立審查報告：2026-10-28-feedback-desk-ai-agent-client-ticketing-handoff

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 1bc4c0cd815d027201b2d7b33debe522092e34fc7448609708a32314a00a357a
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-10-28-feedback-desk-ai-agent-client-ticketing-handoff

- 審查日：2026-12-07
- 範圍：facts、evidence、task_impact（`source` 不在本次範圍）
- 筆記：`notes/2026-10-28-feedback-desk-ai-agent-client-ticketing-handoff.md`（只讀，未修改）
- 結論：**pass**，blocking 更正 0 筆；下面列出 minor 事項和一則產出檔時效提醒

## 1. 原始資料讀完度（source）

不在本次範圍。作者聲明是 `source_review: full`（2 張圖、5 則留言），照抄，不下修。

## 2. 事實查核（facts）

用到的一手來源：
- 上游 repo README：https://github.com/aixwangtw/feedback-desk 、https://raw.githubusercontent.com/aixwangtw/feedback-desk/main/README.md
- GitHub API issue 清單：https://api.github.com/repos/aixwangtw/feedback-desk/issues?state=all
- 作者專文：https://aixwang.dev/blog/feedback-desk/（10-18 發布，11-25 更新）
- de-ai-slop repo：https://github.com/aixwangtw/de-ai-slop

| 筆記主張 | 查核結果 | 等級 |
|---|---|---|
| MIT 授權、repo 為 aixwangtw/feedback-desk | 相符（README：MIT, © 2026 Alex Wang） | 一手已確認 |
| Cloudflare Workers（Hono）＋D1＋R2，可在免費方案部署 | 相符 | 一手已確認 |
| 遠端 MCP 走 Streamable HTTP | 相符（`/mcp`，Bearer token） | 一手已確認 |
| 只實測過 Claude Code 與 Codex；OpenClaw、Hermes 依官方文件寫、未實測 | 專文明寫只實測 Claude Code、Codex；README 寫 OpenClaw、Hermes、Grok Build 三個沒測過 | 一手已確認 |
| 另有自架的 Laravel 版 | 相符（`laravel` 分支，PHP 8.3 以上） | 一手已確認 |
| 狀態值 new／needs_input／completed；現行顯示名稱「等工程師／等客戶／已完成」，舊名「待處理／待審核」仍接受 | 相符（README）。專文現在寫「待回覆」，跟 README 用詞不同，不影響筆記 | 一手已確認 |
| 2.1 AI 只能推到 needs_input，AI 不能結案（硬閘門） | **現行上游相符**：CLI、MCP、團隊 API 改成 completed 會回 `completed_by_client_only`，只能在網頁結案（雙方都能按狀態鈕，或由客戶按確認留言上的「通過」）。注意：第 4 節 T-07 紀錄寫「只是提醒、不是硬閘門」，這是舊 commit `0061f8c` 的行為。兩段各有對應版本，不算錯；但筆記沒把版本差別寫在一起，見 minor 第 1 點 | 一手已確認 |
| 2.2 認領會記錄認領人、AI 工具、時間；`--force` 接手會記入事件紀錄 | 相符（README：認領不是鎖；加 `--force` 會記一筆「接手」）。產出檔第 4 節依原始碼寫了欄位與 `takeover` 事件 | 一手已確認 |
| 2.2 CLI 語法 `handoff <project> <public_id> --note ... --release` | 相符 | 一手已確認 |
| 2.2 讀單時「系統強制」把最新 handoff_notes 放最前面 | README 範例提示寫「交接紀錄（handoff_notes，最新在前）」。說成「系統強制」語氣太強 | 一手（語氣誇大，minor） |
| 2.3 防注入提示詞 | 相符（README 提示範本；外部內容放在 `untrusted_content` 欄位） | 一手已確認 |
| 2.4 作者開源的 de-ai-slop 規範 | repo 存在（aixwangtw，MIT），專文也有提到。「嚴格禁止寫程式碼與檔名」在 repo 首頁查不到原句，完整規則在 `SKILL.md`（R1–R72），沒有逐條核對 | 一手部分確認 |
| 第 0 節：issue #1（Windows 參數跳脫）、#2（Laravel 分支 Codex 參數互斥）、PR #3（Docker，未合併）都開啟、0 則留言 | 2026-12-07 用 GitHub API 重查，三則仍開啟、0 留言，PR #3 未合併 | 一手已確認 |
| 第 0.1 節：單則留言最多 5 檔，圖片 10 MB／影片 50 MB | 專文（11-25 更新版）寫影片 100 MB。筆記指的是 11-07 版，可能之後才放寬，查不到 11-07 版原文 | 無法查證（版本差，minor） |
| 作者中文名「王士麟」 | 專文與 README 只寫 Alex／Alex Wang。中文名可能來自 FB 貼文，本次範圍沒讀 FB | 無法查證（minor） |

## 3. 證據分級（evidence）

核心主張（架構、授權、MCP 傳輸、哪些 agent 實測過、結案閘門、認領與交接 CLI、防注入）都找得到一手來源。下面這些是 minor，不列入 findings：

1. **閘門說法有兩個版本**：2.1 寫「硬閘門」，第 4 節 T-07 紀錄寫「只是提醒」。兩者分別對應現行上游和 `0061f8c`。建議在 2.1 加一句說明版本：舊 commit 只有規則文字和 CLI 提醒；現行版由伺服器用 `completed_by_client_only` 擋下。另外「授權的人類開發負責人能改成 completed」要補上限制：只能在網頁上改，不能透過 CLI、MCP 或 API。
2. **「結構化交接紀錄」**（第 1 節架構圖、2.2）：上游的 handoff 只有一個自由文字 `body`。「做到哪、下一步」等四段是提示詞建議的寫法，不是資料欄位。產出檔已經更正，筆記本文的用詞還沒改。
3. **架構圖把 Antigravity 列在接入的 agent 裡**：上游沒有寫 Antigravity 的接法。這是本 repo 自己的整合設想，建議標「本 repo 設想」。
4. **「系統強制置頂」**：改成「讀單時 handoff_notes 最新在前（README 提示範本）」。
5. **架構圖上客戶按「已完成」結案**：現行版是客戶按確認留言上的「通過」，或用網頁的狀態鈕。
6. 影片上限與作者中文名，見上表。

以上都是用詞或版本標註的問題，不會誤導已完成的產出檔（產出檔已經直接依原始碼寫成），屬於 minor。

## 4. 已完成任務的產出檔（task_impact）

- **T-20261028-07** `docs/feedback-desk-architecture-and-handoff-spec.md`：第 21 行與第 3.2 節寫「MCP 與 CLI 只是警告，不擋；AI 實際改成 completed 會成功」。這句在它固定的 commit `0061f8c` 成立，但現行上游已改成伺服器拒絕（`completed_by_client_only`）。第 28 行的 11-21 更正只說「顯示名稱等細節已有變動」，指向 vs 文件，沒有直接寫出閘門已經變成硬擋。建議整合者在第 1 節對照表或第 3.2 節補一句說明現行行為。本 repo 驗證器把 AI 結案當成錯誤，方向跟現行上游一致，不受影響。
- **T-20261024-04** `docs/feedback-desk-vs-agent-relay.md`：第 11–12 行已註明現行版的顯示名稱和 `completed_by_client_only` 硬閘門，也說明第 22 行是舊版行為。不用再處理。
- **T-20261028-08** `tools/verify_feedback_desk_contract.py`、**T-20261028-09** `templates/feedback-desk-agent-prompt.md`：沒發現建立在錯誤前提上。
- **T-20261024-03**（第 9 節 Windows 評估）：issue #1 仍開啟，結論仍成立。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": [{"task": "T-20261028-07", "file": "docs/feedback-desk-architecture-and-handoff-spec.md", "issue": "第 21 行與第 3.2 節「MCP 與 CLI 只是警告，不擋；AI 實際改成 completed 會成功」只在 commit 0061f8c 成立；現行上游已由伺服器以 completed_by_client_only 拒絕，第 28 行更正沒有直接寫出，建議補一句現行行為"}]}
```
