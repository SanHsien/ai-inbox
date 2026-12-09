# 獨立審查報告：2026-12-06-bnext-anthropic-3x-faster-performance-sprint-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: d5d117cb207166de7eff65aaa389e1de019fa6285ab5702b72d658d60a4523f3
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-09
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-06-bnext-anthropic-3x-faster-performance-sprint-eval

- 審查日期：2026-12-09
- 範圍：facts, evidence, task_impact
- 內容雜湊：以 `tools/review_ledger.py` 的 `analysis_text` 計算，結果為 `d5d117cb…23f3`，與派工一致。

結論：`changes_requested`，更正 1 處（另有 3 項 minor）。

## 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `full`。

## 2. 事實查核：1 處更正

一手原文：https://claude.dev/blog/how-we-made-claude-ai-faster/ （2026-09-23，作者 Raymond Wang、Sam Attard、Issac G.）

逐項核對後，以下主張與原文相符：
- 使用 Claude Tag（beta），模型是約當 Opus 5.5 的內部研究模型；透過 Datadog MCP 分析資料。
- 量測方法：Valgrind 指令數、React commits、V8 呼叫數、style recalc、DOM mutations；以 begin-frame 控制鎖定 120 Hz（8.33 ms，240 begin-frames）。
- 指令數減少 48%／31%，對應實機耗時減少 78%／44%。
- em dash 讓頁面凍結約 1 秒，修正約 20 行。
- CLS 約 0.008；56 px prerender 頁尾，約 100 ms 後收起，`0.18 × 56 ≈ 10 px`。
- jsdom 靜態殼：14 種視窗尺寸、誤差 ≤1 px、擊鍵交接測試。
- 6,900 個 hooks、900 個 store 訂閱；`:has()` 每次 DOM 變動多 24 ms；每日 50 萬次隱藏重載；IndexedDB 每分鐘複製 2 次快照。
- 同時超過 150 條執行緒；近 200 個 flags，已清掉逾半；900 行 PR 只省 2 ms，被否決。
- 8/13 對 8/27 的 p75：13 項指標幾何平均快 3.1 倍；網頁可輸入時間 3.1 s → 0.55 s；桌面冷啟動 1.9 倍；Cowork 送出 19 倍；串流阻塞約 750 ms → 約 200 ms。
- 合併 3,000+ 次修改，0 事故、0 回滾；重現測試 20/20。
- 原文說第 95 百分位與超長對話仍有改進空間。

二手來源：https://www.bnext.com.tw/article/92386/anthropic-claude-ai-3x-faster-performance-sprint
- 2026-09-28 刊出，作者李先泰，註明 AI 初稿。
- 文中確實引用 RuntimeWire，指出成果是公司自述、沒公開流量樣本。筆記引用正確。

更正（blocking）：
- F1：第 1 段 Key Metrics 寫「開新對話 `0.8s → 0.3s`；載入雲端對話 `2.6s → 0.73s`」，產品與情境標錯了。
  - 原文的 0.8 s → 0.3 s 是「開新的 Claude Code session」，不是 claude.ai 開新對話。
  - 2.6 s → 0.73 s 是「載入 Claude Cowork 雲端 session」。
  - 這兩個數字數位時代都沒有寫，是作者從一手原文轉寫時標錯的，等於把指標歸到錯的產品。
  - 建議改為「Claude Code 新 session 啟動 `0.8s → 0.3s`；Cowork 雲端 session 載入 `2.6s → 0.73s`」。

Minor（不計入更正）：
- M1：第 0 段寫「抓出側邊欄 `31%` 在可操作後仍跳動」。原文的 31% 指「網頁載入中，有 31% 在可操作後還有內容位移」；側邊欄是調查起點和主要例子，31% 不是側邊欄專屬的比例。建議改寫成「31% 的網頁載入在可操作後仍有位移（由側邊欄跳動調查發現）」。
- M2：第 2 段寫 Anthropic「明言最慢 `5%`」仍待改進。原文用的是「第 95 百分位」，意思相同，但原文沒有「最慢 5%」這個說法，建議改用原文用語。
- M3：一手原文的發布日期（2026-09-23）沒有寫進筆記，建議補上，好跟數位時代的 09-28 區分。

## 3. 證據分級：通過

- 筆記已把 3.1x 標成「Anthropic 官方自述、非獨立第三方稽核」，並引用 RuntimeWire 的保留意見（經數位時代轉述），分級正確。
- F1 屬轉寫錯誤，不是證據分級問題，已列在第 2 項。

## 4. 任務與產出影響：通過（只回報）

- `T-20261206-02`：尚未完成。目標檔 `docs/ai-performance-ratchet-spec.md` 在審查 repo 與 `C:\GitHub\ai-inbox\docs` 都不存在（現有的 `docs/ratchet-rule-linter-and-hook-eval.md` 是另一篇筆記的產出，與本任務無關）。
- 任務步驟引用的前提都已核實成立：確定性代理指標、先驗證與 wall-clock 相關、beginFrame、`PerformanceObserver` 原始 layout-shift、14 視窗對齊與擊鍵測試、900 行換 2 ms 被駁回、V8 two-byte 正則、56 px prerender。F1 的指標標錯沒有進入任務步驟。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "開新對話 0.8s → 0.3s；載入雲端對話 2.6s → 0.73s", "problem": "一手原文中 0.8s→0.3s 是開新 Claude Code session，2.6s→0.73s 是載入 Claude Cowork 雲端 session；筆記把指標歸到錯的產品／情境（數位時代原文也沒有這兩個數字）", "evidence": "https://claude.dev/blog/how-we-made-claude-ai-faster/", "fix": "改為「Claude Code 新 session 啟動 0.8s → 0.3s；Cowork 雲端 session 載入 2.6s → 0.73s」"}], "task_impact": []}
```
