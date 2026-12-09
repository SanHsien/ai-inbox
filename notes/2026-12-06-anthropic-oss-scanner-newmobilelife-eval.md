---
id: "2026-12-06-anthropic-oss-scanner-newmobilelife-eval"
title: "Anthropic OSS Scanner 開源免費漏洞掃描服務與一手文件查證：零人工分流、離線 Docker 沙盒與 threat_model.md 契約"
source_url: "https://www.newmobilelife.com/2026/10/09/anthropic-launches-oss-scanner/"
primary_source_url: "https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source"
secondary_doc_url: "https://red.anthropic.com/oss-scanner/"
github_repo: "https://github.com/anthropics/oss-scanner"
source_platform: "流動日報 (Doris) ＋ Anthropic 一手公告與 red.anthropic.com 規格頁"
author: "Doris（流動日報）；Anthropic Frontier Red Team & Safeguards Research"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 1
source_replies: 0
source_review_note: "2026-12-06 已完整讀取流動日報原文（2026-10-09，無留言區）與 1/1 張本文首圖（Anthopic-Claude-800x500.jpg）；並抓取核對 Anthropic 一手公告（launching-opt-in-vuln-finding-service-for-open-source）、red.anthropic.com/oss-scanner/ 完整 FAQ 與 anthropics/oss-scanner GitHub 倉庫即時數據（1,917 stars、projects/ 共 555 個已註冊開源專案）。"
status: done
cluster: 2
cluster_role: "開源AI漏洞掃描"
short_title: "Anthropic OSS Scanner評估"
tags:
  - oss-scanner
  - anthropic
  - claude-mythos
  - vulnerability-scanning
  - open-source-security
  - threat-model
  - sandbox
---

# Anthropic OSS Scanner 開源免費漏洞掃描服務與一手文件查證：零人工分流、離線 Docker 沙盒與 threat_model.md 契約

