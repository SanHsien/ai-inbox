# 獨立審查報告：2026-11-22-bnext-claude-17-advanced-tips-memory-projects-prompts

- reviewer: claude/opus-5.5@eaee6b98-5ce8-4f9d-b17f-a9d8844cc105
- content_sha256: 5e9ba87dbee97751cb24417429ec57aa7c85479b72abedb7b23fb24dfd37642f
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-11-30
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）

---
# 獨立審查報告：數位時代 Claude 17 招進階實踐

- 審查日期：2026-11-30（範圍：`source`）
- 原始來源：https://www.bnext.com.tw/article/93067/claude-17-advanced-tips-memory-projects-prompts
- 讀取方式：用 Chrome 直接開原文，不採信筆記自述。頁面是未登入狀態，全文可讀。

## 1. 原始資料讀完度（`source`）

- **正文**：讀完 17 個技巧、限制表、FAQ 與資料來源。作者蘇柔瑋、日期 2026.11.18，與筆記相符。文內連結的目標頁沒有在本次打開。
- **圖片**：首圖（1200×1431）已分段看完 17 項，內文圖（2000×2385）也捲到畫面上看過，兩者是同一張「Claude 17 個進階技巧一覽」表的不同尺寸，不重複計算。其餘是頭像、網站標誌與推廣圖。`source_images: 1` 正確。
- **留言**：頁面文字沒有「留言」或「評論」，也沒有找到留言元件，讀到 0 則，`source_replies: 0` 正確。
- **判定**：`full`，與作者相同。
- **前次更正複核**：技巧 3 已改成條件式建議；技巧 9 已改成避免引導式問句，3 個反對理由標為範例。兩處都和本次讀到的原文一致。技巧 10、17 的但書也與原文相符。
- **其餘轉述**：技巧 1～17 逐項比對，除下列更正外，對應到本文的內容相符。筆記另外引用的 Anthropic 官方說明屬 `facts` 範圍，沒有重查。

### 更正（2 處，出處都是上面的原文）

1. **技巧 5 把筆記查到的資料寫成文章的提醒**：「研究邊界」段以「文章特別提醒」開頭，接著說模型自動降級已有官方說明文件。原文說的是，未能從 Anthropic 官方文件確認這項機制與對應設定是否普遍存在，應視為作者（Hassid）的個人說法；限制表也把模型自動切換列為缺乏官方驗證。筆記要補官方文件可以，但要和文章的說法分開，並寫出文章當時沒有確認到。官方文件的內容本次沒有查。
2. **技巧 6 的效果說過頭，也漏了但書**：筆記寫摘要後重開可「防止上下文退化」。原文只說能快速掌握進度、減少不必要的歷史訊息，並提醒摘要可能漏掉細節，重要決策與數據要另外保存。筆記的「二手轉述，待測」沒有涵蓋這項但書。

### 不列更正的觀察

- 技巧 3、9 的「本次未能重開原文核對」是當時作者的狀態。本次已核對相符，整合者可以更新這兩處註記。
- frontmatter 是 `status: archived`，正文卻寫「待辦 (Pending)」，兩者不一致。這不是原始資料問題，請整合者確認。
- 原文文末註明初稿由 AI 編撰，再由蘇柔瑋整理編輯。筆記可以補上這項來源背景。

## 2. 事實查核（`facts`）

不在本次範圍。

## 3. 證據分級（`evidence`）

不在本次範圍。

## 4. 已完成任務的產出檔（`task_impact`）

不在本次範圍。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": 0, "corrections": 2, "scope": ["source"],
 "findings": [
  {"kind": "source", "claim": "文章特別提醒：……至於模型自動降級（技巧 5），特定安全檢查觸發自動降級已有官方說明文件（研究邊界段）", "problem": "原文說未能從官方文件確認這項機制，並把它列為缺乏官方驗證的個人說法；官方說明是筆記另外補的資料，不是文章的提醒", "evidence": "https://www.bnext.com.tw/article/93067/claude-17-advanced-tips-memory-projects-prompts（技巧 5 與限制表）", "fix": "先寫「文章未能從官方文件確認，視為 Hassid 個人說法」，再另起一句標明「本筆記另行查到」的官方說明與適用範圍"},
  {"kind": "source", "claim": "長對話 10 行摘要切換可防止上下文退化（技巧 6）", "problem": "原文只說可快速掌握進度、減少不必要的歷史訊息，並提醒摘要可能遺漏細節、重要決策與數據應另外保存；筆記把效果說過頭，也漏了但書", "evidence": "https://www.bnext.com.tw/article/93067/claude-17-advanced-tips-memory-projects-prompts（技巧 6）", "fix": "改成「方便接續進度、減少不必要的歷史訊息；摘要可能遺漏細節，重要決策與數據應另外保存」，保留二手轉述、待測標示"}
 ],
 "task_impact": []}
```
