# 獨立審查報告：2026-11-26-comfyui-seedance-ai-comic-drama-fact-check

- reviewer: codex/gpt-6.1-sol@01a22355-52c9-71d3-9bc7-f7df7c7f4942
- content_sha256: deba08c68bd30256c188a577c6a8a09fedec911c60ce7bdeb55b606861f41742
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a22355-52c9-71d3-9bc7-f7df7c7f4942

---
結論：`changes_requested`，1 處證據補正。內容雜湊與指定值相符；未修改任何檔案。

### 1. 原始資料讀完度（source）

本次未審完，從 `scope` 移除。

重新開啟 [YouTube 原片](https://youtu.be/MIf8wDBlXog)，僅取得頁面外框；另用下載工具讀取資料時遭網路限制。未能查看影片影格、說明欄及留言。

- 平台留言計數：本次無法確認；筆記記載 276 則。
- 實際讀到留言：0 則。
- 實際看過作者圖片：0 張。

保留作者的 `full` 聲明，不因本次存取限制下修，也不列為更正。

### 2. 事實查核（facts）

- **模型搭配已確認**：ComfyUI 官方文件列有筆記記載的擴散模型與 Qwen 文字編碼器。官方 VAE 檔名為 `ae.safetensors`；影片可能使用改名檔，不能僅憑名稱差異判定錯誤。[官方教學](https://docs.comfy.org/tutorials/image/z-image/z-image-turbo)
- **Seedance 2.5 已發布**：官方公告日期為 2026-07-31；筆記使用此版本名稱並無明顯時間矛盾。但這不能證明影片實際使用它。[官方公告](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
- 影片發布日期、觀看數、讚數、片長、字幕狀態、畫面參數及留言內容，本次均無法獨立確認，不列為已查證或錯誤。

### 3. 證據分級（evidence）

**更正 1：節點參考缺少官方來源與重現入口。**

筆記第 47～50、71 行列出模型組合及參數，並建議作為製作參考，但全文沒有補入相關官方 repo、文件或模型取得方式，未符合 repo 對技術分析的來源補齊要求。

建議補入：

- [Z-Image 官方 repo](https://github.com/Tongyi-MAI/Z-Image)：架構、模型與安裝入口。
- [ComfyUI 官方教學](https://docs.comfy.org/tutorials/image/z-image/z-image-turbo)：模型下載、放置路徑與工作流入口。

並明確區分「作者記錄的影片畫面參數」與「官方文件確認的搭配」。這是來源補正，**不代表 10 steps 或 CFG 1.0 已被證明錯誤**。

其他分級：

- 留言已限定為個人感受與建議，屬二手來源，沒有被升格為工具整體結論。
- 取樣外的自動化步驟已標未查證，限制表達合理。
- 對特定參數能否改善分鏡一致性的評估，屬建議，尚非實測結果。

### 4. 已完成任務產出（task_impact）

本篇為 `archived`，任務行數為 0，沒有已完成任務或對應產出檔需要追查。

下一步：補齊官方來源，再另派可讀影片與留言的審查者完成 `source`。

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
      "kind": "evidence",
      "claim": "第 47～50、71 行將模型組合及參數列為節點與製作參考。",
      "problem": "筆記未補相關官方 repo、文件及模型取得或重現入口，未符合 repo 的技術來源補齊要求；影片畫面記錄與官方確認的搭配也應分開標示。",
      "evidence": "notes/2026-11-26-comfyui-seedance-ai-comic-drama-fact-check.md:47-50,71；AGENTS.md 第 3 節；https://github.com/Tongyi-MAI/Z-Image；https://docs.comfy.org/tutorials/image/z-image/z-image-turbo",
      "fix": "補官方 repo、ComfyUI 教學及最小重現入口；區分影片觀察參數與官方文件確認內容，不將檔名差異直接判為錯誤。"
    }
  ],
  "task_impact": []
}
```
