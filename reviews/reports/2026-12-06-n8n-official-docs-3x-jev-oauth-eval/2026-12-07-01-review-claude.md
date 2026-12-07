# 獨立審查報告：2026-12-06-n8n-official-docs-3x-jev-oauth-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 66330e929154c8493429fdd6daf53e4539906bd8b2a9695483f4d88c8e9420af
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：n8n 官方技術基準與 3.x 演進（2026-12-06-n8n-official-docs-3x-jev-oauth-eval）

- 審查日期：2026-12-07
- 審查範圍：facts、evidence、task_impact（source 不在本次範圍）
- 審查依據：`docs/source-review-sop.md` 清單第 1～4 項

## 1. 原始資料讀完度（source）

不在本次範圍。source_review 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 筆記主張 | 查核結果 | 出處 |
|---|---|---|
| Stable 3.4.4／Beta 3.5.3 | 正確 | https://docs.n8n.io/changelog |
| GitHub 213.3k stars、61.8k forks、Sustainable Use License | 正確（審查時 213.4k，屬時間差）；另有 n8n Enterprise License（LICENSE_EE.md），筆記未提，minor | https://github.com/n8n-io/n8n |
| 頂層有 `.agents/`、`.claude/`、`.claude-plugin/`、`.opencode/skills/setup-mcps/`、AGENTS.md、CLAUDE.md、REVIEW.md、agent-harness.lock.json；topics 含 mcp-server／mcp-client | 正確 | https://github.com/n8n-io/n8n |
| docs 支援網址加 `.md`、提供 `llms.txt` | 正確（Google OAuth 文件頁頭連到 llms.txt 並說明加 `.md`） | https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service.md |
| **2026-09-30「官方內建 TypeSafe AI (Jev) 節點」** | **錯誤**。日期與功能描述正確（回傳決定＋信心值；priority／routing／review／confidence gating）。但 n8n 整合頁寫明此節點由 Typesafe AI 夥伴建置維護、經 n8n 驗證，屬 partner-built verified community node，不是 n8n 內建／核心節點。changelog 本身也沒有說是 built-in。自架與 Cloud 都需要自己的 TypeSafe AI API key（Cloud 部分方案可用 Gateway credits） | https://n8n.io/integrations/typesafe-ai/ ；https://docs.n8n.io/changelog |
| Agents：2.40（2026-09-21）、3.3（2026-11-17）Archive/Restore、MCP `archive_agent` | 正確（2.40 為 Preview；`archive_agent` 取代 `delete_agent`）。changelog 用詞是「agents」，「Standalone」為筆記自稱，minor | https://docs.n8n.io/changelog |
| Durable Scheduler 2.45（2026-10-20）預設啟用；every N 分／秒改從發布時刻起算；停用開關 Deprecated | 正確 | https://docs.n8n.io/changelog |
| 3.1（2026-11-03）Git Promote；憑證密鑰不進 Git | 正確。筆記漏寫此功能為 **Enterprise 的 Preview**，minor | https://docs.n8n.io/changelog |
| 3.4.1（2026-11-26）Node and Credential Policies，Preview，Enterprise | 正確（Cloud 與自架皆可） | https://docs.n8n.io/changelog |
| 2.35（2026-08-18）Self-hosted Assistant，Docker／Daytona sandbox＋SearXNG | 正確（亦可用 Brave Search API；Preview） | https://docs.n8n.io/changelog |
| Managed OAuth2 限 Cloud、14 項節點；自架必須 Custom OAuth2 | 正確（14 項清單核對無誤） | https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service.md |
| Docs／Sheets／Slides 需同時啟用 Drive API；Vertex AI 需 Cloud Resource Manager API | 正確 | 同上 |
| 3,071 integrations、14,136 workflows | 未逐一查核（快照型數字，非核心），minor | — |
| 任務步驟 2 的「`2.33+` 自訂 Scope」 | changelog 2.33 條目是 SharePoint Excel，無 Google 自訂 Scope；此說法來自交叉參照筆記 `notes/2026-12-06-deanlin-raymond-n8n-core-nodes-workflows-eval.md` 第 91 行（2.33.0 Google/MS 自訂 Scope 紀錄），非本筆記列的官方來源。實作時應補上 GitHub release notes 出處，minor | https://docs.n8n.io/changelog |

## 3. 證據分級（evidence）

- 第 1 節大部分主張屬「一手來源已確認」（changelog、官方 OAuth 文件、GitHub 首頁）。
- 「官方內建 TypeSafe AI 節點」被寫成一手事實語氣，但一手來源（n8n 整合頁）顯示是夥伴建置的驗證社群節點 → 已列為 finding（與事實錯誤合併為一筆）。
- 「可視為大型 Monorepo 導入多 Agent 護欄的重要對照樣本」屬作者推論，語氣尚可，minor。
- 「`2.33+` 自訂 Scope」屬二手轉引（來自另一篇筆記），建議明寫出處，minor。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261206-12`：未完成，`docs/n8n-selfhosted-upgrade-and-oauth-checklist.md` 不存在，無產出受影響。實作時要注意上面 minor 的 2.33 出處問題，以及 Git Promote 為 Enterprise Preview。
- `T-20261122-05`（未勾選）：`notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md` 第 196 行執行步驟第 10 點寫「n8n 官方於 2026-09-30 推出」「平台內建 System One 分流器之正式整合案例」，第 198 行 DoD 寫「n8n `TypeSafe AI` 官方節點」，都建立在「官方內建」的錯誤前提上。現有產出 `docs/system-one-decision-model-landscape.md` 尚未提到 n8n，目前沒有受影響。只回報、不修改。

## 結論

有 1 筆 blocking：TypeSafe AI (Jev) 節點被認定為 n8n 官方內建節點，實際上是 Typesafe AI 建置、n8n 驗證的夥伴節點。這屬於工具歸屬認錯，而且已經寫進待辦 T-20261122-05，會誤導實作，所以給 `changes_requested`。其他核心事實都和官方來源一致。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "第 1 節 3.：「2026-09-30 — 官方內建 TypeSafe AI (Jev) 節點」（第 2 節亦稱官方節點）", "problem": "n8n 整合頁寫明此節點由 Typesafe AI 夥伴建置維護、經 n8n 驗證，屬 partner-built verified community node，不是 n8n 內建／核心節點；changelog 也未稱 built-in；使用需自備 TypeSafe AI API key（Cloud 部分方案可用 Gateway credits）", "evidence": "https://n8n.io/integrations/typesafe-ai/ ; https://docs.n8n.io/changelog", "fix": "改為「2026-09-30 n8n changelog 公告 TypeSafe AI 節點（Typesafe AI 夥伴建置、n8n 驗證的社群節點，需自備 API key）」，並同步修正 T-20261122-05 第 10 點與 DoD 的「官方／內建」用詞"}], "task_impact": [{"task": "T-20261122-05", "file": "notes/2026-11-22-jev-typesafe-six-day-open-source-ecosystem-catalog.md", "issue": "第 196 行步驟 10「n8n 官方於 2026-09-30 推出」「平台內建 System One 分流器」與第 198 行 DoD「n8n TypeSafe AI 官方節點」建立在錯誤前提上；產出 docs/system-one-decision-model-landscape.md 目前未提及 n8n，尚未受影響"}]}
```
