# 獨立審查報告：2026-11-27-aiposthub-astrbot-im-agent-framework-eval

- reviewer: codex/gpt-6.1-sol@01a23c37-e69f-73b0-acdb-65618d5c9764
- content_sha256: baf8efed7da32755fe67a25141b410ea7578294b53d38106ff777df673a9da40
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23c37-e69f-73b0-acdb-65618d5c9764

---
結論：`changes_requested`，共 **1 處更正**。未修改任何檔案；分析內容雜湊與指定值一致。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言。`source_review` 照抄作者的 `full`，不代表本次確認讀完；留言歸屬需 Chrome 道補讀。

2. **事實查核：授權說明須更正**

   Python 3.12+、主要通訊平台、模型服務、MCP／Skills、插件與部署方式，符合[該版本 README](https://raw.githubusercontent.com/AstrBotDevs/AstrBot/v4.30.0-beta.2/README.md)。FAISS 使用可由[知識庫原始碼](https://raw.githubusercontent.com/AstrBotDevs/AstrBot/v4.30.0-beta.2/astrbot/core/knowledge_base/kb_helper.py)確認。

   發布日期符合[版本頁](https://github.com/AstrBotDevs/AstrBot/releases/tag/v4.30.0-beta.2)；Windows AppContainer 的合併日期與實作入口，符合 [PR #10466](https://github.com/AstrBotDevs/AstrBot/pull/10466)及[程式差異](https://github.com/AstrBotDevs/AstrBot/pull/10466/files)。這只確認功能存在，未做隔離實測。

   **更正 1：第一節授權段與核心結論把義務過度簡化。** AGPL 第 13 節的條件是修改程式後，讓使用者透過網路互動；不限於修改「核心」、對外公開或收費。義務是向這些使用者顯著提供免費取得完整對應原始碼的機會，不等於必須向全世界公開。公司內部用途也不宜概括成義務豁免。[專案 LICENSE 第 13 節](https://github.com/AstrBotDevs/AstrBot/blob/v4.30.0-beta.2/LICENSE#L479-L488)

3. **證據分級**

   - **一手確認**：上述版本、功能、部署、FAISS 與沙盒實作。
   - **二手轉述**：Threads 的 LINE 成本與 CLI 提問；筆記已交代來源及未查證限制，未據此認定不支援 CLI。
   - **未能重建的歷史數據**：47.6k Stars、Forks 與語言比例，不能用目前數值判定當時錯誤。
   - LINE 官方明定 Reply 不計入方案訊息量，Push 等方式才計入；因此筆記保留成本推論的限制有必要，不能直接判定高頻對話必須升級。[LINE 官方計費規則](https://developers.line.biz/en/docs/messaging-api/pricing/)

4. **已完成任務產出：無**

   本篇為 `archived`，沒有任務 ID 或已完成任務產出檔，`task_impact` 為空。下一步由整合者修正授權段後再審。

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
      "claim": "核心結論與第一節授權段將原始碼提供義務描述為修改核心並對外提供服務或收費 SaaS 時須公開修改後原始碼。",
      "problem": "AGPL 第 13 節不限核心修改、對外公開或收費；修改版本支援遠端網路互動時，須向所有透過網路互動的使用者顯著提供免費取得該版本完整對應原始碼的機會。這不等於必須向全世界公開，公司內部用途也不是該節明文豁免。",
      "evidence": "https://github.com/AstrBotDevs/AstrBot/blob/v4.30.0-beta.2/LICENSE#L479-L488",
      "fix": "改為：修改 AstrBot 並讓使用者透過網路與修改版本互動時，須依 AGPL 第 13 節向這些使用者提供免費取得完整對應原始碼的機會；不能只以是否收費、是否對外或是否修改核心判斷義務。"
    }
  ],
  "task_impact": []
}
```
