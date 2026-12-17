# 獨立審查報告：2026-10-21-strata-consumer-gpu-large-llm-inference

- reviewer: codex/gpt-6.1-sol@01a2815f-8ce1-7d71-ab5d-474fbfec3031
- content_sha256: f5cf39513b7b9facb57a44f61d5c92772fbccee48c586d98deb9df212b7860b5
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2815f-8ce1-7d71-ab5d-474fbfec3031

---
結論：`changes_requested`，有 2 項核心更正。未修改任何檔案；依 repo 算法重算的內容雜湊與指定值一致。

1. **原始資料讀完度**

   不在本次範圍。沿用作者聲明 `partial`；未檢視作者圖片或社群留言。筆記所指歷史 commit 本次無法開啟，不對其內容與日期下結論，也不因此列錯。

2. **事實查核**

   已確認專案、MIT 授權、模型識別及記憶體限制。官方文件支持：一般量化版本需依尺寸配置約 48～64GB RAM；32GB RAM 配 12～16GB GPU 可執行 Coder，不能泛化為所有版本。[官方模型指南](https://github.com/Niko1221/Strata/blob/main/docs/MODELS.md)

   **Blocking 1：第 1.2 節混淆生成與提示詞處理。**  
   生成時，GPU 計算快取專家，未命中的專家由 CPU 在 RAM 就地計算；筆記卻寫成 CPU／PCIe 背景預載，會誤導對 CPU、RAM 頻寬及 GPU 分工的理解。PCIe 串流專家到 GPU 是提示詞處理的另一條流程。[官方架構說明](https://github.com/Niko1221/Strata/blob/main/docs/HOW_IT_WORKS.md)

   ```text
   生成：GPU 快取專家 + CPU 計算其餘專家
   提示詞處理：專家透過 PCIe 串流到 GPU
   ```

3. **證據分級**

   - **一手來源確認**：三層分工、MTP 投機解碼、模型與記憶體需求。
   - **二手來源**：筆記列出的社群速度、穩定性與單請求限制；目前已有標示來源，本次不視為官方保證。
   - **推算／未查證**：本地模型是否足以完成敏感專案的深度審計，仍是應用構想。

   **Blocking 2：第 2.3 節把本地推論延伸成整套流程的隱私保證。**  
   無遙測、模型可離線，不代表連接的 Coding Agent 與工具不外連。官方明列網頁搜尋、外部模型、MCP 等連線，並指出外接程式有自己的網路行為。敏感資料能否維持本地閉環，須另外驗證。[官方隱私與安全說明](https://github.com/Niko1221/Strata/blob/main/docs/SAFETY.md)

   Minor：效能數字應補測試條件；「零改動串接」宜改為「依工具設定端點與模型」。官方連接指南仍要求工具各自的設定，不另計更正。[連接指南](https://github.com/Niko1221/Strata/blob/main/docs/TERMINAL_LAUNCH.md#connect-your-apps-strata-connect)

4. **任務與產出影響**

   - `T-20261021-01`：本地安裝驗證，狀態為「不做」。
   - `T-20261021-02`：離線備援整合，狀態為「不做」。

   筆記與 `docs/ARCHIVE_INDEX.md` 一致；沒有已完成任務或對應產出檔需回報。由整合者修正上述兩項後，再核對改動處。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1.2 節將 GPU 未快取的專家處理描述為 CPU／PCIe 背景預載。",
      "problem": "混淆生成與提示詞處理。生成時未快取的專家由 CPU 在 RAM 就地計算，並非一律搬到 GPU 計算。",
      "evidence": "https://github.com/Niko1221/Strata/blob/main/docs/HOW_IT_WORKS.md",
      "fix": "分開描述兩條流程：生成由 GPU 快取專家與 CPU 其餘專家並行計算；提示詞處理才描述 PCIe 專家串流。"
    },
    {
      "kind": "evidence",
      "claim": "第 2.3 節以 Strata 無遙測、無雲端依賴，推導敏感專案可維持純本地閉環。",
      "problem": "把模型離線能力擴大為整套 Agent 流程的隱私保證。官方明列可外連的工具與服務，且外接 Coding Agent 的網路行為不受 Strata 控制。",
      "evidence": "https://github.com/Niko1221/Strata/blob/main/docs/SAFETY.md",
      "fix": "限定為模型下載完成後可離線推論；敏感工作流須另行停用或驗證外部模型、網頁工具、MCP 及外接 Agent 的外連行為，才能宣稱本地閉環。"
    }
  ],
  "task_impact": []
}
```
