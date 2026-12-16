# 獨立審查報告：2026-10-31-dvk-lab-70-webgl-shader-hero-sections

- reviewer: codex/gpt-6.1-sol@01a280d6-60b6-78d1-a195-2748751ede04
- content_sha256: e434213dd01434a718047d464471efb286a4edfd88be98c39fcfdfeac8c8b83e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-17
- verdict: changes_requested；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a280d6-60b6-78d1-a195-2748751ede04

---
結論：**changes_requested**。發現 2 項會影響採用的錯誤；三項已完成任務的產出未見沿用這些錯誤。未修改任何檔案。

內容雜湊依 repo 的 `content_hash()` 計算，與派工值一致。

### 1. 原始資料讀完度

**不在本次範圍**。未檢視 Threads 圖片與留言；`source_review` 照抄作者聲明 `full`，不代表本次重新確認。

### 2. 事實查核

官方 README 可確認：專案為 `diiviikk5/Hacktemplates`、收錄 70 款 Hero、提供完整 Hero／背景兩種形式；程式碼採 MIT，參考圖片不在授權範圍。零構建仍可能需要圖檔、HTTP 服務；兩款捲動體驗另載入 CDN 套件。[官方 README](https://github.com/diiviikk5/Hacktemplates#readme)

**Blocking 1：生命週期功能被誤寫為原作保證。**

第 1 節架構圖與第 2.1 節把 context 遺失處理、卸載資源釋放、離屏暫停概括成原作功能。但官方 Vermilion 原始碼沒有 context 遺失監聽、`deleteProgram` 或 `IntersectionObserver`，渲染迴圈持續排程。本 repo 規範第 2、4 節也明確區分：恢復與 Dispose 是本 repo 額外補上的要求。[官方原始碼](https://github.com/diiviikk5/Hacktemplates/blob/main/templates/vermilion/bg.js)、[本 repo 規範](docs/zero-build-shader-hero-sections-spec.md)

建議：把原作已具備、自製範例新增、採用時應補強三者分開；不要保證所有模板都有完整保護。

**Blocking 2：勘誤作品仍出現在有效採用建議。**

第 2.2 節雖標成歷史對照，第 2.3 節仍建議 AI／算力網站選用 `Cyber Swarm`；第 1 節架構圖也沿用已否定的分類。規範第 3.3 節已將該作品列為查無依據，不能繼續作為可選模板。[勘誤與正確名單](docs/zero-build-shader-hero-sections-spec.md)

建議：同步修正第 1、2.3 節與任務說明；使用確實存在的作品，或明標為自製效果構想。

### 3. 證據分級

- **一手已確認**：專案識別、README 宣稱的數量、官方家族、授權邊界與交付方式。
- **二手紀錄**：本 repo 規範記載的全庫文字統計、過往瀏覽器量測。本次沒有重跑，不當成新實測。
- **推算／未查證**：跨裝置穩定 60fps、視覺品質提升、特定 Agent 預覽整合效果。應標為目標或採用建議；其中 60fps 屬次要證據標註問題，不另計退修。

固定版本的多個網頁讀取失敗，因此未重新確認全部 70 款原始碼統計；不將讀取失敗列為筆記錯誤。

### 4. 已完成任務產出

- `T-20261031-04`：已讀 `docs/zero-build-shader-hero-sections-spec.md`。已更正分類、作品名，並區分原作與新增工程要求。
- `T-20261031-05`：已檢視 `assets/shader-hero-demo/index.html`、`tests/test_shader_hero_demo.py`。程式確有資源釋放與 context 重建邏輯；本次未執行瀏覽器測試。
- `T-20261031-06`：已檢視 `templates/zero-build-hero-injector-skill.md`。明標四個模板為自製，並揭露粒子與字元效果的限制。

未發現須列入 `task_impact` 的產出錯誤。下一步由整合者修正筆記上述兩處，再針對差異複審。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 2,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第 1 節架構圖及第 2.1 節將完整 context 遺失處理、卸載資源釋放與離屏暫停列為原作功能。",
      "problem": "官方 Vermilion bg.js 沒有 context 遺失監聽、deleteProgram 或 IntersectionObserver，仍持續排程渲染；本 repo 規範亦將恢復與 Dispose 列為額外工程要求。概括為原作保證會誤導直接採用。",
      "evidence": "https://github.com/diiviikk5/Hacktemplates/blob/main/templates/vermilion/bg.js ; docs/zero-build-shader-hero-sections-spec.md 第 2、4 節",
      "fix": "區分原作既有功能、本 repo 自製範例新增功能與採用時應補強項目；移除所有模板均具完整生命週期保護的描述。"
    },
    {
      "kind": "fact",
      "claim": "第 2.3 節仍推薦 AI／算力網站選用 Cyber Swarm；第 1 節架構圖沿用已勘誤的分類。",
      "problem": "第 2.2 節的歷史對照警語未涵蓋有效採用建議；本 repo 規範已將 Cyber Swarm 列為原作查無依據的作品，讀者仍會被引導尋找不存在於查核名單的模板。",
      "evidence": "docs/zero-build-shader-hero-sections-spec.md 第 3.1 至 3.3 節 ; https://github.com/diiviikk5/Hacktemplates#readme",
      "fix": "同步修正架構圖、採用建議與任務說明，改用官方可確認的作品；自製粒子效果須明標為構想或本 repo 範例。"
    }
  ],
  "task_impact": []
}
```
