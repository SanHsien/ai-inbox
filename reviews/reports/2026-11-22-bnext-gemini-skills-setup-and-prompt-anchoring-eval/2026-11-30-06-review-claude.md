# 獨立審查報告：2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval

- reviewer: claude/opus-5.5@b89109a0-80a5-4267-a16d-23ab72a8e751
- content_sha256: 19bdcba4eaa638861bdc6ed886122933cafe3bd02481842bd0227da150622d46
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-11-30
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）

---
# 獨立審查報告：2026-11-22-bnext-gemini-skills-setup-and-prompt-anchoring-eval

- 角色：review；範圍：source
- 讀取方式：正文用 Claude in Chrome 讀（`document.body.innerText`，從「早安呀！」到「延伸閱讀」）。Chrome 截圖逾時，6 張內文圖改用內建瀏覽器直接開公開圖片網址看；封面圖在 Chrome 文章頁截圖看過。
- 原始來源：https://www.bnext.com.tw/article/93097/gemini-skills-setup-guide（2026.11.18，韋惟珊）

## 1. 原始資料讀完度（source）

- 正文：全文讀完。`get_page_text` 在這頁會抓到下方另一篇業配文，所以改從頁面文字擷取正文。
- 圖片：頁面上屬於本文的 `img-mcp-*` 圖片共 7 張，全部看過，與 `source_images: 7` 相符。
  - 封面（`3987ebba…`）：貓整理盒子的插畫加標題，與筆記相符。
  - 圖 1（`df64b7be…`）：自訂 → 技能分頁 → 建立按鈕，相符。
  - 圖 2（`f2135add…`）：建立選單有**三個**選項：「運用 Gemini 建立」「手動建立」「上傳」。圖上只框出第一與第三項。見更正 1。
  - 圖 3（`8e996482…`）：輸入 `@`，在「技能」區選 deep-question-designer，相符。
  - 圖 4（`435f8346…`）：提示詞帶技能標籤，回覆直接給 Day 1–5 表，相符。畫面上沒有「Skills: 技能名稱」字樣。見更正 2。
  - 圖 5（`3fa75eba…`）：句首寫技能名稱，先列已知事實與待確認假設，再進入深化流程，相符；沒有前後對照，筆記已正確說明。
  - 圖 6（`8bc017f8…`）：貓帶行李箱在月台、旁邊三色列車，相符。
- 留言：頁面文字沒有「留言」字樣，也找不到 class 或 id 含 comment／disqus 的元素；沒有留言區，貼文計數不適用，讀到 0 則，`source_replies: 0` 相符。
- 筆記引用的同媒體頁 https://1day1ai.bnextmedia.com.tw/articles/gemini-skills-setup-guide 可以開啟：同樣列出這 7 個圖片檔，抽查的三句（推薦兩種做法、生成過程中短暫出現技能名稱、三個平台）與數位時代版相同。這頁沒有全文逐句比對。
- 2026-11-25 Chrome 道的 3 處更正（Antigravity 歸屬、圖 5、圖 6）在目前版本都已修正。
- 判定：`full`，與作者相同。

### 更正

1. 筆記寫「Gemini 技能建立支援兩種方式」，圖 2 寫「建立技能之兩大途徑」。原文是作者「推薦兩種做法」，不是 Gemini 只支援兩種；圖 2 的選單還有「手動建立」。應改成「文章推薦兩種做法；圖 2 的選單另有『手動建立』」。出處：原文「怎麼建立Gemini技能？」段、https://image-cdn.learnin.tw/bnextmedia/image/album/2026-11/img-mcp-f2135add09fa9c8d.jpg
2. 筆記寫「畫面上方已顯示 `Skills: [技能名稱]`」。原文只說畫面顯示已呼叫技能，並說「Skills: 技能名稱」會在生成過程中短暫出現，沒有寫在畫面上方；圖 4 看到的是提示詞裡的技能標籤，不是這行字。應改成「畫面顯示已呼叫技能（文章說生成過程中會短暫出現 `Skills: 技能名稱`；圖 4 看到的是提示詞裡的技能標籤）」。出處：原文「如何在Gemini對話裡呼叫已安裝的技能？」段、https://image-cdn.learnin.tw/bnextmedia/image/album/2026-11/img-mcp-435f8346eda37227.jpg

## 2. 事實查核（facts）

不在本次範圍。

## 3. 證據分級（evidence）

不在本次範圍。

## 4. 已完成任務的產出檔（task_impact）

不在本次範圍，沒有開啟產出檔。

## 結論

changes_requested，2 處更正。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 7, "source_replies": 0, "corrections": 2, "scope": ["source"],
 "findings": [
  {"kind": "source", "claim": "Gemini 技能建立支援兩種方式；圖 2：建立技能之兩大途徑", "problem": "原文是作者推薦兩種做法，不是 Gemini 只支援兩種；圖 2 的選單有三項，另有「手動建立」", "evidence": "https://image-cdn.learnin.tw/bnextmedia/image/album/2026-11/img-mcp-f2135add09fa9c8d.jpg ；https://www.bnext.com.tw/article/93097/gemini-skills-setup-guide（「怎麼建立Gemini技能？」段）", "fix": "改成「文章推薦兩種做法（對話建立、上傳）；圖 2 的選單另有『手動建立』」，圖 2 的說明同步修改"},
  {"kind": "source", "claim": "畫面上方已顯示 Skills: [技能名稱]", "problem": "原文說這行字在生成過程中短暫出現，沒有說在畫面上方；圖 4 看到的是提示詞裡的技能標籤，沒有這行字", "evidence": "https://www.bnext.com.tw/article/93097/gemini-skills-setup-guide（「如何在Gemini對話裡呼叫已安裝的技能？」段）；https://image-cdn.learnin.tw/bnextmedia/image/album/2026-11/img-mcp-435f8346eda37227.jpg", "fix": "改成「畫面顯示已呼叫技能（文章說生成過程中會短暫出現 Skills: 技能名稱；圖 4 看到的是提示詞裡的技能標籤）」"}
 ],
 "task_impact": []}
```
