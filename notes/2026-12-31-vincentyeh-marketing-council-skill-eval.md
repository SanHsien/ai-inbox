---
id: "2026-12-31-vincentyeh-marketing-council-skill-eval"
title: "marketing-council 模擬行銷顧問會：固定安排反對者的決策技能、原文查證與可借鏡規則"
source_url: "https://www.threads.com/@vincent.yeh0412/post/Dhk32UjHczJ"
source_platform: "Threads (@vincent.yeh0412) / GitHub"
author: "@vincent.yeh0412 轉介 / Corey Haines (@coreyhaines31)"
analyzed_at: "2026-12-31"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
source_review_note: "貼文標示 22 則回覆，展開並逐一打開回覆頁後讀到 21 則，其餘 Threads 標示無法顯示；貼文沒有附圖或影片。"
source_reviewed_at: "2026-12-31"
source_images: 0
source_replies: 21
status: done
cluster: 3
cluster_role: "決策反方檢查"
short_title: "模擬行銷顧問會"
tags:
  - marketing-council
  - marketingskills
  - agent-skills
  - decision-making
  - devils-advocate
  - threads
revised_at: "2027-01-01"
---

# marketing-council 模擬行銷顧問會：固定安排反對者的決策技能、原文查證與可借鏡規則

- **來源貼文**：[Threads `@vincent.yeh0412`](https://www.threads.com/@vincent.yeh0412/post/Dhk32UjHczJ)
- **技能原文**：[`marketing-council/SKILL.md`](https://github.com/coreyhaines31/marketingskills/blob/main/skills/marketing-council/SKILL.md)（所屬 repo 為 MIT，2026-12-31 查為 70,316 星）
- **分析日期**：2026-12-31
- **當前狀態**：`🟢 已完成 (Done)`
- **相關筆記**：[Muse 15 個推薦技能（含同一 repo 的其他 4 個技能）](2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md)

## 結論

**不安裝，借用它的討論規則。** 本機已有功能相近的 `business-diagnosis` 技能（私有 repo），由 6 個角色輪流分析，但沒有規定誰要反對，也沒有禁止編造名人說法。

最值得補上的是：每次固定安排一位反對者、先問「如果產品不存在，客戶現在怎麼做」、列出意見衝突，以及說明什麼證據能分出對錯。

---

## 0. 原始資料盤點

- **作者內容**：用這個技能檢視自己的商業模式與產品。最有感的是被迫回答「產品不存在時，人們現在怎麼做」。沒有公開討論結果。
- **網友留言重點**：
  - 要先提供限制，例如流失客戶的原話、每月預算、這週必須做的決定，否則容易變成作文比賽。
  - 每位顧問都應提出 7 天內能驗證的小實驗，並寫明失敗門檻。
  - 真正的競爭者可能是客戶現有的替代做法；問完 AI 後，還是要去問沒有購買的真人。
  - 有人提醒，這就像同一個小孩分飾多角，各角色並不是真正獨立的意見。
  - 另有人用 100 個虛擬香港使用者測試網站，並分享提示詞；沒有提供準確度比對。
- **對分析的影響**：留言提出的限制條件、短期實驗與失敗門檻，原技能沒有完整涵蓋，已放進任務。

---

## 1. 貼文說法查證

| 貼文說法 | 查證結果 |
| --- | --- |
| 12 位行銷人會針對問題各自發言 | 要補充：名單有 12 位，**預設只請 3–5 位**；全員討論只建議用在重大決策 |
| 每場刻意安排反對者 | 正確，至少一位的立場必須與目前傾向衝突 |
| 使用公開的框架 | 技能附有 12 份人物資料，並禁止捏造引言。本篇只抽看 April Dunford 一份，其餘未查證 |
| 「產品不存在時怎麼做」 | 正確，出自[April Dunford 的人物資料](https://github.com/coreyhaines31/marketingskills/blob/main/skills/marketing-council/references/advisors/april-dunford.md) |
| 這是模擬，不是本人 | 正確，技能要求在開頭標示 |

---

## 2. 運作方式

```text
要決定的事＋限制條件
        |
        v
請 3–5 位觀點不同的顧問，其中至少 1 位反對
        |
        v
各自提出看法 --> 找出真正的衝突 --> 什麼證據能分出對錯？
                                              |
                                              v
                              建議＋警訊＋下一步，由使用者決定
```

**主要限制**：所有角色通常由同一個模型扮演。看起來有 5 種意見，不等於有 5 份獨立證據；角色全部同意也不能當成市場驗證。

---

## 3. 適用性評估

| 項目 | 判斷 |
| --- | --- |
| 安裝整套 marketingskills | 不採用。本機已有相近技能，沒有必要增加常駐的技能說明 |
| 固定反對者、衝突表、證據門檻 | **採用觀念**，補進既有技能 |
| 模擬名人口吻 | 不採用。用功能角色即可，也能避免誤植名人的意見 |
| 用虛擬使用者測試網站 | 只適合找明顯問題，不能取代真人測試 |

本篇只讀技能原文，沒有安裝或執行，也沒有做完整安全掃描。

---

## 4. 拆解待辦事項（Action Items）

- [x] **`T-20261231-03`**｜**[優先級：中]** 為 business-diagnosis 加上反對者與可驗證的結論
  - **目標範圍**：既有的 `business-diagnosis` 技能（私有 repo），不新增技能或 repo
  - **具體做法**：
    1. 分析前收集：要做的決定、可用預算與時間、真實客戶說法；缺少時標示「沒有客戶證據」。
    2. 固定先問：「如果這個產品不存在，客戶現在怎麼做？」
    3. 每次指定一個角色反對目前最傾向的方案，並提出最有力的理由。
    4. 結論列出主要衝突、能分出對錯的證據，以及一個 7 天內可做的小實驗與失敗門檻。
    5. 寫明這是同一模型的模擬，不得編造客戶、數據或名人說法。
    6. 自行撰寫，並註明觀念出自 `coreyhaines31/marketingskills`（MIT）與致謝。
  - **驗收標準（DoD）**：
    1. 用同一個虛構案例比較修改前後，新版能找出至少一個舊版沒指出的前提錯誤或衝突。
    2. 沒有提供客戶資料時，輸出會標明證據不足，不會自行編造。
    3. 技能檢查通過，相關索引同步更新。
  - **完成日期**：2027-01-01
  - **實作紀錄 / 證據**：技能已更新並推送到私有 repo（commit b881eb3e，CI 通過），共用技能庫已同步，靜態安全檢查 0 項失敗。同一個虛構的早餐店記帳 App 案例，新舊版各跑一次：新版標出「沒有客戶證據」、指定反方、列出最危險的前提與能分出對錯的證據，並附 7 天實驗的成敗門檻；舊版沒有這些標示與判斷依據。兩版都指出「討厭記帳不代表會買」，改善在證據與驗證方式。只比較一個案例、每版一次。本篇由未參與撰寫的 Claude 新對話審查通過。
