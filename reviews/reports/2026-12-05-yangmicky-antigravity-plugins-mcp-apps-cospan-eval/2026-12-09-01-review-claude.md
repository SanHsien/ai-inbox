# 獨立審查報告：2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 7be7a85f76649317618677f130719ad95809574869c896b8de5d55fdaefb57ad
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-09
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-yangmicky-antigravity-plugins-mcp-apps-cospan-eval

- 審查日期：2026-12-09
- 範圍：facts, evidence, task_impact
- 內容雜湊：以 `tools/review_ledger.py` 的 `analysis_text` 計算，結果為 `7be7a85f…57ad`，與派工一致，審查期間筆記未變動。

結論：`pass`，更正 0 處（3 項 minor 寫在正文）。

## 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `full`；我沒有重讀 Threads 原文、圖片與留言。

## 2. 事實查核：通過

以 GitHub API（2026-12-09）一手核對四個倉庫：

- `modelcontextprotocol/ext-apps`：存在，描述為 MCP Apps 協定的官方 spec 與 SDK，用途是在 AI 聊天介面內嵌 UI。筆記描述正確。現為 3,221 stars（筆記寫 3,198，四天差距屬正常成長）。
  - 出處：https://github.com/modelcontextprotocol/ext-apps
- `keli-wen/cospan`：MIT 授權正確；README 自述「zero-dependency CLI, native host plugin, and stdio MCP server」，Node.js `>= 20.6`，符合「純 Node 零依賴」。
  - 指令格式為 `/cospan-<harness>`，harness 含 claude、codex、agy、dsh、grok，`skills/` 下有 `claude`、`codex` 目錄，所以 `/cospan-claude`、`/cospan-codex` 成立。
  - 「看板」成立：`web/cospan-board.js` 存在。
  - 支援 DeepSeek Harness（`dsh`），筆記圖中「DeepSeek」正確。
  - 出處：https://github.com/keli-wen/cospan （README 第 14、36、159、230 行附近）
- `Domush/antigravity-plugin-context-mode`：MIT 正確；「90%+」是 README 自述，筆記用「號稱／宣稱」標示，語氣恰當。安裝位置 `~/.gemini/config/plugins/context-mode` 與筆記的外掛目錄一致。
  - 出處：https://github.com/Domush/antigravity-plugin-context-mode
- `biTQ-m/awesome-antigravity-plugins`：存在，描述含 Antigravity plugins 與 UI Sidecars 精選清單，筆記正確。
  - 出處：https://github.com/biTQ-m/awesome-antigravity-plugins
- Antigravity 條款摘要（允許未修改 harness 經支援介面執行；禁止在官方 runtime 外使用 OAuth 憑證、改作 raw model proxy）與官方條款第 6 條一致，也與本批前次審查 `r-2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md` 的核對結果一致。
  - 出處：https://antigravity.google/terms
- 本機 `agent-relay` 有 Ed25519 簽章、在暫時 worktree 驗證後合併：與維護者記憶 `project-agent-relay.md` 紀錄相符。

Minor（不計入更正）：
- M1：筆記寫 MCP Apps 側欄以 `mcp-app-development` 生成。`ext-apps` 倉庫內的技能名稱是 `create-mcp-app`、`add-app-to-server`、`convert-web-app`、`migrate-oai-app`，查無 `mcp-app-development`（出處：https://github.com/modelcontextprotocol/ext-apps/tree/main/plugins/mcp-apps/skills ）。這可能是貼文作者自己的用詞，建議標成「貼文用詞」，或改寫成官方技能名。
- M2：stars 數字是 2026-12-05 的快照，已有成長；建議註明查詢日期（筆記標題列已寫 `2026-12-05`，可接受）。

## 3. 證據分級：通過

- 四個倉庫的事實都標示為一手 GitHub 查證，經複核成立。
- 「90%+」標成作者宣稱，分級正確。
- 額度數據標成脫敏示意，沒有當事實使用。
- Minor M3：`source_review_note` 提到參考了「Meta AI 對 8 張附圖的文字整理」。依 SOP，平台自動產生的內容不是證據。第 0 段的圖片摘要如果只來自 Meta AI 整理，就不該寫成「8/8 張圖內容核對」。這一項屬 `source` 範圍，本次沒有審，只提醒整合者，或交給審 source 的人確認。
- 「`agent-relay` 穩定度與安全邊界遠高於剛起步的 `cospan`」是主觀比較，不是可查核的事實。它只用來支持「不採納 cospan」的決定，不影響待辦，所以算 minor。

## 4. 任務與產出影響：通過

- `T-20261205-08`：尚未完成（筆記狀態 pending）。目標檔 `docs/antigravity-context-mode-and-ext-apps-eval.md` 在 repo 與 `C:\GitHub\ai-inbox\docs` 都不存在，沒有產出檔建立在錯誤前提上。
- 任務前提（context-mode 是 MIT、本機外掛、要先過靜態掃描；ext-apps 是官方規格；禁止抽取 OAuth 憑證）都已核實成立。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
