# 獨立審查報告：2026-11-08-frigate-nvr-rtsp-openvino-local-ai-camera

- reviewer: codex/gpt-6.1-sol@01a264c7-91ba-7690-b4b6-46a12579662b
- content_sha256: 5a99f65b53923c47abc44784c955b35dc0df2221c834ef9afc19c72eb4751eb2
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-11
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a264c7-91ba-7690-b4b6-46a12579662b

---
結論：**changes_requested，4 項 blocking 更正**。已完成 `facts`、`evidence`、`task_impact` 審查，未修改任何檔案。依 repo 的內容雜湊規則核對，結果符合派工值，審查期間筆記未變。

### 1. 原始資料讀完度

**不在本次範圍。** 未重讀 Threads 圖片、影片與留言；沿用作者的 `source_review: full`，不代表本次重新驗證。

### 2. 事實查核

- **F1：語意搜尋引入版本錯誤。** 第 2.1 節 C2 寫成 v0.14；官方 v0.15 發布紀錄明確將 Semantic Search 與 GenAI Search 列為新功能。應改成 **v0.15**。[官方發布紀錄](https://github.com/blakeblackshear/frigate/releases/tag/v0.15.0)

- **F2：WebSocket RCE 的防護描述不完整。** 第 2.3 節將 `GHSA-93xj-hg88-ffg7` 與禁開 5000 埠並列，漏掉關鍵前提：已登入的最低權限 viewer 也能透過受驗證的 WebSocket 路徑，在容器內取得 root 程式執行能力。關閉 5000 埠不能取代升級。該漏洞影響 **0.18.0～0.18.1**，0.18.2 已修補；不應泛寫成所有 `<0.18.2`。[官方安全公告](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-93xj-hg88-ffg7)

- **F3：把部署範例寫成強制契約。** 第 2.3 節要求固定 `shm_size: "512mb"` 與 tmpfs，並斷言預設 64MB 必然出錯。官方要求依偵測解析度與鏡頭數估算共享記憶體，512MB 是範例；`/tmp/cache` 使用 tmpfs 則是建議。應改成依負載配置，並保留作者實測條件。[官方安裝文件](https://docs.frigate.video/frigate/installation/)

已確認的主要內容包括：Frigate 採 MIT 授權、OpenVINO 支援第六代 Intel 平台起、本地語意搜尋，以及 ClearCam 提供 Qwen3 VL 摘要。[授權檔](https://github.com/blakeblackshear/frigate/blob/v0.18.2/LICENSE)、[偵測器文件](https://docs.frigate.video/configuration/object_detectors/)、[語意搜尋文件](https://docs.frigate.video/configuration/semantic_search/)、[ClearCam README](https://github.com/roryclear/clearcam/blob/main/README.md)

### 3. 證據分級

- **F4：硬體相容性被推成穩定效能保證。** 第 2.1 節 C1 以官方文件支持「8GB＋第六代 Intel 內顯可穩定運行單至數路」。官方文件能證明後端相容性，不能證明這組條件的通用穩定性；筆記未提供鏡頭數、解析度、模型與持續負載測試。這會誤導硬體選型，應改成「可作為評估起點，容量與穩定性須實測」。[官方偵測器文件](https://docs.frigate.video/configuration/object_detectors/)

其他證據分級：

- **一手已確認**：上述官方功能、授權、漏洞與設定說明。
- **二手來源**：許哲維的測試數字與背景校準經驗；只能視為其測試環境的回報。[原文章](https://vocus.cc/article/6ae9f056fd8978000135818e)
- **未查證**：歷史 Stars／Forks 快照、自訓新類別所需圖片數。本次不將這些數字認定為已證實。
- 筆記已明示留言屬使用者自述、影片屬示意，並排除 Meta AI 回覆作證；這些分級合理。

Minor：C3 的獨顯需求宜改為效能建議。官方不建議 CPU 跑生成模型，但未將獨立顯示卡列為唯一可行硬體；此處不另計退修。[官方 GenAI 文件](https://docs.frigate.video/configuration/genai/genai_config/)

### 4. 已完成任務影響

本篇只有 **`T-20261108-01`**，已檢查：

- `tools/video_transcript.py`：有目標貼文識別、推薦／引用影片排除及 `bestaudio/best`。
- `tests/test_video_transcript.py`：有對應離線測試。
- `docs/video-transcript-howto.md`：已記錄解析限制，未宣稱 Threads 官方保證該格式。

**未發現這些產出建立在 F1～F4 的錯誤前提上。** 本次未重跑測試或真實轉寫，因此不重新認證歷史執行結果。下一步由整合者修正四項，再只核對修正差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 2.1 節 C2 將語意搜尋的引入版本列為 v0.14。",
      "problem": "官方 v0.15 發布紀錄才將 Semantic Search 與 GenAI Search 列為新功能。",
      "evidence": "https://github.com/blakeblackshear/frigate/releases/tag/v0.15.0",
      "fix": "將引入版本改為 v0.15。"
    },
    {
      "kind": "fact",
      "claim": "第 2.3 節將 GHSA-93xj-hg88-ffg7 概括為低於 0.18.2 的漏洞，並以禁開 5000 埠描述防護。",
      "problem": "公告列明影響 0.18.0～0.18.1；已登入 viewer 可經受驗證的 WebSocket 路徑取得容器內 root 程式執行能力，關閉 5000 埠不能取代升級。",
      "evidence": "https://github.com/blakeblackshear/frigate/security/advisories/GHSA-93xj-hg88-ffg7",
      "fix": "補明受影響版本、viewer 權限與容器內影響；區分升級修補及限制 5000 埠這兩項措施。"
    },
    {
      "kind": "fact",
      "claim": "第 2.3 節將固定 512MB 共享記憶體及 tmpfs 列為必須，並斷言預設 64MB 會出錯。",
      "problem": "官方要求依鏡頭數與偵測解析度估算共享記憶體；512MB 是範例，tmpfs 是建議，並非所有部署的固定必要條件。",
      "evidence": "https://docs.frigate.video/frigate/installation/",
      "fix": "改為依負載估算共享記憶體、建議使用 tmpfs；將 64MB 出錯限定於有證據的測試環境。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.1 節 C1 以官方文件判定 8GB RAM 加第六代 Intel 內顯能穩定運行單至數路鏡頭。",
      "problem": "官方後端相容性不等於該組態的穩定效能保證；筆記未提供相應鏡頭數、解析度、模型及持續負載測試，會誤導硬體選型。",
      "evidence": "https://docs.frigate.video/configuration/object_detectors/",
      "fix": "保留硬體相容性結論，將容量與穩定性改列待實測，避免以官方文件背書未驗證的效能。"
    }
  ],
  "task_impact": []
}
```
