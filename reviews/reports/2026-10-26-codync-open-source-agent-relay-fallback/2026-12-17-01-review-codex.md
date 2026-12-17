# 獨立審查報告：2026-10-26-codync-open-source-agent-relay-fallback

- reviewer: codex/gpt-6.1-sol@01a2813d-409d-78a0-b878-070d0ffa3c54
- content_sha256: 176f0e7f9d2ad9193b74b19d118bc2949d31e6bfe9960876156ac8c60d7c143f
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2813d-409d-78a0-b878-070d0ffa3c54

---
結論：`changes_requested`，共 3 項 blocking 問題。全程唯讀，未修改檔案。

已依 repo 的內容雜湊規則核對，結果符合派工值；先前用整檔雜湊判斷不符的說法已更正。

1. **原始資料讀完度**

   不在本次範圍。未審圖片與社群留言；`source_review` 沿用作者的 `full`，不代表本次重新確認。

2. **事實查核**

   已確認 Apache-2.0、Rust host、ACP 橋接、多端客戶端及群聊功能。[官方 README](https://github.com/leepokai/Codync)、[授權](https://github.com/leepokai/Codync/blob/main/LICENSE)、[群聊文件](https://github.com/leepokai/Codync/blob/main/docs/features/groups-and-replies.md)

   發現三項 blocking：

   - **商業工具比較失實**：第 1.1 節把三款工具一律描述為強制額外收費，並直接判定不符企業資安規範。Meta 官方明載 Muse 提供免費使用及選用訂閱；雲端運行也不能直接推導為違反企業規範。[Meta 官方介紹](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
   - **Fallback 層級與保證寫錯**：Codync 切換的是 Agent，並非直接把模型降成 Gemini Flash 或 GPT-4o。接手有條件，備援全部不可用時仍會失敗，不能保證夜間任務不中斷。[官方 Fallback 文件](https://github.com/leepokai/Codync/blob/main/docs/features/agent-fallback.md)
   - **隱私邊界過度保證**：第 2.1.D 節把直連寫成沒有外網封包，並宣稱程式碼與金鑰永不經第三方。直連只描述客戶端至 host 的通道；模型服務、推播等仍須另看。官方也明載 webhook 會在 Cloudflare 解密並保存驗證金鑰。[官方通道規格 §7.8](https://github.com/leepokai/Codync/blob/main/docs/reference/remote-relay.md)

3. **證據分級**

   - **一手已確認**：上述授權、元件、群聊、Agent 備援及 webhook 邊界。
   - **二手來源**：網友對切換模型後品質與審查成本的看法；筆記已有標示出處。
   - **未查證**：歷史星數、鎖定畫面的完整審批操作、影片 Skill 細節。本次部分歷史固定版本與 Skill 網址無法讀取，不據此退修，也不把現行版本差異當成歷史錯誤。

4. **任務產出影響**

   - `T-20261026-20`：已讀完 `docs/codync-agent-fallback-and-mobile-relay-spec.md`。第 0、1 節已修正或明確保留上述主要疑點，未把筆記的錯誤比較直接當成工程前提。
   - `T-20261026-21`：已讀 `agent-relay` 的派工程式與指定測試。確認有限流改派及避免來回切換；但改派沿用原 prompt，沒有加入前一次嘗試的工作摘要。現有測試只證明切換與成功狀態，未證明任務要求的歷史摘要接力。工程指引第 3.2 節 G1 也已承認此缺口，結案範圍應由整合者釐清。
   - `T-20261026-22`：已標不做，不要求補執行日誌。

下一步：整合者修正三項主張，並釐清 `T-20261026-21` 的結案範圍；複審只需核對改動。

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
      "claim": "第1.1節：三款商業工具均強制額外收費，並不符合企業資安規範。",
      "problem": "Muse官方提供免費使用及選用訂閱，不能概括為強制額外收費；筆記亦未提出各工具條款、架構及適用企業規範，支持其資安定性。",
      "evidence": "https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/",
      "fix": "逐款引用官方收費與架構資料；刪除無證據的普遍性收費及合規判定。"
    },
    {
      "kind": "fact",
      "claim": "第2.1.B節：配額告警後無縫降級至第二順位模型，保證夜間任務不中斷。",
      "problem": "官方描述的是Agent鏈，由Agent回傳符合條件的錯誤後接手；備援耗盡仍會失敗，並非直接模型降級或不中斷保證。",
      "evidence": "https://github.com/leepokai/Codync/blob/main/docs/features/agent-fallback.md",
      "fix": "改為有條件的Agent接手，列出配置、錯誤分類、摘要交接及備援耗盡限制。"
    },
    {
      "kind": "fact",
      "claim": "第2.1.D節：直連沒有外網封包，程式碼與金鑰永不落地第三方。",
      "problem": "直連不能推導整個系統沒有外網流量；官方明載公開webhook在Cloudflare解密，雲端看得到明文並保存驗證金鑰。",
      "evidence": "https://github.com/leepokai/Codync/blob/main/docs/reference/remote-relay.md#78-公開-routine-webhook",
      "fix": "將加密保證限於指定客戶端通道，另列模型服務、推播、中繼資料與webhook的信任邊界。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261026-21",
      "file": "C:/GitHub/agent-relay/agent_relay/dispatch.py",
      "issue": "1267行建立prompt後，1311至1320行限流改派只替換runtime設定，未加入前次嘗試摘要。tests/test_advisor.py的切換測試未驗證歷史摘要接力；docs/codync-agent-fallback-and-mobile-relay-spec.md第3.2節G1亦記錄此缺口。筆記將既有實作視為滿足全部具體做法，應釐清結案範圍或另列未完成項。"
    }
  ]
}
```
