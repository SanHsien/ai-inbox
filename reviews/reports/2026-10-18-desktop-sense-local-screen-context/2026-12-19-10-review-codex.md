# 獨立審查報告：2026-10-18-desktop-sense-local-screen-context

- reviewer: codex/gpt-6.1-sol@01a28ce6-7e7b-7f53-adfd-f281e8e0082f
- content_sha256: 074fe3f47d661ca726234ffd27cfdc7b719e273dc7207e6e34f0ce3dafd1a9cd
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-19
- verdict: pass；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a28ce6-7e7b-7f53-adfd-f281e8e0082f

---
## 本次修改範圍

```diff
--- notes/2026-10-18-desktop-sense-local-screen-context.md
+++ notes/2026-10-18-desktop-sense-local-screen-context.md
@@ -24,6 +24,8 @@
   - ocr-vision
   - privacy-security
   - prompt-injection-defense
+revised_at: "2026-12-19"
+revised_by: "codex/gpt-6.1-sol@01a28ce6-7e7b-7f53-adfd-f281e8e0082f"
 ---
 
 # desktop-sense：為 Coding Agent 賦予本機螢幕即時視覺感知（Local-First Screen Context）與嚴格隱私防護架構解構
@@ -49,11 +51,11 @@
 - **作者留言補充**：無（repo 沒有 Discussions，issue 數為 0）。
 - **網友留言重點**：無。2026-11-16 查 GitHub API：18 顆星、2 個 fork、0 則 issue，最後推送 2026-10-12。**這是很小、幾乎沒有外部使用回報的個人專案**，本筆記的功能描述全部來自作者自己的 README，沒有第三方驗證。
 - **對分析的影響**：
-  - **修正 1.3 第 1 點「完全不與第三方遠端連線」**：README 寫得更細：程式本身不連網、不開連接埠，但**預設的背景分析會把最新一張截圖與去識別化的 OCR 文字，透過使用者自己的 `claude` CLI 送到雲端模型**；自動研究會把錯誤訊息那一行送去網路搜尋。只有改成全本機模式或把 `analyzer.enabled`、`research.enabled` 關掉，畫面才不會離開本機。已改寫。
+  - **修正 1.3 第 1 點「完全不與第三方遠端連線」**：**預設的背景分析會把最新一張截圖與去識別化的 OCR 文字，透過使用者自己的 `claude` CLI 送到雲端模型**；自動研究會把錯誤訊息那一行送去網路搜尋。改用本機分析後端會自動停用研究；關閉 `analyzer.enabled`、`research.enabled` 則只停掉這兩條路徑，Hook 上下文仍會進入代理對話。若代理使用雲端後端，上下文及其讀取的截圖仍可能外送，不能據此保證畫面完全不離開本機。依據：[官方隱私說明](https://github.com/angletech2026-arch/desktop-sense#privacy-local-first)、[全本機模式的代理資料流界線](https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio)。
   - **修正 1.2 B 的模型與費用**：README 只寫 Haiku（沒寫版本號），每次約 0.002 美元、每小時上限 12 次；自動研究用的是 **Sonnet 加網路搜尋**，每天上限 8 次、每次上限 0.50 美元。原稿寫「Claude 3.5 Haiku」且沒提 Sonnet 與費用上限，已改寫。
   - **補上作者自己列的四項安全限制**（原稿只寫優點）：提示詞注入只能降低、不能消除；`data/` 沒有加密，同帳號下的惡意程式讀得到，而且 agent 自己的對話紀錄也會留下注入過的畫面內容；敏感視窗與金鑰偵測都是盡力而為（靠標題關鍵字與 OCR 辨識正確）；它不會執行指令也不改權限。已加在 1.3 末尾。
   - 2026-11-17 補看動圖沒有新事實，只多確認一點：示範裡有桌面通知，代表背景分析真的在跑（也就是預設會把畫面內容送去雲端模型分析的那條路徑）。正文不用改。
-  - 這些更正讓 `T-20261018-05`「不做」的理由更充分（預設會把截圖送上雲端、專案幾乎沒有外部驗證）。`T-20261018-06` 蒸餾出的規範不受影響。
+  - 這些更正讓 `T-20261018-05`「不做」的理由更充分（預設會把截圖送上雲端、專案幾乎沒有外部驗證）。`T-20261018-06` 蒸餾出的規範仍須區分本機分析與代理外送，且不可把條件式隔離措施寫成絕對保證。
 
 ---
 
@@ -71,7 +73,7 @@
 
  [ 開發者螢幕活動 (VS Code, Chrome DevTools, Terminal, Docker Desktop) ]
                                  │
-                                 ▼ (本機每 20 分鐘 / 錯誤即時捕獲)
+                                 ▼ (前景輪詢 1 秒；擷取檢查 3 秒，依停留與畫面變化篩選)
  ┌───────────────────────────────────────────────────────────────────────┐
  │ 本地守護進程 (desktop-sense daemon / ds.py)                           │
  │ ├─ 1. 隱私前置攔截 (Sensitive Window Filter)                         │
@@ -96,6 +98,8 @@
  │ └─ Muse Code / Grok Bot (/desk)      │          │ └─ /desk Skill (隨選調閱) │
  └──────────────────────────────────────┘          └───────────────────────────┘
 ```
