# 獨立審查報告：2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: ea111989010a5ccb9744f38685a3f2cc855c96811b2d0af6ee9cf4735b72153e
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-09
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# ai-inbox 獨立複審報告｜Windows SSH PQC 評估＋九大廠聯合聲明四層健檢

**結論：通過（`pass`），阻擋問題 0 項，另有 2 項 minor。**

- 入帳雜湊（`review_ledger.analysis_text`）：`ea111989010a5ccb9744f38685a3f2cc855c96811b2d0af6ee9cf4735b72153e`，與派工一致。
- 未修改任何檔案。

## 複審範圍說明

前次報告 `reviews/reports/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval/2026-12-05-03-review-codex.md` 給 `pass`，對應的雜湊是 `98ebd460…`。我實算過，commit `bc56991` 和 `8e206f2~1` 的筆記雜湊都是這個值，所以前次通過的版本就是整併前的版本。

之後只有 commit `8e206f2`（2026-12-06）改過這篇。它把原獨立筆記 `2026-12-05-lee-cho-hsuan-4-layer-pqc-audit-eval` 併進來，改了這些地方：

- frontmatter：title、source_urls、author、source_replies 等欄位
- 新增任務 `T-20261205-16`，狀態標為「不做，已併入 `T-20261125-07`」
- 新增第 3 節「九大廠 PQC 聯合聲明與四層加密健檢」

本輪只審這些整併進來的內容。前次已審過的 SSH 部分沒有變動，沿用前次結論。

## 1. 原始資料讀完度（`source`）

不在本次範圍。沿用作者聲明 `full`。我沒有讀併入的 Facebook 貼文與留言。

## 2. 事實查核（`facts`，新增第 3 節）

| 主張 | 一手來源 | 結果 |
|---|---|---|
| 2026-12-02 發布，九家聯署：Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI、Oracle | https://www.anthropic.com/news/joint-statement-post-quantum-cryptography | 日期與九家名單都相符 |
| ONCD／NSA／CISA 發布指引 | https://therecord.media/CISA-ONCD-NSA-CRYPTOGRAPHY-WARNINGS-QUANTUM-RESISTANCE-GUIDANCE ：聯合聲明由 NSA、CISA、Office of the National Cyber Director 發布 | 相符 |
| EO 14412，目標年份為 2030（金鑰交換）、2031（簽章） | https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks 、https://www.whitehouse.gov/wp-content/uploads/2026/06/eo-14412.pdf ；The Record 也寫 key 2030、signatures 2031 | 相符 |
| 背景動機：AI 進展加上 Harvest Now, Decrypt Later | The Record 引述政府機關提到 AI 公司「recent discoveries」，NSA 也提到對手「already collecting」加密資料 | 相符（這是政府指引的說法，不是企業聲明本文的說法，見 minor 2） |
| GCP SSL policy 有 post-quantum key exchange `ENABLED` 選項 | https://docs.cloud.google.com/load-balancing/docs/ssl-policies-concepts 、https://docs.cloud.google.com/load-balancing/docs/post-quantum-tls | 相符 |
| OpenSSH 10.0+ 與 OpenSSL 3.5 支援混合式 PQ | 已落地的 `docs/production-smoke-security-checklist.md` §8 引用了 https://www.openssh.org/txt/release-10.0 與 OpenSSL 3.5 NEWS | 相符 |

## 3. 證據分級（`evidence`）

- **一手來源已確認**：聯署名單、日期、EO 編號與年份、GCP 設定、OpenSSH／OpenSSL 版本門檻。
- **二手來源**：四層健檢的架構，以及「AWS 避免退回 2016 舊政策」等操作建議，來自李卓軒 Facebook 貼文。這是整併段落，來源已在段首標明。

**Minor 1（不計入 corrections）**：「Cloudflare 回源僅約 15% 啟用」寫成事實語氣，沒有附出處。Cloudflare 官方文章 https://blog.cloudflare.com/automatic-key-exchange-for-origins/ 的數字是「回源支援 PQ 從 0.5% 成長到 12.8%」，屬於有日期的快照。即時數據要看 Radar 的 origin 圖（https://blog.cloudflare.com/radar-origin-pq-key-transparency-aspa/ ）。建議改成「貼文稱約 15%；Cloudflare 官方曾公布 12.8%，以 Radar 即時數據為準」。這個數字沒有進入任何產出檔，不影響任務，所以不列為阻擋。

**Minor 2**：「AI 數學求解進展」是 ONCD／NSA／CISA 指引的說法，見 The Record 的報導。企業聯合聲明本文沒有提到動機。另外，The Record 列的聯署企業只有 8 家（沒有 Meta），以 Anthropic 一手頁面的 9 家為準，所以筆記的寫法正確。建議把「定調…」一句的主詞改成政府指引。

## 4. 已完成任務的產出檔（`task_impact`）

- `T-20261205-16`：已標為不做，內容併入 `T-20261125-07`。產出檔 `docs/production-smoke-security-checklist.md` 已有 §8「後量子密碼（PQC）四層唯讀健檢」（第 127 行起）。§8 引用 OpenSSH 10.0 與 OpenSSL 3.5 的一手發行說明，沒有引用「約 15%」這個數字，也沒有建立在錯誤前提上。**沒有受影響的地方。**
- `T-20261204-01`：README 第 56 行仍標為未做，`docs/windows-ssh-pqc-assessment.md` 不存在。沒有已完成的產出受影響。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
