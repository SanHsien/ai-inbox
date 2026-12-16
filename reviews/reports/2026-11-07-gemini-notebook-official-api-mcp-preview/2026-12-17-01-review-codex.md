# 獨立審查報告：2026-11-07-gemini-notebook-official-api-mcp-preview

- reviewer: codex/gpt-6.1-sol@01a2806b-6783-77a0-ae48-176d490e1545
- content_sha256: 7cb4ff84feb890932513739475bdc49395563c48350b87394ccc459d1e8225d6
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2806b-6783-77a0-ae48-176d490e1545

---
**結論：`changes_requested`，3 項 blocking 更正。** 已完成指定三項範圍，未修改檔案。依 repo 的內容雜湊算法核對，與派工值一致。

1. **原始資料讀完度：不在本次範圍。**

   未重讀 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不代表本次重新確認。

2. **事實查核：須更正三處。**

   - **工具數量與 PDF 支援已過時。** 官方現行 MCP 文件列出 8 個工具，新增 `upload_source`，可上傳 PDF 等檔案，單次上限 4 MiB。應更新標題、第 2 節與評估限制，或明確限定為歷史版本。本次證據不能反推 11 月當時已經支援。[官方 MCP 文件](https://developers.google.com/notebook/docs/mcp)
   - **把廣泛 scope 寫成整個專案權限，會誤導安全判斷。** `cloud-platform` 是 OAuth 授權範圍；實際資源操作仍受 IAM（身分權限管理）限制。另開未綁計費專案，也不能據此認定同一帳號的憑證只影響該專案。[Google Cloud 授權說明](https://docs.cloud.google.com/docs/authentication#authorization_methods_for_google_cloud_services)
   - **ADC 與廣泛 scope 並非唯一接入方式。** 官方將 ADC（自動尋找憑證）列為本機開發捷徑，也提供 OAuth client 流程，僅申請 `notebook` scope。應把第 3 節改成「官方 ADC 快速入門採用此方式」，避免將其寫成 API 必要條件。[官方驗證文件](https://developers.google.com/notebook/docs/authentication)

   核心判斷仍成立：現行工具沒有問答、摘要取回或刪除功能；資訊取回、產物生成、Drive 與 Workspace 支援仍列於路線圖。[官方路線圖](https://developers.google.com/notebook/docs/roadmap)

3. **證據分級：主要來源可核對，另有少量 minor。**

   - **一手已確認**：官方預覽版、個人帳號限制、端點、現行工具清單與方案額度。[官方概覽](https://developers.google.com/notebook/docs)、[額度文件](https://developers.google.com/notebook/docs/rate-limits)
   - **二手轉述**：作者圖卡、留言與省額度心得；本次未獨立確認社群內容。
   - **推算／未查證**：未提供實測的省額度效益、失敗是否無提示，不宜寫成必然行為。
   - **Minor**：官方已明載 ADC access token 一小時到期，可移除「文件未載明」；來源上限單位是 500,000 **words**，宜改成「50 萬詞」。改名日期也已有官方公告可補連結。這些不另計 findings。[MCP 文件](https://developers.google.com/notebook/docs/mcp)、[額度文件](https://developers.google.com/notebook/docs/rate-limits)、[改名公告](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html)

4. **已完成任務產出：已讀，僅回報影響。**

   本篇只有已完成任務 `T-20261107-05`。工具與測試已移至 `SanHsien/agent-safety-checks`，本次讀到：

   - [工具第 414 行](C:/GitHub/agent-safety-checks/tools/verify_cloud_persistence_audit.py:414)：命中 `cloud-platform` 會要求人工審查，但統一標為 `HIGH`。
   - [測試第 208 行](C:/GitHub/agent-safety-checks/tests/test_verify_cloud_persistence_audit.py:208)：單獨出現該 scope 也必須回報異常。

   保留人工複核提醒合理；其意義應是「檢查最小權限」，不能解讀為已取得全專案權限。靜態 Bearer／`ya29.` 偵測的必要性不受上述更正影響。未重跑測試，不對歷史綠燈重新背書。

下一步由整合者修正三處，再只核對修訂差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "標題與第 2 節以目前僅有 7 個工具、不能上傳 PDF 作為評估前提。",
      "problem": "官方現行文件列出 8 個工具，新增 upload_source，可上傳 PDF 等檔案。這是現況過時；不能據此斷言 11 月原始版本也錯。",
      "evidence": "https://developers.google.com/notebook/docs/mcp",
      "fix": "更新工具數量、PDF 支援與上限；若保留歷史描述，明確標示版本日期並追加現況。"
    },
    {
      "kind": "fact",
      "claim": "第 3 節將 cloud-platform scope 外洩描述成取得整個 GCP 專案權限。",
      "problem": "OAuth scope 不會額外授予帳號原本沒有的 IAM 權限；使用專用未綁計費專案，也不能單獨構成帳號憑證的資源隔離。",
      "evidence": "https://docs.cloud.google.com/docs/authentication#authorization_methods_for_google_cloud_services",
      "fix": "說明暴露範圍取決於 scope、帳號既有 IAM 權限及其他存取限制；隔離建議須納入測試帳號與最小權限。"
    },
    {
      "kind": "fact",
      "claim": "第 3 節將 ADC 登入與同時申請 cloud-platform、notebook 寫成官方接入必要條件。",
      "problem": "官方另提供 OAuth client 流程，只申請 notebook scope；ADC 是本機開發的快速入門選項。",
      "evidence": "https://developers.google.com/notebook/docs/authentication",
      "fix": "區分 API 驗證需求與 ADC 快速入門範例，補上只使用 notebook scope 的官方替代流程。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261107-05",
      "file": "C:/GitHub/agent-safety-checks/tools/verify_cloud_persistence_audit.py",
      "issue": "第 414–418 行對 cloud-platform 命中要求人工審查並統一標為 HIGH；應明確界定為權限複核提醒，不能沿用筆記的全專案權限推論。"
    },
    {
      "task": "T-20261107-05",
      "file": "C:/GitHub/agent-safety-checks/tests/test_verify_cloud_persistence_audit.py",
      "issue": "第 208 行測試要求單獨出現 cloud-platform 即回報異常；這只能驗證本地提醒政策，不能證明帳號具有全專案權限。"
    }
  ]
}
```
