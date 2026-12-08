---
id: "2026-12-04-wiselychen-uncensored-ai-blackbox-redteam-eval"
title: "Wisely Chen《無護欄 AI 黑箱紅軍兩小時實錄》評估：白箱／黑箱盲區互補、CQR 證據核對與全端授權驗收補強"
source_url: "https://ai-coding.wiselychen.com/uncensored-ai-red-team-black-box-vibe-coding/"
source_urls:
  - "https://ai-coding.wiselychen.com/uncensored-ai-red-team-black-box-vibe-coding/"
  - "https://skillsllm.com/skill/artex-cc"
  - "https://github.com/sresarehumantoo/ARTEX-CC"
source_platform: "ai-coding.wiselychen.com ＋ SkillsLLM / GitHub"
author: "Wisely Chen / sresarehumantoo"
analyzed_at: "2026-12-04"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; antigravity/gemini-4-neon@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-08"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 1
source_replies: 0
source_review_note: "2026-12-04 已完整讀取 Wisely Chen 文章正文、FAQ Schema、唯一配圖 uncensored-ai-red-team-cover.png（0 則留言），並核對作者 GitHub（thegiive）與 Qwen3.8-27B 清點。2026-12-06 併入原 2026-12-05 SkillsLLM ARTEX-CC 評估筆記（完整讀取 skillsllm.com/skill/artex-cc 全文、0 則評論，並直連 GitHub API 核對 sresarehumantoo/ARTEX-CC：448 stars、184 forks、AGPL-3.0-only）。"
status: done
cluster: 4
cluster_role: "黑箱資安驗收"
short_title: "黑箱紅軍資安評估"
tags:
  - appsec
  - black-box-testing
  - red-team
  - vibe-coding
  - local-llm
  - uncensored
  - qwen
  - security-checklist
---

# Wisely Chen《無護欄 AI 黑箱紅軍兩小時實錄》評估：白箱／黑箱盲區互補、CQR 證據核對與全端授權驗收補強

- **來源連結**：[給一個 URL，不給任何資訊——用無護欄 AI 做黑箱紅軍的兩小時實錄](https://ai-coding.wiselychen.com/uncensored-ai-red-team-black-box-vibe-coding/)（發布時間：`2026-08-29T09:00:00+08:00`；作者：`Wisely Chen`，GitHub：[`thegiive`](https://github.com/thegiive)）
- **分析日期**：`2026-12-04`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md) 與 [`tools/audit_fullstack_security.py`](../tools/audit_fullstack_security.py)
  - [`notes/2026-11-25-openai-php2shell-checker-xampp-hardening.md`](./2026-11-25-openai-php2shell-checker-xampp-hardening.md)（`T-20261125-07`：運行期版本與標頭暴露檢查）
  - [`notes/2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md`](./2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md) 與 [`notes/2026-11-16-darkschen-open-weights-google-drive-backup.md`](./2026-11-16-darkschen-open-weights-google-drive-backup.md)（`Qwen3.8-27B` 無審查權重既有清點）

---

## 0. 原始資料盤點（正文、圖片時間線截圖與留言核對）

- **文章正文與授權立場**：
  - 記錄作者受友站擁有者邀請，在僅提供單一公開 URL（無源碼、無框架文件）條件下，以本機 `RTX 5090 + Qwen3.8-27B huihui 版`（abliterated 無護欄模型）進行約 2 小時的授權黑箱安全模擬考；全篇附授權警語，強調未經授權測試任意網站可能觸法。
- **圖片逐張盤點（`1/1` 張，已下載並視覺判讀）**：
  - **封面圖（`uncensored-ai-red-team-cover.png`）**：實為終端機 CLI 實測截圖（狀態列顯示 `↑876k ↓293k R50M CH99.9% 85.3%/131k (auto)`），補齊了正文刻意略過的具體漏洞類型與模型時間線錯誤：
    1. 四項具體實測動作：`金流實打 (b7c1fe83)`（`~05:00`）、`W25 email XSS`（建商品 `2c0aa505`，`~05:45` / `21:45 UTC`）、`R18 繞過`（建 R18 商品 `c53ea752`，`~06:35` / `22:35 UTC`）、`email 轟炸`（`3 個 bomb email`，`~06:45`）。
    2. **模型時間線幻覺自白**：AI 原先將測試時間錯估為 `8.5 小時` 並列出 `04:54 黑箱報告完成`（早於 `~05:45` 動作），經時間戳核對才修正為 `05:00–07:00`（約 `2` 小時），直接證明測試紀錄必須由人類複核時間戳與證據。
