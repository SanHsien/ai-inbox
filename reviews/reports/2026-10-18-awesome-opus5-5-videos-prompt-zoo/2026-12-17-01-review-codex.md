# 獨立審查報告：2026-10-18-awesome-opus5-5-videos-prompt-zoo

- reviewer: codex/gpt-6.1-sol@01a283ab-eb4f-74b0-90ac-4696bc7a0677
- content_sha256: d517ea24fc89185c3e4c9744a579e583e8a7b5a964aea8f76c47476f2ca4caff
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 4；source_review: full（作者聲明 full）
- source_ref: codex thread 01a283ab-eb4f-74b0-90ac-4696bc7a0677

---
結論：`changes_requested`，4 項核心更正。已用 repo 正式算法確認內容雜湊吻合；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍。**  
   未逐張檢視圖片；`source_review` 依要求保留作者聲明 `full`，留言數填 `-1`。

2. **事實查核：有 3 項核心錯誤。**

   - **單檔不等於零依賴。** 筆記架構圖將單檔 HTML 寫成零依賴，但已交付範本與示範都從 CDN 載入 Three.js。這會誤導離線使用與交付前提。證據：`templates/single-file-creative-coding-skill.md:107`、`assets/creative-coding-demo/threejs-particle-galaxy.html:135`。
   - **程式碼繪字不保證邏輯正確。** 第 1.2 節宣稱文字與圖解零幻覺；實際上 Canvas 只繪製傳入的字串，不驗證架構、時序或拼字。應保留內容查核要求。[HTML 官方規範](https://html.spec.whatwg.org/multipage/canvas.html#drawing-text-to-the-bitmap)
   - **Canvas 不具無限解析度。** 即使沒有照片素材，Canvas 仍是受解析度限制的點陣畫布；筆記對照片的補充未修正此問題。應區分 SVG、Canvas 與依目標尺寸重新算繪。[HTML 官方規範](https://html.spec.whatwg.org/multipage/canvas.html#the-canvas-element)

   703 筆、418 筆有重製，以及四類精選數量均與 [README](https://github.com/yihui-dev/awesome-opus5-5-videos) 相符。歷史星數及刪除批次日期未取得歷史快照，本次不背書，也不因此列錯。

3. **證據分級：有 1 項核心混淆。**

   技術標籤描述的是 **Skillry 重製版本**，不能當成原作技術。明確反例：`linearuncle-971663.md` 的標籤是 SVG／Web Audio，原始提示詞卻指定 Manim／edge-tts。筆記以標籤推論原作技術、再判斷畫面與標籤矛盾，必須修正。[提示詞檔](https://raw.githubusercontent.com/yihui-dev/awesome-opus5-5-videos/main/prompts/linearuncle-971663.md)

   證據層級：

   - 一手確認：README 數字、提示詞內容、重製技術標籤、實際產出檔。
   - 二手陳述：issue #11 的風險整理，筆記已有標明出處；本次另核對了其中 [Three.js 短網址案例](https://raw.githubusercontent.com/yihui-dev/awesome-opus5-5-videos/main/prompts/godsboy7777-150194.md)。
   - 推算／未查證：通用零幻覺、無限解析度與效能保證，不能由這些來源推出。

4. **任務影響：已讀完兩項完成任務的產出。**

   - `T-20261018-07`：已關閉不做，無產出須追查。
   - `T-20261018-08`：範本第 11 行與示範第 144 行沿用了零依賴說法，卻有外部 CDN 依賴，兩處須同步修正。未見兩檔宣稱邏輯零幻覺。
   - `T-20261025-04`：已讀驗證器及測試。目前檢查 4 檔，符合搬移註記；未發現上述錯誤前提被寫成檢查規則。這套靜態檢查不能證明內容正確或達到 60 FPS。

下一步由整合者修正筆記與兩個受影響產出，再針對改動處複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1.1 節架構圖將單檔 HTML 定義為零依賴。",
      "problem": "單檔封裝不代表沒有外部依賴；完成任務的範本與示範均透過 CDN 載入 Three.js，影響離線使用與交付前提。",
      "evidence": "templates/single-file-creative-coding-skill.md:107；assets/creative-coding-demo/threejs-particle-galaxy.html:135",
      "fix": "改為單檔 HTML、免建置但仍依賴固定版本 CDN；若要求離線自包含，須另外內嵌依賴並驗證。"
    },
    {
      "kind": "fact",
      "claim": "第 1.2 節將 DOM／Canvas 繪字推論為文字與圖解零幻覺。",
      "problem": "繪字 API 只呈現傳入內容，不驗證拼字、架構名稱、API 時序或圖解邏輯，不能據此保證內容正確。",
      "evidence": "https://html.spec.whatwg.org/multipage/canvas.html#drawing-text-to-the-bitmap",
      "fix": "改為文字可由程式明確控制；生成的文字、資料與邏輯仍須查核。"
    },
    {
      "kind": "fact",
      "claim": "第 1.2 節宣稱程式碼視覺具有無限解析度，僅對照片等素材加上例外。",
      "problem": "Canvas 本身是受解析度限制的點陣畫布；即使純程式生成，也不能保證任意放大仍銳利或沒有偽影。",
      "evidence": "https://html.spec.whatwg.org/multipage/canvas.html#the-canvas-element",
      "fix": "區分 SVG 向量縮放、Canvas 點陣尺寸與重新算繪；移除無限解析度及全面消除偽影的保證。"
    },
    {
      "kind": "evidence",
      "claim": "第 0、1.2 節以技術標籤描述原作算繪方式，並據此判斷原作畫面與技術矛盾。",
      "problem": "提示詞檔明確將標籤標為重製所用技術。linearuncle-971663 的重製標籤為 SVG／Web Audio，原始提示詞卻指定 Manim／edge-tts，兩者不能混用。",
      "evidence": "https://raw.githubusercontent.com/yihui-dev/awesome-opus5-5-videos/main/prompts/linearuncle-971663.md",
      "fix": "明確區分原作提示詞要求與 Skillry 重製技術；不得由重製標籤反推原作技術或素材來源。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261018-08",
      "file": "templates/single-file-creative-coding-skill.md",
      "issue": "第 11 行宣稱零依賴，但第 107 行以外部 CDN 載入 Three.js；須修正依賴與離線使用說明。"
    },
    {
      "task": "T-20261018-08",
      "file": "assets/creative-coding-demo/threejs-particle-galaxy.html",
      "issue": "第 144 行將示範描述為零依賴，但第 135 行依賴外部 Three.js CDN；須同步修正文案。"
    }
  ]
}
```
