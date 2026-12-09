# 獨立審查報告：2026-12-08-rain-snoopy-anthropic-skills-hobbling-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: a8a8df08371b1b16b8eb304c447c5a84e5ac6d8383c69d68ed9407a9c885a6fa
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-09
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-08-rain-snoopy-anthropic-skills-hobbling-eval

- 審查範圍：facts, evidence, task_impact
- 筆記內容雜湊（analysis_text）已重算比對：`a8a8df08…c9d8a6fa`，與派工一致，審查有效。
- 查證方式：網頁搜尋與讀取官方或接近一手的頁面。Threads 貼文、留言與 YouTube 影片本體都沒讀（不在範圍）。

## 1. 原始資料讀完度（source）

不在本次範圍，照抄作者聲明 `partial`。貼文計數（16 萬瀏覽、749 讚、52 回覆等）與留言內容沒有重新核對。

## 2. 事實查核（facts）

| 筆記主張 | 核對結果 |
|---|---|
| Barry Zhang 與 Mahesh Murag 合講〈Don't Build Agents, Build Skills Instead〉，2025 年底 | 符合：AI Engineer Code Summit 2025 官方頁 https://ai.engineer/talks/agent-skills |
| 模型＝晶片／處理器、Agent＝作業系統、Skill＝應用程式 的類比 | 屬二手確認：多篇演講摘要都有這個類比（例：https://wikidocs.net/blog/@jaehong/8112/ ），影片本體未看 |
| `SKILL.md` 資料夾，頂部 `name`／`description` 決定何時載入 | 符合：https://agentskills.io/（discovery 階段只載入 name 與 description） |
| `agentskills.io` 後來捐給 Linux Foundation 旗下 AAIF | 符合：Anthropic 官方 changelog，2026-10-22 https://claude.com/changelog/agent-skills-agentic-ai-foundation |
| 「超過 70 家平台採納」 | 官方 changelog 頁面沒有這個數字；只有二手報導轉述 Anthropic 說法（例：https://winbuzzer.com/2026/10/27/anthropics-ai-workflow-standard-joins-the-linux-foundation-xcxwbn/ ）。筆記 §0 已改寫成「生態追蹤口徑」，屬 minor |
| Boris Cherny：新模型（Opus 5）上線時刪掉約 80% Claude Code 系統提示詞 | 屬二手確認：YC 現場訪談逐字稿摘要 https://sozai.app/transcript/boris-cherny-cut-80-percent-claude-code-prompt/index.md 、YC podcast 頁 https://podscan.fm/podcasts/y-combinator-startup-podcast/episodes/boris-cherny-building-claude-code ；多篇報導一致 |
| Hobbling／Product Overhang 概念、每 6 個月清掉 CLAUDE.md | 逐字稿有「product overhang」及「every 6 months delete your Claude MD」，但逐字稿沒有分講者，這句是主持人還是 Cherny 說的不確定 |
| 「YC Startup School 訪談」 | 找到的資料只標 Y Combinator 現場訪談／YC Startup Podcast，沒有證據指出是 Startup School，屬 minor 名稱精度問題 |

### Minor（不計入 corrections）

1. 「YC Startup School 訪談」建議改成「Y Combinator 訪談（YC Startup Podcast《Boris Cherny: Building Claude Code》）」。出處：https://podscan.fm/podcasts/y-combinator-startup-podcast/episodes/boris-cherny-building-claude-code
2. 「70+ 平台採納」應註明是二手報導轉述 Anthropic 的說法，官方 changelog 頁面本身沒有這個數字。出處：https://claude.com/changelog/agent-skills-agentic-ai-foundation
3. 「每 6 個月清空」：逐字稿沒有分講者，不一定是 Cherny 本人說的，建議寫成「訪談中提到」。出處同上 sozai 逐字稿。
4. Level 3「桌面 App 螢幕錄影生成 Skill」：筆記已自行標成二手、未核對，處理方式恰當。

## 3. 證據分級（evidence）

- 一手已確認：演講存在與講者、Agent Skills 格式、捐給 AAIF。
- 二手：處理器／作業系統類比、80% 刪減、hobbling 概念（多篇報導與自動逐字稿一致，筆記以「引述」語氣呈現）、70+ 平台。
- 推算：本庫安全邊界豁免（作者自己的治理判斷，已明確寫成本庫規則提案）。

筆記沒有把推算寫成事實，二手內容大多已標註；上面的 minor 只是要再寫清楚出處。沒有 blocking 項。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261208-02`：未勾選（pending）；`docs/agent-skills-curation-and-context-budget-spec.md` 目前沒有 hobbling／消融／Cherny 相關內容，表示還沒實作，無已完成產出可檢查。實作時建議採用 minor 1–3 的出處寫法。

## 結論

核心事實（講者、演講、Skill 標準與 AAIF 捐贈、80% 刪減）都查得到來源，沒有 blocking 錯誤，給 `pass`。

```json
{"verdict": "pass", "source_review": "partial", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