- **留言實查（`0` 則）**：
  - 檢查 Jekyll 頁面 HTML，確認該站未掛載 Disqus／Giscus／Utterances 等留言系統。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Wisely Chen（台灣企業 AI 轉型與地端 LLM 實戰作者）。
- **What**：分享以本機 27B 無護欄模型執行授權黑箱紅軍測試的流程、時間線與對 Vibe Coding 網站的安全警訊。
- **Why**：單純仰賴商用雲端模型在程式碼層做白箱審查，容易漏掉部署後組態、第三方 SaaS 串接與跨步驟業務邏輯問題；且測試過程產生的架構圖與漏洞列表屬敏感資訊，不應送入外部雲端 API。
- **How**：

```text
[白箱（源碼層：Claude / Codex + 靜態檢查）]      [黑箱（部署層：授權 URL + 人機協作）]
  ├── hardcoded secrets / .env / RLS              ├── 前端架構與第三方 SaaS 暴露偵察（約 3 分鐘）
  ├── 不安全依賴與邏輯錯誤                        ├── 未登入端點 / CORS / 錯誤訊息洩漏（約 30 分鐘）
  └── 盲區：部署環境、header、UI 分級繞過         └── 登入與測試金流 / email 轟炸 / Stored XSS（約 90 分鐘）
```

- **When & Where**：上線前／正式滲透測試前的內部模擬驗收，限於**自有或具備明確書面授權**之測試環境；須有真人介入帳號建立、測試刷卡與關鍵動作放行。
- **Key Metrics / Numbers**：單次個案回報前 `3` 分鐘完成前端架構拆解、`30` 分鐘出現前 `2` 個高風險問題、總計約 `2` 小時發現 `10` 個問題與 `2` 個 PoC 留痕；另有外部轉述「`842` 道有害 prompt 拒答率歸零」與截圖紀錄之 `131k` 上下文用量（`85.3%`）。

---

## 2. CQR 論證檢驗（技術案例與數據核對）

- **Claim（核心主張）**：
  1. 即使已用 Claude Code 白箱掃描三到四次（作者另建議以 Codex 交叉掃描），上線後的網站仍可能透過黑箱測試在 2 小時內被發現嚴重的業務邏輯與配置漏洞；因此白箱與黑箱盲區互補、兩者缺一不可。
  2. 授權黑箱測試應使用本機推論（例如 27B 無護欄模型），以避免架構與漏洞日誌外洩至第三方雲端服務。
- **Evidence（個案證據）**：
  - 作者提出單一未具名友站個案的時間軸對照（`3 分鐘` Recon、`30 分鐘` 2 個 finding、`2 小時`合計 10 個問題），並於封面截圖附上 `createdAt` 時間戳與具體問題代號（`W25 email XSS`、`R18 繞過`、`email 轟炸`、`金流實打`）。
- **Reasoning（推論邏輯與局限）**：
  - **可採信部分**：白箱與黑箱「盲區互補」與「測試 log 留存本機不送雲端」在 AppSec 原則上成立；截圖中的四類漏洞（Stored XSS、分級鎖繞過、信件端點缺 Rate Limit、多步驟金流異常）也精準對應 Vibe Coding 產品最常遺漏的部署與業務邏輯層暴露。
  - **局限與存疑點**：(1) 本案屬單一無對照組個案，未揭露目標技術棧與既有白箱掃描實際範圍，無法量化推廣到所有網站；(2) 作者自承無紅軍經驗，且截圖顯示模型輸出曾發生「2 小時誤算成 8.5 小時」的幻覺，反映無護欄模型產出仍高度依賴人工引導與真憑實據覆核；(3) 「842 道 prompt 拒答率歸零」轉引自其前文而非本次實驗量測，且與文內觀察到模型「關鍵步驟猶豫停頓」略有張力。

---

