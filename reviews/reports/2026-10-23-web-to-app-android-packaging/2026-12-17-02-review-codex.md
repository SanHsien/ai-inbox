# 獨立審查報告：2026-10-23-web-to-app-android-packaging

- reviewer: codex/gpt-6.1-sol@01a28256-3182-7d51-8754-1c6cf05ef2b6
- content_sha256: f103683c8ec03c3a04c1be2833a1cf518c1c0fa29faf990bee85559e0c71dc59
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28256-3182-7d51-8754-1c6cf05ef2b6

---
結論：`pass`。前次兩項退修均已修正；產出文件仍有三項影響，依規定只回報，不計入筆記更正數。未修改任何檔案。

審查日期：2026-12-17。已用 repo 正式算法核對，內容雜湊與派工值一致：`f103683c8ec03c3a04c1be2833a1cf518c1c0fa29faf990bee85559e0c71dc59`。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Facebook 圖片與留言。`source_review` 保留作者聲明 `full`，不代表本次重新確認。

2. **事實查核：前次退修已修正**

   - **變現整合**：筆記第 1 節已刪除內建 AdMob／IAP 的斷言，改列需另行開發與驗收。[Issue #1496](https://github.com/shiaho777/web-to-app/issues/1496)確為 Billing 功能請求，不能證明已有整合。
   - **AAB 適用類型**：第 1、2 節已區分 APK 與 AAB，列出五種服務端執行環境及資源加密類型不支援 Play AAB，與[官方指南](https://shiaho777.github.io/web-to-app/guide/more-features/google-play)一致。

3. **證據分級：修訂合格**

   AAB 限制有官方文件支持；變現整合已改為缺乏官方依據，沒有把功能請求當成現成功能。本次只核對前次退修與實際修改處，未重驗歷史實測。

4. **已完成任務產出：仍須整合者處理**

   - `T-20261023-03`：`docs/web-to-app-evaluation.md` 第 2 節仍未限定 AAB 適用類型；現存紀錄僅支持 HTTP 網址型 APK，不能延伸為其他類型已驗證。
   - `T-20261023-04`：`docs/web-to-app-freelance-workflow.md` 仍只要求確認 AAB 功能是否存在，未納入類型限制與 Billing 整合成本。
   - 同文件的金鑰遺失條款仍過度概括；採 Play App Signing 時，上傳金鑰可申請重設，無須因此更換包名。依據：[Android 官方簽名說明](https://developer.android.com/studio/publish/app-signing#reset_upload_key)。

下一步：入帳本次筆記複審，另由整合者處理以下產出影響。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": [
    {
      "task": "T-20261023-03",
      "file": "docs/web-to-app-evaluation.md",
      "issue": "第 2 節架構與打包流程第 5 項仍未限定 AAB 適用類型，須補官方排除的五種服務端執行環境及資源加密類型。現存實測僅支持 HTTP 網址型 APK，不能延伸為離線封裝、服務端執行環境或 AAB 已驗證。依據：https://shiaho777.github.io/web-to-app/guide/more-features/google-play"
    },
    {
      "task": "T-20261023-04",
      "file": "docs/web-to-app-freelance-workflow.md",
      "issue": "步驟四至六仍只檢查 AAB 功能是否存在，未加入應用類型限制；數位商品需求亦須另估 Billing 整合與驗收成本，不能假定工具已內建。依據：https://shiaho777.github.io/web-to-app/guide/more-features/google-play ; https://github.com/shiaho777/web-to-app/issues/1496"
    },
    {
      "task": "T-20261023-04",
      "file": "docs/web-to-app-freelance-workflow.md",
      "issue": "第二部分第 4 項仍把金鑰遺失一律視為無法更新且須改包名。應區分自行保管的應用簽名金鑰與 Play App Signing 上傳金鑰；後者可申請重設並繼續更新原應用。依據：https://developer.android.com/studio/publish/app-signing#reset_upload_key"
    }
  ]
}
```
