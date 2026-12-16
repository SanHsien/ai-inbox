# 獨立審查報告：2026-11-15-chatgpt-dots-custom-permissions-eval

- reviewer: codex/gpt-6.1-sol@01a27f29-f1c2-7001-acdd-5e898daac7cf
- content_sha256: 40015771b5b9779b0fe1640a546e9d0a7aedb35f0acaabf918b3837973136645
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: changes_requested；corrections: 1；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a27f29-f1c2-7001-acdd-5e898daac7cf

---
結論：`changes_requested`，1 處阻擋問題。筆記對登入畫面的保護保證過廣，須限縮為官方支援的登入流程。

已依 `tools/review_ledger.py --hash` 確認內容雜湊與指定值相符。未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   沿用作者聲明 `unavailable`；作者圖片未檢視，留言數填 `-1`。

2. **事實查核**

   官方文件支持桌面與網頁的設定路徑、Custom Rules、Auto-review，以及本機存取須另行授權。[權限控制](https://learn.chatgpt.com/docs/dots/controls)、[電腦連線](https://learn.chatgpt.com/docs/dots/computers-and-apps)

   **阻擋問題**：第 1 節概括宣稱，遇到密碼登入畫面就會暫停畫面擷取並交由人工接管。官方只承諾「支援的登入流程」會暫停，透過安全表單讓憑證不暴露給模型；不能延伸成所有登入頁都自動停止擷取。這會影響使用者判斷何時能安全輸入密碼。[官方安全 FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)

3. **證據分級**

   - **一手來源已確認**：自訂規則可能出錯、不能覆蓋核心安全要求；提示注入防護只能降低風險。[權限控制](https://learn.chatgpt.com/docs/dots/controls)、[官方安全 FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
   - **二手轉述**：匿名社群規則範本，原貼文不可追溯，不能視為官方建議。
   - **推算／未查證**：確認疲勞的情境評估，以及本機防線「更嚴格」的比較，未附對照實測。
   - **輕微事項**：現行官方文件允許連接多台電腦，每個執行緒一次使用一台；筆記的單一本機描述宜補版本日期。這不證明撰寫當時錯誤，不列阻擋。[電腦連線](https://learn.chatgpt.com/docs/dots/computers-and-apps)

4. **任務與產出影響**

   本篇為 `archived`，沒有 `T-...` 任務、完成紀錄或需追查的任務產出。交叉參照文件不等於本篇產出，`task_impact` 為空。

下一步：限縮登入保護敘述並補官方連結，再針對該處複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節將密碼登入畫面的保護概括為自動暫停畫面擷取並交由人工接管。",
      "problem": "官方只對支援的登入流程說明暫停與安全表單保護，沒有承諾所有密碼登入畫面都會停止擷取。這項泛化會誤導安全輸入憑證的判斷。",
      "evidence": "https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs",
      "fix": "改為：支援的登入流程會暫停，由使用者透過安全表單或接管完成登入；不可假設任意登入畫面都會自動停止擷取，也不要在對話或文件中提供密碼。"
    }
  ],
  "task_impact": []
}
```
