# 獨立審查報告：2026-11-29-casper-lu-director-work-claude-hooks-eval

- reviewer: codex/gpt-6.1-sol@01a2265e-da80-7551-ba71-d7dd83e2701b
- content_sha256: 31c28ba203cef93e2f89bf7558b3e08cada08501df4d04d0afbb57c7c34a05cd
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-11-29
- verdict: changes_requested；corrections: 4；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2265e-da80-7551-ba71-d7dd83e2701b

---
結論：`changes_requested`，共 4 處更正。筆記內容雜湊符合指定值；全程唯讀，未執行第三方程式、安裝或修改檔案。

### 1. 原始資料讀完度

不在本次範圍。未查 Facebook、圖片與留言；沿用作者的 `partial`。

### 2. 事實查核

實際核對範圍：提供材料中的固定版本交接文件、交接範本、Claude／Antigravity README，以及本 repo 的驗收解析與結案程式。未核對 Hook 實作與平台執行行為。

**更正 1：交接測試被寫成日常開工門檻。**

筆記第 1 節第 5 點及架構圖，將答題通關描述成每次新對話的開工條件。固定版本範本把它列為**變體發版前的換手測試**：15 題至少答對 14 題；日常接手則先驗證交接資料並依恢復程序處理。

建議區分官方發版測試與本機擬新增的開工限制；T-20261129-02 的 3–5 題須標為自行調整的方案。出處：[固定版本交接範本](https://raw.githubusercontent.com/scottpuppylu/DIRECTOR-WORK/0e9ae223339bce379a8cfc4164503979bb863ff1/templates/DIRECTOR_HANDOFF.md)。

**更正 2：大小檢查與自動注入混為一談。**

筆記聲稱狀態檔在開局自動注入時受位元組上限限制。提供的一手文件只支持：

- 狀態檔需經格式與大小檢查。
- 開局必讀文件鏈連同平台規則段落，合計上限為 24 KB。

這些資料不足以證明所述的自動注入機制。建議分開描述狀態檔檢查與文件鏈上限；自動注入須另附實作證據。出處：[續航規格](https://raw.githubusercontent.com/scottpuppylu/DIRECTOR-WORK/0e9ae223339bce379a8cfc4164503979bb863ff1/docs/06_resume_lossless.md)、[Claude README](https://raw.githubusercontent.com/scottpuppylu/cld-DIRECTOR-WORKER/69f41c986152fb7fd5b39f6179620369e32fa0dc/README.md)。

### 3. 證據分級

**更正 3：跨平台評估漏列輸出遮罩限制。**

筆記將合併輸出遮罩的分派設計推薦給跨平台環境，但 Antigravity README 明列：其 Hook 不支援 `updatedToolOutput`，替代方式是執行前阻擋憑證讀取，以及稽核紀錄遮罩。後者不能直接視為工具輸出替換。

建議在架構與 T-20261129-01 中分列平台能力；官方 README 的防禦設計屬「一手文件已確認」，實際效果仍未驗證。Claude README 亦明示規格閘門是護欄，不能當成安全邊界。出處：[Antigravity README](https://raw.githubusercontent.com/scottpuppylu/agy-DIRECTOR-WORKER/dc81e3fa6106e96e62049380071e681629721bb8/README.md)、[Claude README](https://raw.githubusercontent.com/scottpuppylu/cld-DIRECTOR-WORKER/69f41c986152fb7fd5b39f6179620369e32fa0dc/README.md)。

**更正 4：T-20261129-02 的二選一驗收與結案程式不符。**

實際解析結果：

```text
採納：更新外部 Skill ─┐
                     ├─ 筆記允許二選一
不採納：提交評估文件 ─┘

程式：只擷取 repo 內評估文件路徑
      → 文件不存在就拒絕結案
```

[`DOD_ARTIFACT`](tools/build_index.py:280) 不擷取外部 Skill 路徑，卻會擷取括號內的 `docs/director-work-hooks-eval.md`；[`missing_dod_artifacts`](tools/build_index.py:283) 不解析「或」，[`cmd_complete`](tools/task_cli.py:315) 則先拒絕缺檔的任務。

因此，採納路徑即使完成 Skill 更新與問答實測，仍須有評估文件才能通過這項檢查；反之，文件存在也不代表 Skill 更新或問答實測已完成。

建議把評估文件改為兩條路徑的共同產出，記錄採納決定、Skill 變更證據或不採納理由，以及模擬交接結果。

### 4. 任務與產出檔

兩項任務均未完成，`docs/director-work-hooks-eval.md` 尚不存在；沒有已完成產出需追溯，`task_impact` 為空。

- **T-20261129-01**：產出文件路徑可被正確擷取。安全掃描結果、檢閱內容與採納建議仍須人工驗收；檔案存在不代表內容合格。
- **T-20261129-02**：兩條驗收路徑有上述衝突。模擬交接亦應明定題數、通過門檻、答案分存位置及結果保存位置。

下一步由作者修正筆記與驗收描述，再送審。

```json
{
  "verdict": "changes_requested",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 4,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "第1節第5點及架構圖將交接答題通關描述成新對話開工門檻。",
      "problem": "固定版本範本將15題、至少答對14題列為變體發版前測試，沒有將它列為每次接手的開工條件。",
      "evidence": "https://raw.githubusercontent.com/scottpuppylu/DIRECTOR-WORK/0e9ae223339bce379a8cfc4164503979bb863ff1/templates/DIRECTOR_HANDOFF.md",
      "fix": "區分發版測試與日常接手程序；將3–5題及開工限制標為本機擬議調整。"
    },
    {
      "kind": "evidence",
      "claim": "第1節第5點描述開局自動注入狀態檔的位元組限制。",
      "problem": "提供文件支持狀態檔格式與大小檢查，以及必讀文件鏈24 KB上限，尚不足以確認所述自動注入機制。",
      "evidence": "https://raw.githubusercontent.com/scottpuppylu/DIRECTOR-WORK/0e9ae223339bce379a8cfc4164503979bb863ff1/docs/06_resume_lossless.md ; https://raw.githubusercontent.com/scottpuppylu/cld-DIRECTOR-WORKER/69f41c986152fb7fd5b39f6179620369e32fa0dc/README.md",
      "fix": "分列狀態檔大小檢查與文件鏈上限；自動注入另附實作證據，否則標為未確認。"
    },
    {
      "kind": "evidence",
      "claim": "第1、2節將含工具輸出遮罩的分派設計推薦給跨平台環境，未列平台能力差異。",
      "problem": "Antigravity README明列不支援updatedToolOutput，改用執行前阻擋憑證讀取與稽核紀錄遮罩，不能視為相同的工具輸出替換能力。",
      "evidence": "https://raw.githubusercontent.com/scottpuppylu/agy-DIRECTOR-WORKER/dc81e3fa6106e96e62049380071e681629721bb8/README.md",
      "fix": "分列Claude與Antigravity能力、限制與待驗證項目，避免將文件設計寫成跨平台已驗證效果。"
    },
    {
      "kind": "fact",
      "claim": "T-20261129-02的DoD允許更新外部Skill或提交不採納文件。",
      "problem": "DOD_ARTIFACT只擷取其中的repo文件；missing_dod_artifacts不解析二選一，cmd_complete會在該文件缺少時拒絕結案，也不驗證外部Skill或問答結果。",
      "evidence": "notes/2026-11-29-casper-lu-director-work-claude-hooks-eval.md:106 ; tools/build_index.py:280 ; tools/build_index.py:283 ; tools/task_cli.py:315",
      "fix": "將評估文件列為共同必要產出，再分別要求採納或不採納證據，並明定問答測試的保存位置與通過標準。"
    }
  ],
  "task_impact": []
}
```
