# 獨立審查報告：2026-12-05-ninedter-llm-usage-tracker-v030-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: d9ba89c551ffa8c98d0ee1d93feaf5e3406d00c0dfa2d64d8ecbb503cfe6d8e4
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-ninedter-llm-usage-tracker-v030-eval

- 筆記：`notes/2026-12-05-ninedter-llm-usage-tracker-v030-eval.md`
- 內容雜湊：以 `tools/review_ledger.py` 的 `content_hash` 重算為 `d9ba89c5…cfe6d8e4`，與派工一致，審查有效。
- 範圍：facts、evidence、task_impact

## 1. 原始資料讀完度（source）

不在本次範圍。作者聲明 `full` 照抄。使用者貼文本身我讀不到，所以「貼文宣稱 MIT」這句無法對照原貼文。

## 2. 事實查核（facts）

用 `gh api repos/ninedter/llm-usage-tracker` 查官方 repo，逐項核對：

| 筆記主張 | 一手來源結果 | 判定 |
|---|---|---|
| 21 stars、1 fork、最近更新 2026-11-30 | API：stars 21、forks 1、updated_at 2026-11-30T05:17Z、pushed_at 2026-11-30T15:58Z | 正確 |
| 版本 0.3.0 | `package.json` version 0.3.0；tag `v0.3.0` 存在（另有 v0.2.0）；沒有 GitHub Release 物件 | 正確 |
| 根目錄無 LICENSE、API license 為 null | 根目錄清單無 LICENSE；API `license: null`；`package.json` 也沒有 license 欄位，且 `"private": true` | 正確 |
| 四家：Claude、OpenAI/Codex、Grok、Google Antigravity | README 第 5 行原文列出這四家 | 正確 |
| localhost:3789、Docker 自架 | README Quick start：`docker compose up -d --build`，連到 `http://localhost:3789` | 正確 |
| Session／Tools／Files／Models 分析、Monitor 即時看工具呼叫 | README「Follow a live session」「Explore session history」兩段 | 正確 |
| VS Code／Antigravity IDE 側欄與狀態列 | README 第 44 行；`integrations/vscode/` 存在 | 正確 |
| 多機匯總 `edge/` | README 連到 `edge/README.md`（Track activity from another machine）；`edge/` 目錄存在 | 正確 |
| collector.py 需要 Python 3.9+，只讀對話 id、步數、修改時間；不讀 prompt／transcript／protobuf／憑證 | `integrations/antigravity/README.md` 第 3–15 行 | 正確 |
| 對話 id 用本機隨機金鑰做 HMAC-SHA256 | 同檔目錄表：ledger.db 裡的 id 只存 HMAC-SHA256 | 正確 |
| 私人目錄 0700 不掛進容器；公開快照 0644；mkstemp＋fsync＋os.replace；hub 端用 O_NONBLOCK\|O_NOFOLLOW | 同檔第 17–35 行 | 正確 |
| 文件以 macOS／POSIX 為預設 | 同檔提到「macOS system python3」，範例路徑都是 `/Users/...` | 正確，筆記也只說 Windows「未經驗證」，用語妥當 |

我沒有找到 blocking 的事實錯誤。

Minor（不算更正）：
- 技術棧那行寫「Python 3.9+ 本機采集器（`collector.py`）」，容易被讀成四家共用。其實 `collector.py` 只在 `integrations/antigravity/` 下。Claude 和 Codex 走 `hooks/` 裡的 hook（例如 `agent-monitor-hook.py`、`claude-hooks-config.json`）。T-20261205-13 第 1 步已經要求逐家審查，所以不會誤導實作。
- 「采集」應寫成台灣用字「採集」。
- 「本機已設每日 21:00 額度紀錄排程」是本機狀態，這次沒有核對。

## 3. 證據分級（evidence）

- 一手來源已確認：repo 中繼資料、LICENSE 缺漏、四家支援、埠號、edge 和 IDE 擴充、Antigravity collector 的資安設計（GitHub API 和官方 README）。
- 二手：「貼文宣稱 MIT」來自使用者貼文。筆記明寫「貼文宣稱」，並另外寫出 repo 實況，分級正確。
- 推算：「Windows 11 相容性未經驗證」寫成待驗證，沒有寫成事實，分級正確。

沒有把二手或推算寫成事實語氣的地方。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-13`：README 任務表標為 🔴 未做。`docs/llm-usage-tracker-windows-eval.md` 不存在。沒有產出檔，所以沒有受影響的地方。

## 結論

pass，corrections 0。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
