# 獨立審查報告：2026-11-16-darkschen-open-weights-google-drive-backup

- reviewer: codex/gpt-6.1-sol@01a23bec-8afb-76c0-bf09-3711389477ac
- content_sha256: 30160a4f5d7bff0e24c6b4084f068f7170a10bf2eeb0e23ecf98b41a43900e76
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a23bec-8afb-76c0-bf09-3711389477ac

---
結論：`changes_requested`，共 **2 處更正**，皆在第 4 節。未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Facebook 圖片與留言；沿用作者的 `source_review: full`，不視為本次確認。貼文內容、留言歸屬與計數需由 Chrome 道查核。

2. **事實查核**

   - `8 MB/s × 24 小時 = 691.2 GB` 的十進位換算正確。Workspace 的每日 750 GB 合併上傳／複製限制與筆記一致；筆記也已保留個人 AI Pro 條款未確認的限制。[Google 官方文件](https://knowledge.workspace.google.com/admin/drive/storage-and-upload-limits-for-google-workspace)
   - Colab 有執行時間與資源限制，筆記這部分正確；「比家用寬頻快」仍只是留言建議，未經實測。[Colab 官方 FAQ](https://research.google.com/colaboratory/faq.html)
   - **更正 1：DeepSeek 的獨立模型大小不完整。** 91,862,148,960 bytes 是三份 GGUF 的總和；發布者另外要求 202,758,040,592 bytes 的 Engram 資料。不能把前三份稱為獨立可運行模型；完整必要資料約 294.62 GB，尚未計入選用附件。[發布者模型卡](https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF#quickstart)

3. **證據分級**

   - **更正 2：部分倉庫的「無審查」分類缺乏依據。** `hum-ma` 說明的是修改 Unsloth 量化分片以支援載入；DeepSeek REAP192 與 GLM REAP50 說明的是官方模型的專家剪枝。這些資料不能直接證明已移除拒答行為，應標「無審查屬性未確認」，不能納入已確認無審查模型的最小體積比較。[hum-ma 說明](https://huggingface.co/hum-ma/Qwen3.8-Flash-Next-UD-IQ1_Strata-GGUF)、[DeepSeek 模型卡](https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF)、[GLM 上游模型卡](https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2)
   - 已讀取本機 `MANIFEST.md`，下載檔的大小與 `GGUF` 檔頭相符；筆記記載的 SHA-256 也與[遠端檔案頁](https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF/blob/main/RVN-Q4_K_M-multilingual.gguf)相符。但本次重新計算完整檔案雜湊逾時，因此不宣稱已獨立完成本機雜湊複驗。
   - 未釘選版本的歷史最小檔案大小，以及 LucyAI886 的歷史檔頭測試，仍屬既有紀錄，本次未獨立重現；不因此認定筆記錯誤。

4. **已完成任務與產出影響**

   本篇沒有任務 ID，維持封存，無已完成任務可追查。延伸產出 `D:\AgentData\uncensored-open-models\MANIFEST.md` 同樣使用上述分類與 DeepSeek 大小說法，整合者修筆記時應同步檢查。這兩處更正不改變「超過 22 GB，略過下載」的結果。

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
      "claim": "第 4 節將 REAP192-L3 的 91,862,148,960 bytes 列為最小獨立量化模型大小。",
      "problem": "三份 GGUF 不包含執行必需的 Engram 資料；發布者另要求 202,758,040,592 bytes 的外部 row files。",
      "evidence": "https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF#quickstart",
      "fix": "區分 GGUF 三分片大小與完整必要資料大小；後者合計 294,620,189,552 bytes，約 294.62 GB，選用附件另計。"
    },
    {
      "kind": "evidence",
      "claim": "第 4 節把 hum-ma 的 Strata 修補版、DeepSeek REAP192 與 GLM REAP50 納入無審查候選比較。",
      "problem": "發布者文件只支持量化修補或專家剪枝，未提供足以確認無審查屬性的說明；剪枝或格式修補不能直接視為移除拒答。",
      "evidence": "https://huggingface.co/hum-ma/Qwen3.8-Flash-Next-UD-IQ1_Strata-GGUF ; https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF ; https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2",
      "fix": "將這些候選標為無審查屬性未確認，與有明確去拒答來源的候選分開；不要據此宣稱無審查模型的最小體積。"
    }
  ],
  "task_impact": []
}
```
