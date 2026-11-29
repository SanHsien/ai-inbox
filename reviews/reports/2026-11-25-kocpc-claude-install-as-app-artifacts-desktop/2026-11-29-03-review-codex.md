# 獨立審查報告：2026-11-25-kocpc-claude-install-as-app-artifacts-desktop

- reviewer: codex/gpt-6.1-sol@01a22550-c2e7-7632-b6bb-6aedd1603ca9
- content_sha256: 1d35e5afe55191bb3117e7f6acf499765f5322d6d8dd8ca83f64e0f266493c3a
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a22550-c2e7-7632-b6bb-6aedd1603ca9

---
結論：`changes_requested`，1 處證據措辭需修正。未修改任何檔案。

### 1. 原始資料讀完度（source）

已讀指定的原文 HTML 存檔，並逐張檢視四張配圖：

1. Debris Space Tracker 的安裝確認視窗。
2. Artifact 選單中的安裝入口。
3. Line 4 changeover 計時器獨立視窗。
4. 員工示範 App 合集，含 Linnet、Tern 等。

四張圖與筆記描述相符；HTML 中重複的延遲載入圖片不重複計數。[原文](https://www.kocpc.com.tw/archives/704598)

留言部分：存檔中的留言容器為空，未見留言表單、留言計數或可展開入口；實際讀到 **0 則**。這只能證明存檔未呈現留言，不能確認網站現況。

線上讀取受額度限制，內嵌影片也未播放，因此本次不將 `source` 列入已完成範圍；保留作者的 `full`，不因存取限制提出更正。

### 2. 事實查核（facts）

指定的官方公告及說明頁存檔支持以下內容：

- Mac／Windows 測試版、免費方案可用、獨立圖示與視窗、自動更新。
- 三級權限、版本更新後重新授權、拒絕權限持續有效。
- 完整電腦存取的作者／組織限制，以及安裝前不審查 App。
- 外站載入程式碼可變更而不重新要求授權。
- Docs／Slides／Sheets 範本產物、舊版 Artifact、Cowork live artifacts 不可安裝。
- 安裝位置、背景常駐、解除安裝及 Claude 請求計入方案額度。

以上與筆記相符。[官方公告](https://claude.com/resources/articles/install-as-app)、[官方說明](https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app)

### 3. 證據分級（evidence）

- **一手來源已確認**：上述功能、權限與類型限制。
- **二手來源**：電腦王阿達的轉述；作者 Rocky、發表日期與配圖已由原文存檔核對。
- **分析判斷**：安全模型的價值及與離線 HTML 互補的選型建議。

**更正 1：持續連網的說法超出官方文字。**

筆記將網路要求延伸至整段執行期間。官方兩頁明確要求的是「開啟 App」時連網並登入；說明頁還討論離線時無法檢查存取資格的情況，不能據此推定一斷網就無法繼續執行。

建議改成：**開啟 App 須連網並登入 Claude Desktop；持續執行及各功能的離線能力未經本次驗證。** 同步收斂選型段落對持續連網的絕對描述。[官方公告](https://claude.com/resources/articles/install-as-app)、[官方說明](https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app)

### 4. 已完成任務產出（task_impact）

不在本次範圍。筆記列出的 `T-20261125-03` 尚未完成，未審查其目標產出。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 4,
  "source_replies": 0,
  "corrections": 1,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 0 節將網路與登入要求延伸至開啟及整段執行期間，第 1 節亦據此描述連網依賴。",
      "problem": "官方明確要求開啟 App 時連網並登入，未證明整段執行期間必須持續連網。筆記把未驗證的延伸判斷寫成確定限制。",
      "evidence": "https://claude.com/resources/articles/install-as-app ; https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app",
      "fix": "改為開啟 App 須連網並登入 Claude Desktop；持續執行及各功能的離線能力未經驗證。同步收斂選型段落的絕對描述。"
    }
  ],
  "task_impact": []
}
```
