# 獨立審查報告：2026-11-26-vista-researcher-tw-gemini-notebook-academic-guide

- reviewer: codex/gpt-6.1-sol@01a2234c-d4d2-7870-a52d-30b71c6cde0f
- content_sha256: 55432159201f886e6c0de40e480a1d0f68fac5a61737650c5da6b399269bec4c
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2234c-d4d2-7870-a52d-30b71c6cde0f

---
結論：`changes_requested`，共 2 處更正。審查前後內容雜湊均符合指定值；未修改任何檔案。

### 1. 原始資料讀完度（source）

已讀取[原始簡報](https://deck.researcher.tw/decks/gemini-notebook-research-guide/)可擷取的正文，頁面導覽顯示共 101 頁；未見留言區，實際讀到留言 0 則。

本次未能逐張查看作者圖表與封面，因此 **`source` 不列入完成範圍**。圖片實際檢視數為 0；保留作者的 `full` 聲明，不因審查工具限制下修，也不列為更正。後續須補圖像審查。

### 2. 事實查核（facts）

**更正 1：肺癌研究的統計單位被換成引用筆數。**

筆記將 95% 解釋為「每 20 筆有 1 筆指錯」。原論文的方法定義是：100 個虛構案例中，引用位置適當的**案例比例**，不是逐筆引用的正確率。

建議改為：100 個虛構案例中，95 個案例的引用位置判定適當；完整 TNM 分期判斷正確率為 86%。[原論文 §2 Evaluation、§3 Results](https://arxiv.org/html/2410.10869v1)

其餘主要數字核對結果：

- 更名日期、用戶與組織數、原生程式碼執行功能，有[Google 公告](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)支持。
- 單一來源 500,000 words／本機上傳 200MB，有[官方說明](https://support.google.com/gemininotebook/answer/16269187?hl=en)支持。
- 新聞實驗的 2/15、出錯回答平均 3 個幻覺，與[原論文 §5.1](https://arxiv.org/html/2509.25498v1)一致。
- 57 篇、1,710 格、91.17%、17.7 人時與推估 165.1 人時，與[Samaan 預印本](https://preprints.jmir.org/preprint/107732)一致。
- 三份火星火山學語音摘要皆在結尾出錯，有[匹茲堡大學報導](https://www.pittwire.pitt.edu/features-articles/2026/02/17/ian-flynn-notebooklm-podcasts-agu-perspectives)支持。

額度表已標為 2026 年 9 月歷史基線；本次未取得同期官方快照，不能獨立確認該歷史表。[現行官方頁](https://support.google.com/gemininotebook/answer/17670842?hl=en)已採運算用量制，不宜把舊表當現行規格。

### 3. 證據分級（evidence）

**更正 2：把非官方、未公開介面統稱為未授權端點，證據不足。**

筆記對三套社群工具作出一致的授權判定，但一手文件能確認的是：

- `roomi-fields` 使用未公開內部介面，並有瀏覽器備援。[README](https://github.com/roomi-fields/gemini-notebook-mcp#readme)
- `tmc/nlm` 使用逆向協定。[README](https://github.com/tmc/nlm#readme)
- `PleasePrompto` 主要驅動 Chrome，並已於 2026-09-10 封存。[專案頁](https://github.com/PleasePrompto/notebooklm-mcp)

這些資料不足以確認三者一律屬於「未授權端點」。建議改成「非官方自動化工具，依賴逆向協定或瀏覽器操作；缺乏官方相容性保障」。授權或違約判定若要保留，須另附適用條款與具體依據。

證據等級整理：

- **一手來源已確認**：上述官方規格、研究數字、隱私與 Chat View 限制、專案封存狀態。
- **二手來源／作者經驗**：20 篇後平均化、核心層 8–15 篇、掃描 PDF 靜默失敗；筆記已標明限制。
- **推算／未查證**：歷史額度表，以及三套工具一律未授權的判定。Samaan 的人工工時已正確標為推估。

### 4. 任務影響（task_impact）

本篇只有 `T-20261126-03`，仍未完成，目標為 `templates/academic-reading-prompt.md`；沒有已完成產出需回報。

任務要求補入來源核對紀律，方向不受上述更正推翻。若後續引用肺癌研究，應採案例層級統計。下一步由整合者修正兩處，再補圖像審查。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": 0,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "95% 被解釋為每 20 筆有 1 筆指錯",
      "problem": "原論文以案例為統計單位，並非逐筆引用；此解釋更換了分母。",
      "evidence": "https://arxiv.org/html/2410.10869v1",
      "fix": "改為 100 個虛構案例中，95 個案例的引用位置判定適當；完整 TNM 分期判斷正確率為 86%。"
    },
    {
      "kind": "evidence",
      "claim": "三套社群工具均屬未授權端點",
      "problem": "一手文件支持非官方內部介面、逆向協定或瀏覽器自動化，未能支持三者一律未授權的判定；PleasePrompto 的 README 描述為驅動 Chrome。",
      "evidence": "https://github.com/roomi-fields/gemini-notebook-mcp#readme ; https://github.com/tmc/nlm#readme ; https://github.com/PleasePrompto/notebooklm-mcp",
      "fix": "改為非官方自動化工具，依賴逆向協定或瀏覽器操作，缺乏官方相容性保障；授權判定須另附適用條款與依據。"
    }
  ],
  "task_impact": []
}
```
