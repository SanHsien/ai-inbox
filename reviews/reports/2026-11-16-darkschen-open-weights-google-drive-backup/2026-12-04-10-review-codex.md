# 獨立審查報告：2026-11-16-darkschen-open-weights-google-drive-backup

- reviewer: codex/gpt-6.1-sol@01a24184-d9b0-7261-bd8e-8afb6bb08d7c
- content_sha256: f56e5691a15574e23514b412e8c8b19509c487da13113ebb051c211cb6351a45
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24184-d9b0-7261-bd8e-8afb6bb08d7c

---
結論：`pass`，本次未發現需更正的筆記內容。前次兩項退修已修正；本機延伸清冊仍有舊說法，另列供整合者處理。未修改任何檔案。

審查內容雜湊已核對：
`f56e5691a15574e23514b412e8c8b19509c487da13113ebb051c211cb6351a45`

1. **原始資料讀完度：不在本次範圍**

   本次未讀 Facebook 原文、作者圖片或留言。沿用作者聲明 `source_review: full`，不代表本次重新確認。已讀第 09 號 Chrome 道報告，但不將別人的觀測算成本次讀取數。

2. **事實查核**

   - 限速換算正確：`8 MB/s × 86,400 秒 = 691.2 GB`，採十進位單位。[Google 官方文件](https://knowledge.workspace.google.com/admin/drive/storage-and-upload-limits-for-google-workspace)確認 Workspace 每位使用者的上傳及複製合計受 24 小時內 750 GB 限制。筆記已保留個人 AI Pro 適用條款未確認、限速不能保證避開限制的說明。
   - Colab 有執行時間與資源限制，筆記沒有宣稱無限使用；是否比家用寬頻快，仍屬留言建議，並無本次實測。[Colab 官方 FAQ](https://research.google.com/colaboratory/faq.html)
   - **前次更正 1 已修正**：DeepSeek 三份 GGUF 合計 `91,862,148,960` bytes，加上必要 Engram 資料 `202,758,040,592` bytes，合計 `294,620,189,552` bytes，與筆記一致。[發布者模型卡](https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF#quickstart)
   - 已下載 Qwen 檔案的本機大小為 `16,547,400,224` bytes，檔頭為 `GGUF`；筆記中的 SHA-256 與[發布者檔案頁](https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF/blob/main/RVN-Q4_K_M-multilingual.gguf)一致。本次未重新計算整個本機檔案的雜湊，也未載入或執行推論。
   - 其他模型的歷史最小大小，以及 LucyAI886 的歷史檔頭測試，未釘選來源版本，本次無法完整重建。現行頁面差異不足以證明歷史紀錄錯誤，不列更正。

3. **證據分級**

   - **一手來源已確認**：Google 配額說明、Colab 限制、DeepSeek 必要資料與上述遠端雜湊。
   - **前次更正 2 已修正**：筆記已將三款屬性未確認的版本移出無審查比較。[hum-ma 文件](https://huggingface.co/hum-ma/Qwen3.8-Flash-Next-UD-IQ1_Strata-GGUF)說明載入相容性修補；[DeepSeek 文件](https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF)及 [GLM 文件](https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2)說明專家剪枝，不能據此確認去拒答屬性。
   - **二手轉述／未查證**：平台掃描、WhatsApp 與 HammerSpace 關係、舊版模型及 ModelScope 留言等，筆記均已標明歸屬與限制。留言是否轉述正確屬 Chrome 道範圍，本次不另下結論。
   - **推算／本次未複驗**：691.2 GB 為理論換算；歷史下載完整性及其他模型大小紀錄，不當成本次重新實測。

4. **已完成任務與產出影響**

   本篇沒有任務 ID，維持封存，沒有已完成任務或 DoD 可驗收，故 `task_impact` 為空。

   已開啟延伸產出 `D:\AgentData\uncensored-open-models\MANIFEST.md`，仍有兩項未同步內容：

   - 第 1 節 DeepSeek 列仍把 `91.86 GB` 視為獨立模型大小，漏計必要 Engram 資料。
   - 第 1 節 Qwen、DeepSeek、GLM 列仍把前述屬性未確認的版本列入無審查最小體積比較。

   這是延伸產出問題，不另計筆記更正數；整合者應同步清冊，不影響這些候選超過 `22 GB` 的篩選結果。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
