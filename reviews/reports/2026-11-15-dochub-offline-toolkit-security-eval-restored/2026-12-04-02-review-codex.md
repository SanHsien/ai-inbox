# 獨立審查報告：2026-11-15-dochub-offline-toolkit-security-eval-restored

- reviewer: codex/gpt-6.1-sol@01a24188-374f-7073-9303-8f13bba1e6f4
- content_sha256: 1a31a9afde9c9952debcc3a75660582329a70326e6dd96f8b32f736d2ad1e1d3
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24188-374f-7073-9303-8f13bba1e6f4

---
結論：`changes_requested`，共 **2 處更正**。前次六項退修已補正；本次發現替代工具功能對照及結論仍過度概括。

內容雜湊與指定值一致，審查期間未變。未修改任何檔案、執行上游程式或測試目標。

1. **原始資料讀完度：不在本次範圍**

   未讀 Facebook 原文、圖片與留言；涉及貼文日期、留言回報與作者更新節奏的主張，需 Chrome 道補讀。本次照抄作者的 `source_review: full`，不因存取限制降級。

2. **事實查核**

   前次退修逐項核對：
   
   - **熱鍵與權限**：已移除高權限監聽推論，並標明實作未查證，符合 [Microsoft 熱鍵文件](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-registerhotkey)。
   - **離線條件**：已區分首次下載、持續連網、選用雲端與區網功能，並註明沒有斷網實測。
   - **防護重新啟用**：已補近期更新條件，符合 [Microsoft FAQ](https://support.microsoft.com/en-gb/windows/security/threat-malware-protection/smart-app-control-frequently-asked-questions)。
   - **Code - OSS 授權**：已區分原始碼與 Microsoft 發行版，符合 [官方 FAQ](https://code.visualstudio.com/docs/supporting/faq)。
   - **BentoPDF 離線準備**：已補 WASM、OCR 與字型資源條件，符合 [官方部署說明](https://github.com/alam00000/bentopdf#-air-gapped--offline-deployment)。
   - **Stirling-PDF 授權**：已補不同目錄適用個別授權，符合 [官方 LICENSE](https://github.com/Stirling-Tools/Stirling-PDF/blob/main/LICENSE)。

   **F1｜Flameshot 被列為滾動長截圖替代，功能對照不準確。**  
   第 2.2 節把 ShareX、Flameshot 並列於滾動長截圖與標註需求。ShareX 官方明列捲動擷取；Flameshot 的對應功能仍在需求討論中，2026-11-12 維護者仍表示歡迎實作 PR。應拆開：ShareX 對應滾動截圖與標註；Flameshot 對應一般截圖與標註。[ShareX 功能](https://getsharex.com/)、[Flameshot 功能需求與維護者回覆](https://github.com/flameshot-org/flameshot/issues/1130)

   **查證限制：**DocHUB 官網含／不含 `www` 均讀取失敗。因此作者身分、版本、檔案大小、授權限制、簽章狀態、更新及連網功能，本次無法重新確認；不因此列為錯誤。

3. **證據分級**

   - **一手來源已確認**：上述官方文件，以及 pii-guard 的 MIT、台灣個資辨識、CKIP 與可還原代號功能。[pii-guard](https://github.com/danyuchn/pii-guard)
   - **二手來源**：社群使用回報；作者對離線、收費與網域的保證僅能證明其自述。
   - **未查證**：DocHUB 實際權限、網路流量、斷網行為及替代方案的完整覆蓋率。

   **F2｜結論的全面替代判斷缺少證據。**  
   第 3 節宣稱所有子功能都有成熟開源替代，但第 2.2 節只對照四類需求，未涵蓋筆記自己列出的直播、小遊戲、手機傳檔、語音轉文字及 AI 整理等，也沒有逐項成熟度驗收。這不代表替代品不存在，而是目前證據不足以支持全面結論。應限縮為「已列核心需求有可評估的開源替代」，其餘標為未評估。出處：`notes/2026-11-15-dochub-offline-toolkit-security-eval-restored.md` 第 0、2.2、3 節。

4. **已完成任務產出**

   本篇沒有任務 ID、已完成任務或需驗收的產出檔，`task_impact` 為空。由整合者修正以上兩處後再審。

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
      "claim": "第 2.2 節將 Flameshot 與 ShareX 並列為滾動長截圖與標註的替代工具",
      "problem": "Flameshot 對應功能仍在需求討論中；維護者於 2026-11-12 仍表示歡迎實作 PR，不能當成已發布的滾動截圖功能。",
      "evidence": "https://github.com/flameshot-org/flameshot/issues/1130 ; https://getsharex.com/",
      "fix": "拆分功能：ShareX 對應滾動截圖與標註；Flameshot 僅列一般截圖與標註，滾動截圖標為未確認支援。"
    },
    {
      "kind": "evidence",
      "claim": "第 3 節宣稱所有子功能皆已有成熟、可審查授權與原始碼的開源替代方案",
      "problem": "替代表只涵蓋四類需求，沒有逐項對照全部子功能，也沒有成熟度驗收，無法支持全面替代的結論。",
      "evidence": "notes/2026-11-15-dochub-offline-toolkit-security-eval-restored.md:98 ; notes/2026-11-15-dochub-offline-toolkit-security-eval-restored.md:108",
      "fix": "限縮為已列核心需求有可評估的開源替代；其他子功能與成熟度標為未評估。"
    }
  ],
  "task_impact": []
}
```
