# 獨立審查報告：2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl

- reviewer: codex/gpt-6.1-sol@01a280df-536c-73f0-a7e1-47e3f975eaaa
- content_sha256: 2a940cf8371a5445061bd95c4cc5e9d99c98ff2b6e1ded7b9570f06d80503026
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280df-536c-73f0-a7e1-47e3f975eaaa

---
結論：**changes_requested**，共 3 項阻擋問題。全程未修改檔案；審查前後的內容雜湊均與派工值一致。

1. **原始資料讀完度：不在本次範圍。**  
   未重查 Threads 圖片與留言；沿用作者聲明 `full`，不代表本次重新確認。

2. **事實查核：錄影方式與隱私邊界須修正。**
   - **錄影方式**：正文將保存錄影描述成只在目標移動時觸發；實際 `_open_ffmpeg` 持續寫入 HLS 分段檔，另有容量清理與事件匯出。這會誤導儲存容量估算。[官方原始碼](https://github.com/roryclear/clearcam/blob/main/clearcam.py)
   - **隱私邊界**：本地推論有依據，但不能概括成所有模式都不經雲端。官方明說 Premium 使用伺服器與雲端儲存，程式也有加密片段上傳流程。[官方 FAQ](https://clearcam.org/#FAQ)、[上傳程式](https://github.com/roryclear/clearcam/blob/main/utils/helpers.py)

   tinygrad、YOLOv9、OC-SORT、Qwen3 VL 的整合有原始碼支持；SQLite 也確實存在，不列錯誤。[主程式](https://github.com/roryclear/clearcam/blob/main/clearcam.py)、[資料庫實作](https://github.com/roryclear/clearcam/blob/main/utils/db.py)

3. **證據分級：量化效益仍被寫成事實。**  
   第 0 節已承認兩項 90% 數字是原分析推演，但第 1、2.1 節仍直接宣稱效益，沒有基準、測量方式或一手實測。應刪除數字或明標未驗證。[筆記第 0、1、2.1 節](notes/2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl.md)

   另，Webhook JSON 已標示為自擬示意；官方範例實收 multipart 表單。若重啟任務，不能直接拿示意欄位當官方契約。[官方接收範例](https://github.com/roryclear/clearcam/blob/main/utils/sample_server.py)

4. **任務與產出影響：已審完，沒有已完成產出。**
   - `T-20261031-16`：不做；`docs/edge-smart-nvr-and-vlm-pipeline-spec.md` 不存在。
   - `T-20261031-17`：不做；`tools/verify_nvr_event_webhook.py`、`tests/test_verify_nvr_event_webhook.py` 不存在。
   - `T-20261031-18`：不做；`templates/smart-nvr-home-assistant-agent-template.md` 不存在。

   因此 `task_impact` 為空。下一步由整合者修正上述三項，再針對改動複審。

限制：查證以目前官方來源為準；歷史版本查詢的核准請求失敗，未取得原因。因此未把 Python 需求版本差異判為原筆記錯誤。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節將錄影保存描述成只在目標出現並移動時觸發。",
      "problem": "官方程式持續保存 HLS 串流分段，事件匯出是另外的流程；事件觸發不能等同只保存事件錄影。",
      "evidence": "https://github.com/roryclear/clearcam/blob/main/clearcam.py",
      "fix": "區分持續錄影、事件偵測、事件片段匯出與容量清理，依實際保存方式估算儲存需求。"
    },
    {
      "kind": "fact",
      "claim": "第 2.4 節概括所有影像與資料都只在區網運行。",
      "problem": "本地推論與官方 Premium 的資料路徑不同；Premium 使用伺服器與雲端儲存，程式包含加密片段上傳。",
      "evidence": "https://clearcam.org/ ; https://github.com/roryclear/clearcam/blob/main/utils/helpers.py",
      "fix": "將完全本地的描述限定於相應部署設定，明列 Premium 遠端觀看與通知涉及外部服務。"
    },
    {
      "kind": "evidence",
      "claim": "第 1、2.1 節仍把儲存與程式碼的 90% 效益寫成確定結果。",
      "problem": "第 0 節已承認這些數字是推演，正文卻未同步更正；沒有比較基準或實測證據。",
      "evidence": "notes/2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl.md，第 0、1、2.1 節",
      "fix": "刪除兩項 90% 數字及未驗證的效能結論，或明標為待測假設並補上測量依據。"
    }
  ],
  "task_impact": []
}
```
