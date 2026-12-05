# 獨立審查報告：2026-11-30-infoq-jiohotstar-coding-agent-kb-eval

- reviewer: codex/gpt-6.2-sol@01a24414-c4d7-79f2-8c8c-84e7899e8f14
- content_sha256: 5509703b6e74f418ac3bccc8fb81c9a7332882fc84187a2b34f8a65232235fc9
- role: review；lane: codex；scope: facts
- reviewed_at: 2026-12-05
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: codex thread 01a24414-c4d7-79f2-8c8c-84e7899e8f14

---
# ai-inbox 獨立審查報告

**結論為 `changes_requested`，共 3 處更正。** 筆記內容雜湊在審查前後均與指定值相符。此次完成 `facts`，InfoQ 圖片與評論區留待補審。未修改任何檔案。

## 1. 原始資料讀完度（`source`）

已讀完 InfoQ 中文正文，確認頁面列出 Leela Kumili、田橙及發布日期 2026-11-27。頁面有 3 個文章配圖連結，實際看過 0 張。頁面讀取結果未顯示評論區或留言計數，實際讀到 0 則，總數未確認。依交付規則，`scope` 省略 `source`，`source_review` 沿用作者的 `full`，`source_replies` 填 `-1`。 [InfoQ 中文原文](https://www.infoq.cn/article/Ql4GGMIEqA3bI2W2lh7h)

## 2. 事實查核（`facts`）

JioHotstar 工程原文確認了 Claude Sonnet、五種檢索方案加檔案系統基線，以及 Lite 與 Verified 合計 24 題。筆記的核心結論有原文支持：檔案搜尋在明確任務中仍具競爭力，Sourcebot 在這次 Verified 子集的準確率較高、成本較低，Lite 多數檢索方案增加成本與輪數，語意檢索在 CodeScaleBench 的模糊任務更有幫助。 [JioHotstar 工程原文](https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727)

官方倉庫支持 Graphify、CocoIndex Code、Repowise 與 CodeScaleBench 的定位及主要授權。Graphify 的 `NOTICE` 也載明，部分早期程式碼仍可依 MIT 條款取得。11 月 30 日的星數與更新時間屬歷史快照，這次沒有取得當日 API 回應。InfoQ 的發布分鐘與閱讀數也未獨立確認。 [Graphify](https://github.com/Graphify-Labs/graphify/blob/v8/NOTICE) · [CocoIndex Code](https://github.com/cocoindex-io/cocoindex-code) · [Repowise](https://github.com/repowise-dev/repowise/blob/main/LICENSE) · [CodeScaleBench](https://github.com/sourcegraph/CodeScaleBench)

1. **Sourcebot 的 MIT 標示需要限定版本與範圍。** §0、§1 與任務 `T-20261130-02` 用公開倉庫的 MIT 標籤概括整合對象。JioHotstar 用的是 v4 容器，v4 發布公告載明符號定義及引用導航當時需要企業授權。Sourcebot 又自 v6 起轉為閉源開發，仍提供自架版本。請分別寫明公開倉庫授權、受測版本及擬採用版本的功能與條款。 [公開倉庫 LICENSE](https://github.com/sourcebot-dev/sourcebot/blob/main/LICENSE.md) · [v4 發布公告](https://www.sourcebot.dev/changelog/v4) · [v6 閉源公告](https://www.sourcebot.dev/blog/sourcebot-is-now-closed-source)
2. **§0 的評測設計缺少各測試的比較範圍。** 六種是整體方案清單。CodeScaleBench 最終共同子集排除了 Repowise。JioHotstar 內部問答主要比較 Sourcebot MCP 與 GitHub MCP，由語言模型評分。請在各基準旁標明比較對象與評分方式。 [JioHotstar 工程原文](https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727)
3. **多次執行的數據與變異數需要分開寫。** InfoQ 引述 Tarun Bhargava 詢問同一設定重跑後的成本與準確率數據。§0 將問題縮窄為「變異數」，任務步驟又要求從原文補齊。JioHotstar 公開文章未列同一設定的多次執行變異數。請用原問題的範圍轉述，並在任務步驟寫明，未公開的統計量依現有驗收標準記為缺失。 [InfoQ 英文報導](https://www.infoq.com/news/2026/11/jiohotstar-codingagent-retrieval/) · [JioHotstar 工程原文](https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727)

## 3. 證據分級（`evidence`）

不在本次範圍。

## 4. 已完成任務的產出檔（`task_impact`）

不在本次範圍。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts"],
  "findings": [
    {
      "kind": "fact",
      "claim": "§0、§1 與 T-20261130-02 將 Sourcebot 概括標為 MIT",
      "problem": "公開倉庫的 MIT 授權不足以說明受測映像及現行產品。研究使用 v4 容器，v4 發布時符號導航需要企業授權，v6 起則轉為閉源開發。",
      "evidence": "https://github.com/sourcebot-dev/sourcebot/blob/main/LICENSE.md；https://www.sourcebot.dev/changelog/v4；https://www.sourcebot.dev/blog/sourcebot-is-now-closed-source",
      "fix": "分別標明公開倉庫的授權、受測 v4 的功能條件，以及擬整合版本的授權與功能條款。"
    },
    {
      "kind": "fact",
      "claim": "§0 的六種方案與三組評測基準",
      "problem": "並列清單未交代各組的比較範圍。CodeScaleBench 最終共同子集排除 Repowise，內部問答主要比較 Sourcebot MCP 與 GitHub MCP，並由語言模型評分。",
      "evidence": "https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727",
      "fix": "保留六種整體方案清單，逐組補上比較對象、排除項目與內部問答評分方式。"
    },
    {
      "kind": "fact",
      "claim": "§0 的 Tarun Bhargava 提問摘要及 T-20261130-02 的變異數查核步驟",
      "problem": "InfoQ 引述的是同一設定重跑後的成本與準確率數據。筆記將其縮窄為變異數，任務步驟又要求從未列該統計量的 JioHotstar 公開文章補齊。",
      "evidence": "https://www.infoq.com/news/2026/11/jiohotstar-codingagent-retrieval/；https://blog.hotstar.com/what-we-learned-from-benchmarking-knowledge-bases-for-coding-agents-6bbdd9e53727",
      "fix": "按報導轉述為詢問同一設定重跑後的成本與準確率數據，並在任務步驟明列未公開的統計量應記為缺失。"
    }
  ],
  "task_impact": []
}
```
