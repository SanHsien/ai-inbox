# 獨立審查報告：2026-11-29-webwright-and-openai-agents-sandbox-eval

- reviewer: codex/gpt-6.1-sol@01a22769-6f32-7142-a1e0-0ed83b248cb6
- content_sha256: 4e25e61054744197b1c6bebd948b8b5c807049d7fa002d7d0c14531cd2ecb79c
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 6；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a22769-6f32-7142-a1e0-0ed83b248cb6

---
結論：`changes_requested`，共 6 處更正。未修改任何檔案。

內容雜湊符合指定值。可取得的前次執行紀錄因額度中斷，報告為空，無法逐項確認「上次退修已修正」；以下直接核對目前內容。

### 1. 原始資料讀完度

原 LINE 筆記、原社群貼文、圖片及留言未取得；貼文留言總數未知，本次讀到圖片 0 張、留言 0 則。

本次連網查證受額度及沙箱限制，僅核對提供的官方文件節錄，沒有即時確認上游現況。保留作者的 `partial`，從完成範圍移除 `source`；不將存取缺口算成筆記錯誤。

### 2. 事實查核

1. **Webwright 名稱、規模與跑分缺少版本區分。**  
   官方 README 節錄記載：2026-05-04 初版約 1.5k 行，2026-09-01 更新基準，2026-10-03 改名 CUAWright。筆記將約 1,000 行寫成現況，也未區分歷史版本。應補改名及版本日期，舊數字須附當時版本來源。[官方 README](https://github.com/microsoft/Webwright#readme)

2. **精確架構數字與執行機制未獲確認。**  
   提供的官方節錄無法支持 Runner／模型介面／環境的精確行數，也未確認固定 20 步壓縮及全新環境重跑機制。不能據此判定功能不存在，但應補對應 commit 的原始碼，否則標為二手轉述或未查證。[官方倉庫](https://github.com/microsoft/Webwright)

3. **Hermes 授權敘述與官方 README 不符。**  
   官方 README 節錄明列本專案 MIT。規劃使用的外部 Darwinian Evolver 另列 AGPL v3，不能混為本專案授權。應刪除「無明確授權」作為暫不採用的理由。[官方授權段落](https://github.com/NousResearch/hermes-agent-self-evolution#license)

4. **Hermes 將規劃功能寫成已實作。**  
   README 狀態表只有 Skill 檔案優化已實作；工具描述、系統提示詞、程式碼及持續改進流程皆為規劃。程式碼演化規劃使用 Darwinian Evolver，也不能全部歸給 DSPy＋GEPA。[官方功能狀態表](https://github.com/NousResearch/hermes-agent-self-evolution#what-it-optimizes)

5. **OpenAI 隔離建議被簡化為 Docker。**  
   官方文件節錄說明：Windows 可選 Docker 或 hosted sandbox；可信任的 macOS／Linux 本機開發另有 Unix-local。隔離能力取決於後端，不能由 `SandboxAgent` 名稱推定。保留「按專案需要安裝」的評估，但改正官方建議的適用條件。[官方 README](https://github.com/openai/openai-agents-python#readme)、[Sandbox clients](https://openai.github.io/openai-agents-python/sandbox/clients/)

### 3. 證據分級

- **一手文件節錄可支持**：SDK 的定位與安裝方式、Windows 後端選項、CUAWright 改名及版本日期、Hermes 的授權與功能狀態。以上均未即時重抓。
- **二手來源**：IT之家與電腦王阿達介紹；不可替代版本化原始碼證據。
- **推算／未查證**：精確模組行數、固定壓縮週期、重跑門控、星數快照及「消耗大量額度」。Hermes README 的費用估計也是上游自述，不能當成本機實測。

第 6 處更正：筆記將 Webwright 設計與本機驗證流程描述為完全相同，證據不足。最多可寫成作者認為設計理念相近；驗證器通過不等於在全新環境重播最終腳本。[官方倉庫](https://github.com/microsoft/Webwright)、[本 repo 驗證器](https://github.com/SanHsien/ai-inbox/blob/main/tools/verify_inbox.py)

### 4. 已完成任務的產出檔

本篇無任務 ID、無已完成任務，也沒有指定產出檔；`task_impact` 為空。下一步由整合者修正上述 6 處，再送審；原始來源另行補讀。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 6,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0、1 節將 Webwright 約 1,000 行與跑分描述為未分版本的現況",
      "problem": "官方 README 節錄記載 2026-05-04 初版約 1.5k 行、2026-09-01 基準更新及 2026-10-03 改名 CUAWright；筆記未交代版本差異。",
      "evidence": "https://github.com/microsoft/Webwright#readme",
      "fix": "補上 CUAWright 改名與版本日期；歷史行數及基準各附對應版本來源。"
    },
    {
      "kind": "evidence",
      "claim": "第 1、2 節的模組行數、固定 20 步壓縮與全新環境重跑機制",
      "problem": "提供的官方節錄無法確認這些精確數字與機制；目前不可當成已核實功能。",
      "evidence": "https://github.com/microsoft/Webwright",
      "fix": "補對應 commit 的原始碼與位置；未取得前改標二手轉述或未查證，刪除確定語氣。"
    },
    {
      "kind": "fact",
      "claim": "第 0、1 節將 Hermes 專案列為無明確授權",
      "problem": "官方 README 節錄明列本專案為 MIT；外部 Darwinian Evolver 的 AGPL v3 是另一項依賴授權。",
      "evidence": "https://github.com/NousResearch/hermes-agent-self-evolution#license",
      "fix": "改為 README 聲明 MIT，分開說明外部引擎授權，移除授權不明的採用判斷。"
    },
    {
      "kind": "fact",
      "claim": "第 0、1 節將 Skills、Prompts 與程式碼優化並列為現有能力",
      "problem": "官方狀態表只有 Skill 檔案優化已實作；其餘階段仍為規劃，程式碼階段規劃使用不同引擎。",
      "evidence": "https://github.com/NousResearch/hermes-agent-self-evolution#what-it-optimizes",
      "fix": "分列已實作與規劃功能；DSPy 加 GEPA 不概括為所有階段的引擎。"
    },
    {
      "kind": "fact",
      "claim": "第 1 節將官方隔離建議概括為放進 Docker",
      "problem": "官方文件節錄提供 Windows 的 Docker 或 hosted 兩種選項；Unix-local 則有平台與信任條件限制，SandboxAgent 本身不保證隔離。",
      "evidence": "https://github.com/openai/openai-agents-python#readme ; https://openai.github.io/openai-agents-python/sandbox/clients/",
      "fix": "說明 Windows 可選 Docker 或 hosted，並依後端區分隔離能力；將按需安裝保留為作者評估。"
    },
    {
      "kind": "evidence",
      "claim": "第 2 節將 Webwright 機制與本機驗證流程視為完全相同",
      "problem": "未提供兩邊實作對照；設計理念相近不足以證明驗證機制相同。",
      "evidence": "https://github.com/microsoft/Webwright ; https://github.com/SanHsien/ai-inbox/blob/main/tools/verify_inbox.py",
      "fix": "改為作者的設計類比，移除完全一致的斷言；需要技術等同性結論時補實作對照。"
    }
  ],
  "task_impact": []
}
```
