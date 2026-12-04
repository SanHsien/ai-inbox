# 獨立審查報告：2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts

- reviewer: claude/opus-5.5@d5b0b4eb-fd4d-4dae-96fe-891779042d3d
- content_sha256: b62ef36dacc37379737d9cf88eb157aa32efe852767eb6e1fe6fcf7e537677c5
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-12-04
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）

---
# 獨立審查（Chrome 道，review／source）：2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts

- 審查者：claude/opus-5.5（Claude in Chrome）
- 審查日期：2026-12-04
- 原始來源：https://www.bnext.com.tw/article/93067/claude-17-advanced-tips-memory-projects-prompts

## 1. 原始資料讀完度（範圍 `source`）

- **正文**：重新打開原文讀完全文（2026.11.18、作者蘇柔瑋），包含導言、五大類 17 個技巧、「官方研究與個人經驗要分清楚」限制表、FAQ 七題、資料來源與文末署名。筆記第 1 節逐項對照原文：
  - 技巧 1：CL-Bench 0.655→0.838、約 28%、Managed Agents、每題新工作階段 —— 相符。
  - 技巧 2：Sonnet 3.7 413 檔／225 資料夾／1 枚徽章、Fable 5 約 10 檔／4 枚、Opus 5.5 精簡筆記完成遊戲、105→26 條、「保留／修正／刪除」—— 相符。
  - 技巧 3：關閉「Use account memory」—— 相符。
  - 技巧 4：回到出錯前訊息按 Edit；單一事實錯誤可直接指出 —— 相符。
  - 技巧 5：原文說無法從官方文件確認，視為個人說法 —— 筆記第 1 節「研究邊界」轉述相符（筆記另外補的官方說明頁有標明是筆記自查）。
  - 技巧 6～11：10 行摘要四要素與「摘要可能遺漏細節」、目標＋背景＋反問、完成標準與暫停確認、「3 個最強的反對理由」、20 個選項與「自估機率不能當統計」的但書、語音與截圖 —— 相符。
  - 技巧 12～15：Workspace 側邊欄測試版與指定方案、GitHub 連結不等於能讀完整專案、CSV 儀表板、Word／Excel／PDF —— 相符。
  - 技巧 16、17：回饋可能保存最長 5 年、銀行 CSV 去個資；自訂指令建議「並非官方要求、不一定適合所有人」—— 相符。
  - 限制表四列（28% 有測試條件、記憶精簡不一定較好、模型切換與清空自訂指令缺官方驗證、方案權限限制）—— 筆記有轉述。
- **圖片**：文章內容圖只有 1 張「Claude 17 個進階技巧一覽」表（類別×技巧編號），頁首封面與正文「圖／數位時代」處是同一個檔案（檔名相同），算 1 張，與筆記 `source_images: 1` 一致；另外兩個小圓圖是作者頭像，不算。表內 17 項名稱與正文目錄一致，沒有正文以外的資訊。
- **留言**：頁面沒有留言區或評論外掛，0 則，與筆記一致。

判定：`full`，與作者聲明一致。

附帶觀察（不計入更正）：原文文末註明「本文初稿為AI編撰」，筆記沒有記下這點；整合者可考慮在第 0／1 節補一句，方便後續證據分級時知道這篇媒體整理稿的性質。FAQ 裡的 Dreaming、無痕對話不用於訓練、Claude Code 記憶分段載入三題，筆記沒有轉述，屬取捨，不影響結論。

## 2. 事實查核（範圍 `facts`）

不在本次範圍。

## 3. 證據分級（範圍 `evidence`）

不在本次範圍。

## 4. 已完成任務的產出檔（範圍 `task_impact`）

不在本次範圍。

## 結論

原始資料讀完度沒有發現更正：`pass`。

```json
{"verdict": "pass", "source_review": "full", "source_images": 1, "source_replies": 0, "corrections": 0, "scope": ["source"], "findings": [], "task_impact": []}
```
