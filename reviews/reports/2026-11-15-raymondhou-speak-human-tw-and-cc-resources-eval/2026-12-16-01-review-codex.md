# 獨立審查報告：2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval

- reviewer: codex/gpt-6.1-sol@01a27eb5-031c-7320-8eea-b45d2ab82893
- content_sha256: dafca4bcc3cf6f54b67a19ecf9741764df9d2f73bff97282a5b5601d670f7016
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a27eb5-031c-7320-8eea-b45d2ab82893

---
結論：`changes_requested`，有 1 項核心證據錯誤。筆記內容雜湊與派工值一致；全程未修改檔案。

1. **原始資料讀完度：不在本次範圍。**  
   `source_review` 沿用作者聲明 `full`；圖片不計入本次查核，留言數填 `-1`。

2. **事實查核：主要內容吻合。**  
   已核對固定版本的 v1.4.0、47 組詞表、38 類痕跡、42 條現有案例與40 條舊評測。授權分別為 [MIT](https://github.com/Raymondhou0917/speak-human-tw/blob/14885da5c91ed7ca2972f084599edcdd2a32ad04/LICENSE)及 Starter Kit 的 [CC BY-NC-SA 4.0](https://github.com/Raymondhou0917/claude-code-resources/blob/1320df1e396e7630b09d2dc80fae4b2c96861d54/LICENSE)，筆記敘述一致。

3. **證據分級：PR #6 的實測結果被寫錯。**  
   第 0 節與第 1 節把狀態行、表格改成散文寫成使用者實測結果。但貢獻者後續明確更正：合成樣本中，原規則的狀態摘要行有 **3/20 次整行消失**；表格、章節標題與 metadata 在20次測試中均未受影響。測試只載入兩份規則檔，並非完整 Skill 實測。筆記因此把初始猜測擴寫成錯誤的實測結論，影響採納風險判斷，列為 blocking（須修正）。[實測與更正留言](https://github.com/Raymondhou0917/speak-human-tw/pull/6#issuecomment-5173524650)

   其餘證據分級合理：上游評測列為作者自報，平台問題列為讀者回報，跨平台與安全隔離保留未驗證限制。

4. **已完成任務產出：未發現受影響項目。**  
   唯一任務 `T-20261115-16` 已完成，已讀 `docs/speak-human-tw-assessment.md` 全文，並核對歷史檢查器與測試原始碼。文件未沿用上述錯誤實測結論；其不整包替換、先保護引用與網址的裁決仍有獨立依據。本輪未重跑歷史測試。

下一步：整合者修正兩處 PR #6 摘要，複審只核對這項更正與差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 0 節與第 1 節將 PR #6 描述為狀態行、表格被改寫成散文的實測案例。",
      "problem": "貢獻者後續已更正失效機制：合成樣本中狀態摘要行在原規則下有 3/20 次整行消失，表格、章節標題與 metadata 均未受影響。筆記把初始猜測當成實測結論，並擴大受影響範圍。",
      "evidence": "https://github.com/Raymondhou0917/speak-human-tw/pull/6#issuecomment-5173524650",
      "fix": "同步修正第 0 節與第 1 節：明寫這是貢獻者的有限合成樣本實測，只載入 SKILL.md 與 protected-list.md；觀察到狀態摘要行遭刪除，未觀察到表格改寫。保留不直接全域套用的風險判斷，但不要稱其為表格改成散文的實證。"
    }
  ],
  "task_impact": []
}
```
