# 獨立審查報告：2026-11-26-guijilab-gpt-6-astra-computer-use-eval

- reviewer: codex/gpt-6.1-sol@01a23c1e-3f7f-77c0-acaf-80ae17fb5518
- content_sha256: b87a59dbb3b5f8bee55ff34c93b67690d021bf975485750d59e2726e99984a89
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23c1e-3f7f-77c0-acaf-80ae17fb5518

---
結論：`changes_requested`，共 2 處更正。筆記內容雜湊與指定值一致；未修改任何檔案。

1. **原始資料（source）**

   [YouTube 原頁](https://www.youtube.com/watch?v=bq5cxNqzzeY)無法讀取，未取得完整影片、逐字稿、畫面及留言。平台留言總數無法確認，實際讀到 0 則；筆記所載的 0 則未獨立核實。

   本次排除 `source` 範圍，保留作者的 `full` 聲明，不將存取限制列為更正。

2. **事實查核（facts）**

   - **更正 1：發布日期混寫。** 核心結論把 GPT-6 Astra 與 ChatGPT Work 一起放在 2026-09-03 的發布敘述下。官方更新紀錄將 Work 的推出列於 **2026-07-09**，Astra 則列於 **2026-09-03**。應拆開日期；若指當日的新資料，須列出具體公告。[官方更新紀錄](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
   - **更正 2：操作能力過度概括。** 第一節將人能操作介面，直接推成 AI 都能操作。官方說明明列網站支援、存取權限及操作步驟等限制，不能當成普遍成功保證。應改為可嘗試操作受支援且已授權的介面，實際流程仍需驗證。[官方瀏覽器說明](https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt)

3. **證據分級（evidence）**

   - **一手確認：** 現行 Astra 輸入／輸出／快取費率為每百萬 token 10／50／1 美元；長上下文及加速、批次倍率也與筆記數字相符。但現行文件不能證明 2026-09-03 的歷史表格。[官方模型文件](https://developers.openai.com/api/docs/models/gpt-6-astra)
   - **一手確認：** Terra、Luna 現行輸出費率分別為 12、1.2 美元，筆記的 4.2、41.7 倍換算正確。[Terra](https://developers.openai.com/api/docs/models/gpt-5.6-terra)、[Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna)
   - **二手／未查證：** Workday 示範、技能重用細節、管理員預設與 10 路並跑的 9.9 億 token 案例，未取得原影片或案例原始證據。
   - **條件式推算：** 990 與 49,500 美元算術正確；筆記已明示假設及非真實帳單，無須因此更正。

4. **任務影響（task_impact）**

   本篇為 `archived`，沒有任務 ID、已完成任務或對應產出檔。無任務影響項目。

下一步：整合者修正上述兩處；影片與留言另補 `source` 審查。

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
      "claim": "核心結論將 GPT-6 Astra 與 ChatGPT Work 的發布敘述共同繫於 2026-09-03。",
      "problem": "官方更新紀錄列 ChatGPT Work 於 2026-07-09 推出，GPT-6 Astra 於 2026-09-03 推出，應區分產品推出日期與後續公告日期。",
      "evidence": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes",
      "fix": "拆開兩項日期；若只是指 2026-09-03 發布的新資料，明列該資料的公告名稱與連結。"
    },
    {
      "kind": "fact",
      "claim": "第一節將人類能操作的舊系統概括為 AI 都能操作。",
      "problem": "官方說明指出可完成程度取決於網站、存取權限及操作步驟；人能操作介面不足以保證 AI 可完成流程。",
      "evidence": "https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt",
      "fix": "改為可嘗試操作受支援且已授權的介面，並註明須逐流程驗證成功率與確認步驟。"
    }
  ],
  "task_impact": []
}
```
