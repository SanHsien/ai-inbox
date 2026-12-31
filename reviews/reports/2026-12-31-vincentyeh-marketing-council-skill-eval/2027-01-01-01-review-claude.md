# 獨立審查報告：2026-12-31-vincentyeh-marketing-council-skill-eval

- reviewer: claude/opus-5.6@d5f86529-4d56-412c-8d77-f2cc647cc0ee
- content_sha256: 438b3790628f8ddf9b351c150293cae22ac9615027722fe6dca3a491b19b04b8
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2027-01-01
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）

---
# 審查報告：marketing-council 模擬行銷顧問會

結論：pass，沒有 blocking 錯誤，筆記未修改。

## 1. source

不在本次範圍。沒有開 Threads 原文與留言，因此第 0 節的留言摘要，以及第 1 節「貼文說法」欄是否忠實轉述，本次都沒有驗證。

## 2. facts

以唯讀 `gh api` 讀 `coreyhaines31/marketingskills` 預設分支（2027-01-01）：

| 筆記說法 | 結果 | 出處 |
| --- | --- | --- |
| repo 為 MIT、作者 Corey Haines | 正確 | https://github.com/coreyhaines31/marketingskills/blob/main/LICENSE |
| 2026-12-31 為 70,316 星 | 合理：審查時 70,326，無法回查前一天的精確值 | https://github.com/coreyhaines31/marketingskills |
| 名單 12 位，預設 3–5 位，全員只用在重大決策 | 正確（Session Modes 表；另有單一顧問的 quick take，筆記未提） | https://github.com/coreyhaines31/marketingskills/blob/main/skills/marketing-council/SKILL.md |
| 至少一位反對者，立場與目前傾向衝突 | 正確（Seating the Council 第 2 點） | 同上 |
| 12 份人物資料、禁止捏造引言、開頭標示模擬 | 正確（`references/advisors/` 共 12 檔；Grounding Rules） | 同上 |
| 衝突圖要寫什麼證據能分出對錯；結論含建議、警訊、下一步 | 正確（Session Protocol 第 4、5 點） | 同上 |
| 「產品不存在時怎麼做」出自 April Dunford 人物資料 | 正確（Signature questions 第一題）；搜尋結果摘要顯示 Dunford 自己的文章也以同一問題起頭，未開啟全文 | https://github.com/coreyhaines31/marketingskills/blob/main/skills/marketing-council/references/advisors/april-dunford.md 、https://www.aprildunford.com/post/a-quickstart-guide-to-positioning |

本機 `business-diagnosis`（私有 repo）：讀 commit `b881eb3e` 的前一版，確有 6 個角色，沒有指定反方，也沒有禁止編造的規則，筆記的前提在分析當時成立。

## 3. evidence

- 只抽看一份人物資料、沒有安裝執行、沒有完整安全掃描，筆記都有寫明，沒有誇大。
- 「同一模型扮演，不等於獨立證據」是作者的推論，寫法合理。

## 4. task_impact

- `T-20261231-03` 的前提與做法和技能原文、舊版技能相符，沒有誤導實作的內容。
- 任務要求的技能修改已存在於私有 repo commit `b881eb3e`。讀現行 `SKILL.md`，具體做法 1–6 都有對應內容。DoD 1、2 的前後比較沒有看到輸出，DoD 3 的技能檢查沒有重跑，本次**不背書**這些項目；結案時要由作者附證據。
- 筆記沒有要求本 repo 內的產出檔，沒有其他檔案受影響。

## Minor（不退修）

1. 結論寫本機技能「沒有規定誰要反對，也沒有禁止編造」，現在已過時（`b881eb3e` 已補上）。結案時建議註明是修改前的狀態。
2. 「最值得補上」包含「列出意見衝突」，但舊版已有「分歧觀點（觀點A vs 觀點B）」欄。真正新增的是每項衝突要附上能分出對錯的證據。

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
