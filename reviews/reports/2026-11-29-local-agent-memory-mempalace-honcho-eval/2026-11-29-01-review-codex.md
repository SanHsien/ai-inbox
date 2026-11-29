# 獨立審查報告：2026-11-29-local-agent-memory-mempalace-honcho-eval

- reviewer: codex/gpt-6.1-sol@01a22672-0221-78b0-a2d6-053e997547b6
- content_sha256: d96b1f73cfeb6615c3564e697af0e3f47c8272fe34d227e731ebbecb3d197f8d
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 5；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22672-0221-78b0-a2d6-053e997547b6

---
結論：`changes_requested`，共 5 處更正。內容雜湊與指定值相符；未修改任何檔案。

本次依提供的一手公開文件節錄查核。線上讀取遇到額度限制，未完成即時驗證；以下不把 README 宣稱當成實測結果。

### 1. 原始資料讀完度

LINE 原訊息未提供，無法核對原文、圖片、留言與計數。三層記憶文章依本次提供的存取結果為 HTTP 404，不推論內容。

因此排除 `source` 範圍，保留作者的 `partial`；圖片、留言填 0 僅代表本次未讀到，不代表原來源沒有。

### 2. 事實查核

1. **MemPalace 架構描述需更新。** 現行官方 README 說明原文儲存、語意檢索與可替換後端，預設 ChromaDB；不能直接以 AAAK 壓縮、單一依賴及 120 tokens 概括現行功能。若描述歷史版本，須補版本與原始碼出處。[官方 README](https://github.com/MemPalace/mempalace/blob/main/README.md)

2. **基準數字缺版本與指標。** 官方節錄列的是 LongMemEval 原始檢索 `96.6% R@5`；筆記的三組分數及 120 tokens 未附可核對版本。不能混用檢索召回率、回答正確率與載入量。[官方 README](https://github.com/MemPalace/mempalace/blob/main/README.md)

3. **登入態與 Cookie 讀取混為一談。** browser-mcp-lite README 宣稱不要求 `cookies` 權限，但可讀登入後頁面，也提供腳本執行工具。這支持敏感頁面存取風險，不能直接推成讀取 Cookie；反之，也不能只憑 README 宣告 Cookie 完全不可讀。[官方工具與安全說明](https://github.com/notoriouslab/browser-mcp-lite/blob/main/README.md)

### 3. 證據分級

4. **Honcho 細節超出已確認證據。** 官方文件支持背景推理、摘要、向量化儲存、自架與多 Agent 整合；未確認筆記所寫的 Ollama 中文 embedding 配置。維運成本比較也未實測，應標為評估。[官方 README](https://github.com/plastic-labs/honcho/blob/main/README.md)

5. **競品比較未標明出處。** 對其他瀏覽器 MCP 的權限、混淆程式碼、登入態與雲端依賴描述，來自 browser-mcp-lite 作者的比較，不能泛化成整類產品的已查證事實。[比較來源](https://github.com/notoriouslab/browser-mcp-lite/blob/main/README.md)

授權方面，提供的官方 README 分別標示 MemPalace、browser-mcp-lite 為 MIT，Honcho 為 AGPL-3.0；未另讀 LICENSE 全文。即時星數、倉庫移轉歷史、memory-lancedb-pro 授權尚未查核。

### 4. 任務影響

只有 `T-20261129-04`，尚未完成；`docs/mempalace-and-browser-mcp-lite-eval.md` 不存在，沒有已完成產出可追查。

任務目前要求唯讀原始碼檢閱，屬靜態檢查，沒有要求執行期驗證。建議補明：採納建議僅依靜態證據，不代表已驗證實際權限隔離、資料流或安全性。

記憶僅用於確認審查慣例，未作為本篇事實依據。



```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 5,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0、1 節以 AAAK 壓縮、單一依賴及 120 tokens 描述 MemPalace",
      "problem": "提供的現行官方 README 說明原文儲存、語意檢索與可替換後端，預設 ChromaDB；筆記未交代壓縮說法所屬版本。",
      "evidence": "https://github.com/MemPalace/mempalace/blob/main/README.md",
      "fix": "依現行文件重寫架構；歷史 AAAK 說法另列版本、原始碼及限制，未確認項目標為未查證。"
    },
    {
      "kind": "evidence",
      "claim": "第 1、2 節的 LongMemEval、ConvoMem、LoCoMo 分數與 120 tokens 主張",
      "problem": "未附版本、測試配置與指標定義；官方節錄列出 LongMemEval 原始檢索 96.6% R@5，不能與回答正確率或載入量混用。",
      "evidence": "https://github.com/MemPalace/mempalace/blob/main/README.md",
      "fix": "逐項附一手基準出處、版本與指標；無法確認的舊分數保留為社群轉述，不作現行能力結論。"
    },
    {
      "kind": "fact",
      "claim": "第 0、2 節將 browser-mcp-lite 的登入態存取與 Cookie 存取並列",
      "problem": "保留登入態不等於直接讀取 Cookie。README 宣稱無 cookies 權限，但也列出登入頁面讀取與腳本執行能力；尚未完成實作查核。",
      "evidence": "https://github.com/notoriouslab/browser-mcp-lite/blob/main/README.md",
      "fix": "分開描述登入頁面內容、擴充套件權限與腳本能力；Cookie 可讀範圍及執行期隔離標為未驗證。"
    },
    {
      "kind": "evidence",
      "claim": "第 1、2 節的 Honcho 會議紀要、Ollama 中文 embedding 與維運成本描述",
      "problem": "官方文件支持背景推理、摘要、向量化儲存及多 Agent 整合；所提供節錄未確認特定 Ollama 中文 embedding 配置，成本比較也未實測。",
      "evidence": "https://github.com/plastic-labs/honcho/blob/main/README.md",
      "fix": "以官方功能名稱描述；特定 embedding 配置補官方設定證據，成本比較標為評估並列出假設。"
    },
    {
      "kind": "evidence",
      "claim": "第 1 節對市面瀏覽器 MCP 權限、混淆程式碼、登入態與雲端依賴的概括",
      "problem": "這些比較來自 browser-mcp-lite 作者，未逐一核對被比較專案，卻寫成整類產品的事實。",
      "evidence": "https://github.com/notoriouslab/browser-mcp-lite/blob/main/README.md",
      "fix": "明標為專案作者的比較說法，限縮到其指定專案；未查核部分不作採納依據。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261129-04",
      "file": "docs/mempalace-and-browser-mcp-lite-eval.md",
      "issue": "任務未完成且產出檔不存在。DoD 的採納建議應註明僅依靜態檢閱，不代表執行期權限隔離、資料流或安全性已驗證；AAAK 評估須先確認適用版本。"
    }
  ]
}
```
