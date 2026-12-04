# 獨立審查報告：2026-12-01-kangtinyou-skill-preinstall-security-audit-prompt-eval

- reviewer: codex/gpt-6.1-sol@01a24013-64e2-72d1-bc08-151492388873
- content_sha256: 8f4e4b8d6f71fe8a402caaf2a9d1a5c01c7ff04f7c17530d1809c7c8ca6ff4ad
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24013-64e2-72d1-bc08-151492388873

---
結論：`changes_requested`，共 2 處更正。未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   未讀取 Facebook 原文、4 張圖片及留言；貼文日期、互動數與提示詞內容未重新確認，需 Chrome 道補讀。保留作者的 `source_review: full`，不據此新增更正。

2. **事實查核**

   Snyk 官方確認：掃描 3,984 個 Skills，534 個（13.4%）有至少一項 CRITICAL 問題，1,467 個（36.82%）有至少一項安全問題。這是 **2026-02-05 的研究快照**，不是目前市場比例。[官方研究](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)

   **更正 1：第 32 行的嚴重度分類需釐清。** 官方導言雖也提及憑證暴露，但詳細分類表將寫死金鑰及不安全憑證處理列為 HIGH；CRITICAL 列的是提示詞注入、惡意程式與可疑下載。建議照分類表改寫例子，並補官方連結。

3. **證據分級**

   - **一手已確認**：Snyk 數字；本機全域規範要求兩項掃描；本機掃描器原始碼明載「靜態啟發式、通過不代表安全」。可支持掃描與人工覆核互補的結論。
   - **二手轉述**：筆記整理的 Facebook 提示詞、圖片與留言內容，本次未獨立確認。
   - **未查證／判斷**：提示詞適合非工程師屬評估；版本鎖定已落地的說法缺證據。

   **更正 2：第 59～60 行把版本鎖定寫成既有治理，證據不足。** 已讀的[查核清單第 12 節](docs/agent-skills-curation-and-context-budget-spec.md#12-挑選第三方技能的查核清單改寫自貼文作者的提示詞)、`skill-vetting` 與實際全域規範，未見安裝版本須鎖定審查 SHA 的要求。應補既有條文／實作證據，否則改為建議補強，並收斂「無系統缺口」的結論。

4. **任務與驗收影響**

   本篇無任務 ID、無已完成任務，沒有對應產出須回報。歸檔決策是否維持，交由整合者在更正後判斷。

   本機未找到本篇審查紀錄或報告；`revised_at` 為 2026-12-01。Git 歷史因物件讀取權限失敗，未核實修訂差異。內容雜湊已比對，與指定值一致。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第32行將寫死金鑰／憑證外洩納入CRITICAL問題例子。",
      "problem": "官方導言措辭較廣，但詳細分類表將Secret Detection及Credential Handling列為HIGH；筆記未區分分類。",
      "evidence": "https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/#the-toxicskills-threat-taxonomy",
      "fix": "按詳細分類表改寫CRITICAL例子，將寫死金鑰與不安全憑證處理另列HIGH，補官方研究連結及快照日期。"
    },
    {
      "kind": "evidence",
      "claim": "第59至60行認定版本鎖定符合既有治理，並據此判斷沒有系統缺口。",
      "problem": "已查閱的全域規範、skill-vetting及所引查核清單未提供鎖定審查SHA安裝的既有要求；不能把這項建議視為已落地。",
      "evidence": "docs/agent-skills-curation-and-context-budget-spec.md:264-319",
      "fix": "補既有條文或實作證據；否則標為建議補強，收斂沒有系統缺口的結論，再評估是否維持歸檔。"
    }
  ],
  "task_impact": []
}
```
