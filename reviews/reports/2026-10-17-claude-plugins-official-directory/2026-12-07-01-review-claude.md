# 獨立審查報告：2026-10-17-claude-plugins-official-directory

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 1fb2560df9d7dabae85f4417aad1b19b41b5bd5f1dc43df1f05dc307649455ff
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-10-17-claude-plugins-official-directory

- 審查日期：2026-12-07
- 審查範圍：facts, evidence, task_impact（source 不在本次範圍）
- 查證方式：以 `gh api` 直接讀 GitHub 官方 repo `anthropics/claude-plugins-official`（metadata、README、plugin 原始檔、commit 歷史、issue #7024／#1272）

## 1. 原始資料讀完度（source）

不在本次範圍。source_review 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 筆記主張 | 查證結果 | 出處 |
|---|---|---|
| repo 建立於 2025-11-20 | 正確（created_at 2025-11-20T18:36:20Z） | https://api.github.com/repos/anthropics/claude-plugins-official |
| 語言 Python、授權 Apache-2.0 | 正確 | 同上 |
| 2026-10-17 約 4.09 萬星、單日 +1,552 | 歷史星數無法用一手來源回溯，屬貼文附圖轉述；目前 49,344 星，量級合理。筆記已註明來源是貼文附圖 | 同上 |
| README：第三方改到 claude.ai/directory/manage 送件、PR 沒人看、marketplace.json 逐步只留 Anthropic 自家插件 | 正確，README 原文相符 | https://github.com/anthropics/claude-plugins-official/blob/main/README.md |
| README 警語：Anthropic 不控制、不驗證插件內的 MCP server／檔案 | 正確 | 同上 |
| 安裝指令 `/plugin install <name>@claude-plugins-official` | 正確 | 同上 Installation 段 |
| #7024：約 2026-11-05 起 command hook 與本機 MCP 只收已驗證組織 | 正確（issue 2026-11-06 開，仍 open） | https://github.com/anthropics/claude-plugins-official/issues/7024 |
| #1272：後台顯示已發布卻不在市集 | 正確（2026-04-07 開，已 closed） | https://github.com/anthropics/claude-plugins-official/issues/1272 |
| claude-code-setup：作者 Isabella He／Anthropic、v1.0.0 | 作者正確（README 寫 Isabella He，plugin.json author 為 Anthropic）。版本在 2026-12-03 commit `7e7f47e4` 升為 1.0.1，筆記 12-06 整併時沿用 1.0.0（minor） | https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup |
| 檔案清單（plugin.json、README、SKILL.md、references/ 五檔） | 正確；另有 LICENSE 與一張示意 png 未列（minor） | 同上 |
| 純唯讀、無 hook、無腳本 | 正確：SKILL.md 明寫 read-only，無 hooks/ 目錄、無腳本檔 | 同上 SKILL.md |
| 觸發詞、掃描 package.json 等五種 manifest 與 `.claude/`、`CLAUDE.md`；各類推 1–2 項、單類 3–5 項 | 正確 | SKILL.md、README.md |
| 1.3 架構圖列 Code Review／Frontend Design／Security／Cloud-DevOps 插件 | 示意性質。code-review、frontend-design、security-guidance、claude-security、github、gitlab、terraform 存在；圖上寫的 AWS／Azure 串接在目錄中找不到對應資料夾（minor，示意圖） | `plugins/`、`external_plugins/` 目錄列表 |
| 2 節「宣告格式（plugin.json 或 YAML）」 | 官方 manifest 只有 `.claude-plugin/plugin.json`；YAML 只出現在 SKILL.md frontmatter（minor） | README「Plugin Structure」段 |

結論：核心事實（repo 身分、授權、送件規則改版、README 安全警語、issue 內容、claude-code-setup 內容）全部有一手來源支持，沒有 blocking 錯誤。

## 3. 證據分級（evidence）

- 一手來源已確認：README 改版內容與警語、建立日期、授權、語言、#7024／#1272、claude-code-setup 結構與唯讀性質、安裝指令。
- 二手（轉述）：2026-10-17 星數 40,886／+1,552（貼文附圖），筆記已寫明出處。
- 推算／未查證，寫成事實語氣（minor，建議改語氣）：
  - 1.4 節「Windows 11 原生環境完全相容」：SKILL.md Phase 1 用的是 bash 語法（`ls -la … 2>/dev/null`），在 Windows 上依賴 Claude Code 的 Git Bash；筆記沒有實測紀錄。建議改成「依賴 Git Bash，未實測」。
  - 1.2 節標題「從『野蠻生長』到『官方驗證』」仍保留「官方驗證」字樣，與第 0 段已更正的結論（README 明說不驗證）矛盾；內文已更正，只剩標題。建議改成「官方集中目錄」。
  - 1.2 節「社群開發者普遍共鳴」：第 0 段自述 Threads 無網友留言，「普遍共鳴」沒有支撐，屬作者推論。

以上皆為語氣／標題層級，依 SOP 第 6 條列 minor，不計入 corrections。

## 4. 已完成任務的產出檔（task_impact）

- `T-20261017-07` → `docs/claude-plugins-official-review.md`：開頭已有 2026-11-16 更正段，寫明 README 警語、external_plugins 不經驗證、送件改版；external_plugins 清單（Asana、Context7、Firebase、GitHub、GitLab、Laravel Boost、Linear、Playwright、Serena、Terraform＋Discord、fakechat、iMessage、Telegram）與目前 repo 實際目錄一致。未發現建立在錯誤前提上的段落。
- `T-20261017-08`：產出是本機已安裝的個人 plugin（agent-advisor-claude、myr2d2），走自建 marketplace，不受官方目錄送件規則影響；前提無誤。

無 task_impact 項目。

## 結論

pass。核心事實皆經一手來源確認；只有 minor：claude-code-setup 版本已升到 1.0.1、檔案清單漏 LICENSE／png、架構圖 AWS／Azure 示意、「plugin.json 或 YAML」、「Windows 完全相容」與「官方驗證」標題的語氣。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
