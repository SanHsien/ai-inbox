# 獨立審查報告：2026-11-21-infoq-gemini4-neon-antigravity-swe-sweep-harness-eval

- reviewer: claude/opus-5.5@eaee6b98-5ce8-4f9d-b17f-a9d8844cc105
- content_sha256: d50278ca9cfb005b2a3acddacc111c1c995ea090042b5ffe81a4b6ceedd71306
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-11-30
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）

---
# 獨立審查報告：InfoQ Gemini 4 Neon 接入 Antigravity

- 審查日期：2026-11-30（範圍：`source`）
- 原始來源：https://www.infoq.cn/article/tDxNggErsJNeb53ZkYeF
- 讀取方式：用 Chrome 直接開原文，不採信筆記自述。InfoQ 頁面是未登入狀態，全文可讀。

## 1. 原始資料讀完度（`source`）

- **正文**：讀完全文，到文末 3 條參考連結為止。作者 Tina、日期 2026-11-20，與筆記相符。參考連結的目標頁沒有在本次打開。
- **圖片**：封面 1 張、正文 5 張，共 6 張，逐張捲到畫面上看過。
  - 封面是三人面向發光球體的示意圖，沒有評測數據。
  - 智能指數長條圖標示 Neon 61，圖上註明是 xhigh 檔；Carbon high 是 60。這和正文「最高檔比 Carbon high 高 1 分」一致。
  - 成本散佈圖以頁面顯示尺寸閱讀，確認標題、座標軸和主要模型標籤；淡色的小字標籤沒有逐一辨識。
  - 定價表、SWE-sweep 對照表、Varun Mohan 貼文截圖的內容都與筆記相符。
  - `source_images: 6` 正確。
- **評論區**：捲到頁尾，顯示「暂无评论」，讀到 0 則，`source_replies: 0` 正確。
- **轉述核對**：成本、速度、定價、Terminal-Bench、FrontierCode、SWE-sweep、GDP.pdf、AA-Briefcase、MKA、額度規則與 Windsurf 背景，凡筆記註明或可對應到 InfoQ 的內容，都和原文比對過，除下列更正外相符。筆記另引 Google 與 Artificial Analysis 的內容，屬 `facts` 範圍，沒有重查。
- **判定**：`full`，與作者相同。

### 更正（2 處）

1. **「低 52%」不是 InfoQ 的數字**：筆記第 1 節寫「`$3.74`／低 52% 是 InfoQ 的數字」。InfoQ 有 3.74 與 7.76 美元，小標只說成本「不到一半」，正文和圖片都沒有寫 52%。由兩個金額計算，(7.76 − 3.74) ÷ 7.76 約 51.8%，所以 52% 是推算值。出處：https://www.infoq.cn/article/tDxNggErsJNeb53ZkYeF（「同样是 60 分」小節）。
2. **圖片數前後不一致**：第 1 節標題寫「5 張圖片」，但同一節內文與 frontmatter 都是 6 張。本次看到的也是 6 張（封面 1 張、正文 5 張）。出處：同一原文，以及 `notes/2026-11-21-infoq-gemini4-neon-antigravity-swe-sweep-harness-eval.md` 第 1 節。

### 不列更正的觀察

- 原文在 `/swarm` 前還提到隨 Hydrogen 推出的模型切換機制：Neon 負責規劃和較難的問題，常規工作交給 Hydrogen。筆記沒有寫這項，可以補，但現有的 `/swarm` 轉述沒有錯。
- 圖片清單「Neon 標示 61」可補上 xhigh，避免和 high 檔的 60 分混淆。

## 2. 事實查核（`facts`）

不在本次範圍。

## 3. 證據分級（`evidence`）

不在本次範圍。

## 4. 已完成任務的產出檔（`task_impact`）

不在本次範圍。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 6, "source_replies": 0, "corrections": 2, "scope": ["source"],
 "findings": [
  {"kind": "source", "claim": "`$3.74`／低 52% 是 InfoQ 的數字（第 1 節）", "problem": "InfoQ 列出 3.74 與 7.76 美元，並說成本不到一半，但沒有寫 52%；52% 是由兩個金額算出的推算值（約 51.8%）", "evidence": "https://www.infoq.cn/article/tDxNggErsJNeb53ZkYeF（「同样是 60 分」小節）", "fix": "改成「$3.74 與 $7.76 是 InfoQ 的數字；低約 52% 是本筆記依兩者計算」"},
  {"kind": "source", "claim": "第 1 節標題「正文、5 張圖片與評論區」", "problem": "同一節內文與 frontmatter 都記 6 張，原文也是封面 1 張加正文 5 張", "evidence": "https://www.infoq.cn/article/tDxNggErsJNeb53ZkYeF；notes/2026-11-21-infoq-gemini4-neon-antigravity-swe-sweep-harness-eval.md 第 1 節", "fix": "標題改成「正文、6 張圖片（封面 1＋正文 5）與評論區」"}
 ],
 "task_impact": []}
```