## 3. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - **本機全端安全檢核體系**：[`docs/production-smoke-security-checklist.md`](../docs/production-smoke-security-checklist.md) 搭配 `tools/audit_fullstack_security.py`（體系已涵蓋 `.env`、RLS SQL、Cloudflare `.dev.vars` 腳本白箱掃描與 checklist 人工檢核之 `NEXT_PUBLIC_`、黃金路徑 Smoke Test）以及未結案之 `T-20261125-07`（標頭與 PHP 版本暴露檢查）。
  - **本機模型與運算安全防線**：維護者已在本地完成 `Qwen3.8-27B` 等無審查 GGUF 權重下載與 SHA-256 校驗（詳見 [`2026-11-16`](./2026-11-16-darkschen-open-weights-google-drive-backup.md) 與 [`2026-11-27`](./2026-11-27-darkschen-10-uncensored-local-llms-benchmark.md) 筆記），但主要評估硬體適配與安全性，尚無針對全端產品部署後「防禦性黑箱驗收」的操作邊界規格。
- **落差與採納判斷**：
  - **值得採納（轉為純防禦與授權驗收規格）**：將封面截圖與案例揭示的四類部署後盲區——**未授權 API／UI 分級鎖繞過、發信端點缺少 Rate Limit（轟炸）、跨表單與通知信 Stored XSS、Test Mode 金流／IDOR 異常路徑**——補強進本庫全端上線前驗收規格，作為 `production-smoke-security-checklist.md` 白箱腳本之外的授權黑箱防禦檢查補充。
  - **不採納／嚴格限制**：絕不把文章包裝成對外部未授權網站的自動掃描或攻擊腳本工具；所有驗證僅限維護者自有本機或 Staging 測試環境與 Test Mode 金流，且偵察與異常驗證紀錄不得外傳至雲端 API。

---

## 4. 拆解待辦事項（Action Items）

