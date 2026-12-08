# 獨立審查報告：2026-12-05-otto-scope-thesysdev-openui-genui-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 8cfb422fd6ef7cc2da4b2c1a9aefbc355e6eb77f5cf68db2335a9ab26b0a7dda
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-08
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-05-otto-scope-thesysdev-openui-genui-eval

- 筆記：`notes/2026-12-05-otto-scope-thesysdev-openui-genui-eval.md`
- 內容雜湊：以 `tools/review_ledger.py` 的 `content_hash` 重算為 `8cfb422f…6b0a7dda`，與派工一致。
- 範圍：facts、evidence、task_impact

## 1. 原始資料讀完度（source）

不在本次範圍。Threads 貼文、附圖和留言我都讀不到。作者聲明 `full` 照抄。

## 2. 事實查核（facts）

一手來源：`gh api repos/thesysdev/openui` 和它的 README（https://github.com/thesysdev/openui）；`vercel-labs/json-render` README（https://github.com/vercel-labs/json-render）。

| 筆記主張 | 一手來源結果 | 判定 |
|---|---|---|
| 維護者 thesysdev、MIT、TypeScript | API：license MIT、language TypeScript | 正確 |
| 17,723 stars、1,262 forks（2026-12-05） | 2026-12-08 查到 21,269 stars、1,692 forks。12-05 的快照無法回溯，數字往上走方向一致 | 無法查證快照值（minor） |
| 「up to 67% fewer tokens than JSON」，筆記解讀為「最高省 67%」 | README 第 24、164 行原文一致；benchmark 表最大是 contact-form −67.1% | 正確 |
| lang-core 不依賴框架；React／Vue 3／Svelte 5／Angular 綁定；LangChain／LangGraph；React Email；browser-bundle 支援 CDN、iframe、免建置；a2ui 支援 A2UI v1.0 | README 套件表第 94–111 行全部有 | 正確（官方另有 SwiftUI、Jetpack Compose、channels，筆記沒列，不算錯） |
| observability-cloud 是選配的 Thesys 雲端服務 | README 第 111 行：Cloud sink，事件送到 OpenUI Gateway | 正確 |
| Zod 定義元件結構、依元件庫自動產生 prompt、串流渲染 | README 第 43、50、166 行 | 正確 |
| 對照表把 json-render 寫成「JSON Schema 嚴格」。Zod 受控和依元件庫自動產生 prompt 只寫在 OpenUI 列，當成 OpenUI 的差異點 | json-render README 第 22 行寫 React renderer 需要 Zod 4；第 68–71 行用 `z` 定義 catalog；第 142 行有 `catalog.prompt()` 產生 system prompt；第 12 行說明 SpecStream 會串流漸進渲染 | **錯誤（blocking）** |
| 「實際節省幅度仍需對照實測」 | 官方 README 已經有 7 個情境對 Vercel JSON-Render 的 tiktoken 實測：總計 −52.8%，範圍 −45.4% 到 −67.1% | 筆記沒有提到既有基準（evidence 缺漏，見第 3 節，算 minor） |

**Blocking 理由**：T-20261205-05 本身就是「OpenUI vs json-render 選型」。筆記把 Zod 受控元件和自動產生 prompt 寫成 OpenUI 獨有。實際上 json-render 也用 Zod catalog，也會產生 prompt，也能串流。照這個前提寫選型矩陣，會把兩邊共同具備的能力誤判成差異點。

## 3. 證據分級（evidence）

- 一手來源已確認：授權、語言、套件清單、「up to 67%」措辭、Zod 和串流機制、observability-cloud 的性質。
- 二手：貼文和資訊卡上的 17,180★／+231。筆記標明來自附圖，分級正確。
- 推算或未查證：
  - json-render 列的「JSON Schema 嚴格、生態熟悉」沒有附出處，而且和一手來源不符，已列為上面那條 blocking。
  - 「67% 屬官方基準上限宣稱」方向正確，但官方已公開完整 benchmark：對 json-render 總計 −52.8%，最低 −45.4%。建議在筆記裡補上這組數字，T-05 步驟 1 再拿實測去對照官方數字（minor，不計入更正）。

## 4. 已完成任務的產出檔（task_impact)

- `T-20261205-05`：README 任務表標為 🔴 未做。`docs/openui-vs-json-render-eval.md` 不存在，沒有受影響的產出檔。實作的人要留意，選型矩陣不能照筆記對照表的「json-render＝JSON Schema、OpenUI＝Zod」寫。

## 結論

changes_requested，corrections 1。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 1, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "第 2 節對照表：json-render 強項寫「JSON Schema 嚴格」，Zod 受控與自動產生 Prompt 只列在 OpenUI 列，當成 OpenUI 的差異點", "problem": "json-render 也用 Zod 定義 catalog（React renderer 需要 Zod 4），也用 catalog.prompt() 產生 system prompt，也用 SpecStream 串流漸進渲染；兩邊共有的能力被寫成 OpenUI 獨有，會誤導 T-20261205-05 的選型矩陣", "evidence": "https://github.com/vercel-labs/json-render （README：Zod 4 需求、defineCatalog 搭配 z、catalog.prompt()、SpecStream）", "fix": "json-render 列改寫為「Zod catalog＋catalog.prompt()＋SpecStream 串流，輸出 JSON spec」；差異點改成輸出格式（JSON spec vs OpenUI Lang），再加上官方 benchmark：對 json-render 總計 −52.8%，最高 −67.1%"}], "task_impact": []}
```
