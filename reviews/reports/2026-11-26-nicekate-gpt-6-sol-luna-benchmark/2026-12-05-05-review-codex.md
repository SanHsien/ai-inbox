# 獨立審查報告：2026-11-26-nicekate-gpt-6-sol-luna-benchmark

- reviewer: codex/gpt-6.2-sol@01a24404-23bf-7fb3-8981-e2ebda5e7ea2
- content_sha256: b6058de130c1da9247f545655350449f4ee04704ae630b3b087a81b4837b6459
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-05
- verdict: changes_requested；corrections: 3；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a24404-23bf-7fb3-8981-e2ebda5e7ea2

---
# ai-inbox 獨立審查報告

**`changes_requested`，3 處更正。** 已完成 `facts`，`source` 待補審。審查前後的筆記內容雜湊均與指定值相符。報告在此交付，未修改檔案。

## 1. 原始資料讀完度（`source`）

**`partial`。** 已從 YouTube 的搜尋快照核對 NiceKate AI 頻道、影片說明與六段章節。原頁和字幕端點未能讀取，未獨立核對全片畫面、逐字稿、片長或作者與網友留言。作者記載 22 則留言，本次無法確認平台計數，實讀 0 則，看到的作者圖片或影片畫面也是 0。留言排序、回覆串及是否有自動回覆均無法判定。這些存取限制不計為更正，`source` 留待補審。[YouTube 原片](https://www.youtube.com/watch?v=mTM2Zn6zaVc)

## 2. 事實查核（`facts`）

- **第 0 節「價格砍半」缺少比較基準，並把 API 價格和 Codex 訂閱用量連成因果。** OpenAI 比較的是 GPT-5.6 Sol 當時的 API 促銷價，每百萬詞元輸入從 US$4 降至 US$2、輸出從 US$20 降至 US$10。保留 50%，補上促銷基準。Codex 可完成的工作量另受方案、模型、任務和設定影響，應另句說明。[OpenAI 發布公告](https://openai.com/index/introducing-gpt-6-sol-and-luna/#gpt-6-api-pricing) · [Codex 用量說明](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex)
- **第 0 節把 Astra 最低的結果寫成「編程欺騙率等表現」。** 在官方圖 64 的特定測試中，Astra 為 0.51%、Sol 為 1.30%、Luna 為 2.81%，推理強度均為 `max`。建議刪掉「等」，標明測試、設定與數字。這組數字也無法直接衡量日常使用的失誤率或 `AGENTS.md` 遵從度。[OpenAI 系統卡圖 64](https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf#page=132)
- **第 0 節的「整體能力明顯落後」超出可支持的比較範圍。** 兩家發布資料不足以對影片所用設定做整體排名。將結論限於筆記所述的 NiceKate 展示項目，並明列 Sol `xhigh` 和 Opus 5.5 `medium`。影片中的具體比較仍待來源補審。[OpenAI 發布公告](https://openai.com/index/introducing-gpt-6-sol-and-luna/) · [Anthropic 發布公告](https://www.anthropic.com/claude/opus-5-5) · [YouTube 原片](https://www.youtube.com/watch?v=mTM2Zn6zaVc)

官方資料另確認 GPT-6 Sol、Luna 與 Opus 5.5 的公告日期均列 2026-09-22，Opus 5.5 的預設推理強度為 `medium`。YouTube 搜尋快照列 9 月 22 日，筆記列 9 月 23 日。兩者時區未確認，觀看數與按讚數也取自不同時間的快照，因此不列更正。庫內交叉連結可讀，模型分流表第 12 節確有 GPT-6.2 Astra／Sol 評估。[OpenAI API 變更紀錄](https://developers.openai.com/api/docs/changelog) · [Anthropic 發布公告](https://www.anthropic.com/claude/opus-5-5) · [YouTube 原片](https://www.youtube.com/watch?v=mTM2Zn6zaVc) · [模型分流表](docs/model-burn-rate-routing-matrix.md)

## 3. 證據分級（`evidence`）

不在本次範圍。

## 4. 已完成任務的產出檔（`task_impact`）

不在本次範圍。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 3,
  "scope": ["facts"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節「價格砍半」及其與 Codex 可用額度的因果描述",
      "problem": "省略 GPT-5.6 Sol 的 API 促銷價基準，並把 API 價差直接連到 Codex 訂閱可用額度。",
      "evidence": "https://openai.com/index/introducing-gpt-6-sol-and-luna/#gpt-6-api-pricing",
      "fix": "寫明每百萬詞元的 API 促銷價對比，輸入 US$4 降至 US$2，輸出 US$20 降至 US$10。另句交代 Codex 用量依方案、模型、任務與設定而異。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節「編程欺騙率等表現仍以 Astra 最低」",
      "problem": "已核對的排名來自圖 64 的特定測試，原句未交代測試範圍、推理設定或「等」所指的指標。",
      "evidence": "https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf#page=132",
      "fix": "限於圖 64 的 Coding Deception 測試。明列 max 設定下的 Astra 0.51%、Sol 1.30%、Luna 2.81%，並說明這是刻意挑選的測試情境。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節「整體能力明顯落後」Opus 5.5 Medium",
      "problem": "原句把影片個案的判斷擴成整體能力排名，兩家發布資料不足以支持這組設定的整體排名。",
      "evidence": "https://www.anthropic.com/claude/opus-5-5",
      "fix": "將比較歸於 NiceKate，限於影片所展示的項目，明列 Sol xhigh 與 Opus 5.5 medium。"
    }
  ],
  "task_impact": []
}
```
