# 獨立審查報告：2026-12-06-anthropic-oss-scanner-newmobilelife-eval

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 4e61684c64c49096a90977099e8bdc5ecd19a9d726f1cb522e3d7f375e23db33
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-09
- verdict: pass；corrections: 0；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查：2026-12-06-anthropic-oss-scanner-newmobilelife-eval

- 審查日期：2026-12-09
- 範圍：facts, evidence, task_impact
- 內容雜湊：以 `tools/review_ledger.py` 的 `analysis_text` 計算，結果為 `4e61684c…db33`，與派工一致。

結論：`pass`，更正 0 處（4 項 minor 寫在正文）。

## 1. 原始資料讀完度

不在本次範圍。沿用作者聲明 `full`。

## 2. 事實查核：通過

一手公告：https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source （2026-10-08）
- 以下數字逐項相符：逾 29,000 候選漏洞、約 6,000 經人工分流、近 5,000 份未驗證報告、CyberGym 從低於 20% 升到高於 85%；早期驗證涵蓋 48 個專案、97 則 critical／high，其中 85 則（88%）達 CVD 門檻、11 則真實但重複、1 則誤報。
- 以下維護者回饋都與原文一致：PostgreSQL（Noah Misch）、OpenSSL（Anton Arapov，提到附真實 exploit 的報告對工程師而言幾乎等於完工）、wolfSSL（Todd Ouska：74 份報告中 2 份無效、5 個成為 CVE）、curl（Daniel Stenberg：近幾年最嚴重的 curl 漏洞之一）、HotCRP（Eddie Kohler）。
- Claude Mythos、Claude Security（企業用掃描與修補產品）、Claude for OSS 提供免費 Max 20x、Cyber Verification Program、受 OSS-Fuzz 啟發：都有出處。

規格頁：https://red.anthropic.com/oss-scanner/
- 以下內容與筆記相符：
  - 2026-10-08 上線，2026-10-13 增補資格與作用範圍說明。
  - 由 Frontier Red Team 與 Safeguards Research 合作。
  - 經 PR 新增 `projects/<project>/project.yaml`，並附 Dockerfile。
  - 人工核對身分（SECURITY.md 安全聯絡人）與 Dockerfile 範圍，Dockerfile 每次變更都重審。
  - 建置階段可連網，掃描在硬化沙盒內完全斷網。
  - 選用 `.oss-scanner/threat_model.md`，沒有固定格式，內容可涵蓋範圍、對抗性輸入、嚴重度、patch 風格、PoC。
  - 自動檢查漏洞屬於目標專案本身，不屬於依賴。
  - 設 `pgp` 就加密，而且不加 CC。
  - 未驗證報告不套用 90 天揭露期，人工驗證通知後才可能起算 90 天。
  - `disabled: true` 暫停；刪除目錄即退出，之後只收標準 CVD 報告。

GitHub API（2026-12-09）：`anthropics/oss-scanner` 現有 1,934 stars，`projects/` 下有 572 項，含 `actix-web`、`airflow`、`3x-ui`。筆記寫的 1,917 與 555 是 2026-12-06 的快照，與現況的差距屬正常成長。

Minor（不計入更正）：
- M1：流程圖寫「根因定位/二分法」。規格頁只提到 root cause analysis，沒提到 bisect／二分法。建議刪掉「二分法」。
- M2：第 1 段寫 Anthropic「全額吸收實驗性高 Token harness 成本」。一手公告只說對符合資格的專案免費，沒有提到 token 成本。建議改成「免費提供」，或標明這是推論。
- M3：筆記把 Claude Security 稱為「商業企業版對應產品」。公告只把它描述成給企業的一般可用掃描與修補產品，沒有「對應版本」的說法。這是語氣差異，影響很小。
- M4：作者欄把一手公告的作者寫成「Frontier Red Team & Safeguards Research」。研究公告頁只提 Frontier Red Team，兩個團隊合作的說法出自規格頁。這是出處歸屬的小瑕疵。

## 3. 證據分級：通過

- 筆記清楚區分二手報導（流動日報）與一手公告／規格頁，核心數字與機制都指向一手來源，經複核成立。
- 上述 M2 屬推算寫成事實語氣，但不影響待辦，列為 minor。

## 4. 任務與產出影響：通過

- `T-20261206-06`：尚未完成。目標檔 `docs/oss-scanner-threat-model-and-sandbox-patterns.md` 在審查 repo 與 `C:\GitHub\ai-inbox\docs` 都不存在。
- 任務前提已核實成立：建置連網、掃描斷網；`threat_model.md` 的內容範圍；依賴過濾；身分與範圍人工閘門；未驗證報告不套用 90 天揭露。實作時注意 M1，不要把「二分法」寫進規格。

```json
{"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 0, "scope": ["facts", "evidence", "task_impact"], "findings": [], "task_impact": []}
```
