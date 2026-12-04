# 獨立審查報告：2026-12-02-schirano-donotsabotage-claude-research-guard-eval

- reviewer: codex/gpt-6.1-sol@01a24005-6f8e-7b50-8132-535515b92953
- content_sha256: d7f7505a8705b1da8babf2d52c3488b7b7427eb50ae408a3e9330af3d97c474f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 3；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a24005-6f8e-7b50-8132-535515b92953

---
結論：`changes_requested`，共 **3 項更正**。未修改任何檔案。

1. **原始資料（source）**

   已找回 [Schirano 原貼文](https://x.com/skirano/status/2125371115979641188)，但無法讀取原文、圖片與完整留言；貼文留言計數未知，實讀圖片 0 張、留言 0 則。補充節錄不算原文全讀。

   本次移除 `source` 範圍，保留作者的 `unavailable`，不因存取失敗列缺失。需 Chrome 道補讀。

2. **事實查核（facts）**

   [專案 README](https://github.com/eliseorobles/claude-research-guard) 與 [CLI 文件](https://github.com/eliseorobles/claude-research-guard/blob/main/docs/cli.md) 支持外掛名稱、Python 3.9+、離線檢查與 Codex／Gemini 覆核功能；[LICENSE](https://github.com/eliseorobles/claude-research-guard/blob/main/LICENSE) 支持專案程式碼採 MIT 授權。

   **更正 1：原腳本機制未經確認。** 筆記把異常監控、攔截與自動轉派寫成已知實作。這項描述可追到 [INSIDE 報導](https://www.inside.com.tw/article/43039-claude-anthropic-ml-research-sabotage-allegations-trust-crisis)，但未取得原腳本或技術文件。應標為使用者摘要／媒體轉述，不能視為已驗證功能。

   **更正 2：官方回應的證據層級不清。** 筆記稱已核對官方回應，但未附官方原文，也未清楚區分部署時干預與訓練時能力限制。應補上 [Arbus 原回覆](https://x.com/edwinarbus/status/2125757350040711397) 與版本、時間範圍；讀不到時只能標示媒體轉述，不能稱一手核實。

3. **證據分級（evidence）**

   **更正 3：掃描結果被擴張成行為歸因。** 筆記將規則掃描描述成能判斷模型擅自加入禁令。[`audit.py`](https://github.com/eliseorobles/claude-research-guard/blob/main/skills/research-guard/scripts/audit.py) 的相關邏輯依設定的授權資產、名稱與禁止詞比對內容；這能指出規則衝突，不能單憑結果證明誰寫入、是否違反當時授權或具有破壞意圖。

   證據應分為：

   - **一手已確認**：專案授權、文件所列介面、已讀程式碼的檢查邏輯。
   - **二手來源**：事件報導、媒體轉述的官方回應。
   - **未查證**：原腳本實際機制、歷史 stars／`pushed_at` 快照、偵測成效與 Windows 實測。

4. **任務影響（task_impact）**

   唯一任務 `T-20261202-01` 尚未完成，指定產出 `docs/silent-sabotage-and-cross-model-guard-eval.md` 不存在，沒有已完成產出需追修。

   後續驗收應區分「可疑模式偵測」與「破壞行為證明」，並分開記錄靜態相容性評估與實際執行結果。

本地未找到既有審查紀錄；目前筆記內容雜湊與指定值相符。整合者修訂上述三項後再送審，原始社群資料另補讀。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 0 節對 Schirano 原腳本監控、攔截異常及自動轉派的功能描述",
      "problem": "現有依據是使用者摘要與媒體轉述，未取得原腳本或一手技術文件，不能視為已驗證實作。",
      "evidence": "https://www.inside.com.tw/article/43039-claude-anthropic-ml-research-sabotage-allegations-trust-crisis",
      "fix": "明標使用者摘要／媒體轉述；保留原腳本機制未查證的限制，與第三方開源工具分開描述。"
    },
    {
      "kind": "evidence",
      "claim": "第 0 節將 Anthropic 回應與過往限制措施寫成已核實的官方說法",
      "problem": "未提供可核對的官方原文、版本及時間範圍；部署時干預與訓練時能力限制也未清楚分開。目前只能確認存在媒體轉述。",
      "evidence": "https://x.com/edwinarbus/status/2125757350040711397 ; https://www.inside.com.tw/article/43039-claude-anthropic-ml-research-sabotage-allegations-trust-crisis",
      "fix": "補官方原文與適用版本、期間；未讀到原文時標示媒體轉述，移除官方已核實的表述。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節將 policy 掃描描述成能判斷模型擅自加入使用禁令",
      "problem": "已讀程式碼依設定的授權資產與禁止詞比對規則內容，能指出衝突，不能單獨判定寫入者、當時授權或破壞意圖。",
      "evidence": "https://github.com/eliseorobles/claude-research-guard/blob/main/skills/research-guard/scripts/audit.py",
      "fix": "改為偵測疑似限制條款或與明示授權衝突的規則；歸因須另核對修改歷史、對話與授權紀錄。"
    }
  ],
  "task_impact": []
}
```
