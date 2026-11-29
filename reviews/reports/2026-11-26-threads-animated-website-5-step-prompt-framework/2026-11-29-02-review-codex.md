# 獨立審查報告：2026-11-26-threads-animated-website-5-step-prompt-framework

- reviewer: codex/gpt-6.1-sol@01a22533-6f80-71c3-a937-fbeda0849b17
- content_sha256: e8c18281ce3b32b120d93aa4b158ce660183d802628cd1853ea219ce9539c0bd
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a22533-6f80-71c3-a937-fbeda0849b17

---
結論：`changes_requested`，1 處更正。內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料讀完度（source）**  
   未完成，從結果 scope 排除。筆記未附原始 Threads URL；網頁查證因帳號用量限制受阻，無法搜尋原文、核對圖片與留言。貼文留言計數未知，實讀圖片及留言均為 0。保留作者的 `unavailable`，不把存取限制列為錯誤。

2. **事實查核（facts）**  
   已核對筆記引用的本庫規範與範本；原貼文六段步驟、作者及遊艇範例無法查證，不予背書。發現 1 處更正：
   
   - **位置**：[筆記](notes/2026-11-26-threads-animated-website-5-step-prompt-framework.md)第 1 節工程缺口第 2 點。
   - **問題**：將 `verify_hero.py` 描述為「結構檢查」，並稱引用規範第 7 節涵蓋「視覺截圖驗收閉環」，與實作不符。
   - **證據**：[範本](templates/zero-build-hero-injector-skill.md)第 2 節步驟 4 的驗證器使用真實瀏覽器檢查像素、滑鼠互動、context 恢復及資源釋放；[規範](docs/zero-build-shader-hero-sections-spec.md)第 7 節列出動態測試，未列截圖驗收流程。
   - **建議**：改為瀏覽器動態與像素驗證；若要加入截圖人工驗收，應另列為分析者建議。

3. **證據分級（evidence）**  
   - **一手來源已確認**：本庫存在主體盤點、反罐頭設計、減少動畫偏好與瀏覽器驗證規範。
   - **二手來源**：第 0 節是作者整理的貼文轉述，未取得原文比對。
   - **推算／未查證**：減少遺漏的預期效益、浮誇角色設定的設計風險，筆記已明示未做對照實測，無須另列更正。

4. **任務影響（task_impact）**  
   本篇為 `archived`，沒有任務 ID 或已完成任務，因此沒有任務產出檔需回報。下一步由整合者修正驗證方式的描述；原始來源另待補審。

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
      "claim": "第 1 節工程缺口第 2 點對 verify_hero.py 與第 7 節驗收方式的描述",
      "problem": "verify_hero.py 實際包含真實瀏覽器動態與像素驗證，不能概括為結構檢查；引用規範第 7 節也未列出視覺截圖驗收閉環。",
      "evidence": "templates/zero-build-hero-injector-skill.md：第 2 節步驟 4 與內嵌 verify_hero.py；docs/zero-build-shader-hero-sections-spec.md：第 7 節",
      "fix": "改為瀏覽器動態與像素驗證，列明互動、context 恢復及 reduced-motion 等檢查；截圖人工驗收若要保留，另標為分析者建議。"
    }
  ],
  "task_impact": []
}
```
