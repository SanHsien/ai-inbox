# 獨立審查報告：2026-11-15-dochub-offline-toolkit-security-eval-restored

- reviewer: codex/gpt-6.1-sol@01a23c2f-b075-75a1-a543-885e59c0d606
- content_sha256: 0860908e0daca3f49abe05a93c20f6035028505f79f26f77cdd9c08e1b63a1b1
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 6；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23c2f-b075-75a1-a543-885e59c0d606

---
結論：`changes_requested`，共 **6 處更正**。未修改任何檔案；筆記內容雜湊與指定值一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Facebook 圖片與留言，不判定作者是否讀完。`source_review` 照抄作者的 `full`；本次圖片讀取數為 0，留言數填 `-1`。

2. **事實查核**

   - **F1｜全域熱鍵不能直接推成高權限監聽。** 第 2.1 節及結論把快捷鍵、自動更新列為高權限特徵，但未提供權限清單、程式碼或執行觀測。Windows 可透過快捷鍵註冊接收特定組合通知；這不足以證明全面鍵盤監聽或權限提升。應改寫為「接觸敏感資料及更新供應鏈的風險，實際權限與鍵盤實作未查證」。[Microsoft 官方說明](https://learn.microsoft.com/en-us/windows/desktop/api/winuser/nf-winuser-registerhotkey)

   - **F2｜存在連網功能，不足以否定離線能力。** 第 0、2.1 節列出的首次下載、雲端 AI、更新與區網傳檔，應分別說明依賴條件。這些資料最多支持「整套工具並非所有功能皆無須網路」，不能證明本機 PDF 等功能無法離線使用。應標為依官網描述提出的判斷，尚無斷網實測。[筆記第 2.1 節](notes/2026-11-15-dochub-offline-toolkit-security-eval-restored.md)

   - **F3｜永久關閉防護的描述過度。** Microsoft 現行 FAQ 明載，近期更新允許重新啟用 Smart App Control，無須重新安裝。官方另一篇總覽仍留有舊限制，故應註明版本與更新條件，不能概括為永久關閉或多數版本必須重設。[Microsoft FAQ](https://support.microsoft.com/en-gb/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions)

   - **F4｜VS Code 發行版不等於 MIT 開源版本。** 替代表把 VS Code Diff 統列為開源本機工具，需區分：`Code - OSS` 原始碼採 MIT；Microsoft Visual Studio Code 發行版另採產品授權。可改列 Code - OSS，或寫清楚發行版差異。[VS Code 官方 FAQ](https://code.visualstudio.com/docs/supporting/faq)

   - **F5｜BentoPDF 離線使用有準備條件。** 官方文件要求先備妥 WASM、OCR worker、語言資料與文字層字型等資源；預設線上資源不會自動成為完整離線環境。替代表應補上預先下載或自架條件。[BentoPDF 官方離線部署說明](https://github.com/alam00000/bentopdf#-air-gapped--offline-deployment)

   - **F6｜Stirling-PDF 授權需區分元件。** 官方自稱 open-core；根目錄授權也明列多個目錄採各自授權，不能只以「開源」涵蓋整個產品。應註明版本、所選功能與適用授權。[官方 LICENSE](https://github.com/Stirling-Tools/Stirling-PDF/blob/main/LICENSE)

   已確認 `pii-guard` 的 MIT 授權、台灣個資辨識、CKIP 與可還原代號；ShareX 官方也列有捲動截圖功能。[pii-guard](https://github.com/danyuchn/pii-guard)、[ShareX](https://getsharex.com/)

   **查證限制：**DocHUB 官網讀取失敗，因此作者身分、版本、檔案大小、授權文字、未簽章及各項下載容量，本次均無法重新確認。這項存取限制不列為筆記錯誤。Facebook 日期、作者回覆及使用回報需 Chrome 道補讀。

3. **證據分級**

   - **一手來源已確認：**上述替代工具文件、授權與 Windows API 行為。
   - **二手轉述待複核：**筆記記載的社群留言、更新節奏及使用回報。
   - **推算／未查證：**DocHUB 實際權限、網路流量、斷網功能與全部子功能的替代完整度。F1、F2 須降低斷言強度；官網功能說明也不能當成程式實測結果。

4. **已完成任務產出**

   本篇沒有任務 ID、完成任務或要求檢查的產出檔，`task_impact` 為空。下一步由整合者修正以上 6 處後再審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 6,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 2.1 節與結論將全域熱鍵、自動更新列為高權限特徵",
      "problem": "缺少權限、程式碼或執行證據；快捷鍵通知不足以證明全面鍵盤監聽或權限提升。",
      "evidence": "https://learn.microsoft.com/en-us/windows/desktop/api/winuser/nf-winuser-registerhotkey",
      "fix": "改述敏感資料接觸面與更新供應鏈風險，將實際權限及鍵盤實作標為未查證。"
    },
    {
      "kind": "evidence",
      "claim": "第 0 節與第 2.1 節否定離線能力",
      "problem": "列出連網功能不能證明其他本機功能無法離線；未提供斷網實測。",
      "evidence": "notes/2026-11-15-dochub-offline-toolkit-security-eval-restored.md:89",
      "fix": "分列首次下載、持續連網、選用雲端與區網功能，改為並非所有功能皆無須網路。"
    },
    {
      "kind": "fact",
      "claim": "第 2.1 節將停用 Smart App Control 描述為永久關閉防護",
      "problem": "Microsoft 現行 FAQ 說明近期更新允許無須重裝即可重新啟用，原敘述缺少版本條件。",
      "evidence": "https://support.microsoft.com/en-gb/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions",
      "fix": "保留停用防護的風險判斷，但移除永久及未佐證的多數版本概括，補註更新條件。"
    },
    {
      "kind": "fact",
      "claim": "第 2.2 節將 VS Code Diff 統列為開源本機比對工具",
      "problem": "Code - OSS 採 MIT，Microsoft Visual Studio Code 發行版另採產品授權。",
      "evidence": "https://code.visualstudio.com/docs/supporting/faq",
      "fix": "改列 Code - OSS，或區分原始碼授權與 Microsoft 發行版授權。"
    },
    {
      "kind": "fact",
      "claim": "第 2.2 節將 BentoPDF 概括為純瀏覽器 WASM 離線替代",
      "problem": "省略完整離線所需的 WASM、OCR 與字型等資源準備條件。",
      "evidence": "https://github.com/alam00000/bentopdf#-air-gapped--offline-deployment",
      "fix": "註明須預先備妥所用功能的全部資源，並依官方離線部署文件設定。"
    },
    {
      "kind": "fact",
      "claim": "第 2.2 節未區分 Stirling-PDF 元件授權",
      "problem": "官方採 open-core，根目錄 LICENSE 明列多個目錄適用個別授權。",
      "evidence": "https://github.com/Stirling-Tools/Stirling-PDF/blob/main/LICENSE",
      "fix": "補列版本、使用功能及適用授權，避免把整個產品概括為同一開源授權。"
    }
  ],
  "task_impact": []
}
```
