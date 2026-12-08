# 獨立審查報告：2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: e880c4acc836c38c256177db79d0b909475523306d16f00f04771c01a9ab10fc
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-1weiho-open-slide-10k-stars-agent-slides-eval

- 審查範圍：facts, evidence, task_impact
- 內容雜湊核對：`tools/review_ledger.py --hash` 算出 `e880c4ac…ab10fc`，與派工一致。

## 1. 原始資料讀完度（source）

不在本次範圍。Threads 貼文與留言審查者讀不到，未重查 2,179 讚／61 留言等計數；照抄作者聲明 `partial`。

## 2. 事實查核（facts）

| 主張 | 結果 | 出處 |
|---|---|---|
| 倉庫 `open-slide/open-slide`，原 `1weiho/open-slide` 移轉 | 已確認（舊路徑轉址到新倉庫；CHANGELOG 早期 PR 連結仍指 `1weiho/open-slide`） | `gh api repos/1weiho/open-slide` → `open-slide/open-slide` |
| MIT、建立 2026-04-26、推送 2026-12-04、10,266 stars／741 forks／124 issues | 已確認；今日為 10,329／745／127（時間點快照差異） | `gh api repos/open-slide/open-slide` |
| `@open-slide/core@2.6.0`、`@open-slide/cli@2.0.1`，2026-11-28 發布 | 一手已確認 | GitHub releases；npm registry time 欄 |
| pnpm@10.17.0 + Turbo monorepo；`packages/core`、`packages/cli` | 已確認 | 根目錄 `package.json` |
| 內建技能 create-slide／apply-comments／create-theme／current-slide／slide-authoring | 一手已確認 | `packages/core/skills/` |
| `@babel/parser`／`@babel/types` 用於 `src/editing/` 回寫 | 依賴與目錄已確認 | `packages/core/package.json` 第 75–76 行、`packages/core/src/editing` |
| Agent Panel 支援 claude／codex，用既有登入免 API Key，首次開啟在工作區安裝 SDK | 一手已確認 | `packages/core/src/agent/providers/{claude,codex}.ts`；README 第 19–26 行 |
| 固定 1920 × 1080 畫布；匯出 HTML／PDF／PPTX；svgl 品牌 Logo；Vercel OSS Program 2026 | 一手已確認 | https://github.com/open-slide/open-slide README 第 7、46–48、72 行 |
| v1.0.6 PR #54 修 Windows `/@fs/` 磁碟機路徑 | 一手已確認 | `packages/core/CHANGELOG.md` 第 677–683 行 |
| 作者 Yiwei Ho | 已確認 | `gh api users/1weiho` |
| 對照表中 Artifact PDF 點陣、PPTX 圖表為圖片、pptx skill 不忠實還原 | 與本庫實測一致 | `docs/claude-artifact-slides-export-test.md` 第 46、108、111、126 行 |

無 blocking 錯誤。

### Minor（不計入 corrections）

1. 「`svgl` 整合 `1,500+` 品牌 Logo」：官方 README 只寫 brand logo search via svgl，未給數字；審查者抓 https://api.svgl.app 目前回傳 686 筆。建議刪掉 1,500+ 或改為「依 svgl 官方 API，約 690 筆（2026-12-08）」。
2. 倉庫結構只列 `apps/demo`、`apps/web`，實際還有 `apps/desktop`（根 `package.json` 有 `dev:desktop` 腳本）。不影響待辦。
3. 「CHANGELOG 顯示自 v1.0.6 起已修過 Windows 路徑」可補後續相關修正：#172 Inspect overlay 路徑分隔符、#604 Windows command shims 找 agent CLI（`packages/core/CHANGELOG.md` 第 533、61 行），對 Windows 實測待辦有參考價值。

## 3. 證據分級（evidence）

- 一手已確認：倉庫中繼資料、版本、技能清單、README 功能、CHANGELOG 條目、作者身分。
- 二手（作者 Threads 自述）：「半年開發」、按讚／留言／瀏覽數；筆記已標為貼文內容。
- 推算／未查證：「1,500+ 品牌 Logo」（見 Minor 1）；表格中 open-slide 的「本機離線」優點屬設計推論，筆記已明寫「尚未在本機 Windows 11 實測」，語氣得當。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261205-01`：README 狀態 🔴 未做，`docs/open-slide-windows-export-eval.md` 不存在，無受影響產出檔。前提（三條路線短板、open-slide 支援三種匯出與 Windows 路徑已修）經查成立。

```json
{"verdict": "pass", "source_review": "partial", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
