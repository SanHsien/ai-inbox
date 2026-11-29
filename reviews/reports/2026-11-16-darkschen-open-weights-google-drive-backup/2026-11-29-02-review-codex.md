# 獨立審查報告：2026-11-16-darkschen-open-weights-google-drive-backup

- reviewer: codex/gpt-6.1-sol@01a2253f-2901-7ff1-8470-ec246259857d
- content_sha256: 20b3d3f7d03df50081797ffb4a0ac1628a57302b8b03b415ca8184be54ebfd1c
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2253f-2901-7ff1-8470-ec246259857d

---
結論：`changes_requested`，1 處更正。未修改任何檔案；內容雜湊與指定值一致。

### 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `full`，不代表本次重新確認；未讀作者圖片與留言。

### 2. 事實查核

**部分完成，`facts` 不列入已完成範圍。** 網頁查證因額度限制失敗，直接連線亦遭沙箱拒絕，因此未能確認 Google、Colab、Apple 與各模型倉庫的現行資料。

本機核對結果：

- `8 MB/s × 86,400 秒 = 691.2 GB`，十進位估算正確。
- 已下載模型大小為 `16,547,400,224` bytes，前四個位元組為 `b'GGUF'`。
- 本次未重算整檔 SHA-256，也未核對遠端 ETag；不重新背書完整性聲明。
- Facebook 作者動機、截圖清單及留言轉述，需 Chrome 道補讀確認。

### 3. 證據分級

**更正 1：配額限制的保留條件未同步全文。**

第 2 節已將個人 AI Pro 帳號是否適用相同條款標為待確認；但第 0、1 節仍直接套用每日 `750 GB`，第 1 節並將限速描述成能避免觸發上限。前後證據強度不一致。

- **出處**：[筆記第 0、1 節](notes/2026-11-16-darkschen-open-weights-google-drive-backup.md:48)、[第 2 節限制說明](notes/2026-11-16-darkschen-open-weights-google-drive-backup.md:74)。
- **分級**：作者做法屬轉述；每日流量屬推算；個人帳號適用條款仍未查證。
- **建議**：同步改成作者以該配額數字規劃限速，並註明個人帳號適用性待確認、不能保證避開限制。這是修正證據語氣，並非判定實際配額不同。

其餘本機下載紀錄由清單支持；發布者說明有本機副本，但未釘選版本，不視為現行遠端確認。

### 4. 已完成任務的產出檔

本篇沒有 `T-...` 任務，維持 `archived`，無已完成任務產出需要回報。

第 4 節另記載下載成果，已查看 `D:/AgentData/uncensored-open-models/MANIFEST.md` 與模型 README，並核對檔案大小、檔頭。筆記已明寫本機推論尚未驗證，未發現需要列入 `task_impact` 的項目。

下一步：整合者同步修正配額敘述，再補外部一手來源查核。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 0、1 節直接套用每日 750 GB 上傳配額，並將 8 MB/s 限速描述成能避免觸發上限。",
      "problem": "第 2 節已承認 Workspace 文件能否直接適用個人 AI Pro 帳號尚待確認，也指出限速不能保證避開配額；前文仍使用確定語氣，未同步保留條件。",
      "evidence": "notes/2026-11-16-darkschen-open-weights-google-drive-backup.md:48；notes/2026-11-16-darkschen-open-weights-google-drive-backup.md:56；notes/2026-11-16-darkschen-open-weights-google-drive-backup.md:64；notes/2026-11-16-darkschen-open-weights-google-drive-backup.md:74",
      "fix": "第 0、1 節同步標明這是作者採用的配額假設；個人 AI Pro 帳號適用條款待確認，且 8 MB/s 限速不能保證避開配額鎖定。"
    }
  ],
  "task_impact": []
}
```
