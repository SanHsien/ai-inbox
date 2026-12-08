# 獨立審查報告：2026-12-05-ryanchou0210-x-post-reader-fxembed-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 2de6b812b70195e08223d01ae38a232067bb8da7d1e422e3a0981bdc3c8e122f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-05-ryanchou0210-x-post-reader-fxembed-eval

- 審查範圍：facts、evidence、task_impact
- 筆記內容雜湊（review_ledger.content_hash 實算）：`2de6b812b70195e08223d01ae38a232067bb8da7d1e422e3a0981bdc3c8e122f`，與派工一致。
- 一手來源：GitHub API `repos/escape9th/x-post-reader`、README.md、`scripts/xpost.py`（main 分支，最新 commit `ff67d14`，2026-10-18）。

## 1. 原始資料讀完度（source）

不在本次範圍。source_review 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 主張 | 一手來源核對結果 |
|---|---|
| 倉庫 `escape9th/x-post-reader`、MIT、建立 2026-10-09、最近推送 2026-10-18 | 正確（https://api.github.com/repos/escape9th/x-post-reader） |
| 168 stars、16 forks | 2026-12-08 實查為 201 stars、19 forks；屬時間快照，minor |
| `scripts/xpost.py` 12.1 KB、純標準庫 | 正確（12125 bytes；import 只有 argparse/json/os/re/sys/urllib） |
| 另有 `mcp/server.py`、`SKILL.md` | 正確；MCP 需另外 `pip install "mcp<2"`（README） |
| 讀 `HTTP_PROXY`/`HTTPS_PROXY` 與 Windows 系統代理 | 正確（README「安装」段與 xpost.py docstring） |
| 走 `api.fxtwitter.com/2/...` 與 v1 | 正確但**不完整**：單則推文 `v1_tweet()` 依序嘗試 `api.fxtwitter.com` → `api.vxtwitter.com` → `cdn.syndication.twimg.com`（xpost.py 第 40–42、76–79 行；docstring 也寫 "and Twitter's official syndication endpoint"）。見更正 1 |
| 唯讀、不能發文按讚、無私密內容；search 淺索引常回空/404 | 正確（README「局限 / Limitations」） |
| 本庫 `templates/agent-reach/SKILL.md` 2026-11-16 警告「禁止使用 `agent-reach configure twitter-cookies`（會複製 Chrome 個人 Cookie）」 | **錯誤**：該警告（第 30 行）談的是需登入平台首次使用會複製 Chrome 登入、以及禁止 `configure --from-browser`；沒有點名 `configure twitter-cookies`。同檔第 84–87 行仍把 `configure twitter-cookies` 列為可用指令（Cookie 由使用者提供、經環境變數傳入）。見更正 2 |

Minor（不計入 corrections）：stars/forks 數字建議標明是實查當日快照；README 另寫鏡像 API 限流約 1000 次/分鐘，筆記「風險留意」可補。

## 3. 證據分級（evidence）

- 一手已確認：倉庫中繼資料、檔案組成、零依賴、代理、讀取能力與限制（README／原始碼）。
- 推算／未附出處：§1 Why 的「匯入 Cookie 方案有極高資安外洩與封號風險」不是 README 說法，是筆記自己的推論（封號風險在本庫 agent-reach 範本有 issue #498 使用者回報可佐證，但屬二手）。語氣可改成註明出處，minor。
- §2「完全免 Cookie、免登入」：原始碼確認不讀 Cookie、不需登入，屬一手確認；但「只連 api.fxtwitter.com」的隱含說法與原始碼不符（更正 1）。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-04`：README.md 第 64 行狀態為「🔴 未做」，產出檔 `docs/x-post-reader-fxembed-eval.md` 不存在，尚無受影響產出檔。
- 但任務「具體做法」第 1 步「確認…無不明外連除 `api.fxtwitter.com`」建立在錯誤前提上：照此標準，實作者會把 `api.vxtwitter.com` 與 `cdn.syndication.twimg.com` 誤判為不明外連，或漏寫這兩個第三方依賴的風險。已列為更正 1，請整合者連同 README.md 第 64 行任務列一併修正。

## 結論

兩處 blocking：（1）外連端點描述不完整並寫成任務驗收前提；（2）錯誤轉述本庫 agent-reach 範本的警告內容。verdict：`changes_requested`。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1,
 "corrections": 2, "scope": ["facts", "evidence", "task_impact"],
 "findings": [
  {"kind": "fact", "claim": "§1 How 圖與 §3 T-20261205-04 第 1 步「確認無不明外連除 api.fxtwitter.com」", "problem": "xpost.py 讀單則推文時會依序 fallback 到 api.vxtwitter.com 與 Twitter 官方 cdn.syndication.twimg.com，不只連 api.fxtwitter.com；任務驗收前提因此錯誤", "evidence": "https://github.com/escape9th/x-post-reader/blob/main/scripts/xpost.py （第 4、40-42、76-79 行）", "fix": "How 圖與風險段改為「fxtwitter 為主，fallback vxtwitter 與 Twitter syndication」；任務第 1 步改為確認外連僅限這三個端點，並把 vxtwitter 穩定性列入風險"},
  {"kind": "fact", "claim": "§2「templates/agent-reach/SKILL.md 在 2026-11-16 特地加註警告，禁止使用 agent-reach configure twitter-cookies（會複製 Chrome 個人 Cookie）」", "problem": "2026-11-16 警告禁止的是 configure --from-browser 與在主帳號 Chrome 啟用需登入平台，未點名 configure twitter-cookies；同檔仍把 configure twitter-cookies 列為可用指令（Cookie 由使用者提供）", "evidence": "templates/agent-reach/SKILL.md 第 30 行、第 84-87 行", "fix": "改寫為「2026-11-16 警告禁止 configure --from-browser、需登入平台會複製 Chrome 登入；讀 X 仍需提供 auth_token/ct0 Cookie，x-post-reader 可免除此需求」"}
 ],
 "task_impact": [{"task": "T-20261205-04", "file": "README.md", "issue": "第 64 行任務列與筆記 §3 第 1 步「無不明外連除 api.fxtwitter.com」前提錯誤；產出檔 docs/x-post-reader-fxembed-eval.md 尚未建立"}]}
```
