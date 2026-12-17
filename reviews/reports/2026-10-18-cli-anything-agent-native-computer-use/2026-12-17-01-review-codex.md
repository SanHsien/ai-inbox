# 獨立審查報告：2026-10-18-cli-anything-agent-native-computer-use

- reviewer: codex/gpt-6.1-sol@01a283ab-3102-7ee3-8132-380b1c33fdce
- content_sha256: 157f4f3786b88a154d6ab567ca8a64b64cb79bfb69489f86b40f1edff2439939
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a283ab-3102-7ee3-8132-380b1c33fdce

---
結論：`changes_requested`。發現 2 項影響工具能力判斷與驗收方式的錯誤。未修改任何檔案；依 repo 規則計算的內容雜湊與派工值相符。

1. **原始資料讀完度**

   不在本次範圍。未重讀 Threads 圖片與留言，保留作者聲明 `full`；不代表本次重新確認讀完度。

2. **事實查核**

   已確認專案、論文、Apache-2.0 授權、七階段流程、Phase 6.5 技能生成，以及原始碼與模型能力限制。[官方 README](https://github.com/HKUDS/CLI-Anything)、[HARNESS.md](https://github.com/HKUDS/CLI-Anything/blob/main/cli-anything-plugin/HARNESS.md)、[論文](https://arxiv.org/abs/2606.03854)

   兩項 blocking：

   - **結構化回傳不保證成果正確**：1.1、2.1 把 JSON 與結束碼提升為確定成功的驗收證據。官方論文第 6 節明確指出，後端可能成功結束卻沒有有效產物，必須另驗證產出；「亞秒級」也未找到對應量測。[論文第 6 節](https://arxiv.org/html/2606.03854v1#S6)
   - **OBS 能力描述超出實作**：1.3 宣稱可即時控制串流；已查到的官方 harness 是編輯場景集合與串流設定。`set_streaming()` 修改專案字典，沒有啟停直播的動作，不能據此宣稱能控制執行中的 OBS。[官方說明](https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/README.md)、[實作](https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/core/output.py)

3. **證據分級**

   - **一手確認**：上述架構、授權、生成流程與限制。
   - **二手轉述**：第 0 段的社群使用經驗；筆記已說明不是 CLI-Anything 實測。
   - **未查證**：歷史星數、本機測試與安全審查結果，本次沒有取得原始紀錄，不判定為錯誤。
   - **Minor**：1.3 的工具簡稱宜改為官方 `cli-anything-<software>` 名稱；`/refine` 宜依使用平台提供完整指令。這些不另計更正。

4. **已完成任務產出**

   - **T-20261018-11**：repo 內未找到另存的實作報告；目前可讀證據是筆記與 `docs/ARCHIVE_INDEX.md` 的摘要。既有 Mermaid harness 測試不能單獨證明七階段生成流程已驗收，請整合者補上紀錄或縮小完成聲明。
   - **T-20261018-12**：已讀協議、轉換器與測試。協議開頭已澄清 JSON 格式是本 repo 自訂；但第 2 節仍把它寫成上游固定產物。第 3 節要求自動安全防護，轉換器實際只依 `destructive` 標記插入警語；未標記的 `delete` 不會收到警語，`--token` 也原樣保留。這些僅列任務影響，交由整合者處理。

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
      "kind": "evidence",
      "claim": "1.1 宣稱亞秒級、零猜測；2.1 將 JSON 與 Exit Code 視為確定成功的驗收證據。",
      "problem": "官方論文指出後端成功結束仍可能沒有有效產物，必須驗證實際輸出。未找到支持通用亞秒級效能的量測；此說法會誤導驗收方式。",
      "evidence": "https://arxiv.org/html/2606.03854v1#S6",
      "fix": "改為提供可程式化回饋，仍須驗證產物內容與任務條件；移除未附量測的亞秒級保證。"
    },
    {
      "kind": "fact",
      "claim": "1.3 將 OBS harness 描述為支援即時串流控制。",
      "problem": "官方說明與已查核實作提供場景集合編輯及串流設定；set_streaming 修改專案資料，不能據此宣稱可啟停或控制執行中的直播。",
      "evidence": "https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/README.md ; https://github.com/HKUDS/CLI-Anything/blob/main/obs-studio/agent-harness/cli_anything/obs_studio/core/output.py",
      "fix": "改為支援場景集合與串流參數設定；若保留即時控制主張，須補上實際橋接指令與驗證來源。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261018-11",
      "file": "notes/2026-10-18-cli-anything-agent-native-computer-use.md",
      "issue": "任務標題包含生成管線驗證，但完成摘要僅記載既有 Mermaid harness 測試；未找到獨立報告可核對生成流程、產物驗證與安全審查範圍。應補紀錄或縮小完成聲明。"
    },
    {
      "task": "T-20261018-12",
      "file": "docs/cli-anything-to-skill-protocol.md",
      "issue": "開頭已澄清輸入格式為本 repo 自訂，第 2 節仍將 JSON 中繼描述寫成 CLI-Anything 固定產物，正文應與更正註記一致。"
    },
    {
      "task": "T-20261018-12",
      "file": "tools/cli_to_skill.py",
      "issue": "協議第 3 節要求自動安全防護，但程式只依 destructive 標記插入警語；未標記的 delete 不會收到警語，--token 不會改寫，也未注入路徑限制。應區分已實作功能與規範目標。"
    }
  ]
}
```
