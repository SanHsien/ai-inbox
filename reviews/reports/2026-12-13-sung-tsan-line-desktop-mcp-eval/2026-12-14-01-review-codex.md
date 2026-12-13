# 獨立審查報告：2026-12-13-sung-tsan-line-desktop-mcp-eval

- reviewer: codex/gpt-6.1-sol@01a2705d-91bb-7200-ab66-adb332478e95
- content_sha256: 6940a7c5d416ce4bc713c61a018113c292fe5f0cf275326d4a2168acbf7fb8ad
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-14
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2705d-91bb-7200-ab66-adb332478e95

---
結論：`changes_requested`。發現 1 處版本歸屬錯誤；平台區分與歸檔決議有依據。全程未修改檔案。

依 repo 的分析內容雜湊規則核對，結果與指定的 `6940a7c5d416ce4bc713c61a018113c292fe5f0cf275326d4a2168acbf7fb8ad` 一致，審查期間內容未變。

1. **原始資料讀完度**
   
   不在本次範圍。`source_review` 沿用作者的 `full`；本次未檢視作者圖片，留言數填 `-1`。

2. **事實查核**
   
   **Blocking：把 fork 版本誤列為上游版本。** 筆記的倉庫介紹及 `source_review_note`，將 `v1.2.0-ax.1` 接在上游名稱後，形成上游版本的敘述。但該版本是 Sung-tsan 分支自行提升；提交歷史顯示 `780f613` 修改版本，其前一個上游版本為 `1.1.2`。建議改成「fork 自 `dtwang/line-desktop-mcp`；本 fork 套件版本為 `1.2.0-ax.1`」。出處：[分支提交歷史](https://github.com/Sung-tsan/line-desktop-mcp/commits/main/)、[fork package.json](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/73a32cc1f1f331088989bb9bbc596a518d70e1b0/package.json)、[上游 package.json](https://raw.githubusercontent.com/dtwang/line-desktop-mcp/main/package.json)。

   其餘主要主張可確認：MIT 授權、Apple Vision 本機辨識、macOS 掃描排程、Windows AHK 路徑，以及自動發訊預設關閉。[授權](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/73a32cc1f1f331088989bb9bbc596a518d70e1b0/LICENSE.md)、[OCR 原始碼](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/73a32cc1f1f331088989bb9bbc596a518d70e1b0/native/ocr.swift)、[掃描入口](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/73a32cc1f1f331088989bb9bbc596a518d70e1b0/scripts/scan-once.js)、[Windows 原始碼](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/main/src/automation/windows-line-automation.js)、[發訊閘門](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/73a32cc1f1f331088989bb9bbc596a518d70e1b0/src/server.js)。

3. **證據分級**
   
   - **一手來源確認**：上述功能與安全閘門；`line-summary` 的 HMAC 分頁及錯誤遮罩也有原始碼依據。[分頁程式](https://raw.githubusercontent.com/yung13yubabie/line-summary/main/safety.py)、[MCP 伺服器](https://raw.githubusercontent.com/yung13yubabie/line-summary/main/line_mcp_server.py)。
   - **作者實測陳述**：LINE 失焦約一秒收起視窗、Accessibility 無訊息文字，來自維護者 README／程式註解，本次未重做桌面實測。建議補「維護者測試的 LINE 版本」，屬 minor。[測試說明](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/73a32cc1f1f331088989bb9bbc596a518d70e1b0/src/scan/scan-engine.js)。
   - **未獨立重現**：歷史安檢的掃描數、退出碼與 GIF 大小。Homebrew 指令確實只是輸出字串，但本次讀到的位置是第 105 行，與筆記行號不同；屬 minor。[postinstall.js](https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/main/scripts/postinstall.js)。

4. **任務影響**
   
   本篇已歸檔，沒有自建任務。引用的 `T-20261212-01` 在 `notes/2026-12-12-yung13yubabie-line-summary-mcp-eval.md` 仍未勾選，預定產出 `docs/line-summary-mcp-readonly-eval.md` 尚不存在，沒有已完成產出需回報修正。版本歸屬錯誤不影響目前的 Windows 歸檔決議。

下一步只需修正版本歸屬，再針對該處差異複審。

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
      "kind": "fact",
      "claim": "倉庫介紹及 source_review_note 將 v1.2.0-ax.1 列為 dtwang/line-desktop-mcp 的上游版本",
      "problem": "1.2.0-ax.1 是 Sung-tsan 分支自行提升的套件版本；提交歷史顯示版本提升由該分支提交 780f613 完成，其前一個上游版本為 1.1.2。",
      "evidence": "https://github.com/Sung-tsan/line-desktop-mcp/commits/main/ ; https://raw.githubusercontent.com/Sung-tsan/line-desktop-mcp/73a32cc1f1f331088989bb9bbc596a518d70e1b0/package.json ; https://raw.githubusercontent.com/dtwang/line-desktop-mcp/main/package.json",
      "fix": "兩處統一改為：fork 自 dtwang/line-desktop-mcp；本 fork 套件版本為 1.2.0-ax.1。"
    }
  ],
  "task_impact": []
}
```
