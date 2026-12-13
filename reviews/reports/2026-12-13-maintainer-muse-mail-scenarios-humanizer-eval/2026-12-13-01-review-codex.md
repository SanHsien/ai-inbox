# 獨立審查報告：2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval

- reviewer: codex/gpt-6.1-sol@01a26f87-33d5-7d53-94f9-5b84f63e8f6b
- content_sha256: 7e4804f5fb6f20a583ed57ba79f47bf542f83a8c161679d50dfa9f8da2232463
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-13
- verdict: changes_requested；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a26f87-33d5-7d53-94f9-5b84f63e8f6b

---
結論：`changes_requested`，共 3 項 Blocking。未修改任何檔案；依 repo 入帳算法核對，內容雜湊符合指定值，審查期間未變。

1. **原始資料讀完度：不在本次範圍**

   保留作者聲明 `partial`。本次未看作者圖片、未讀留言；不重判來源讀完度。

2. **事實查核**

   - **已確認**：Muse Mail 與個人信箱分離，建立它不會取得 Gmail／Outlook 收件匣權限；可轉寄特定信件、驗證外部寄件地址及由助理寄信。[官方說明](https://www.meta.com/help/superintelligence/1149305437517250/)
   - **已確認**：Power／Maximum 的官方月費與每週額度，符合筆記所列。[官方方案](https://www.meta.com/hi-in/help/subscriptions/1021145227643680/)
   - **已確認**：兩個 GitHub 專案的 fork 關係；換路技能 README 的測試數字、版本說明，以及 Humanizer 的 31 項編輯線索，與筆記大致一致。[換路技能](https://github.com/kevintsai1202/muse-find-a-way)、[Humanizer](https://github.com/kevintsai1202/Humanizer-zh-TW)

   **Blocking 1：確認機制寫得過度絕對。**  
   筆記第 0.1 節把寄信、刪信、取消訂閱等操作全部描述成逐次確認。官方區分：購買每次須核准；其他操作可取得任務、網站或連接器的持續授權。應補上權限設定條件，避免使用者誤認每次都有攔截。[官方權限說明](https://www.meta.com/help/superintelligence/1385290430137537/)

   **Blocking 2：任務引用的詞表誤排除「手機」。**  
   `templates/muse-humanizer-zh-tw-prompt.md:232` 把「手機」列為應避免的大陸用語，但教育部辭典收錄此詞，釋義為行動電話。這會誤導 `T-20261213-01` 的候選詞分類；應允許「手機」，不要形成替換規則。[教育部辭典](https://dict.concised.moe.edu.tw/dictView.jsp?ID=45231&la=0&powerMode=0)

3. **證據分級**

   - **一手已確認**：上述官方功能、方案與可讀取的 GitHub 文件。
   - **作者自述／二手資料**：技能效能數字已明確歸屬上游單次測試，未冒充獨立驗證，這點合格。
   - **未獨立確認**：指定 commit 內容頁無法開啟；本機攻略原稿、靜態掃描輸出、精確星數與部分介面細節未取得可重查證據。不能將本次查到的 `main` 文件當成指定 SHA 的驗證；也不因讀不到而列為錯誤。

   **Blocking 3：提示詞缺少上游授權聲明。**  
   筆記第 0.2 節將範本列為可整份使用的實質衍生內容；實際範本只有 MIT 字樣，沒有上游著作權與完整許可聲明。上游 LICENSE 要求複本或實質內容保留兩者。應先補齊授權，再作為完整可轉用範本交付。[上游 LICENSE](https://github.com/kevintsai1202/Humanizer-zh-TW/blob/main/LICENSE)

4. **任務與產出影響**

   - `T-20261213-01`：未完成，`docs/muse-humanizer-zhtw-vocab-diff.md` 尚不存在。現有輸入範本第 232 行的詞彙誤分類，以及缺漏的授權聲明，須由整合者處理，避免帶入後續產出。
   - `T-20261213-02`：未完成，`docs/muse-find-a-way-fallback-eval.md` 尚不存在。未發現已完成產出需回修；其唯讀比較、安全限縮與防編造方向未見 Blocking。

下一步：修正上述三處；複審只核對修訂差異與授權補件。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0.1 節將寄信、下單、刪信與取消訂閱描述成一律逐次確認。",
      "problem": "官方只有購買明確要求每次核准；其他操作可能依持續授權執行，不能概括為逐次確認。",
      "evidence": "https://www.meta.com/help/superintelligence/1385290430137537/",
      "fix": "區分購買的逐次核准與其他操作的權限設定，註明持續授權可能免除後續詢問。"
    },
    {
      "kind": "fact",
      "claim": "第 0.2 節及 T-20261213-01 採用範本第 9.2 節作為台灣用語比較依據。",
      "problem": "範本第 232 行將手機列為應避免的大陸用語；教育部辭典收錄此詞，這項分類會誤導後續詞表。",
      "evidence": "templates/muse-humanizer-zh-tw-prompt.md:232；https://dict.concised.moe.edu.tw/dictView.jsp?ID=45231&la=0&powerMode=0",
      "fix": "允許手機與行動電話，於筆記及任務前提註明這項更正，不將手機列入自動替換候選。"
    },
    {
      "kind": "evidence",
      "claim": "第 0.2 節將整合提示詞列為可整份轉用的 MIT 衍生範本。",
      "problem": "實際範本只有 MIT 字樣，未保留上游著作權與完整許可聲明，缺少上游要求的轉用條件。",
      "evidence": "templates/muse-humanizer-zh-tw-prompt.md；https://github.com/kevintsai1202/Humanizer-zh-TW/blob/main/LICENSE",
      "fix": "在範本或明確隨附的授權檔保留上游完整 MIT 聲明，並補來源與修改說明。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261213-01",
      "file": "templates/muse-humanizer-zh-tw-prompt.md",
      "issue": "現有輸入範本第 232 行誤排除手機，且未附上游完整 MIT 聲明；應先修正再進行詞表比對。任務尚未完成，目標產出檔尚不存在。"
    }
  ]
}
```
