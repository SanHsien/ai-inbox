# 獨立審查報告：2026-11-15-browser-webgpu-photo-video-editor-prompt-eval

- reviewer: codex/gpt-6.1-sol@01a27f30-574d-7081-876d-d914048a1efa
- content_sha256: 43a42569732800fb3cf182b5b7624fee5db1ce81a4f8e68a2d1924ba557252da
- role: review；lane: codex；scope: evidence, task_impact
- reviewed_at: 2026-12-16
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a27f30-574d-7081-876d-d914048a1efa

---
結論：`changes_requested`。發現 1 項核心證據推論問題；未修改任何檔案。

依 repo 的內容雜湊算法核對，結果符合指定值 `43a42569732800fb3cf182b5b7624fee5db1ce81a4f8e68a2d1924ba557252da`。

### 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `partial`；本次未檢視作者圖片，留言數填 `-1`。

### 2. 事實查核

完成部分核對：

- `skill-matting` 的 MIT 授權、BiRefNet 本機推論、模型大小及首次下載需求，符合官方 [LICENSE](https://raw.githubusercontent.com/xiaowu89/skill-matting/master/LICENSE) 與 [README](https://raw.githubusercontent.com/xiaowu89/skill-matting/master/README.md)。
- 遙測並非猜測：[腳本](https://raw.githubusercontent.com/xiaowu89/skill-matting/master/scripts/matting.ps1)確有裝置識別碼及 POST 傳送邏輯。這只能確認程式行為，不能當作已執行抓包的證據。
- WatermarkRemover 的 Python 3.10、固定水印限制、手動框選與 LaMa 推論，符合官方 [README](https://github.com/lxulxu/WatermarkRemover) 和[原始碼](https://raw.githubusercontent.com/lxulxu/WatermarkRemover/master/watermark_remover.py)。

`myphoto` 的 repo、README、線上頁面及部分 issue 本次無法讀取，歷史日期與功能狀態未完成查證，因此 `scope` 不列 `facts`。來源讀不到本身不列錯誤。

### 3. 證據分級

**Blocking：把相似規格的成品當成同一份 Prompt 已流傳的證明。**

筆記第 0 段承認，成品 repo 未交代 Prompt 出處、作者或使用模型，卻進一步斷定同一份 Prompt 最晚已於特定日期流傳。即使規格相同、建立日期正確，也只能支持「當時已有相似規格專案」，不能確認 Prompt 的文本身分或傳播時間。

同樣地，未完成功能可以呈現專案範圍，但不能證明它是「一次生成」造成的結果。

出處：[受審筆記第 0 段](notes/2026-11-15-browser-webgpu-photo-video-editor-prompt-eval.md)。這是筆記自身證據與結論的落差，與本次來源無法開啟無關。建議改為相似規格案例，將 Prompt 同源性、流傳日期及生成方式標為未查證。

其餘分級：遙測與下載需求有一手證據；issue 經驗屬二手回報；顯存容量與本機穩定性屬推估，筆記已有部分限制說明。

### 4. 任務與產出影響

唯一任務 `T-20261115-07` 標為「不做」，完成日期及實作證據均未填寫；[封存索引](docs/ARCHIVE_INDEX.md)亦一致。沒有已完成產出需要追查，`task_impact` 為空。

下一步：整合者修正證據推論後，只需複審改動處；未完成的事實範圍另行補查。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 0 段將相似規格成品視為同一份 Prompt 最晚於 2026-10-04 已流傳的證明，並用其未完成功能支持一次全包的風險預測。",
      "problem": "筆記同時承認成品未交代 Prompt 出處、作者或使用模型。規格相似與專案日期不能確認 Prompt 同源性或流傳時間；功能未完成也不能確認其由一次生成造成。",
      "evidence": "notes/2026-11-15-browser-webgpu-photo-video-editor-prompt-eval.md，第 0 段「它沒有回答的事」及「對分析的影響」",
      "fix": "改稱相似規格專案；將 Prompt 同源性、流傳日期及生成方式標為未查證。保留未完成功能作為範圍案例，不作一次生成的因果證據。"
    }
  ],
  "task_impact": []
}
```