- **二手報導來源**：[流動日報《Anthropic 推出 OSS Scanner 免費為開源項目掃描漏洞》](https://www.newmobilelife.com/2026/10/09/anthropic-launches-oss-scanner/)（`2026-10-09`，作者：`Doris`，無留言區）
- **一手官方公告與規格（`2026-12-06` 核對）**：
  - [Anthropic Research《An opt-in vulnerability-finding service for open-source software》](https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source)
  - [OSS Scanner 服務與 FAQ 規格頁](https://red.anthropic.com/oss-scanner/)（`2026-10-08` 上線、`2026-10-13` 增補資格與作用域驗證說明）
  - GitHub 報名倉庫：[`anthropics/oss-scanner`](https://github.com/anthropics/oss-scanner)（`2026-12-06` GitHub API 實查：**`1,917` stars**、`projects/` 目錄已收錄 **`555`** 個專案，涵蓋 `actix-web`、`airflow`、`3x-ui` 等）
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-15-claude-mythos-cyber-verification-program.md`](./2026-11-15-claude-mythos-cyber-verification-program.md)（Claude Mythos 與 Cyber Verification Program 防禦存取資格）
  - [`docs/claude-bughunter-security-audit.md`](../docs/claude-bughunter-security-audit.md)（本地程式碼漏洞檢索樣式與自我否決清單安全借鏡）
  - [`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md)（既有部署前安全檢查規範）

---

## 0. 原始資料盤點（報導摘要 vs 一手研究公告與架構契約）

- **流動日報報導與圖片盤點（`1/1` 張配圖、`0` 則留言）**：
  - 圖 1 為 Claude 品牌字標首圖；正文摘要 Anthropic 推出自願加入（opt-in）的免費開源漏洞掃描服務 **OSS Scanner**，報告全由 Claude Mythos 等最強模型自動生成而不經人工審查／分流，並點出先前 Linux「Copy Fail」漏洞及 Linus Torvalds、Google 面對大量 AI 錯誤漏洞報告的消化壓力。
- **一手官方公告揭露之關鍵背景與實測數據（流動日報未展開之核心細節）**：
  1. **人類分流瓶頸催生 Fast-Track**：過去 6 個月 Anthropic 以最新模型在重點開源專案發現逾 **`29,000`** 個候選漏洞，但人工僅能審查並分流約 **`6,000`** 個；多位維護者收到首批報告後主動要求直接寄送全部未經驗證報告與候選修補（累計已寄出近 **`5,000`** 份）。在 `CyberGym` 學術找漏基準測試上，LLM 的檢出率已從去年初 `< 20%` 升至今年 `> 85%`。
  2. **Early Validation 盲審準確率（48 專案 97 則 High/Critical 報告）**：交由負責 CVD 審查的專業滲透測試員複檢，其中 **`85` 則（`88%`）** 符合協調揭露（CVD）門檻、**`11` 則**為真實存在但與已知／同批重複、僅 **`1` 則（約 `1%`）** 為無效誤報（false positive）；少數維護者回報嚴重度分級偏高或模型誤解專案威脅模型。
  3. **早期試點維護者實務回饋**：
     - **PostgreSQL（Noah Misch）**：高比例發現實質缺陷，部分附帶幾乎可直接套用的修補，得以在 GA 發布前修復。
     - **OpenSSL（Anton Arapov）**：報告附帶真實可重現 exploit 時工程師能立即驗證。
     - **wolfSSL（Todd Ouska）**：收到 `74` 份報告僅 `2` 份無效，其中 **`5` 項成為正式 CVE**。
     - **curl（Daniel Stenberg）**：協助發現多個可修復缺陷，包含近年 curl 最嚴重的漏洞之一；HotCRP（Eddie Kohler）肯定其理解複雜權限模型與優先排序。

---

## 1. OSS Scanner 架構契約與安全設計剖析（5W1H 初篩）

- **Who / What**：Anthropic Frontier Red Team 與 Safeguards Research 合作推出，定位類似 Google `OSS-Fuzz`，但由 LLM 進行定期深層漏洞掃描；商業企業版對應產品為 **Claude Security**，OSS Scanner 則由 Anthropic 全額吸收實驗性高 Token harness 成本並免費服務高關鍵度開源專案（同時搭配 `Claude for OSS` 提供免費 `Claude Max 20x` 修復協助與 `Cyber Verification Program`）。
- **How（標準化註冊與離線沙盒執行鏈路）**：

```text
維護者開 PR 至 anthropics/oss-scanner (projects/<project>/project.yaml + Dockerfile)
   │
   ├─► 人工身分核驗：核對維護者帳號與 SECURITY.md 安全聯絡信箱（防他人冒名收漏洞）
   ├─► 人工範圍核驗：審查 Dockerfile 僅建置目標專案（每次 Dockerfile 變更皆重審）
   │
   ▼ 建置階段（允許連網下載依賴，建議內含測試通過驗證）
[硬化離線沙盒 Container：徹底關閉網路連線]
   │  └─ 讀取可選 .oss-scanner/threat_model.md（定義範圍、對抗輸入、嚴重度分級與補丁風格）
   │  └─ 執行深層掃描 Agents（複核 Bug ＋ 根因定位/二分法 ＋ 產生候選 Patch ＋ PoC Reproducer）
   │
   ▼ 自動依賴過濾：驗證漏洞位於目標專案自身程式碼（排除第三方依賴誤報）
[加密寄送給主聯絡信箱（若 project.yaml 含 pgp 公鑰則 GPG 加密且不副本抄送）]
```

- **Why（重要治理規則）**：
  - **不套用 90 天強制公開倒數**：因為未經人工驗證可能含誤報，Anthropic 明文承諾不對未驗證的 OSS Scanner 報告啟動 90 天公開期限（僅當未來人工透過 CVD 驗證通知後才起算 90 天）。
  - **單檔控制重開與退出**：在 `project.yaml` 設 `disabled: true` 即可隨時暫停，刪除目錄即完全退出並退回標準人工 CVD 流程。

---

## 2. 與本專案現有架構的對照與啟發

- **與本庫資安規格之連結與差異**：
  1. 本庫目前 [`docs/claude-bughunter-security-audit.md`](../docs/claude-bughunter-security-audit.md) 處理的是「從第三方攻防技能抽取靜態 grep 樣式＋回報前自我否決清單」，尚缺少針對「自動化 AI 安全掃描器本身」的**運行期範圍控制與噪音治理契約**。
  2. Anthropic 在 OSS Scanner 設計了三層可遷移至自有專案與本地審查代理的精準機制：
     - **建置連網、掃描完全斷網（Build-Online, Scan-Offline）**：透過專案自帶 `Dockerfile` 先裝妥依賴與測項，執行 AI 審查 Agent 前完全切除網路出口，兼顧依賴完備與零外洩／零誤觸外部主機。
     - **人類可讀的 `.oss-scanner/threat_model.md` 契約**：不規定死板 YAML，讓維護者以白話寫清「什麼算安全邊界內／外、哪些輸入視為不可信、嚴重度如何認定、PoC 與 patch 要最小展示還是可直接合併」，直接治癒 AI 掃描器最常被維護者詬病的「誤解威脅模型與嚴重度灌水」。
     - **「附自包含 Reproducer＋依賴歸屬過濾」門檻**：要求每份報告具備可重現輸入與根因定位，並過濾第三方依賴自身漏洞，避免維護者被不可重現或無權修補的噪音淹沒。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261206-06`**｜**[優先級：低]** 萃取 Anthropic OSS Scanner 之離線 `Dockerfile` 沙盒隔離、`.oss-scanner/threat_model.md` 威脅邊界契約與依賴過濾規範，產出 `docs/oss-scanner-threat-model-and-sandbox-patterns.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\oss-scanner-threat-model-and-sandbox-patterns.md`（收錄於集群 2；僅沉澱防禦性架構規格與 `threat_model.md` 範本設計，不報名外部服務亦不將本機私有專案提交至外部掃描器）
  - **具體做法**：
    1. 彙整 Anthropic OSS Scanner 的兩段式沙盒（建置聯網預裝＋掃描斷網運行）、維護者身分／範圍雙重人工閘門，以及不強制 90 天揭露的未分流報告處理原則。
    2. 設計一份可直接放進維護者既有開源或內部儲存庫的 `.oss-scanner/threat_model.md` 與本地 AI 程式碼審計 Prompt 邊界範本（明確區分對抗輸入面、排除第三方依賴與 PoC 必備欄位）。
  - **驗收標準（DoD）**：完成 `docs/oss-scanner-threat-model-and-sandbox-patterns.md`（含標準範本與邊界檢查清單），並通過 `python tools/verify_inbox.py`。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：docs/oss-scanner-threat-model-and-sandbox-patterns.md
