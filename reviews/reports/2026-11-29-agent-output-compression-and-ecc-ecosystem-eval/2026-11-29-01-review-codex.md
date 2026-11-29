# 獨立審查報告：2026-11-29-agent-output-compression-and-ecc-ecosystem-eval

- reviewer: codex/gpt-6.1-sol@01a2266a-fe19-7d50-8ac5-6bff17a6e029
- content_sha256: 9d6e9fa0f05735a973579d7f08b8e63854094784bc013ff34cd59cbb5b8c318d
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2266a-fe19-7d50-8ac5-6bff17a6e029

---
結論：`changes_requested`，共 3 處更正。內容雜湊與指定值相符；未修改任何檔案。

### 1. 原始資料讀完度

原 LINE 訊息、圖片、留言及計數未提供，無法審完 `source`，因此從結果範圍移除。維持作者的 `partial`，不因本次讀不到而列錯。

公開網頁查詢遇到用量限制；以下依提供的官方 README 節錄查核，未宣稱已讀完整倉庫或程式碼。

### 2. 事實查核

已由官方文件節錄確認：

- Caveman 宣告 Apache-2.0；bu-ketao、ECC 宣告 MIT。未逐份核對 LICENSE 與第三方授權。
- Caveman 有工具輸出壓縮功能，但節錄不足以證明所有原始輸出都能還原。
- Caveman CLI 預設傳送使用統計；Auto 與 Cloud 模式另有內容傳輸。純文字 Skill 也有 `/caveman-compress` 例外，不能以「本機」推論無外傳。[官方說明](https://github.com/JuliusBrussee/caveman/blob/HEAD/README.md)
- ECC 文件列出 Windows 原生環境的功能限制，包含 observer daemon 與 memory-vault writes；後續整合評估須納入。[平台支援說明](https://github.com/affaan-m/ECC/blob/HEAD/README.md#platform-support)

尚未完成獨立核對：八個精確星數及其時間快照、144 角色／12 部門、其餘五個專案的授權與功能、bu-ketao 的十組完整測試、Caveman Windows 11 支援、ECC 改名時間及 instincts 實作。這些不因查核受限直接判錯，也不能視為本次已確認。

### 3. 證據分級與更正

1. **可還原保證缺少條件。**  
   筆記將 Caveman 工具輸出描述成普遍可還原；現有節錄只明確提到記憶檔壓縮會備份，不能據此證明工具輸出的保存位置、期限、還原介面與失效條件。應補實作來源，否則改列未查證。[官方 README](https://github.com/JuliusBrussee/caveman/blob/HEAD/README.md)

2. **ECC 建議被寫成硬性紅線。**  
   筆記將少於十個 MCP 稱為紅線，任務又稱其為數量上限，但未附可定位的官方段落或版本。現有節錄支持選擇性載入，未證明硬性限制。應補出處並區分經驗建議、伺服器數、工具數與實際上下文成本。[官方 README](https://github.com/affaan-m/ECC/blob/HEAD/README.md)

3. **KohakuTerrarium 的限流結論過度延伸。**  
   表格稱為社群實測，正文卻推成二十美元方案普遍容易立即限流，未提供實測連結、模型、併發量、帳號用量或錯誤內容。這是未附來源的二手轉述，不能支撐普遍結論；應補原始回報並限縮措辭，否則刪除。[筆記相關段落](notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md#1-核心內容摘要5w1h-初篩)

bu-ketao 的約 72% 已寫成作者宣稱，可維持此證據等級；不能改寫成普遍可達的節省率。[官方 README](https://github.com/notoriouslab/bu-ketao/blob/HEAD/README.md)

### 4. 任務影響與 DoD

本篇只有 `T-20261129-05`，尚未完成；`docs/caveman-and-ecc-token-eval.md` 不存在，沒有已完成產出需追溯更正。

DoD 已列產出路徑、檔案清單、安全評估、整合建議及格式驗證，但結案時須補足：

- 指定檢閱版本，列明還原機制與失效條件。
- 分開評估 Skill、CLI、代理、Auto、Cloud 的資料流；無證據時寫未確認。
- 分開記錄 Windows 原生與 WSL 支援。
- `verify_inbox.py` 通過只能證明倉庫契約，不能證明無外傳或還原正確。

下一步由作者修正三處證據表述，再補查未完成項目。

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
      "kind": "evidence",
      "claim": "Caveman 的工具輸出可還原，並以此作為主要工程價值與任務前提。",
      "problem": "現有官方節錄不足以支持普遍可還原保證；記憶檔備份不能代替工具輸出還原機制的證據。",
      "evidence": "https://github.com/JuliusBrussee/caveman/blob/HEAD/README.md",
      "fix": "補上指定版本的工具輸出保存與還原實作，列明保存期限、還原介面及失效條件；補齊前標為未查證。"
    },
    {
      "kind": "evidence",
      "claim": "ECC 要求少於十個 MCP，並將其稱為紅線與數量上限。",
      "problem": "未提供可定位的官方段落或版本，無法確認其為硬性限制；現有節錄僅支持選擇性載入。",
      "evidence": "https://github.com/affaan-m/ECC/blob/HEAD/README.md",
      "fix": "補上官方段落與版本，區分經驗建議和硬性限制，並釐清計數對象是伺服器還是工具。"
    },
    {
      "kind": "evidence",
      "claim": "KohakuTerrarium 在二十美元方案容易立即觸發限流，因而不建議導入。",
      "problem": "未附社群實測來源與測試條件，將個別二手回報擴大為普遍結論。",
      "evidence": "notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md:47; notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md:58; notes/2026-11-29-agent-output-compression-and-ecc-ecosystem-eval.md:66",
      "fix": "補實測連結、模型、併發及用量條件，明列二手證據；無法補齊時刪除普遍限流結論，將不導入改寫為本機成本偏好。"
    }
  ],
  "task_impact": []
}
```
