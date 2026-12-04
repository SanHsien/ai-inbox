# 獨立審查報告：2026-11-29-agent-output-compression-and-ecc-ecosystem-eval

- reviewer: codex/gpt-6.1-sol@01a2415c-a683-79e1-987a-d7d2652a1983
- content_sha256: 43573f815085faa170d3fbc4f6484a5fb39c9860050f3c92d000dbd57cea0b33
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-04
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2415c-a683-79e1-987a-d7d2652a1983

---
結論：`pass`，本次未發現需更正處。指定內容雜湊相符；未修改任何檔案。原始 LINE 資料未取得，因此排除 `source`，保留作者的 `partial`。

### 1. 原始資料讀完度

已重新開啟八個官方倉庫。未讀到 LINE 原文、作者圖片、留言及貼文計數；實際看過原始圖片 0 張、留言 0 則。這是本次存取限制，不列為筆記錯誤，原始資料仍須另補審。

### 2. 事實查核

最近退修兩點均已修正：

- **bu-ketao**：官方表確為 14 組，合計 8,853 降至 2,459 tokens，約省 72%。筆記已限定為官方公布的範例結果。[官方測試表](https://github.com/notoriouslab/bu-ketao#實測結果)
- **ECC**：官方確實建議每專案少於 10 個啟用 MCP、少於 80 個工具。筆記已區分操作建議與平台硬性限制。[官方說明](https://github.com/affaan-m/ECC#context-window-management)

其他核對結果：

- Caveman 的工具輸出壓縮、CLI 預設使用統計及 Auto／Cloud 傳輸，符合官方說明；筆記沒有宣稱無外傳或保證普遍可還原。[官方 README](https://github.com/JuliusBrussee/caveman#privacy)
- AGENTS.md 的開放格式定位、TurboQuant+ 的 KV cache 壓縮實作、Auto-Skill 的經驗累積定位，均有官方依據。[AGENTS.md](https://github.com/agentsmd/agents.md)、[TurboQuant+](https://github.com/TheTom/turboquant_plus)、[Auto-Skill](https://github.com/Toolsai/auto-skill)
- KohakuTerrarium 支援 Web／TUI、Codex OAuth 與多代理組合；其授權有額外命名及標示要求，筆記未誤標為標準 Apache-2.0。[官方 README](https://github.com/Kohaku-Lab/KohakuTerrarium)、[授權原文](https://github.com/Kohaku-Lab/KohakuTerrarium/blob/main/LICENSE)

**未確認部分**：2026-11-29 精確星數、agency-agents 的 144 角色／12 部門對應版本，以及 Terrarium-SWE 的歷史命名。歷史 API 取讀失敗；不以現行版本差異倒推當日筆記錯誤，也不將這些數字列為已確認。

### 3. 證據分級

- **一手已確認**：上述官方功能、操作建議及公布數據。
- **二手／未查證**：KohakuTerrarium 限流轉述已明標未查證，正文也不再推成普遍結論。
- **待實作查核**：Caveman 還原期限、失效條件、各模式資料流與 Windows 差異已留給任務檢閱，未假裝完成驗證。

先前退修的可還原保證、MCP 硬上限及限流推論，均已收斂。未新增 findings。

### 4. 任務影響與驗收

本篇僅有 `T-20261129-05`，仍未完成；`docs/caveman-and-ecc-token-eval.md` 不存在，沒有已完成產出需追溯更正。

DoD 已涵蓋指定版本、檔案清單、還原條件、模式資料流及 Windows／WSL 差異，也正確限定 `verify_inbox.py` 只能證明倉庫契約。下一步由整合者入帳本報告，原始 LINE 資料另補審。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
