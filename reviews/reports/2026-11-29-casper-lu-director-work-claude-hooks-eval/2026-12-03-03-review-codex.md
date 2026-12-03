# 獨立審查報告：2026-11-29-casper-lu-director-work-claude-hooks-eval

- reviewer: codex/gpt-6.1-sol@01a23c4b-3bc2-7b90-a2aa-2e19e74ce056
- content_sha256: 0b6cf0655e56bdfc893ddae9ad7ebbb1c33713ea7865fdc507092277b1e8733d
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a23c4b-3bc2-7b90-a2aa-2e19e74ce056

---
結論：**changes_requested，2 處需更正**。僅審 `facts`，未修改任何檔案；分析內容雜湊與指定值相符：
`0b6cf0655e56bdfc893ddae9ad7ebbb1c33713ea7865fdc507092277b1e8733d`

1. **原始資料讀完度：不在本次範圍**

   沿用作者聲明 `partial`；本次未看作者圖片或留言。Facebook 作者身分、發布時間與互動數需 Chrome 道補讀，未因讀取限制列為更正。

2. **事實查核：2 處更正**

   - **F1：輸出遮罩能力缺少工具限制。** 第 1 節第 2 點及任務 `T-20261129-01` 泛稱 Claude 輸出遮罩，但 `masked_output()` 僅處理 `Bash` 的 `stdout`／`stderr`；其他工具直接略過，檔頭也明載 PowerShell 尚未驗證、保留原樣。應補明這個限制，避免把平台支援 `updatedToolOutput` 等同於此工具包全面實作。[原始碼](https://github.com/scottpuppylu/cld-DIRECTOR-WORKER/blob/main/tools/audit_log.py#L316-L326)

   - **F2：混淆兩種測試保護。** 第 1 節第 3 點把鎖定測試概括為只能尾端追加。實際上，`scope_check.py` 的受保護檔案檢查允許尾端追加；`TESTS_LOCKED` 的雜湊檢查則要求整份內容不變，追加也會失敗。應分開說明適用條件；未設定鎖定檔案或 `protected_tests` 時，也沒有這項追加限制。[追加檢查](https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/tools/scope_check.py#L228-L258)、[鎖定檢查](https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/tools/safety_gate.py#L383-L419)

   其餘主要技術描述有一手資料支持：系列版本表、MIT 授權、3.0.0 的變更紀錄日期、單行程分派、24 KB 文件鏈，以及發版換手測試的 15 題／14 題門檻。[基板說明](https://github.com/scottpuppylu/DIRECTOR-WORK)、[變更紀錄](https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/CHANGELOG.md)、[分派器](https://github.com/scottpuppylu/cld-DIRECTOR-WORKER/blob/main/adapters/claude/post_tool_hook.py)、[換手範本](https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/templates/DIRECTOR_HANDOFF.md)

   `onFailure: "block"` 自 Claude Code 2.1.295 加入，環境變數清理功能也有 Anthropic 官方文件支持。[版本紀錄](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md#21295)、[環境變數文件](https://code.claude.com/docs/en/env-vars)

3. **證據分級：不在本次範圍**

4. **已完成任務產出：不在本次範圍**

   筆記列有 `T-20261129-01`、`T-20261129-02`，均未完成；不提出產出檔影響判定。

下一步：作者補上兩項適用限制後，重新送 facts 審查。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第1節第2點及T-20261129-01對Claude輸出遮罩能力的描述",
      "problem": "未說明工具包僅遮罩Bash的stdout與stderr；PowerShell明列未驗證且保留原樣，其他工具不經masked_output遮罩。",
      "evidence": "https://github.com/scottpuppylu/cld-DIRECTOR-WORKER/blob/main/tools/audit_log.py#L316-L326",
      "fix": "補明Bash限定及PowerShell未驗證，區分Claude平台支援的介面與工具包實際涵蓋範圍。"
    },
    {
      "kind": "fact",
      "claim": "第1節第3點將鎖定測試描述為允許尾端追加",
      "problem": "混淆受保護檔案的追加限制與TESTS_LOCKED整檔雜湊鎖定；後者內容一變即失敗。追加限制亦須有鎖定路徑或protected_tests設定才適用。",
      "evidence": "https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/tools/scope_check.py#L228-L258 ; https://github.com/scottpuppylu/DIRECTOR-WORK/blob/main/tools/safety_gate.py#L383-L419",
      "fix": "分列scope_check的尾端追加規則與TESTS_LOCKED的內容不變要求，補明設定條件。"
    }
  ],
  "task_impact": []
}
```