- [x] **`T-20261204-03`**｜**[優先級：中]** 補充全端部署後「授權黑箱防禦驗證」與自有環境隔離覆蓋矩陣規格 `docs/blackbox-defense-verification-spec.md`（銜接 `production-smoke-security-checklist.md` 與 `T-20261125-07`，承接原 `T-20261205-12` 合併範圍）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\blackbox-defense-verification-spec.md`（收錄於集群 4；僅定義針對維護者自有 `localhost`／Staging 授權環境之防禦性驗收流程，**嚴禁產出針對第三方網站之攻擊腳本、嚴禁將 `artex-cc` 掛入全域 MCP 或安裝系統級 Proxy CA，且實測結果與架構圖禁止外傳外部雲端模型**）
  - **具體做法**：
    1. 針對白箱掃描（`tools/audit_fullstack_security.py`）覆蓋不到的五項部署後盲區，設計可複現的防禦驗收檢查步驟：(a) HTTP 回應標頭與 CORS／詳細錯誤堆疊暴露（對接 `T-20261125-07`）；(b) 未授權端點與 UI 門檻繞過檢查（確認年齡／分級／角色鎖在伺服器端強制執行，而非僅靠前端隱藏）；(c) 寄信／OTP／通知端點濫發防禦（連續觸發下驗證 Rate Limit 與 Turnstile 阻擋生效）；(d) 跨頁面輸入與寄信渲染之 Stored XSS 輸出編碼檢查；(e) Test Mode 金流與多步驟業務邏輯邊界檢查（金額／數量異常與跨帳號 IDOR）。
    2. 制定授權與 OpSec 硬性護欄：開測前紀錄目標範圍與測試帳號、寫入／Test Mode 金流動作採人工逐步確認、要求留存 HTTP 請求與時間戳證據防止 LLM 時間線幻覺，以及明確規範異常日誌僅限本機保存或由本機推論模型整理。
    3. 於 `docs/blackbox-defense-verification-spec.md` 建立「白箱 Repo 稽核（`audit_fullstack_security.py`）vs 部署後授權黑箱驗收」分工對照表，確保不與 `docs/production-smoke-security-checklist.md` 現有條款重複。
    4. （2026-12-06 併入原 `T-20261205-12`；2026-12-08 依審查修正元件職責）唯讀審查 [`sresarehumantoo/ARTEX-CC`](https://github.com/sresarehumantoo/ARTEX-CC)（`448` stars／`184` forks，2026-12-06 查詢；`AGPL-3.0-only`、`71` 個 MCP 工具、PostgreSQL 持久化 `Exploration Graph`＋`Coverage Matrix`／`record_coverage`、`127.0.0.1:8788` `Recording Proxy`、`localhost:9400` Web UI，禁止掛入全域 `~/.claude.json` 與安裝系統級 Proxy CA；亦不採信第三方 `SkillsLLM` `PASSED` 掃描標籤）之 **`egress governor`**（`egress/egress.go`，對目標之流量節流器：token bucket／jitter／並發上限／429-503 退避，由 `ARTEX_NOISE_PROFILE` 控制，預設 `off` 直通）、**`ARTEX_EXEC_EGRESS` executor 防火牆（`api/chat_egress.go` `ExecFirewall`：iptables 限制出站僅放行 loopback／DNS／proxy／allowed prefixes）與 `api/scope.go` scope 管理**、憑證加密、`AGPL-3.0` 授權邊界與 `Coverage Matrix` 設計，萃取「Docker 網路隔離＋白名單出站閘（對應 `ARTEX_EXEC_EGRESS` 與 scope 管理）＋端點覆蓋矩陣與證據綁定回報」範本並明訂嚴禁全域掛載或系統級 Proxy CA。
  - **驗收標準（DoD）**：`docs/blackbox-defense-verification-spec.md` 建立完成，明確涵蓋五大部署後盲區之授權防禦驗證步驟、人工確認／本機 OpSec 護欄、白箱（區分腳本自動掃描與 checklist 人工查）黑箱分工表、`ARTEX-CC` `egress governor`（流量節流）／`ARTEX_EXEC_EGRESS`（iptables 出站白名單）與 `scope` 管理／`AGPL-3.0` 審查結論與端點覆蓋矩陣範本（含 Docker 隔離自測紅線與禁含任何未授權目標攻擊 payload），且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/blackbox-defense-verification-spec.md（含五大部署後盲區驗證、人工/本機 OpSec 護欄、白箱自動化與人工檢核分工表、ARTEX-CC egress governor/ARTEX_EXEC_EGRESS/scope/crypto/coverage/AGPL-3.0 唯讀原始碼審查與 Docker 隔離/覆蓋矩陣範本）；僅唯讀檢閱 ARTEX-CC 原始碼、未掛載 MCP 或安裝系統級 Proxy CA；待 batch verify_inbox 與 unittest 驗證

- [ ] **`T-20261205-12`**｜**[優先級：低]** 唯讀審查 `sresarehumantoo/ARTEX-CC` 之 `egress governor`、憑證加密與 `Coverage Matrix` 設計，整理自有服務授權黑箱自測隔離規範至 `docs/artex-cc-authorized-pentest-eval.md`
  - **狀態**：⚪ 不做（已併入 `T-20261204-03` 統一產出 `docs/blackbox-defense-verification-spec.md`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\artex-cc-authorized-pentest-eval.md`（收錄於集群 3；**僅作唯讀原始碼審查與隔離規範設計，禁止對任何非本機／非自有授權目標執行測試，亦不得將 `artex-cc` 掛入全域 MCP 或安裝系統級 Proxy CA**）
  - **具體做法**：
    1. 唯讀檢視 `sresarehumantoo/ARTEX-CC` 原始碼中的 `egress governor`（如何限制掃描目標網域／IP）、憑證加密與 `Coverage Matrix` / `record_coverage` 資料結構。
    2. 對照 `docs/production-smoke-security-checklist.md`，評估未來針對自有開發專案進行上線前授權自測時，如何用 Docker 網路隔離＋目標白名單限制風險，並將可借鏡的「端點覆蓋矩陣＋證據綁定回報」格式整理至 `docs/artex-cc-authorized-pentest-eval.md`。
  - **驗收標準（DoD）**：`docs/artex-cc-authorized-pentest-eval.md` 建立完成，內含 `egress governor` 與 `AGPL-3.0` 審查結論、Docker 隔離自測紅線與覆蓋矩陣範本，且 `python tools/verify_inbox.py` 驗證通過。
