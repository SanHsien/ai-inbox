---
id: "2026-11-26-nicekate-gpt-6-sol-luna-benchmark"
title: "NiceKate AI 實測評析：《GPT-6 Sol、Luna 值不值得用？》——降價優勢、3D/寫作短板與 `AGENTS.md` 遵從度退步回報"
source_url: "https://youtu.be/mTM2Zn6zaVc"
source_platform: "youtube"
author: "NiceKate AI (kate人不错)"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; codex/gpt-6.2-sol@01a23d00-4240-7210-a6ec-e67d59d0db43; codex/gpt-6.2-sol@01a21765-3f7c-7ed1-93a3-ae4311b8a38b; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: full
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_images: 12
source_replies: 22
source_reviewed_at: "2026-12-23"
source_review_note: "2026-12-23 補讀後共看過 12 張畫面或圖片、22 則留言／平台顯示 22。先前紀錄：已完整解析影片資訊欄（含 6 段章節）、全片 13:42 音訊 Whisper 逐字稿（181 段）及全部 22 則 YouTube 留言；未擷取影片畫面截圖。"
status: archived
cluster: 1
cluster_role: "Sol與Luna實測"
short_title: "GPT-6 Sol與Luna實測"
tags:
  - openai
  - gpt-6-sol
  - gpt-6-luna
  - model-routing
  - agents-md
  - benchmark
---

# NiceKate AI 實測評析：《GPT-6 Sol、Luna 值不值得用？》——降價優勢、3D/寫作短板與 `AGENTS.md` 遵從度退步回報

- **來源影片**：[`youtu.be/mTM2Zn6zaVc`](https://youtu.be/mTM2Zn6zaVc)（頻道：`NiceKate AI`，發布於 `2026-09-23`，片長 `13:42`，`10,941` 次觀看、`68` 讚、`22` 則留言）
- **分析日期**：`2026-09-23` 原片發布 ／ `2026-11-26` 收錄歸檔
- **當前狀態**：`⚪ 歸檔參考 (Archived — 不另開工單)`
- **相關交叉參照**：
  - [`notes/2026-11-24-lingdu-claude-opus-5-5-demos-and-caveats.md`](./2026-11-24-lingdu-claude-opus-5-5-demos-and-caveats.md)（同日同作者對照測試：Opus 5.5 Medium）
  - [`notes/2026-11-20-gpt-6-2-astra-sol-routing-eval.md`](./2026-11-20-gpt-6-2-astra-sol-routing-eval.md)（後續 GPT-6.2 Astra / Sol 雙模型路由評估）
  - [`docs/model-burn-rate-routing-matrix.md`](../docs/model-burn-rate-routing-matrix.md)（多模型選型與燃燒率速查表）

---

## 0. 原始資料盤點（6 段章節、13:42 逐字稿與 22 則留言）

- **定位與價格變化（`00:00–00:49`、`13:12–13:42`）**：
  - NiceKate 使用 GPT-6 Sol（xhigh）與 Luna（max）比較影片中的示範項目，並就其中部分項目偏好 Opus 5.5 medium。OpenAI 的「約半價」指 GPT-6 Sol API 相對 GPT-5.6 Sol 既有促銷價，Codex 訂閱額度另依產品規則。系統卡圖 64 的 Coding Deception 專項在 max 設定下記錄 Astra 0.51%、Sol 1.30%、Luna 2.81%，數字限於該測試情境。[OpenAI API 價格](https://openai.com/index/introducing-gpt-6-sol-and-luna/#gpt-6-api-pricing) · [系統卡圖 64](https://deploymentsafety.openai.com/gpt-6-astra/gpt-6-astra.pdf#page=132)
- **各項實測表現（`00:49–13:12`）**：
  1. **視覺與 3D 建模**：《清明上河圖》畫面簡陋且船上無人；機械蝴蝶與 OpenSCAD 手錶（左上角機械結構露出）尚可；抓娃娃機漏掉右側 Hello Kitty 元素；Blender 沙發弧度雖略勝 Opus 5.5，但 Hello Kitty 抱枕嚴重失真。
  2. **互動、遊戲與指南**：Godot 遊戲中兔子與烏鴉互動失效（不如 Astra）；IKEA 沙發床指南主圖沿用原 PDF 頁面，右側另有小型分步動畫（作者以畫面字卡更正旁白），未做 3D 安裝動畫；3D 魔尺（眼鏡蛇／小狗／火烈鳥）造型失準；快樂向前衝出現嚴重穿模與閃爍。
  3. **代碼動畫與中文寫作**：代碼動畫尚可；在 500 字中文獨白測試中，作者質疑敘事連貫性，提到開頭收到醫院簡訊、後段在檢查單背面計算存款。這兩件事可以同時成立，所列片段不足以判定敘事矛盾。
  4. **`Luna Max` 實測**：快樂向前衝出現人物方向翻轉倒著走與嚴重穿模、機械蝴蝶振翅不自然；唯一亮點是耗時 1.5 小時結合 GPT Image 生成貼圖做出帶人物與屋頂材質的《清明上河圖》。
- **22 則留言區實戰警訊**：
  - **留言 #11（`@kelv4191`）**：使用者實測從 `5.6 Sol` 切到 `6 Sol` 後，**多次未遵循 `AGENTS.md` 指引與漏讀專案環境條件**。
  - **留言 #15–17（`@dingody` 與作者回覆）**：回報 `gpt-6 sol xhigh` 在實際生產任務出現**字串寫錯導致線上錯誤**，作者亦認同該版邏輯穩定度仍待加強。

---

## 1. 評估結論與不另開工單理由

- **價值定位與證據分級**：
  - **單一作者展示與個別網友回報**：紀錄了作者在發布當日對 `GPT-6 Sol (xhigh)` 與 `Luna (Max)` 的個案測試，以及個別留言者回報的 `AGENTS.md` 漏讀與字串錯寫現象（未做受控跨 effort 對照或系統化指令遵從度量測）。
  - **本庫推論與路由建議**：上述早期個案構成風險提示——單靠降價與調高 effort（`xhigh`/`Max`）未必能消弭基礎能力與指令遵從落差；本庫建議維持將高風險／關鍵規劃交由主力強模型，低價模型僅作輔助或採用後續 [`2026-11-20-gpt-6-2-astra-sol-routing-eval.md`](./2026-11-20-gpt-6-2-astra-sol-routing-eval.md) 的分流設計。
- **不另開工單理由**：本庫已於 [`docs/model-burn-rate-routing-matrix.md`](../docs/model-burn-rate-routing-matrix.md) 完成模型分流與 `GPT-6.2 Astra / Sol` 評估，本片屬歷史發布當日對照測試紀錄，無新增待辦項目，故採 `archived` 歸檔備查。

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 12 張畫面或圖片、22 則留言／平台顯示 22。
- 影響：與原文說法牴觸，正文已依此修正。
- 畫面（約6:32）：影片以字卡更正旁白「更正，有動畫，在右側，顯示比較小」，Sol 的 IKEA 指南其實有分步動作演示（小型 2D），不是只貼 PDF 頁面
- 畫面：三方並排標示為 Opus 5.5 medium、Astra high（部分段落）、GPT 6 Sol xhigh、GPT 6 luna max，檔位各不相同
- 畫面（約0:20、13:15）：引用 OpenAI 頁面 DeepSWE 與 FrontierCode 1.1 的分數／單任務成本曲線，含 Claude Opus 5、Fable 5.1，廠商自製圖表
