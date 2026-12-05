# 獨立審查報告：2026-11-26-nicekate-opus-5-5-medium-effort-benchmark

- reviewer: codex/gpt-6.2-sol@01a2440e-dc2b-7a31-b751-1ec6ca2a455a
- content_sha256: 15dd5f06db47282fef3ad005336d723af3ae3c4c2a83aba346ecac66eef08462
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-05
- verdict: changes_requested；corrections: 2；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2440e-dc2b-7a31-b751-1ec6ca2a455a

---
# NiceKate AI／Opus 5.5 Medium 獨立審查

**結論 `changes_requested`，事實查核共 2 處更正。** 原始資料完整度待補審。審查前後的內容雜湊均吻合，未修改任何檔案。 [受審筆記](/C:/temp/ai-inbox-review-20261204/notes/2026-11-26-nicekate-opus-5-5-medium-effort-benchmark.md)

## 1. 原始資料讀完度

YouTube 公開索引確認頻道為 NiceKate AI、作者自述使用 `Medium`，六段章節及六類展示與筆記相符。作者在資訊欄也提到部分建模成果與參考圖有落差。這些資料只足以核對展示主題。 [YouTube 原片與資訊欄](https://www.youtube.com/watch?v=1_empfjtb4Y)

未取得可播放的影片、完整逐字稿及留言串。本次實看作者圖片與影片畫面 0 張、實讀留言 0 則，平台留言計數無法確認。筆記所載 40 則、兩種排序與子回覆完整性均待核對。沿用作者的 `partial`，`source` 不列入本次完成範圍。 [原影片](https://youtu.be/1_empfjtb4Y)

## 2. 事實查核

- **更正 1｜約省 40% 的適用條件。** 第 0 節省略了 Anthropic 的測試條件。官方指出，約 40% 降幅來自兩代模型各用預設設定執行典型工作負載的比較。API 輸入與輸出單價各降 20%，快取讀取單價降 60%。請在 40% 數字旁補上比較條件。 [Anthropic 官方公告](https://www.anthropic.com/claude-opus-5-5)
- **更正 2｜兩個基準的分檔結果。** 第 0 節合寫 Terminal-Bench 與 FrontierCode 的收益遞減，容易讓讀者以為兩者都支持 `Medium` 優於 `High`。FrontierCode v1.1 Main 的 `Medium` 為 54.6%，`High` 約 54.0%，`Max` 回到 54.4%。Terminal-Bench 4.0 則是 `xhigh` 66.36%、`max` 64.8%，官方將這段差距列在測量誤差內。請分別列出測試版本、分檔與分數，將較高檔位的權杖用量敘述限定在有對應數據的比較。 [Anthropic 官方系統卡 §8.4](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=176)、[§8.5](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=178)
- **已確認。** Claude API 的 Opus 5.5 預設為 `medium`。HAProxy 從 C 轉 Rust 的 9.5 小時與 12 小時，確實是 Opus 5.5 與 Fable 5.1 在同一項官方內部測試的結果，修訂稿已寫明條件。 [Claude API 文件](https://platform.claude.com/docs/en/build-with-claude/effort)、[Anthropic 公告 Coding 段](https://www.anthropic.com/claude-opus-5-5#coding)
- **待原片核對。** 片長 20:24、Cursor 的 1 小時 4 分鐘、各案例的建模與動畫細節、使用工具、配音流程及留言實測，現有資料無法逐一確認。片源索引顯示 2026-09-22、10,288 次觀看與 101 讚。同作者的 Bilibili 版本標示 2026-09-23，而 YouTube 說明其觀看頁日期以太平洋時間為準。現有資料不足以判定筆記所載的日期或歷史觀看數有誤。 [YouTube 原片](https://www.youtube.com/watch?v=1_empfjtb4Y)、[Bilibili 同作者版本](https://www.bilibili.com/video/BV1krhW6nEgc/)、[YouTube 日期說明](https://support.google.com/youtube/answer/1270709)

## 3. 證據分級

不在本次範圍。

## 4. 已完成任務的產出檔

不在本次範圍。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 0 節稱 Opus 5.5 較 Opus 5 成本降約 40%",
      "problem": "省略 Anthropic 測試採用預設設定與典型工作負載的條件，且未交代這個數字與 API 單價降幅的差別。",
      "evidence": "https://www.anthropic.com/claude-opus-5-5",
      "fix": "將約 40% 明確限於 Anthropic 在各模型預設設定及典型工作負載下的測試，並區分輸入與輸出單價各降 20%、快取讀取單價降 60%。"
    },
    {
      "kind": "fact",
      "claim": "第 0 節合寫 Terminal-Bench 與 FrontierCode 的高 effort 收益遞減或倒掛",
      "problem": "兩個基準支持的分檔比較不同。FrontierCode v1.1 Main 的 Medium 分數高於 High，Terminal-Bench 4.0 公布的 xhigh 與 max 差距在官方所稱的測量誤差內。",
      "evidence": "https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf#page=176",
      "fix": "分別列出兩個基準的版本、分檔與分數，並把權杖用量的比較限定在有對應觀測值的分檔。"
    }
  ],
  "task_impact": []
}
```
