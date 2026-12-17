# 獨立審查報告：2026-10-21-0x-alpha-glm-5-3-flash-1m-context

- reviewer: codex/gpt-6.1-sol@01a28165-8b93-7470-a655-5b9e25780d8f
- content_sha256: 8a6549ef2672c077aafd87a611afa5861a5d664a67231006ee9680ceac532a19
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: unavailable（作者聲明 unavailable）
- source_ref: codex thread 01a28165-8b93-7470-a655-5b9e25780d8f

---
結論：`changes_requested`，2 處 blocking。筆記內容雜湊符合指定值；未修改任何檔案。

1. **原始資料讀完度**

   不在本次範圍。照抄作者聲明 `unavailable`；未看作者圖片，留言數填 `-1`。

2. **事實查核**

   已確認 GLM-5.3-Flash 的 320B／18B、混合稀疏與線性注意力、原生多模態及 MIT 授權。[官方模型卡](https://huggingface.co/zai-org/GLM-5.3-Flash)

   OpenRouter 確認 Ox Alpha 的正式身分，正式模型頁記載 1M 上下文與 2026-08-26 發布日期。[盲測模型頁](https://openrouter.ai/stealth/ox-alpha)、[正式模型頁](https://openrouter.ai/z-ai/glm-5.3-flash)

   **更正 1：KV Cache 成長率寫錯。** §1.2 把 KV Cache 與注意力計算一併寫成二次方。固定架構下，KV Cache 儲存量隨序列長度線性成長；完整注意力的計算成本才是二次方。這會誤導長上下文的記憶體估算。[Transformers 官方說明](https://huggingface.co/docs/transformers/v4.35.1/llm_tutorial_optimization)

3. **證據分級**

   - **一手確認**：上述模型身分、規格、授權與發布日期。
   - **官方自述**：盲測大量流量及中國製加速器部署，有 Z.ai 官方文章支持；宜明寫「據官方公布」，不是獨立測量。[官方基礎設施文章](https://z.ai/blog/glm-built-its-inference-infrastructure)
   - **二手／未查證**：Doom Loop 社群回報未附可追溯案例；「最佳無感替換」屬評價。「亞秒級生成速度」未交代首字延遲、吞吐量及測試條件，不能當通用效能保證。

   **更正 2：Claude 比較缺乏依據。** §1.1 架構圖宣稱多檔重構能力落在 Claude 3.5 Sonnet 與 Opus 之間，沒有測試名稱、Opus 版本或分數。官方模型卡說的是部分程式與代理基準接近 Opus 4.8，不能換成這個排序。這會誤導模型分工；應改成具名基準與版本，或刪除比較。[官方模型卡](https://huggingface.co/zai-org/GLM-5.3-Flash/raw/main/README.md)

4. **任務與產出影響**

   - `T-20261021-13`：已標「不做」，沒有完成產出需追查。
   - `T-20261021-14`：已讀完成證據所指 `5f069e2` 的守護程式及測試。防循環功能不依賴模型參數或 Claude 排名，無須因上述更正撤回。
   - 另有產出限制：該提交遇到未監看的工具時直接放行，沒有重置次數。因此下列序列也會觸發攔截，與任務所稱「連續」不完全一致，交由整合者處理；不計入本次更正數。

     ```text
     Bash A -> Edit -> Bash A -> Edit -> Bash A
                                           -> 攔截
     ```

     [歷史程式](https://github.com/SanHsien/harness-guard/blob/5f069e2/hooks/anti-doom-loop-guard/claude-code/anti_doom_loop_guard.py)、[歷史測試](https://github.com/SanHsien/harness-guard/blob/5f069e2/hooks/anti-doom-loop-guard/tests/run-tests.py)。本次只讀，未重跑測試。

下一步：修正兩處 blocking，再只核對修訂差異。

```json
{
  "verdict": "changes_requested",
  "source_review": "unavailable",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "§1.2 將傳統 Transformer 的 KV Cache 與計算開銷一併描述為二次方成長。",
      "problem": "混淆快取儲存量與完整注意力計算成本。固定架構下，KV Cache 隨序列長度線性成長，會影響長上下文記憶體估算。",
      "evidence": "https://huggingface.co/docs/transformers/v4.35.1/llm_tutorial_optimization",
      "fix": "分開說明：完整注意力計算通常為二次方；KV Cache 儲存量隨序列長度線性成長。"
    },
    {
      "kind": "evidence",
      "claim": "§1.1 架構圖把多檔案重構能力排在 Claude 3.5 Sonnet 與 Opus 之間。",
      "problem": "未提供測試名稱、Opus 版本或分數。官方模型卡描述部分程式與代理基準接近 Opus 4.8，不能支持筆記的特定排序與多檔重構結論。",
      "evidence": "https://huggingface.co/zai-org/GLM-5.3-Flash/raw/main/README.md",
      "fix": "刪除該排序，或補上具名基準、完整比較版本與分數，並標明官方自評或獨立測試。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261021-14",
      "file": "hooks/anti-doom-loop-guard/claude-code/anti_doom_loop_guard.py",
      "issue": "完成證據提交 5f069e2 的 decide 遇到未監看工具直接放行、不重置計數；穿插 Edit 的三次相同 Bash 仍會攔截，與任務所稱連續三次不完全一致。歷史測試未涵蓋此序列。這是產出限制，不是模型規格更正造成的影響。"
    }
  ]
}
```
