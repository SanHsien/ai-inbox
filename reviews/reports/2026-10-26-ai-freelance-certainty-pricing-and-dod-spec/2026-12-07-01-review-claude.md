# 獨立審查報告：2026-10-26-ai-freelance-certainty-pricing-and-dod-spec

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 62206998546f7ce3cd6a763cc876efcda134f0045f354817d59407f38b3771bb
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-10-26-ai-freelance-certainty-pricing-and-dod-spec

- 筆記：`notes/2026-10-26-ai-freelance-certainty-pricing-and-dod-spec.md`
- 審查範圍：facts, evidence, task_impact
- 審查日：2026-12-07
- 結論：**changes_requested**（1 筆 blocking）

## 1. 原始資料讀完度（source）

不在本次範圍。只確認了影片現行標題：YouTube 頁面標題是〈AI 做網站 199 元起跳：接案新手最容易虧錢的四個地方〉，和筆記第 0 段一致（https://www.youtube.com/watch?v=6M0TBCIyzR4）。說明欄、留言、字幕沒有重讀。source_review 照抄作者的聲明 `full`。

## 2. 事實查核（facts）

| 筆記主張 | 查核結果 | 出處 |
|---|---|---|
| Fiverr Business Trends Index，2026-06-09；Claude Code 需求增加 938%；比較期間 2025/05～10 對 2025/11～2026/04 | **一手來源已確認**。Fiverr 的 GlobeNewswire 新聞稿是 2026-06-09 發布，原文寫「Demand for Claude Code specialists has surged 938%」。方法說明寫的是平台搜尋量，比較期間和筆記一致。筆記寫「搜尋量半年增為 10 倍以上」，跟 938%（約 10.4 倍）相符 | https://www.financialcontent.com/article/gnwcq-2026-6-9-businesses-race-to-hire-claude-code-specialists-as-demand-surges-938 |
| Upwork Future Workforce Index 2026（2026-07-14）；簡單 AI 案量增九成、每案收入少 13% | **確認，但屬於二手轉述**。Upwork 官方頁回 403 讀不到，改用搜尋結果核對。生成式 AI 與創意製作類的合約數年增 90%，每份合約收入減 13%，發布日 7/14 | https://www.upwork.com/research/research-future-workforce-index-2026 ；https://investors.upwork.com/news-releases/news-release-details/upworks-future-workforce-index-2026-how-ai-redefining-value-work |
| 影片現行標題 | 確認 | 同上 YouTube 連結 |
| 第 2.3 節「Grok/Herdr 統一進入點心法」 | 跟 repo 內的來源筆記對得上，那篇第 2.3 節講的就是 Grok Bot＋Herdr＋AGENTS.md 統一進入點 | `notes/2026-10-18-multi-agent-factory-magpie-herdr-routing.md` 第 201–206 行 |
| 第 2.2 節：Sol 6.1、Astra 6 的耗額數字，以及「我們實測」 | **有誤**，見 Finding 1 | `notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md` 第 3、28、48 行 |
| 第 3 節「46 篇筆記、117 項任務」 | 這是 10-26 當時的快照。現在 `notes/` 有 253 篇，所以數字已經過期。這是 Minor：建議補上「（2026-10-26 時）」 | repo `notes/` 目錄 |

## 3. 證據分級（evidence）

- 影片內容（199 元、54 萬、9/30 前提時程、兩倍除錯時間等）：筆記標明是講者在片中說的、數據由 ChatGPT 整理，出處也寫了，分級適當。
- Fiverr 的 938%：一手來源已確認。
- Upwork 的 90% 和 −13%：數字相符。我讀到的是搜尋結果，不是官方頁原文，屬於二手確認。
- **第 2.2 節（Blocking）**：筆記用事實語氣寫「我們實測的 LLM 燃燒率與 Cache 路由基準」、「將底層成本壓低 90%」、「Token 費用驟降 80% 以上」、「百萬級專案高毛利」。問題有三：
  1. 這一節引用的燃燒率筆記，自己已經在 2026-11-17 改標成「單一來源、出處未留存」，並寫明「不再寫成維護者實測」。所以本筆記的「我們實測」跟 repo 現行的來源分級互相矛盾。
  2. 「90%」「80% 以上」在那篇來源筆記裡查不到。那篇寫的是「快取命中率可達 75%~90%」，命中率不等於費用降幅，所以這兩個數字屬於推算或未查證。
  3. 「百萬級專案高毛利」沒有任何出處。
- 第 2.1、2.4、2.5 節是分析者自己的延伸構想，語氣偏強，例如「徹底消滅認知落差」、「白紙黑字、無可辯駁」，但沒有冒稱出處。這是 Minor，只需要語氣標註，不計入更正。
- 第 0 段第 73 行說「1.3 倍」還留在 T-20261026-33 的產出裡，「列在重審回報」。實際上那份產出已在 2026-11-16 移除這個數字（見 task_impact）。這句陳述過期了，屬 Minor。

## 4. 已完成任務的產出檔（task_impact）

| 任務 | 產出檔 | 結果 |
|---|---|---|
| T-20261026-32 | `templates/client-requirement-decomposition-prompt.md` | 第 3 行寫明核心觀點是作者宣稱。沒有引用第 2.2 節的數字，也沒有 1.3 倍。不受影響 |
| T-20261026-33 | `docs/freelance-contract-scope-and-prerequisites-spec.md` | 第 184 行已註明「年薪 × 1.3」不是影片內容，2026-11-16 已移除，請人成本法改用影片的 54 萬例子。現在沒有錯誤前提。筆記第 0 段第 73 行對這份檔的描述已過期，屬 Minor |
| T-20261026-34 | `tools/generate_dod_verifier.py` | 檔內沒有「法律級」、90%、80% 這類主張，沒找到受錯誤前提影響的內容。不受影響 |

## Minor（不計入 corrections）

- 第 3 節「46 篇筆記、117 項任務」建議標明時間點。
- 第 0 段第 73 行「1.3 倍仍在 T-33 產出」已過期，可改成「已於 2026-11-16 移除」。
- 第 2 節各「降維打擊」用的絕對化語氣，建議標成「分析者延伸構想，非影片內容」。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "evidence", "claim": "第 2.2 節：嚴格執行我們實測的 LLM 燃燒率與 Cache 路由基準；將底層成本壓低 90%；Token 費用驟降 80% 以上；百萬級專案高毛利", "problem": "引用的燃燒率筆記已改標為『單一來源、出處未留存』，明寫不再稱維護者實測；90%／80% 在該筆記查無（只有快取命中率 75%~90%，命中率不等於費用降幅）；百萬級毛利沒有出處。推算和未查證的內容被寫成實測事實", "evidence": "notes/2026-10-26-llm-burn-rate-cache-routing-benchmark.md 第 3、28、48、88 行", "fix": "把『我們實測』改成『單一來源、出處未留存的觀察（見燃燒率筆記）』；刪掉或改寫 90%、80% 和百萬級毛利，改成定性描述並標『分析者推論、未查證』；小節標題拿掉『壓低 90%』"}], "task_impact": []}
```
