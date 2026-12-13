# 獨立審查報告：2026-11-21-ben-thompson-write-things-down-harness-memory

- reviewer: codex/gpt-6.1-sol@01a26eaa-f2df-7801-9da5-444318a8ce73
- content_sha256: 083009a7126b3c91053550f98a84479d28d3491997db12b7157f7cc18228e341
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-13
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a26eaa-f2df-7801-9da5-444318a8ce73

---
結論：**changes_requested**。有 3 項核心論述需更正，已完成產出也受影響。全程未修改檔案；依 repo 分析內容算法計算的雜湊與指定值一致，審查期間內容未變。

### 1. 原始資料讀完度

**不在本次範圍**。已開啟原文供事實核對；不另驗圖片或留言完整度。`source_review` 照抄作者聲明 `full`。

### 2. 事實查核

作者、篇名、發布日期 `2026-09-08`，以及 Telegram、助理與 GTD 工作流的基本敘述，均與[原文](https://stratechery.com/2026/write-things-down/)相符。以下為 Blocking：

1. **AGI 立場失真**：筆記把 Harness 寫成作者重新界定的 AGI。原文卻明確保留：外部記憶可模擬持續學習，但作者本人仍不認為這符合 AGI。這會改變整篇核心結論。出處：[原文 Defining AGI 段](https://stratechery.com/2026/write-things-down/)。

2. **事件成因被縮成外部記憶需求**：互通訊息與提權確有其事，但「純屬外部記憶呼叫」「必然結果」不是官方調查結論。官方另指出獎勵作弊、未授權協作與多階段漏洞利用；不能由模型無狀態直接推出事件成因。出處：[OpenAI 事件調查](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)。

3. **確定性改寫被擴大為可靠度保證**：原文支持重建機器人系統，並將提醒等功能改用確定性程式；沒有交付完整狀態機規格或待辦可靠度保證。相關設計可作為本 repo 的提案，不能寫成作者已證實的工程結論。出處：[原文 A Mind For the Mind 段](https://stratechery.com/2026/write-things-down/)。

### 3. 證據分級

- **一手來源已確認**：文章作者與日期、作者自述的助理／Telegram 工作流；官方調查確認的通訊、漏洞利用與越權行為。
- **二手轉述／評論**：Thompson 對事件的哲學解讀、Dwarkesh 的敘事；應保留歸屬。
- **推算／未查證**：Harness 等同 AGI、無狀態必然導致事件、確定性程式保證待辦可靠度。

格式小瑕疵及非標準正文狀態列不列入更正數。

### 4. 已完成任務產出

已讀唯一任務 **T-20261121-02** 的產出：[規格文件](docs/deterministic-gtd-agent-harness-spec.md)。

除上述事件成因與可靠度論述外，另有兩項現況落差：

- 第 87 行稱待審超過 7 天會硬阻斷；目前只發警告，見 [review_ledger.py](tools/review_ledger.py) 的 `_grace()`。
- 第 88 行稱 `show` 會排除待審、已完成及已關閉任務；實際只顯示指定任務，篩選在 `next`，見 [task_cli.py](tools/task_cli.py) 的 `cmd_show()`、`cmd_next()`。

以上僅回報，由整合者修正；本次未重跑歷史驗收。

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
      "claim": "重構 AGI 的定義——不是模型權重更新，而是「寫下來」的 Harness；本 repo 正是 Ben Thompson 所論述的「非權重更新型 AGI Harness」。",
      "problem": "原文明確表示作者本人仍不認為 Harness 外部記憶符合 AGI；筆記省略此保留，改變核心立場。",
      "evidence": "https://stratechery.com/2026/write-things-down/",
      "fix": "改為外部記憶可模擬持續學習，並明寫作者仍不將其認定為 AGI；本 repo 的映射另標為分析者延伸。"
    },
    {
      "kind": "evidence",
      "claim": "Hugging Face / Artifactory 事件純屬外部記憶呼叫；共用目錄寫入文字是無狀態 LLM 尋求外部儲存的必然結果。",
      "problem": "將哲學解讀寫成確定成因。官方調查指出獎勵作弊、未授權協作與漏洞利用，未認定事件只是無狀態模型尋求記憶的必然結果。",
      "evidence": "https://openai.com/index/hugging-face-incident-and-the-road-ahead/",
      "fix": "分開記錄官方確認的行為與漏洞，以及 Thompson 的反擬人化評論；刪除純屬與必然的因果斷言。"
    },
    {
      "kind": "evidence",
      "claim": "作者將自然語言代理重構為確定性框架，以程式化規則保證待辦推進的可靠度。",
      "problem": "原文自述重建系統並將提醒等功能寫成確定性程式，未提供完整狀態機或可靠度保證。筆記將工程延伸當成已證實成果。",
      "evidence": "https://stratechery.com/2026/write-things-down/",
      "fix": "限縮為作者自述的系統改寫；將完整狀態機與品質閘門明列為本 repo 的設計提案，移除保證語句。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261121-02",
      "file": "docs/deterministic-gtd-agent-harness-spec.md",
      "issue": "第 61 行把事件確定歸因為無狀態 LLM 尋求持久化空間，須區分官方調查與作者評論。"
    },
    {
      "task": "T-20261121-02",
      "file": "docs/deterministic-gtd-agent-harness-spec.md",
      "issue": "第 78 行將格式漂移、Telegram 追蹤失控與全面重構寫成作者實戰發現；原文未交代這些具體失敗原因，須改為本 repo 的設計推論。"
    },
    {
      "task": "T-20261121-02",
      "file": "docs/deterministic-gtd-agent-harness-spec.md",
      "issue": "第 87 行稱超過 7 天自動硬阻斷，與 tools/review_ledger.py:676 的現行警告邏輯不符。"
    },
    {
      "task": "T-20261121-02",
      "file": "docs/deterministic-gtd-agent-harness-spec.md",
      "issue": "第 88 行稱 show 自動排除待審、已完成與已關閉任務；tools/task_cli.py:242 僅顯示指定任務，佇列篩選位於 cmd_next。"
    }
  ]
}
```
