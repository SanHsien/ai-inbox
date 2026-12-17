# 獨立審查報告：2026-10-23-claude-plugin-security-guidance

- reviewer: codex/gpt-6.1-sol@01a2815c-695e-75f2-99ba-6360630464d5
- content_sha256: a9b0691d89c5ab3ecdda1abee092bcee7fbd5ee5fd6c3e214be1dd5203afd579
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2815c-695e-75f2-99ba-6360630464d5

---
結論：**`changes_requested`，4 項 Blocking 更正**。已完成三個指定範圍的審查，未修改任何檔案。依 repo 的內容雜湊算法，審查前後均符合指定雜湊。

1. **原始資料讀完度：不在本次範圍**

   未重讀 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不代表本次重新確認。

2. **事實查核：2 項核心錯誤**

   - **資料外傳邊界錯誤**：筆記把本機日誌不會上傳，擴大成所有本機檔案都不會傳出。官方明載，模型審查會傳送變更路徑、Diff 與相關程式內容；Agentic 審查還會傳送追查時讀取的檔案。應區分「日誌不上傳」與「審查內容會送至設定的模型端點」。[官方隱私說明](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/README.md)

   - **把事後審查當成事前閘門**：編輯與提交審查掛在 `PostToolUse`，提交審查會從執行結果取得 SHA。這是操作完成後回報問題，不能據此宣稱會阻止寫檔或提交。repo 自己的實測也記錄提交後才收到結果，並明說外掛沒有 `PreToolUse`。[官方 hooks 設定](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/hooks/hooks.json)、[本地驗證 F](docs/claude-security-guidance-windows-setup.md#驗證-f安裝後在真實-claude-code-工作階段實測三層2026-11-22)

   ```text
   寫檔／提交完成 → 外掛審查 → 回報問題 → Agent 再處理
   ```

3. **證據分級：另有 2 項 Blocking**

   - **自訂規則適用範圍錯誤**：官方列出的專案位置在 `.claude/`，不包含專案根目錄同名檔；且官方明載 Layer 3 目前不讀這份規則。因此不能宣稱每次審查都會套用範本。關閉 Layer 2 後，尤其不能假設 Commit 審查會執行自訂條款。[官方規則說明](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/README.md)、[路徑載入原始碼](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/hooks/extensibility.py)

   - **設計推演被當成完成證據**：`T-20261023-02` 要求實測越界路徑與空殼函式，但文件「驗證 C」明載未實測；後續「驗證 F」測的是 `eval()`、`os.system()`，且 Layer 2 關閉。這些資料不能證明自訂條款已達驗收標準。[驗證文件](docs/claude-security-guidance-windows-setup.md)、[任務定義](notes/2026-10-23-claude-plugin-security-guidance.md)

   三層功能、安裝指令、開關與最低版本有官方依據；留言回報屬二手證據。舊版規則數應保留版本日期；「零延遲」缺量測，屬 Minor，不另計更正。文件引用的歷史 commit 本次無法取得，不將現行差異直接判為舊版錯誤。

4. **已完成任務產出**

   - **`T-20261023-01`**：已讀安裝文件。驗證 F 支持寫檔後警告與提交後審查，應修正文件前段的攔截描述。
   - **`T-20261023-02`**：已讀範本與整合文件。Commit 前閘門、自訂條款套用 Layer 3，以及已完成整合驗證的說法受影響。
   - **`T-20261025-01`**：已讀驗證器與測試。它們檢查本 repo 的規則與掃描函式，不能代替官方外掛的整合實測；未重跑測試。

下一步由整合者修正文案、任務證據與受影響產出，再聚焦複審。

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
      "claim": "第 1 節宣稱所有本機檔案都不會傳送至第三方伺服器。",
      "problem": "官方僅說偵錯日誌不會上傳；模型審查會傳送 Diff、相關程式內容與追查時讀取的檔案，目的地取決於模型端點設定。",
      "evidence": "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/README.md#privacy-and-data-handling",
      "fix": "區分本機日誌與模型審查資料流，明載送出的內容與端點。"
    },
    {
      "kind": "fact",
      "claim": "標題、架構與第 3 節將外掛描述為能事前阻止違規寫檔及提交的機械閘門。",
      "problem": "編輯與提交審查使用 PostToolUse；本地驗證 F 也記錄提交後才收到問題，且明載沒有 PreToolUse。事後警告不能視為事前阻擋。",
      "evidence": "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/hooks/hooks.json ; docs/claude-security-guidance-windows-setup.md:396-426",
      "fix": "改為操作後審查與回饋；需要事前阻擋時，另行配置並驗證真正的提交閘門。"
    },
    {
      "kind": "fact",
      "claim": "第 1、2 節包含專案根目錄規則檔，第 3 節宣稱每次審查皆套用自訂規範。",
      "problem": "官方專案載入位置在 .claude/；README 明載 Layer 3 不讀此規則檔。關閉 Layer 2 後，不能假定 Commit 審查仍套用自訂條款。",
      "evidence": "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/README.md#org-specific-policies ; https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/hooks/extensibility.py",
      "fix": "列出正確載入位置，限定自訂規則適用於 Layer 2，移除 Layer 3 自動承接條款的前提。"
    },
    {
      "kind": "evidence",
      "claim": "T-20261023-02 已完成自訂規範的整合驗證。",
      "problem": "驗證 C 明載僅為設計推演；驗證 F 未測越界路徑與空殼函式，且 Layer 2 關閉。現有證據未達任務 DoD。",
      "evidence": "notes/2026-10-23-claude-plugin-security-guidance.md:184-185 ; docs/claude-security-guidance-windows-setup.md:294-304 ; docs/claude-security-guidance-windows-setup.md:375-426",
      "fix": "將完成證據改為範本與設計推演已完成，整合實測未完成；由整合者調整狀態或補齊驗收。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261023-01",
      "file": "docs/claude-security-guidance-windows-setup.md",
      "issue": "第 1 節的即時攔截、阻擋描述與驗證 F 的操作後警告不一致，應區分外掛回饋與既有提交閘門。"
    },
    {
      "task": "T-20261023-02",
      "file": "templates/claude-security-guidance.md",
      "issue": "第 3 節將關閉 Stop 後的 Commit 審查描述為事前終極審查，未說明 Layer 3 不讀自訂規則。"
    },
    {
      "task": "T-20261023-02",
      "file": "docs/claude-security-guidance-windows-setup.md",
      "issue": "驗證 C 的越界情境預期 Layer 3 命中自訂條款，但該層不讀規則檔；整段仍是未實測推演，不能支持任務完成。"
    }
  ]
}
```
