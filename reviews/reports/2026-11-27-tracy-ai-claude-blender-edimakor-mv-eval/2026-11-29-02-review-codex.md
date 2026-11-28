# 獨立審查報告：2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval

- reviewer: codex/gpt-6.1-sol@01a22359-c213-7f30-a3ed-09c4c5d6c797
- content_sha256: e622728faed6c7cdf5ff8b3225633059710489584fe8d11eb52a162b473f3410
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a22359-c213-7f30-a3ed-09c4c5d6c797

---
結論：**changes_requested，2 處更正**。未修改任何檔案。

內容雜湊已核對，與指定值一致：`e622728faed6c7cdf5ff8b3225633059710489584fe8d11eb52a162b473f3410`。

### 1. 原始資料讀完度（source）

未完成此範圍，從結果 `scope` 排除。

[原影片](https://www.youtube.com/watch?v=KEPovpoio9U)及其 oEmbed 資訊均讀取失敗；本次未看影片畫面、逐字稿或留言。留言計數無法取得，實讀 0 則，作者圖片實看 0 張。**不因此下修作者的 `full`，也不列為更正**。影片日期、畫面型號、報價及口白仍須能讀取來源的審查者補核。

### 2. 事實查核（facts）

一手來源確認：

- Edimakor.ai 支援敘事與演唱兩種 MV，音訊為 10–180 秒、要求人聲、不支援純音樂；最多 7 張圖片、五種比例及最高 1080p，與筆記相符。[官方操作頁](https://app.edimakor.ai/jp/studio/ai-music-video-generator)
- Edimakor 支援參考素材輸入，但圖片、影片、音訊的可用組合依模型而異，不能套用到所有模型。[官方指南](https://edimakor.hitpaw.com/guide/ai-video-generator.html)

**更正 1：667 次的功能名稱與適用範圍不完整。**

筆記第 1 節把 667 次概括為影片生成器用量。官方明列其適用於 **Auto-Pick 自動配素材**；文字／圖片生成影片另列最多 63 次。兩者不是相同功能的生成次數，且均為方案估計上限。應保留完整功能名稱與限制。[官方方案及扣點規則](https://edimakor.hitpaw.com/buy-video-editor.html?linksource=header)

### 3. 證據分級（evidence）

- **一手來源已確認**：上述 MV 輸入限制、桌面永久版含 10,000 點、Auto-Pick 與生成影片的不同用量。
- **二手轉述、本次未複核**：影片中的模型名稱、30 秒片長、3–5 分鐘等待時間、台幣歷史報價。
- **推算／待驗證**：灰盒影片搭配角色圖能否移植到其他模型並有效控制鏡頭。筆記已明寫待實測，此處無須更正。

**更正 2：方案整合的說法過度概括。**

第 2 節把工具描述為整合於單一訂閱或買斷方案，但官方購買頁將 **Edimakor Online 另列試用及月費續訂條款**。不能讓讀者理解成桌面買斷即涵蓋本文網頁版 MV 的費用或點數。應分列桌面授權、桌面點數與線上方案，未查到互通依據就標示未確認。[官方購買頁](https://edimakor.hitpaw.com/buy-video-editor.html?linksource=header)

現行方案不能直接證明影片當時報價有誤，因此不另列歷史價格更正。

### 4. 任務影響（task_impact）

僅有 `T-20261127-01`，狀態未完成，預定產出為 `docs/3d-gui-agent-control-bridge.md`。沒有已完成任務需要追溯；已讀該文件，未見本篇提議的 Edimakor 灰盒路徑已增補。

上述兩處更正不直接推翻灰盒路徑的評估方向。下一步由整合者修正方案與用量描述，另派補審影片來源。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節將 667 次概括為 AI 影片生成器用量。",
      "problem": "官方的 667 次限定 Auto-Pick 自動配素材；文字／圖片生成影片另列最多 63 次，不可混為通用生成額度。",
      "evidence": "https://edimakor.hitpaw.com/buy-video-editor.html?linksource=header",
      "fix": "保留 Auto-Pick 完整功能名稱，將兩類功能分列，註明為方案估計上限，實際扣點依功能與設定。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節將片中模型與工具概括為單一訂閱或買斷方案。",
      "problem": "官方購買頁將 Edimakor Online 另列試用及月費續訂條款；筆記未提供桌面買斷涵蓋網頁版 MV 費用或點數的依據。",
      "evidence": "https://edimakor.hitpaw.com/buy-video-editor.html?linksource=header",
      "fix": "分開說明桌面授權、桌面 AI 點數與線上方案；費用或點數是否互通，未取得依據前標示未確認。"
    }
  ],
  "task_impact": []
}
```
