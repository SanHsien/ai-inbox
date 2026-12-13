# 獨立審查報告：2026-12-08-appinn-openssh-post-quantum-mldsa87-eval

- reviewer: codex/gpt-6.1-sol@01a26f9a-821b-7d02-9270-da527e19dd45
- content_sha256: 3891e7b301fbe0c3dbb68050a786c8202e6c53729af8020dccdfa31804d2ca2d
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-13
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a26f9a-821b-7d02-9270-da527e19dd45

---
結論：`pass`。前次退修點與任務產出影響均已修正，無 blocking 問題。僅核對退修項目與修改處，未修改檔案；內容雜湊符合指定值。

1. **原始資料讀完度：不在本次範圍。** 保留作者聲明 `partial`；本次未檢視圖片與留言，分別填 `0`、`-1`。

2. **事實查核：通過。** 本機紀錄已更正為兩筆無舊後綴的名稱，符合 [10.6 版本原始碼](https://github.com/openssh/openssh-portable/blob/V_10_6_P1/ssh-mldsa-eddsa.c#L435-L456)與[官方發布說明](https://www.openssh.org/txt/release-10.6)。ML-DSA-87 的開發版、預設未啟用狀態也符合[官方提交](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94)。

3. **證據分級：通過。** 筆記已補執行檔路徑、套件來源、版本、查詢指令及兩筆輸出，並說明先前混入文章配圖名稱。本機結果仍屬作者實測聲明，本次未重跑；Ubuntu 普及時間已標為媒體預估，ECDLP 也補上[無提交解答不代表不存在解法](https://ecdlp.live/llms-full.txt)的限制。

4. **任務與產出影響：通過。** 本篇無自有任務。已查看承接的 `T-20261204-01` 產出 `docs/windows-ssh-pqc-assessment.md`：第 44 行已分開說明 ML-DSA-44 在 10.6 啟用、ML-DSA-87 後續合入且預設未啟用，前次問題已消除。

下一步可由整合者入帳本次複審。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [],
  "task_impact": []
}
```
