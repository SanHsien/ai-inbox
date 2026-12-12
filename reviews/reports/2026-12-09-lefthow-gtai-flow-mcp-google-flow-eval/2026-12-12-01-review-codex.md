# 獨立審查報告：2026-12-09-lefthow-gtai-flow-mcp-google-flow-eval

- reviewer: codex/gpt-6.1-sol@01a268b1-72a6-71c1-a8b0-09cec1e0b3bc
- content_sha256: 080b26be0f9a74c932ba9e5d57a3ffc7dcb6121e32ba494e91962066b9f3a290
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a268b1-72a6-71c1-a8b0-09cec1e0b3bc

---
結論：**changes_requested**。有 1 項 blocking 問題：筆記把尚未證實的條款風險寫成確定違約，並以 Meta AI 回覆支撐核心判斷。不導入決議可以保留，但須修正理由的證據強度。

依 repo 入帳規則核對，內容雜湊與派工值一致；未修改任何檔案。

1. **原始資料讀完度：不在本次範圍**

   未查 Threads 圖片、續串與留言；沿用作者聲明 `partial`。圖片數填本次看過的 `0`，留言數填 `-1`。

2. **事實查核**

   - **已確認**：指定 commit 的 README 支持獨立 Chrome Profile、CDP 控制、手動登入，以及開發者尚未在 Windows 實機測試的聲明；預算上限與尾幀接續也有文件依據。[指定版本 README](https://github.com/GTAI-1/flow-mcp/blob/25be19999742534bd3a066202f86e22acac8ddc7/README.md)
   - **已確認**：`package.json` 標示 ISC，並列出 `playwright-core`、`kokoro-js`。[指定版本 package.json](https://github.com/GTAI-1/flow-mcp/blob/25be19999742534bd3a066202f86e22acac8ddc7/package.json)
   - **已確認**：Google 官方說明每日提供 50 點；實際影片數仍取決於模型、秒數與方案，不能把貼文的 7–12 顆當固定保證。[Google Flow 點數說明](https://support.google.com/flow/answer/16526234?hl=en)

   **Blocking：條款結論超出證據。** 第 1 節直接斷言違反條款，但專案 README 只提醒「可能」違反。Google 一般條款禁止違反網頁機器可讀指示的自動存取，並規定特定違規情況可停權；這不足以單獨證明此工具必然違約，也不是已發生封號的證據。[專案風險說明](https://github.com/GTAI-1/flow-mcp/blob/25be19999742534bd3a066202f86e22acac8ddc7/README.md)、[Google 服務條款](https://policies.google.com/terms)

3. **證據分級**

   - **一手來源已確認**：上述文件與套件宣告。
   - **二手來源**：Antigravity 較順暢、影片產量與耗時，屬筆記轉述的個別使用經驗；本次未重新確認留言。
   - **未獨立查證**：歷史 stars／forks、49 檔掃描與 8 項 REVIEW 結果。本次未取得原始掃描紀錄，不據此宣稱安全。
   - **須更正**：第 0 節將 Meta AI 生成回覆放入合規風險證據，並在第 1 節形成確定違約結論。生成回覆不是 Google 官方政策依據，應移除其證據地位。

   Minor：第 1 節提及無頭操作，但 README 明確要求顯示器保持喚醒；應改成有視窗的 Chrome／CDP 自動化。此項不另計 findings。[指定版本 README](https://github.com/GTAI-1/flow-mcp/blob/25be19999742534bd3a066202f86e22acac8ddc7/README.md)

4. **任務與產出影響**

   本篇無任務 ID、無已完成任務，明載歸檔且不建立待辦。已讀交叉參照的 `docs/video-transcript-howto.md`，內容是既有轉寫流程，未依賴本篇的條款判斷；`task_impact` 為空。

下一步：整合者移除 Meta AI 的證據地位，將確定違約改為有來源的風險評估，再針對改動複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 1,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "evidence",
      "claim": "第0節引用Meta AI作為條款風險依據，第1節進一步斷言此工具違反平台自動化條款並具真實封號風險。",
      "problem": "Meta AI生成回覆不是政策證據。專案README只提示可能違反條款；Google一般條款列有自動存取限制與停權條件，但目前證據未建立此工具具體違反哪項適用限制，也未證實相關封號案例。這影響不導入決議的核心理由。",
      "evidence": "notes/2026-12-09-lefthow-gtai-flow-mcp-google-flow-eval.md:50、61；https://github.com/GTAI-1/flow-mcp/blob/25be19999742534bd3a066202f86e22acac8ddc7/README.md；https://policies.google.com/terms",
      "fix": "移除Meta AI回覆的證據地位，改引用專案風險聲明與Google官方條款；將確定違約改為可能涉及條款及帳號限制風險，註明未證實具體違約判定或封號案例。不導入可保留為風險取捨。"
    }
  ],
  "task_impact": []
}
```
