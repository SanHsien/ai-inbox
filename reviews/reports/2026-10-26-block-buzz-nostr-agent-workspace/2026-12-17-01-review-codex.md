# 獨立審查報告：2026-10-26-block-buzz-nostr-agent-workspace

- reviewer: codex/gpt-6.1-sol@01a28142-eb86-7da0-9cd4-a28bc4410492
- content_sha256: b493b8c426241cfc7313741b25d7189f1cbf4694e6d71ca150182a1d07814b06
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28142-eb86-7da0-9cd4-a28bc4410492

---
結論：**changes_requested，3 項 Blocking**。未修改檔案；審查前後依 `tools/review_ledger.py` 計算的內容雜湊均與指定值吻合。

**1. 原始資料讀完度（source）**

不在本次範圍。沿用作者聲明 `full`，不重新判定圖片及留言讀完度；本次未檢視圖片，留言數填 `-1`。

**2. 事實查核（facts）**

Block 專案歸屬、Apache-2.0、Nostr Relay、Postgres／Redis／物件儲存與 ACP／MCP 分工，與[官方 README](https://github.com/block/buzz)基本一致。以下三項須更正：

- **F1：並行 Session 上限認錯。** §2.1B 把上限寫成 8；原始碼的 `max_sessions` 預設為 `usize::MAX`，8 是單輪並行工具數。這會誤導容量與部署設計。[官方設定原始碼](https://github.com/block/buzz/blob/main/crates/buzz-agent/src/config.rs)；本機另核對筆記採用的 `9e8c9fc`，結果相同。
- **F2：Windows 回收保證過度。** §2.1C 宣稱可強制回收所有後代行程，但程式先啟動行程、再指派 Job Object，且忽略設定與指派 API 的回傳值。指派前的競態或 API 失敗，都未被這項保證涵蓋。應改成有條件的行程樹回收機制，不能當完整沙盒保證。[官方 shell 原始碼](https://github.com/block/buzz/blob/main/crates/buzz-dev-mcp/src/shell.rs)
- **F3：審計能力被擴大。** §1、§2.1D 把雜湊鏈描述為不可篡改，並保證每次命令、審批與合併均可追溯六個月。官方定義是**可偵測竄改**；審計非同步寫入，失敗不會使事件提交失敗，也不記錄短暫事件。README 的六個月是使用情境，不能當保存與完整性保證。[官方審計實作](https://github.com/block/buzz/blob/main/crates/buzz-audit/src/lib.rs)、[官方架構說明](https://github.com/block/buzz/blob/main/ARCHITECTURE.md)

**3. 證據分級（evidence）**

- **一手來源已確認**：上述設定值、Job Object 呼叫順序、雜湊鏈與審計限制。
- **二手回報**：#2698 的模型差異、金鑰傳遞、工具缺失與 log 數量，屬留言者的環境觀察；不能推廣成所有版本的共同原因。筆記第 0 段大致保留了回報者歸屬。[Issue #2698](https://github.com/block/buzz/issues/2698)
- **推算／未查證**：NAS 常駐、心跳與 `NODELIVERY` 尚屬設計；產出文件已有標明。F2、F3 將有限機制寫成全面安全保證，須依上列來源收斂。

Minor：§3.1 的頻道隔離應避免稱為物理隔離；實際仍需獨立行程、身分與工作目錄。產出文件 §3.1 已說明這些條件，不另計更正。

**4. 已完成任務產出（task_impact）**

已檢視五項任務的產出：

- `T-20261026-08`：`docs/buzz-nostr-agent-architecture.md`。第 0、4.4、5.2 節已澄清 F1～F3，原筆記尚未同步。
- `T-20261026-09`：`docs/evidence/2026-10-26-buzz-windows-build.md`。有成功編譯與測試紀錄，也保留競態未測限制，不能據此支持全面回收保證。
- `T-20261026-10`：`C:/GitHub/agent-relay/docs/nostr-nip01-evaluation.md` 與原型。明載未簽章、未實連 Relay，未見承襲上述錯誤。
- `T-20261026-27`、`T-20261026-35`：`docs/buzz-nas-deployment-and-heartbeat-spec.md`。部署與偵測規則均標示未實測；但開頭仍說編譯未成功，與已完成的 Windows 驗證紀錄矛盾，應同步。

下一步：整合者修正三項主要問題及過時敘述，再只覆核改動處。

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
      "claim": "§2.1B 將 buzz-agent 的並行 Session 上限寫成 8。",
      "problem": "max_sessions 預設為 usize::MAX；8 是 max_parallel_tools，兩者用途不同。",
      "evidence": "https://github.com/block/buzz/blob/main/crates/buzz-agent/src/config.rs；C:/GitHub/buzz 同檔案於 commit 9e8c9fc 的設定亦相同。",
      "fix": "改為 Session 上限可設定，預設不設固定數量上限；單輪並行工具數預設為 8。"
    },
    {
      "kind": "fact",
      "claim": "§2.1C 將 Windows Job Object 描述為所有後代行程的全面回收保證。",
      "problem": "行程先 spawn 再指派 Job Object，存在競態；SetInformationJobObject 與 AssignProcessToJobObject 回傳值未檢查，因此不能保證所有後代均被回收，也不能視為完整沙盒。",
      "evidence": "https://github.com/block/buzz/blob/main/crates/buzz-dev-mcp/src/shell.rs；docs/buzz-nostr-agent-architecture.md 第 4.4 節。",
      "fix": "限縮為成功設定及指派後的行程樹回收機制，明列指派競態與 API 失敗限制，移除全面沙盒保證。"
    },
    {
      "kind": "evidence",
      "claim": "§1、§2.1D 宣稱不可篡改，且每次命令、審批與合併均能完整追溯六個月。",
      "problem": "官方只承諾可偵測竄改的雜湊鏈；審計非同步寫入且可失敗，短暫事件不入鏈。README 的六個月使用情境不是完整保存與稽核保證。",
      "evidence": "https://github.com/block/buzz/blob/main/crates/buzz-audit/src/lib.rs；https://github.com/block/buzz/blob/main/ARCHITECTURE.md；https://github.com/block/buzz",
      "fix": "改為 relay 端可驗證的 SHA-256 雜湊鏈；區分事件簽章與審計鏈，刪除所有命令必定入鏈及六個月完整追溯的保證。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261026-27",
      "file": "docs/buzz-nas-deployment-and-heartbeat-spec.md",
      "issue": "開頭的範圍限制仍稱 Windows 缺連結器、編譯未成功；docs/evidence/2026-10-26-buzz-windows-build.md 第 2.1、2.2 節已記錄補裝後編譯與測試成功。應更新此過時敘述，保留尚未部署及協議未實作的限制。"
    }
  ]
}
```
