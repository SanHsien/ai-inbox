# 獨立審查報告：2026-12-08-appinn-openssh-post-quantum-mldsa87-eval

- reviewer: codex/gpt-6.1-sol@01a269bc-5c59-7281-9dc9-46c1cb0db612
- content_sha256: d2546668002de7d71257dd7770126aa7785979e7f374745f0f6261347fbe6d2c
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-12
- verdict: changes_requested；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a269bc-5c59-7281-9dc9-46c1cb0db612

---
結論：`changes_requested`，1 項 blocking。已審完 `facts`、`evidence`、`task_impact`；未修改檔案。審查前後內容雜湊均符合指定值。

1. **原始資料讀完度：不在本次範圍**

   保留作者聲明 `partial`。未檢視作者圖片與留言；圖片數填 `0`，留言數填 `-1`。

2. **事實查核**

   - ML-DSA-87／ECDSA P-384 的演算法名稱、憑證類型及提交時預設未啟用，均有[官方提交](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94)支持。
   - ML-DSA 的矩陣維度、安全等級及體積比較符合 [NIST FIPS 204，第 4 節](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf)。
   - 金鑰交換防側錄後解密、簽章處理身分冒充的區別，符合[官方後量子說明](https://www.openssh.org/pq.html)。

3. **證據分級**

   **Blocking：第 55 行的核心實測紀錄與官方版本衝突。** 筆記稱 Git 內附 10.6p1 同時列出新舊四種 ML-DSA-44 名稱；但[官方 10.6 發布說明](https://www.openssh.org/txt/release-10.6)明確說明已移除舊後綴，且[該版本原始碼](https://github.com/openssh/openssh-portable/blob/V_10_6_P1/ssh-mldsa-eddsa.c#L435-L456)只定義兩個新名稱。

   本次未重跑本機程式，不能斷言下游套件沒有修改；但現有筆記缺少能解釋差異的原始輸出與套件來源。應補證據，或更正版本／輸出，不宜繼續當成已確認基準。

   **Minor：** Ubuntu 28.04 普及時間屬[原文章預測](https://www.appinn.com/openssh-post-quantum-mldsa87/)，不是官方發布承諾；歷史本機結果屬作者實測聲明。ECDLP 網站也[明示](https://ecdlp.live/llms-full.txt)，沒有提交解答不代表不存在解法。這些限制宜補註，不另計更正。

4. **任務與產出影響**

   本篇沒有自有任務。已查看承接筆記與已完成的 `T-20261204-01` 產出 `docs/windows-ssh-pqc-assessment.md`。

   該文件第 44 行把 ML-DSA-44 與 ML-DSA-87 一起描述成預設未啟用，混淆兩者狀態。官方 10.6 已啟用 ML-DSA-44；ML-DSA-87 則是後續開發版新增。由整合者修正，本次僅回報。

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
      "claim": "筆記第 55 行將 Git 內附 OpenSSH_10.6p1 的實測結果記為同時包含新舊四種 ML-DSA-44 名稱。",
      "problem": "官方 10.6 發布說明已移除舊 @openssh.com 後綴，該版本原始碼僅定義兩個新名稱。筆記未提供下游修改來源或原始輸出解釋差異，因此核心實測基準尚有版本與證據矛盾。",
      "evidence": "https://www.openssh.org/txt/release-10.6 ; https://github.com/openssh/openssh-portable/blob/V_10_6_P1/ssh-mldsa-eddsa.c#L435-L456",
      "fix": "補上同一執行檔的完整路徑、版本、套件來源及原始查詢輸出；若確為下游修改，明確標示差異，否則更正版本或四筆輸出紀錄。"
    }
  ],
  "task_impact": [
    {
      "task": "T-20261204-01",
      "file": "docs/windows-ssh-pqc-assessment.md",
      "issue": "第 44 行把 ssh-mldsa44-ed25519 與開發版 ssh-mldsa87-p384 一起歸為預設未啟用。官方 10.6 已啟用前者，應分別描述兩者的發布及啟用狀態。依據：https://www.openssh.org/txt/release-10.6"
    }
  ]
}
```
