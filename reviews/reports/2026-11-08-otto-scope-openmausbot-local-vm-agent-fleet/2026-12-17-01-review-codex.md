# 獨立審查報告：2026-11-08-otto-scope-openmausbot-local-vm-agent-fleet

- reviewer: codex/gpt-6.1-sol@01a27ffe-aced-7ff0-b0e7-6604d5b8631c
- content_sha256: 00102caffed0facff85c5f23c769c4975e4e7664a8a630c444dea35d98a7f832
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a27ffe-aced-7ff0-b0e7-6604d5b8631c

---
結論：`changes_requested`，有 4 項影響安全邊界或平台能力的核心錯誤。完成 `facts、evidence、task_impact` 審查，未修改任何檔案；審查前後的內容雜湊均符合指定值。

1. **原始資料讀完度：不在本次範圍。** 未重新檢視 Threads 圖片及留言；保留作者聲明 `full`，不代表本次重新確認。

2. **事實查核：4 項須修正。**

   - **Local VM 與 Bot Box 混為一談。** Local VM 使用容器桌面；Bot Box 是另加的 bubblewrap 行程沙盒，主要預設用於 Cloud home。指定版本會在 Bot Box 啟用時拒絕 Local VM，不能將兩者描述成同一安全機制。[Local VM 程式碼](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/local-vm-box.ts)、[啟用條件](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/detect.ts)。

   - **金鑰與可寫範圍的保證過強。** 隱藏應用資料目錄，不等於隔離所有憑證；該版本仍將引擎 HOME 掛成可讀寫，保留引擎登入資料，另可掛回指定路徑。應刪除全面隔離憑證的保證。[掛載規劃程式碼](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/plan.ts)。

   - **審批規則被誤寫成全面限制。** 私有檔案的簡單讀取只是自動放行條件之一；Full access 也會自動批准操作，並非所有寫入或複合指令都必須由人批准。此外，官方的第二道網路閘門是 Harness Gate，負責限制內部路由，並非 Permission Broker。[審批程式碼](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/auto-approve.ts#L94-L121)、[Harness Gate](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/harness-gate.ts)。

   - **Windows 能力判定錯誤。** 筆記引用的 v0.1.155 已支援 Windows x64 的本機桌面控制，並隨附驅動與 SDK；不能推論 Windows 只能使用雲端桌面或 Local VM。該版 README 的簡介確實有遺漏 Windows，但能力表和專門文件有明確說明。[版本內的整合文件](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/docs/computer-use-integration.md)、[README 能力表](https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/README.md#L329-L340)。

3. **證據分級：需修正上述安全結論。** 專案定位、舊名、雙行程架構及 Windows 安裝檔有官方資料支持；網友心得仍屬二手資料。歷史星數、留言及圖片內容本次未重驗，不據此退修。筆記雖局部標示未讀原始碼，後文仍作全面安全保證，標註不足以支持結論。

4. **任務影響：無。** 筆記已歸檔，沒有任務 ID 或已完成任務產出；索引也記為 `0 / 0`。下一步由整合者修正上述四項，再針對改動複審。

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
      "claim": "第 2.2 節將 Local VM 的隔離實作歸為 bubblewrap Bot Box。",
      "problem": "兩者是不同機制；v0.1.155 在 Bot Box 啟用時會拒絕 Local VM，Bot Box 也不是所有桌面環境預設啟用。",
      "evidence": "https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/local-vm-box.ts ; https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/detect.ts",
      "fix": "分開說明 Local VM 容器桌面與 Bot Box 行程沙盒，補上啟用條件及互斥限制。"
    },
    {
      "kind": "fact",
      "claim": "第 2.2 節宣稱沙盒無法存取宿主機金鑰，且只有當次工作目錄可寫。",
      "problem": "掛載規劃仍保留可讀寫的引擎 HOME、登入資料及額外指定路徑；隱藏應用資料目錄不能推出全面憑證隔離。",
      "evidence": "https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/plan.ts",
      "fix": "列出實際隱藏與保留的資料範圍，刪除全面隔離憑證及僅工作目錄可寫的保證。"
    },
    {
      "kind": "fact",
      "claim": "第 2.2 節把 Permission Broker 列為第二道閘門，並稱寫入與複合指令均須使用者審批。",
      "problem": "第二道網路閘門是 Harness Gate；審批取決於模式和既有授權，Full access 可自動批准，私有檔案讀取只是放行條件之一。",
      "evidence": "https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/auto-approve.ts#L94-L121 ; https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/server/bot-box/harness-gate.ts",
      "fix": "將 Harness Gate 與 Permission Broker 分開，按審批模式說明行為，並同步修正第 3 節對照。"
    },
    {
      "kind": "fact",
      "claim": "第 4 節判定 Windows 只能使用雲端桌面或 Local VM。",
      "problem": "筆記引用的 v0.1.155 已明載 Windows x64 本機桌面控制與隨附 CUA 驅動；README 簡介的遺漏不能作為不支援的依據。",
      "evidence": "https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/docs/computer-use-integration.md ; https://github.com/milind-soni/OpenMausBot/blob/v0.1.155/README.md#L329-L340",
      "fix": "改為該版本支援 Windows x64 本機桌面控制，並區分預覽截圖與桌面控制兩項能力。"
    }
  ],
  "task_impact": []
}
```