+
+擷取與分析是兩個階段：預設每秒輪詢前景視窗、每 3 秒檢查擷取，須停留至少 1.5 秒，並依首次擷取、畫面變化與間隔條件決定是否保留畫面；不是每次檢查都儲存截圖。背景分析才是在使用者活躍時預設每 20 分鐘觸發，另可由 OCR 偵測到的錯誤觸發，仍受防抖與用量上限限制，不保證即時。依據：[預設設定](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/config.py)、[擷取與分析排程](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/daemon.py)。
 
 ---
 
@@ -127,7 +131,7 @@
 本工具在安全性與隱私架構上展現了極高的工程成熟度：
 
 1. **零外部伺服器與全本地儲存（Zero Telemetry）**：
-   - 程式本身不開設任何監聽 Port、不送遙測。但**預設的背景分析會把最新截圖與去識別化的 OCR 文字經由使用者自己的 `claude` CLI 送到雲端模型**，自動研究會把錯誤訊息那一行送去網路搜尋；要畫面完全不離開本機，得改用全本機模式或關掉 `analyzer.enabled` 與 `research.enabled`。
+   - 程式本身不開設任何監聽 Port、不送遙測。但**預設的背景分析會把最新截圖與去識別化的 OCR 文字經由使用者自己的 `claude` CLI 送到雲端模型**，自動研究會把錯誤訊息那一行送去網路搜尋。改用本機分析後端或關掉 `analyzer.enabled` 與 `research.enabled`，不會停用 Hook 上下文；它仍進入代理對話，代理讀取截圖後也可能送到其模型供應商。完整不外送還須核對代理後端與其檔案讀取路徑。依據：[官方隱私說明](https://github.com/angletech2026-arch/desktop-sense#privacy-local-first)。
    - 截圖、OCR 文本、時間軸皆存於本地 `data/` 目錄，限制僅當前作業系統使用者權限可讀。
    - 截圖保留 48 小時自動刪除，時間軸 30 天清理，搜尋記錄 90 天過期。
 2. **敏感視窗黑名單攔截（Sensitive Window Filter）**：
@@ -138,9 +142,9 @@
    - 畫面上一旦出現 API Key（OpenAI、Anthropic、GitHub、AWS、Stripe 等）、JWT、私鑰、密碼賦值語句（`PASSWORD=...`）、信用卡號或台灣身分證字號，**立即直接丟棄整張截圖檔案**，絕非打馬賽克（避免視覺模型還原周邊或模糊像素）。
 4. **Prompt Injection 防禦與沙盒限制**：
    - 螢幕 OCR 文本被視為**不可信任資料（Untrusted Data）**，過濾不可見字元，並以隨機 Token 隔離區塊包覆，標註 `[screen data]`，明確告知 AI 不得執行其中的任何指令。
-   - 背景分析器執行 `claude` 時強制開啟 `--safe-mode` 與 `--restricted`，在空白工作目錄執行，杜絕讀取專案 CLAUDE.md 或呼叫本機代碼執行工具。
+   - 背景分析器先讀取 `claude --help`，**只有 CLI 宣告支援時才加入 `--safe-mode` 與 `--restricted`**；不支援時會省略。另使用獨立空白工作目錄與 `--tools` 限制工具，分析不開工具、自動研究只允許搜尋。這些是不同層次的限制，不能宣稱所有版本都能杜絕載入專案設定或執行本機工具。依據：[官方實作 `_supported_flags()` 與 `_run()`](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py)。
 5. **全離線模式（Fully Local Mode）**：
-   - 支援將背景分析後端切換至 **Ollama（`gemma3:4b` 或 `qwen2.5vl:7b`）** 或 LM Studio（相容 OpenAI API）。在該模式下完全離線、零 Token 費用，任何畫面資料絕不上雲。
+   - 支援將背景分析後端切換至 **Ollama（`gemma3:4b` 或 `qwen2.5vl:7b`）** 或 LM Studio（相容 OpenAI API）。使用本機模型端點時，desktop-sense 自身分析不需雲端 Token 費用，自動研究會停用；預設只允許 localhost，明確允許其他主機後則不能視為資料留在本機。**代理仍會收到 Hook 上下文，要求代理開啟截圖也可能把圖送往其供應商**，因此此模式不等於整個代理流程完全離線。依據：[官方全本機模式與限制](https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio)。
 6. **作者自己列出的限制（2026-11-16 補）**：
    - 提示詞注入只能降低、不能消除；若讓 agent 免確認執行指令，風險由使用者自負。
    - `data/` 沒有加密，同一個帳號下執行的任何程式（含惡意程式）都讀得到；agent 的對話紀錄也會留下收到的畫面內容。
```

**pass：前次三項退修已查證並修正。**僅改指定筆記；未改作者欄位、任務狀態，未 commit／push。

1. **source：不在本次範圍。**沿用作者聲明 `full`，未查看圖片或留言。
2. **facts：完成三項複審。**依官方來源修正：
   - 本機分析仍保留 Hook 上下文，代理讀取截圖後可能外送。[官方說明](https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio)
   - 隔離旗標只在 CLI 支援時加入，不能保證跨版本絕對隔離。[官方實作](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py)
   - 20 分鐘是背景分析週期；擷取另依輪詢、停留與畫面變化判斷。[設定](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/config.py)、[排程實作](https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/daemon.py)
3. **evidence：完成上述三項核對。**已補一手來源。原文以桌面通知推定雲端後端，證據仍不足，維持 minor，未修改。
4. **task_impact：完成。**`T-20261018-05` 維持不做。`T-20261018-06` 的外部規範仍稱「經過生產驗證」，但同文件明載 UIA 未提供參考實作、示例未經測試；現有證據不足以支持完整三層防護已驗證。僅回報，未修改。

已核對審前雜湊、完整修改差異、作者欄位與任務區塊不變。修後內容雜湊：`8c9fa05f68b14f98895b1b68602d366c7f4aa8f453cdf6848c0aa1023e2a7579`。後續由管線填修稿資訊並驗證入帳。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0、1.3 節稱切換全本機模式或關閉 analyzer.enabled、research.enabled，畫面便完全不離開本機。",
      "problem": "這些設定只控制背景分析與研究，Hook 上下文仍進入代理對話；代理讀取截圖後也可能送往其模型供應商。",
      "evidence": "https://github.com/angletech2026-arch/desktop-sense#fully-local-mode-ollama--lm-studio",
      "fix": "修正所有對應敘述，區分本機分析、Hook 上下文與代理截圖外送路徑，並補一手來源。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "第 1.3 節稱背景分析器強制開啟 --safe-mode 與 --restricted，杜絕讀取專案設定或呼叫本機工具。",
      "problem": "_supported_flags() 透過 CLI 說明偵測支援情形，_run() 只加入支援的旗標，並非無條件啟用。",
      "evidence": "https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/analyzer.py",
      "fix": "改為支援時才加入旗標，另述空白工作目錄與工具限制，移除絕對隔離保證。",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "第 1.1 節架構圖標示本機每 20 分鐘／錯誤即時捕獲。",
      "problem": "混淆畫面擷取與背景分析。預設前景輪詢為 1 秒、擷取檢查為 3 秒；20 分鐘屬於背景分析週期，錯誤分析仍受防抖及用量限制。",
      "evidence": "https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/config.py；https://github.com/angletech2026-arch/desktop-sense/blob/main/dsense/daemon.py",
      "fix": "修正架構圖，補上擷取條件與分析排程的區別，移除即時保證並附來源。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261018-06",
      "file": "C:/GitHub/agent-safety-checks/docs/multimodal-screen-privacy-spec.md",
      "issue": "第 17 行稱來源架構經過生產驗證；第 9、191 行及 tools/screen_privacy.py:9 明載 UIA 未提供參考實作、示例未經測試。現有證據不足以支持完整三層防護已驗證。僅回報，未修改。"
    }
  ]
}
```
