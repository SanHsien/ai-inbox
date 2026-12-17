# 獨立審查報告：2026-10-23-web-to-app-android-packaging

- reviewer: codex/gpt-6.1-sol@01a28158-658a-7520-825a-b64cbbe81e43
- content_sha256: 770acdcbbb4b54d03bcb9edc70a26856e8b50a1c4a2873008956b5cebef2f618
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28158-658a-7520-825a-b64cbbe81e43

---
結論：`changes_requested`，共 2 項 Blocking（影響實作前提）。已完成三個指定範圍，未修改檔案；正式內容雜湊與派工值一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Facebook 圖片與留言；`source_review` 依要求保留作者聲明 `full`，不代表本次重新確認。

2. **事實查核：2 項須更正**

   - **變現整合缺乏依據**：第 1 節把 AdMob、IAP（應用程式內購）列為現成功能。官方 README 未提供這項依據；[Issue #1496](https://github.com/shiaho777/web-to-app/issues/1496) 正是在要求加入 Google Billing，擁有者也沒有確認已有內建整合。應刪除已整合的斷言，改列另行開發與驗證。
   - **AAB 適用範圍漏寫**：第 1、2 節將多語言執行環境與 AAB 輸出並列，容易誤導成這些類型皆可上架。[官方上架指南](https://shiaho777.github.io/web-to-app/guide/more-features/google-play) 明列 Node.js、PHP、Python、Go、WordPress 不支援 Play AAB；它們需要的低目標 API 與 Play 要求衝突。這是類型限制，不能只寫成未來可能移除功能。

   專案識別、Unlicense、手機端 APK 建置、多語言執行環境與 Agent 功能，有[官方 README](https://github.com/shiaho777/web-to-app)及[授權檔](https://github.com/shiaho777/web-to-app/blob/main/LICENSE)支持；不等於本次實測成功。

3. **證據分級**

   - **一手來源已確認**：官方列出的功能、授權、AAB 類型限制，以及擁有者考慮移除 Google Play 功能的聲明。
   - **二手／使用者回報**：CORS 重複 POST 的原始問題回報。官方後於 2026-11-21 合併[修正 #1691](https://github.com/shiaho777/web-to-app/pull/1691)；筆記的 2026-11-16 歷史描述不因此算錯，但引用現況時應補日期。
   - **未獨立驗證**：歷史星數、接案行情與本機實測紀錄。筆記已否定行情可作報價依據，處理合理；已刪除的測試 APK 無法由本文重新驗證。

4. **已完成任務產出影響**

   - `T-20261023-03`：已讀 `docs/web-to-app-evaluation.md`。第 2 節的 AAB 流程須補上不支援的類型。現存測試紀錄只支持透過電腦 HTTP 服務載入網頁的 APK，沒有驗證離線資源封裝、多語言執行環境或 AAB。
   - `T-20261023-04`：已讀 `docs/web-to-app-freelance-workflow.md`。上架與交付步驟須先檢查應用類型；數位商品需求也須另估 Billing 整合成本。
   - 同文件的金鑰遺失條款過度概括。[Android 官方說明](https://developer.android.com/studio/publish/app-signing#reset_upload_key)指出，採 Play App Signing 時，上傳金鑰可申請重設，不必改包名重新上架。此項只回報產出影響，不計入筆記更正數。

下一步由整合者修正兩項筆記前提及受影響文件，再針對改動複審。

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
      "kind": "evidence",
      "claim": "第 1 節 How 將 AdMob 與 IAP 列為已整合的變現功能。",
      "problem": "官方 README 未支持此整合宣稱；Issue #1496 是要求加入 Google Billing，擁有者未確認已有內建整合。這會誤導數位商品接案的成本與功能前提。",
      "evidence": "https://github.com/shiaho777/web-to-app/issues/1496 ; https://github.com/shiaho777/web-to-app/blob/main/.github/docs/README_CN.md",
      "fix": "刪除已整合 AdMob／IAP 的斷言；改為變現功能需依網站與原生介接另行開發、查證及驗收。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節 What 與第 2 節打包輸出，將多語言執行環境與可上架 Google Play 的 AAB 並列，未限定適用類型。",
      "problem": "官方指南明列 Node.js、PHP、Python、Go、WordPress 不支援 Play AAB，因執行環境所需的 targetSdk 28 與 Play 要求衝突；這是類型限制，不只是功能未來可能移除。",
      "evidence": "https://shiaho777.github.io/web-to-app/guide/more-features/google-play",
      "fix": "分開說明 APK 與 AAB 支援範圍；明列五種服務端執行環境類型只能依官方限制採 APK 發行，資源加密類型也不支援 Play AAB。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261023-03",
      "file": "docs/web-to-app-evaluation.md",
      "issue": "第 2 節設備端簽名與 AAB 轉換流程未列應用類型限制；應補官方不支援的類型。現存實測僅支持 HTTP 網址型 APK，不能延伸為離線封裝、服務端執行環境或 AAB 已驗證。"
    },
    {
      "task": "T-20261023-04",
      "file": "docs/web-to-app-freelance-workflow.md",
      "issue": "步驟四至六的 AAB 上架與交付條件，須加入應用類型限制；數位商品需求須另估 Google Billing 整合與驗收，不得依筆記假定已有內建 IAP。"
    },
    {
      "task": "T-20261023-04",
      "file": "docs/web-to-app-freelance-workflow.md",
      "issue": "第二部分第 4 項把金鑰遺失一律寫成永久無法更新並須改包名。應區分自行保管的應用簽名金鑰與 Play App Signing 上傳金鑰；後者可申請重設。依據：https://developer.android.com/studio/publish/app-signing#reset_upload_key"
    }
  ]
}
```
