# 獨立審查報告：2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval

- reviewer: claude/opus-5.5@b89109a0-80a5-4267-a16d-23ab72a8e751
- content_sha256: f5207f7c4353290ba19534bcbae96ef3479ce49cb1dbf152081fe760ea089006
- role: audit；lane: chrome；scope: source, facts, evidence, task_impact
- reviewed_at: 2026-11-30
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）

---
# 強模型覆核報告：2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval

- 角色：audit；範圍：source、facts、evidence、task_impact
- 查核日期：2026-11-30
- 讀取方式：Facebook 貼文與官方 X 文章用已登入的 Claude in Chrome 讀。Chrome 曾多次逾時，所以貼文全文另用內建瀏覽器（未登入）讀過，連結預覽卡也在那裡看；登入後的留言區由 Chrome 讀到。官方文件與 X 原圖用內建瀏覽器讀。

## 1. 原始資料讀完度（source）

- 貼文：https://www.facebook.com/will.fans/posts/1606150151539068/ 全文讀完。痛點三項、待命區、`tool_search`、MCP、prefix caching、計費、「工具越多，省得越明顯」與支援模型，都與筆記的轉述相符。例外見更正 1。
- 發文時間：頁面資料中，`post_id` 1606150151539068 旁的 `creation_time` 是 1795161940，換算為 2026-11-20T08:05:40Z，也就是 16:05:40+08:00，筆記正確。登入頁面的文字另有「上午12:05」，與這個值不同，原因未查證；本次沒有重做懸停提示，時間以 `creation_time` 為準。
- 圖片：1 張 X 文章連結預覽卡（Google AI Studio 主視覺），沒有看到作者另外上傳的圖片。X 原圖也已開啟，是同一張主視覺。
- 留言：登入後頁面顯示「尚無留言」，頁面資料也有 `total_count` 0（頁面另有一個 1037，未查證它屬於哪個項目，不當作留言數）。貼文計數 0、讀到 0，沒有留言可排序或展開。
- 判定：`full`，1 張圖、0 則留言，與作者相同。

## 2. 事實查核（facts）

