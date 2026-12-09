# 獨立審查報告：2026-12-06-kocpc-open-design-claude-design-oss-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: c4881793c106a0aea08100408484751ad997430d250edf5545bc2b69a06ea0f3
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-09
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-12-06-kocpc-open-design-claude-design-oss-eval

- 審查範圍：facts、evidence、task_impact
- 審查日期：2026-12-09
- 一手來源：`gh api repos/nexu-io/open-design`（metadata、根目錄、`skills/`、`design-systems/` 目錄列表、README.md）；原文 https://www.kocpc.com.tw/archives/641080

## 1. 原始資料讀完度（source）

不在本次範圍。source_review 照抄作者聲明 `full`。

## 2. 事實查核（facts）

| 主張 | 查核結果 | 出處 |
| --- | --- | --- |
| 原文標題、作者達小編、2026-04-30 發布、2026-10-21 更新、無留言區 | 相符 | https://www.kocpc.com.tw/archives/641080 |
| 原文快照：5K stars、72 小時 18,700 行、30+ 精簡為 19 Skills、71 套設計系統、HTML/PDF/PPTX/ZIP | 相符。原文稱這是 nexu-io 團隊的成果，但內嵌貼文是 Tom Huang 的自述；筆記把兩者都列為作者，可接受 | 同上 |
| 原文支援代理清單（Claude Code／Codex／OpenCode／Cursor／Gemini CLI／Qwen／Copilot 等） | 相符 | 同上 |
| 111,236 stars、Apache-2.0、2026-12-06 推送 | 寫作時的快照。2026-12-09 實查為 111,649 stars、Apache-2.0，最後推送 2026-12-09，與筆記的數字一致 | `gh api repos/nexu-io/open-design` |
| `skills/` 171 條目、`design-systems/` 154 項、151 套設計系統 | 目錄數相符（171／154）。README 寫「151 design-system packages」 | 同上；README L250、L416 |
| 26 種代理介面 | README 的 coding-agents 圖 alt 文字列了 26 個 CLI | README L134 |
| DeepSeek Harness 原生執行器、BYOK proxy 有 SSRF 防護 | 相符 | README L105、L137、L375–377 |
| HyperFrames 是 HeyGen 的開源框架，流程為 HTML+CSS+GSAP → 無頭 Chrome＋FFmpeg → MP4；Apache-2.0；11 套模板；93 個提示詞 | 相符 | README L220–243 |
| `brief → plugin → direction → design system → artifact → handoff → memory` | 相符。筆記寫成 `DESIGN.md`，README 寫 design system，意思相同 | README L345 |
| 無品牌時提供 5 個方向；五維自評閘門 | 相符 | README L348、L407、L573、L578 |
| 自評 1–5 分、`<3` 分重寫，禁紫色漸層、Inter 當主標等，宣稱避免 80% 返工 | 原文有這些說法；80% 是原文自己的說法，沒有數據 | 原文 |
| `curl -fsSL https://open-design.ai/install.sh \| sh -s <agent>`、`od mcp install` | 相符 | README L282–291 |
| macOS／Windows x64 桌面版、Docker | 相符 | README L251、L264–265、L308–315 |

**Minor（不計入更正）**

1. 第 0 段寫「`skills/` 171 條目（官方稱 100+ 功能技能＋渲染模板）」。README 說渲染模板放在獨立的 `design-templates/`，不在 `skills/` 裡（README L383）。建議改成「官方稱 100+ 功能技能；渲染模板另放 `design-templates/`」。
2. 第 0 段和第 2 段寫成 151 套都含 `manifest.json`／`tokens.css`。README L250、L416 明寫舊套件可能只有 `DESIGN.md`。建議改成「部分新套件含」，這也會影響「更適合程式化稽核」的前提強度。
3. 5 個方向的名稱（Monocle／Modern Minimal 等）來自原文圖 2。README 只寫「5 curated directions」，沒有列名稱。本次沒有查證圖片，名稱應標為二手來源（圖片）。
4. 第 2 段說 README 有遙測開關需核對。README L251 寫產品分析需同意才開，但「scrubbed safety and reliability telemetry is always on」。這可以補進安檢重點，屬於加強，不算錯。

## 3. 證據分級（evidence）

- **一手來源已確認**：倉庫數據、授權、目錄數、代理清單、HyperFrames、SSRF、安裝指令、工作流順序（GitHub API／README）。
- **二手來源**：原文的 5K、72 小時、18,700 行、80% 返工，以及圖片裡的方向名稱。筆記用表格清楚區分「文內快照」和「現行實查」。80% 標了「宣稱」，語氣恰當。
- 沒有發現把推算寫成事實、而且屬於 blocking 等級的地方。

## 4. 已完成任務產出檔（task_impact）

`T-20261206-08` 狀態是未做，「完成日期」和「實作紀錄」都是空白。repo 裡沒有可審的產出檔，所以沒有受影響的檔案。日後實作時，請參考上面 minor 第 2 點（不是每套都有 tokens.css）和第 4 點（有常開遙測）。

## 結論

沒有 blocking 錯誤，給 pass。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
