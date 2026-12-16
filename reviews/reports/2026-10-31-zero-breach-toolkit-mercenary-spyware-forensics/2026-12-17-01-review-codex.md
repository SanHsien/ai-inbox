# 獨立審查報告：2026-10-31-zero-breach-toolkit-mercenary-spyware-forensics

- reviewer: codex/gpt-6.1-sol@01a2807c-4d5d-7180-bdac-fa4213ff6cf3
- content_sha256: 5527ad71158d44d5910ed8210b173ae1936fed81625bb05ddce8a412ccbac001
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2807c-4d5d-7180-bdac-fa4213ff6cf3

---
結論：`changes_requested`，有 2 項 Blocking 更正。審查前後內容雜湊均符合派審值；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍。** 未重讀 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不代表本次重新確認。

2. **事實查核：有 2 項 Blocking。**
   - **第 1 節將唯讀操作提升為司法鑑識完整度保證。** 官方原始碼明示：匯出的證據取自匯出當下，可能不同於掃描時資料；雜湊不能證明來源真實，也不建立交易一致的資料庫或完整設備映像。應改成唯讀掃描設計與保存限制，刪除司法保證。[官方證據匯出實作](https://github.com/interplains/Zero-Breach-Toolkit/blob/main/scan/zbtriage/handoff.py#L27-L35)
   - **第 2 節將 YARA-X 描述為記憶體比對功能。** 官方登錄明確列出它是選用的 Candiru 檔案規則掃描，並註明不檢查執行中記憶體。即使前文標示推測，架構圖仍誤述核心檢測能力，應直接更正。[官方讀取器定義](https://github.com/interplains/Zero-Breach-Toolkit/blob/main/scan/zbtriage/readers.py#L345-L358)

   工具名稱、製作者 `archivegenocide`、跨平台掃描、加密 iPhone 備份及陰性結果限制，有[官方 README](https://github.com/interplains/Zero-Breach-Toolkit#readme)支持。歷史星數與建立日期未取得當時證據，不列為已確認，也不據此退修。

3. **證據分級：**
   - **一手來源已確認**：上述平台、備份與掃描限制，以及兩項更正。
   - **二手來源**：第 0 節網友對工具可信度的疑慮；筆記已有標明留言來源，本次未重驗。
   - **推算／未查證**：Google TAG 整合與歷史數字。STIX2 實際可由[報告原始碼](https://github.com/interplains/Zero-Breach-Toolkit/blob/main/scan/zbtriage/report.py#L297-L302)確認支援；原先只依 README 判為未查證，可順手更新，屬 Minor。

4. **任務產出影響：已審完。**
   - `T-20261031-31`：不做；`docs/mercenary-spyware-forensic-guide.md` 不存在。
   - `T-20261031-32`：不做；`tools/audit_forensic_ioc.py`、`tests/test_audit_forensic_ioc.py` 不存在。
   - `T-20261031-33`：不做；`templates/endpoint-forensic-audit-checklist.md` 不存在。

   沒有已完成產出需要追修。下一步由整合者修正上述兩處，再只覆核改動。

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
      "claim": "第 1 節：保障司法數位鑑識完整度",
      "problem": "將唯讀掃描設計推論為司法鑑識保證。官方實作明示匯出資料可能不同於掃描時資料，雜湊不證明來源真實，且不建立交易一致的資料庫或完整設備映像。",
      "evidence": "https://github.com/interplains/Zero-Breach-Toolkit/blob/main/scan/zbtriage/handoff.py#L27-L35",
      "fix": "刪除司法完整度保證，改述掃描不刻意修改來源證據，並補充匯出時間差、來源真實性與一致性限制。"
    },
    {
      "kind": "fact",
      "claim": "第 2 節：YARA-X 比對記憶體與二進位字串",
      "problem": "官方讀取器將 YARA-X 定義為需明確啟用的 Candiru 檔案規則掃描，並明示不檢查執行中記憶體；架構圖誤述檢測能力。",
      "evidence": "https://github.com/interplains/Zero-Breach-Toolkit/blob/main/scan/zbtriage/readers.py#L345-L358",
      "fix": "改成選用的 YARA-X Candiru 檔案規則比對，須啟用 --patterns；不掃描執行中記憶體，命中仍需專家調查。"
    }
  ],
  "task_impact": []
}
```
