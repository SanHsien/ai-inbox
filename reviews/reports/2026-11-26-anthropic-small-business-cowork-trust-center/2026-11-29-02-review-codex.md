# 獨立審查報告：2026-11-26-anthropic-small-business-cowork-trust-center

- reviewer: codex/gpt-6.1-sol@01a22332-2455-7fe3-a4ce-dd2ffb652285
- content_sha256: dda39b678f4241aee9b4bf5420d61232ec188fb6a97493cee1468bbbdfec5cd5
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 4；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22332-2455-7fe3-a4ce-dd2ffb652285

---
**結論：`changes_requested`，共 4 處更正。** 未修改任何檔案；審查結束時內容雜湊仍與指定值一致。

1. **原始資料讀完度（source）**

   已讀 Trust Center 五個公開分頁及官方產品公告。補充提供的 Trust Center HTML 只有載入框架，不含動態分頁內容；本次改以公開網頁核對。

   圖片及內嵌影片未逐一檢視，因此移除結果的 `source` 範圍，保留作者的 `partial`，不把審查者的存取限制列為筆記錯誤。實際看過圖片 0 張、留言 0 則；官方頁面沒有社群留言計數。未申請或讀取受限文件。

2. **事實查核（facts）**

   發現四處需改：

   - **27 是新增整合數，不是整合總數。** 2026-09-15 官方公告確認 43 個工作流、27 項新增整合，同頁 Monday Brief 段落另列 37 個合作連接器。[官方擴充公告](https://claude.com/resources/articles/claude-for-small-business-launches-new-workflows-integrations-and-training-programs)
   - **人工核准是預設行為，不能寫成所有動作永遠逐次核准。** 官方允許使用者調整核准頻率，也描述授權工作流自行處理潛客回覆。[官方產品頁](https://claude.com/solutions/small-business)
   - **ISO 42001 年度監督稽核不等於 RSP 執行認證。** 官方明確區分 AI 管理系統認證與自願性 RSP；筆記把兩者合併解讀。[官方 FAQ](https://trust.anthropic.com/faq?s=x9fqw5wvl0m3xrqey5u6wx)
   - **合規項目實列七項，且不宜統稱六項認證。** SOC 報告、ISO 認證、HIPAA 適用條件及 FedRAMP 授權應分開表述，保留產品與環境邊界。[Trust Center 矩陣](https://trust.anthropic.com/)

   其餘已核對：BAA 適用及排除範圍、商業產品預設不訓練、Claude for Work 刪除後最多保留 30 天及違規例外、加密與邏輯隔離說明，均有[官方 FAQ](https://trust.anthropic.com/faq?s=x9fqw5wvl0m3xrqey5u6wx)支持。子處理商逐項計數為 [22 家](https://trust.anthropic.com/subprocessors)；文件清單確認 Cowork v5、FISMA v1.0 等名稱，但未核對受限文件內文。[官方文件目錄](https://trust.anthropic.com/resources)

   已讀補充提供的官方 CVE 紀錄：漏洞描述成立，影響安裝程式版本為 **低於 1.1.3363**；後續安全指引宜補上此版本界線。[官方 CVE 紀錄](https://cveawg.mitre.org/api/cve/CVE-2026-22561)

3. **證據分級（evidence）**

   上述確認事項屬一手來源。27 項整合的總數解讀、永久逐次核准及 RSP 認證推論，超出來源支持範圍，須依下列 findings 修正。沒有以二手報導或搜尋摘要取代官方證據。

4. **已完成任務產出（task_impact）**

   不在本次範圍。筆記僅列未完成的 `T-20261126-01`；未審其目標文件，不填產出影響。下一步由作者修正後送再審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 4,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "標題及第 0.1 節將整合規模表述為 27 項",
      "problem": "官方公告的 27 指新增整合，不能當成整合總數；同頁另列 37 個合作連接器。",
      "evidence": "https://claude.com/resources/articles/claude-for-small-business-launches-new-workflows-integrations-and-training-programs",
      "fix": "改為 43 個工作流、27 項新增整合，補上公告日期與連結；標題同步修正。"
    },
    {
      "kind": "fact",
      "claim": "第 0.1 節把所有外部動作描述為必須逐次人工核准",
      "problem": "官方確認預設等待核准，但允許調整核准頻率及授權工作流自行執行，不能表述為永久不可調整的限制。",
      "evidence": "https://claude.com/solutions/small-business",
      "fix": "保留預設核准的描述，補充可調整的授權行為；第 1 節的強制核准要求應標為本專案建議。"
    },
    {
      "kind": "evidence",
      "claim": "第 0.2 節將 ISO 42001 解讀為 RSP 接受第三方年度監督稽核",
      "problem": "年度監督稽核針對 ISO AI 管理系統認證；官方明確區分此認證與 RSP 有效執行的認證，筆記推論過度。",
      "evidence": "https://trust.anthropic.com/faq?s=x9fqw5wvl0m3xrqey5u6wx",
      "fix": "分開描述 ISO 42001 認證、年度監督稽核及其與 RSP 的關聯，不宣稱 RSP 本身已獲該認證。"
    },
    {
      "kind": "fact",
      "claim": "第 0.2 節以六項核心認證概括合規清單",
      "problem": "正文實列七項，且報告、認證、HIPAA 適用條件與 FedRAMP 授權不是同一類資格。",
      "evidence": "https://trust.anthropic.com/",
      "fix": "改稱主要合規項目，分列資格類型及適用產品、部署環境，移除錯誤的六項計數。"
    }
  ],
  "task_impact": []
}
```