- [工具檢索官方文件](https://aistudio.google.com/docs/tool-retrieval)：預覽版、`v1beta` Interactions API 限定、`generateContent` 不支援、6 款型號、`short_description` 或 `description` 第一句、伺服器端搜尋的額外模型呼叫與計費、靜態載入可能較便宜的情況、遠端 MCP 整台延後載入，以及已載入工具會留到對話結束，都與筆記相符。
- 同一份文件與[官方 X 文章](https://x.com/GoogleAIStudio/status/2123489911684866251)都列出伺服器端（預設）與客戶端兩種檢索模式。筆記沒有寫後者，見更正 2。
- [Interactions API 快取文件](https://aistudio.google.com/docs/caching)：只支援隱式快取，並可用 `usage.total_cached_tokens` 查看命中的 token 數，相符。[`generateContent` 版快取文件](https://aistudio.google.com/docs/caching?generate-content=true)：顯式快取適用於 Gemini 3／2.5，不支援 Gemini 4，相符。
- 官方 X 文章寫 Gemini 3.6 以上與所有 Gemini 4 模型，也寫到 prefix caching；筆記對第 6、8 點的對照相符。
- 作者姓名與 Microsoft MVP 身分：與[講師介紹](https://www.duotify.com/Training/Detail/32)相符。

## 3. 證據分級（evidence）

- 比較表的延遲與準確率都標明尚無公開基準或尚待實測，分級適當。
- 第 3 節第 2 點「目前多數既有 Gemini SDK 串接仍基於 `generateContent`」沒有出處，卻寫成事實。見更正 3。

## 4. 任務與產出檔（task_impact）

- 這篇只有 `T-20261122-04` 一項任務，還沒勾選完成。`docs/gemini-tool-retrieval-and-mcp-spec.md` 已存在，所以一併核對：第 2 節、第 2.1 節與第 3.1 節沒有區分伺服器端與客戶端模式，受更正 2 影響；搜尋這份檔案的「client-side」「客戶端」「execution」，也沒有找到客戶端檢索的說明。檔案已存在不代表任務已驗收。
- 更正 1、3 的原句沒有出現在這份產出檔。

## 覆核前面的報告

- 01：時間更正錯誤，03 已改回；本次以 `creation_time` 確認 16:05:40+08:00。01 的另外兩處更正（`defer_loading` 的出處、多列的型號）有原文依據。
- 02：姓名、API 限制、6 款型號、搜尋計費與快取的更正，都有一手資料支持。至於沒有來源的數字與效能判斷，目前筆記已移除數字，並把效能標為待實測，處理方向合理；本次沒有重建當時的筆記版本。
- 03：改回時間與兩處引文的更正都正確。
- 04：摘要截短、Gemini 4 快取限制與工具跨輪保留的更正，都有官方文件支持。
- 05、09：`facts`、`evidence`、`task_impact` 都給 `pass`。09 審的是目前的內容雜湊，漏了更正 2、3；05 審的是較早版本，本次沒有重建那個版本，不判定它是否也漏了。
- 06：審的是較早版本，本次沒有重建；它的 `full` 判定與本次相同，對那一版的其他結論無法重驗。
- 07：X 原圖是 2784×1114，圖片更正正確。它說時間提示採瀏覽器時區，本次沒有重做懸停，無法確認這個說法；換算後的時間正確。它核對的範圍沒有提到客戶端檢索，也沒有指出「多數既有」缺少出處；但它審的是較早版本，本次沒有重建，不判定那一版是否有同樣問題。
- 08：審的是目前的內容雜湊；圖片、留言與 `full` 判定正確，但漏了更正 1。
- 各份報告都沒有把作者的 `full` 下修。

## 更正

1. 第 0 節第 3 點把「目前為預覽版（Preview）」放在「官方硬限制（貼文未提）」之下，但貼文第一句就寫目前是 preview 階段。貼文沒提的是 `v1beta` Interactions API 限定與不支援 `generateContent`。出處：https://www.facebook.com/will.fans/posts/1606150151539068/
2. 第 0 節第 4、7 點、第 2 節流程圖與比較表，把伺服器端檢索寫成 Tool Retrieval 的全部。官方另有 `execution: "client"` 模式，由應用程式自己搜尋，每次搜尋多一次往返；`defer_loading` 只適用於伺服器端檢索。每次搜尋多一次模型呼叫、計入 `total_tool_use_tokens` 的計費說明，也限於伺服器端檢索。出處：https://aistudio.google.com/docs/tool-retrieval （「Choosing a retrieval mode」「Pricing and token usage」「Limitations」）、https://x.com/GoogleAIStudio/status/2123489911684866251
3. 第 3 節第 2 點「目前多數既有 Gemini SDK 串接仍基於 `generateContent`」沒有統計或出處，無法查證。出處：`notes/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md` 第 3 節第 2 點。

## 結論

changes_requested，3 處更正。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": 0, "corrections": 3, "scope": ["source", "facts", "evidence", "task_impact"],
 "findings": [
  {"kind": "source", "claim": "官方硬限制（貼文未提）：……此功能目前為預覽版（Preview），僅限 v1beta 的 Interactions API 支援", "problem": "貼文第一句就寫目前是 preview 階段；貼文沒提的是 v1beta Interactions API 限定與不支援 generateContent。2026-11-26 的 source 審查（08）漏了這點", "evidence": "https://www.facebook.com/will.fans/posts/1606150151539068/", "fix": "改成「貼文已提到預覽階段；貼文未提的是僅限 v1beta Interactions API，以及 generateContent 不支援」"},
  {"kind": "fact", "claim": "工具檢索由 Google 伺服器端託管；每次觸發 tool_search 都會產生一次額外的模型呼叫（第 0 節第 4、7 點、第 2 節流程圖與比較表）", "problem": "這是預設的伺服器端模式，不是全部。官方另有 execution: client 模式，由應用程式搜尋，每次搜尋多一次往返；defer_loading 與這項搜尋計費說明只適用於伺服器端檢索。審查目前版本的 09 漏了這點", "evidence": "https://aistudio.google.com/docs/tool-retrieval（Choosing a retrieval mode、Pricing and token usage、Limitations）；https://x.com/GoogleAIStudio/status/2123489911684866251", "fix": "把相關敘述、流程圖與比較表限定為「伺服器端檢索（預設）」，並補上客戶端檢索：應用程式自己搜尋、每次搜尋多一次往返，且同一請求不能混用兩種模式"},
  {"kind": "evidence", "claim": "目前多數既有 Gemini SDK 串接仍基於 generateContent", "problem": "沒有統計或出處，無法查證，卻寫成事實。審查目前版本的 09 漏了這點", "evidence": "notes/2026-11-22-will-gemini-api-tool-retrieval-on-demand-schema-eval.md（第 3 節第 2 點）", "fix": "改成「若既有串接使用 generateContent，導入前須評估遷移到 v1beta Interactions API」，刪除「目前多數」"}
 ],
 "task_impact": [
  {"task": "T-20261122-04", "file": "docs/gemini-tool-retrieval-and-mcp-spec.md", "issue": "任務尚未勾選完成，但產出檔已存在。第 2 節、第 2.1 節第 4 列與第 3.1 節第 1 點沒有區分檢索模式，把伺服器端搜尋與 total_tool_use_tokens 計費寫成 Tool Retrieval 的通則；應限定為伺服器端檢索，並補上客戶端檢索模式"}
 ]}
```
