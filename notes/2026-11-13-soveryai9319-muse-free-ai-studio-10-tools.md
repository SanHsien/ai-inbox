---
id: "2026-11-13-soveryai9319-muse-free-ai-studio-10-tools"
title: "Muse 指揮 10 個免費工具組 AI 工作室：Kaggle/Simular/OpenRouter 等零成本架構"
source_url: "https://www.threads.com/share/BAexxbxxvd"
source_platform: "threads"
author: "@soveryai9319"
analyzed_at: "2026-11-13"
analyzed_by: "antigravity"
written_by: "legacy/unknown@pre-review; codex/gpt-6.2-sol@01a28202-a19e-7d60-872d-90a245d135aa"
revised_at: 2026-12-17
status: archived
cluster: 3
cluster_role: "免費算力整合"
short_title: "Muse指揮10免費工具"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 0
source_replies: 35
tags:
  - muse
  - free-tier
  - kaggle
  - github-actions
  - simular-box
  - openrouter
  - cloudflare
  - supabase
  - google-colab
  - sakupa
  - zero-cost
  - ai-studio
---

# Muse 指揮 10 個免費工具組 AI 工作室：Kaggle/Simular/OpenRouter 等零成本架構

- **來源連結**：[Threads 貼文：@soveryai9319](https://www.threads.com/share/BAexxbxxvd)
- **發布平台 / 作者**：`threads` / `@soveryai9319`
- **分析日期**：`2026-11-13`
- **當前狀態**：`⚪ 不做 (Archived)`

---

## 0. 原始資料盤點

> 2026-11-16 以未登入瀏覽器重看原貼文（發文日 2026-11-09），讀到 9 則回覆。2026-11-17 以登入狀態補讀（85 讚、40 則回覆、232 次分享）：熱門、最新兩種排序都捲到底、子回覆都點開，共讀到 35 則；剩下 5 則平台不顯示。

- **作者圖片**：無。貼文是純文字清單，沒有圖、沒有影片，也沒有任何成果截圖或架構圖。
- **作者留言補充**：無。讀到的 35 則回覆裡沒有作者本人的回覆，也沒有補連結或設定細節。
- **網友留言重點**：
  - 35 則裡有 32 則是在貼或換**邀請碼**：其中 12 則是同一個帳號（mingming1514）逐一回覆別人的貼碼留言、貼上自己的碼；4 則附的是 App「邀請朋友」頁的截圖。話術是「加入後 48 小時內兌換，雙方各得 10 億代幣」。登入補讀後確認這些都是 **Muse 自己的邀請碼**（截圖是 Muse App 的邀請頁，有人附 `muse.ai/join`）。邀請碼本身不抄進筆記。
  - **reindeer.ainote**：OpenRouter 上好的模型都要付費。這與本筆記對 `:free` 模型每日 50 次上限的整理一致。
  - **nix.0910**：清單裡有兩個服務沒用過（接著也是貼碼）。
  - **whistleblower.ai**：建議改用 Oracle 的 A1 Flex（Oracle Cloud 免費方案的 ARM 主機；額度未另查）。其餘 1 則是「Super」之類的短句。
  - 沒有任何人回報照這套架構實際跑起來的結果。
- **對分析的影響**：
  - **這篇更像導流貼文，不是實作分享**：沒有圖、沒有作者補充、沒有實測回報，留言區大半是邀請碼互換。原稿「概念紮實、可複製的低成本架構」的評語缺乏依據——貼文只有工具清單與三步驟口號，沒有任何一步的設定方法。評估結論已補上這點，評分維持 2/5。
  - 各服務的免費額度數字（Kaggle 每週 30 小時、Workers 每日 10 萬次等）不是貼文寫的，是建檔時另外查的；原稿表頭寫「工具清單（貼文原文）」會讓人誤以為額度出自貼文，已改表頭說明。貼文原文對每個工具只有一句用途。
  - 2026-11-16 當輪未查到 Cloady，留言也未說明；2026-12-17 已找到[官方文件](https://cloady.com/docs)與[服務條款](https://cloady.com/terms)，確認為 NeptoLab LLC 營運的託管平台，撤回名稱筆誤推測及據此扣分的理由。
  - **2026-11-17 登入補讀後，「導流貼文」的判斷更確定**：留言區約九成是 Muse 邀請碼互換，貼文的實際效果是替 Muse 拉新用戶（邀請雙方都拿代幣）。沒有新的技術資訊，評分與處置不變。
  - 結論與處置不變（歸檔、不採用 token 集中給第三方 Agent 的做法、不衍生任務）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：貼文作者 @soveryai9319（凡森）；涉及 10 個第三方免費服務。
- **What**：讓 Muse Agent 統一指揮 10 個免費工具，組成零成本 AI 工作室。
- **Why**：以免費額度拼出算力、資料庫、部署與排程。
- **How**：Muse 規劃部署與排程，各服務帳號授權交給 Muse（見下方架構圖）。
- **When & Where**：個人實驗與低流量專案；各服務額度以官方定價頁為準。
- **Key Metrics / Numbers**：工具用途出自貼文，額度另查；2026-12-17 補正 Simular、Supabase 與 Cloady，歷史方案未重建。

### 摘要原文

**@soveryai9319（凡森）** 分享一套「讓 Muse Agent 統一指揮 10 個免費工具」的零成本 AI 工作室架構。
核心思路：先把每個免費服務的帳號與 token 收攏給 Muse（**與本庫「絕對零機密」原則衝突**：AGENTS.md 第 4 節第 2 條規範機密不得寫入 repo，本作法雖非寫入 repo，但把 10 個服務的 token 集中交給單一第三方 Agent，風險同源），再讓 Muse 自動規劃部署、排程任務、排錯，人只需要負責帳號授權確認。

工具清單（工具名稱與用途出自貼文；「免費額度重點」一欄是建檔時另查的，貼文沒有寫額度數字）：

| # | 工具 | 用途 | 免費額度重點 |
|---|------|------|------------|
| 1 | Kaggle | GPU 算力 | 雙 T4 GPU，每週 30 小時 |
| 2 | GitHub Actions | 自動任務排程 | 2,000 分鐘/月（公開 repo 無限） |
| 3 | Simular Box | AI 雲端電腦 | 一次性共 5,000 credits、各批有效 90 天，4vCPU/8GB RAM；免費方案運作扣點，非每日補充（[官方計費](https://box.simular.ai/docs/pricing.md)，2026-12-17） |
| 4 | Cloady | 免費容器 | 限定地區的免費層或一個月試用；有資源與月用量限制（見下方官方來源） |
| 5 | Supabase | 資料庫 | 2 個活躍專案、500MB PostgreSQL、1GB 檔案儲存；50MB 為單檔上傳限制（2026-12-17） |
| 6 | OpenRouter | 模型 API | `:free` 模型 50 req/day（付 $10 升至 1,000） |
| 7 | Cloudflare Workers | 輕量服務部署 | 100,000 req/day，10ms CPU |
| 8 | Google Colab | GPU 算力 | T4 GPU 免費（有使用時間上限） |
| 9 | Cloudflare R2 | 物件儲存 | 10GB 免費，Class A 100萬次/月 |
| 10 | Sakupa | 靜態網站 | 30 天免費預覽，MCP Server 部署 |

---

## 技術架構深挖

### 整體架構圖（貼文構想，未驗證十項服務整合）

```
Muse Agent（統一指揮）
       │
       ├── 算力層
       │     ├── Kaggle（雙 T4 GPU，模型訓練/推論）
       │     ├── Google Colab（T4，快速實驗）
       │     └── Simular Box（雲端 VM，Agent 自主執行環境）
       │
       ├── 自動化層
       │     └── GitHub Actions（排程任務、CI/CD、webhook）
       │
       ├── 模型 API 層
       │     └── OpenRouter（:free 模型路由，零成本 LLM 調用）
       │
       ├── 後端服務層
       │     ├── Cloady（應用程式與容器託管，免費有條件）
       │     └── Cloudflare Workers（邊緣計算，輕量 API）
       │
       ├── 資料層
       │     ├── Supabase（PostgreSQL + 實時 DB）
       │     └── Cloudflare R2（物件儲存，S3 相容）
       │
       └── 前端/靜態層
             └── Sakupa（MCP Server，AI 聊天 → 一鍵部署靜態站）
```

### 各工具深挖

**Kaggle（雙 T4 GPU）**
- 免費條件：需手機號驗證，每週 30 小時 GPU 配額
- 適合：批次推論、Fine-tuning、Notebook 式任務
- 限制：單次 session 最長 12 小時，不支援持久後台服務

**GitHub Actions（自動任務）**
- 公開 repo：無限分鐘；私有 repo：2,000 分鐘/月
- 適合：Cron job、模型推論觸發、資料同步
- Muse 整合點：透過 workflow dispatch 或 schedule 觸發 Muse 任務

**Simular Box（AI 雲端電腦）**
- 官網：https://box.simular.ai
- 規格：4 vCPU / 8GB RAM / 40GB disk，Ubuntu + 瀏覽器 + terminal
- 免費（2026-12-17）：[官方計費文件](https://box.simular.ai/docs/pricing.md)列一次性先給 3,000 credits、首次 AI 呼叫再給 2,000，各批有效 90 天；不是每日補充。免費方案電腦運作會扣點，耗盡須儲值或選付費方案，不能由初始額度推論長期零成本。未取得 2026-11-13 的歷史方案；無需信用卡與 workspace 保存條件未另查。
- 兼容：Claude / ChatGPT / Cursor / Codex（MCP 相容）
- **Muse 整合重點**：Simular Box 是 Muse 的「身體」，Agent 在此自主執行任務

**Cloady（應用程式與容器託管）**
- 歷史紀錄：2026-11-13 建檔及 11-16 補讀時未找到資料；這不是名稱有誤或服務不可信的證據，撤回筆誤推測及據此替換服務的建議。
- 2026-12-17 查核：[官方文件](https://cloady.com/docs)及[服務條款](https://cloady.com/terms)確認營運者為 NeptoLab LLC。
- [免費層與試用](https://cloady.com/docs/free-tier)限指定地區；免費層有資源、每月用量及閒置限制，試用為一個月。應以部署頁顯示的方案判斷，不能概括為無條件免費。未重建筆記日期的方案。

**Supabase（資料庫）**
- 免費層（2026-12-17 查[官方定價](https://supabase.com/pricing)）：2 個活躍專案，500MB PostgreSQL 資料庫、1GB 檔案儲存總量、單檔上傳上限 50MB，50,000 月活用戶。50MB 並非檔案儲存總量；未取得筆記當日的歷史方案。
- 特色：Realtime 訂閱、Vector 擴展（pgvector，適合 RAG）
- Muse 整合點：Agent 寫入結構化資料與向量嵌入

**OpenRouter（免費模型 API）**
- 免費帳號：50 req/day（付 \$10 一次性升至 1,000 req/day）
- `:free` 模型清單：Gemma、Qwen、Nemotron 等，透過 `openrouter/free` 自動路由
- 注意：credit 低於 0 時，`:free` 模型也會被封鎖（402 錯誤）

**Cloudflare Workers（邊緣服務）**
- 免費：100,000 req/day，10ms CPU 時間/req，128MB 記憶體
- 適合：API proxy、webhook 接收、輕量 LLM routing

**Google Colab（GPU 算力）**
- T4 GPU 免費，使用時間有上限（非固定，依平台負載動態調整）
- 適合：快速實驗，不適合 24/7 後台服務

**Cloudflare R2（物件儲存）**
- 免費：10GB，Class A（PUT）100萬次/月，Class B（GET）1,000萬次/月
- 無 egress 費用（不收流出頻寬費），S3 API 相容
- Muse 整合點：模型快取、任務 artifact 儲存

**Sakupa（靜態網站 + MCP）**
- npm：`npx -y @sakupa/mcp@latest`
- 機制：AI 聊天 → Sakupa MCP → 本地 build → 部署靜態站
- 免費：30 天可更新預覽；付費長期保留（約 ¥200/網站/月）
- 特色：**無需帳號**，credentials 存本地 `~/.sakupa/credentials/`

### Muse 工作流（三步驟；貼文構想，未實測）

```
① 把 10 個工具的帳號 token 交給 Muse
       ↓
② Muse 自動規劃：先配雲端電腦 + GPU + 模型 API
   → Simular Box（VM）
   → Kaggle / Colab（GPU）
   → OpenRouter（:free 模型）
       ↓
③ Muse 接入資料與自動任務層
   → Supabase（DB）
   → Cloudflare R2（Storage）
   → GitHub Actions（排程）
   → Cloudflare Workers（邊緣 API）
   → Sakupa（前端發布）

貼文主張人工只需授權；整合、排錯及費用控制是否仍需人工，未驗證
```

---

## 條件式成本估算（未實測）

只有使用量在各服務免費額度內，且一次性額度尚未到期或耗盡時，才可能暫無支出；這不是持續每月零成本的證據。以下亦未計 Muse 訂閱、外部模型方案與人工成本。

| 層級 | 工具 | 月費 |
|------|------|------|
| GPU | Kaggle + Colab | \$0 |
| VM | Simular Box（一次性共 5,000 credits、各批 90 天） | 初始額度內可零支出；耗盡須儲值或付費 |
| 自動化 | GitHub Actions（公開 repo） | \$0 |
| 模型 | OpenRouter :free | \$0（50 req/day）|
| DB | Supabase | \$0 |
| 儲存 | Cloudflare R2 | \$0（≤10GB）|
| 邊緣 | Cloudflare Workers | \$0（≤100k/day）|
| 前端 | Sakupa | \$0（30 天，更新可延）|
| **合計** | | **無法確認固定月費；不能保證長期零成本** |

---

## 2. CQR 深入論證檢驗（選填）

- **Claim**：一個 Agent 指揮 10 個免費工具即可零成本運作 AI 工作室。
- **Evidence**：工具清單來自貼文，額度另查；2026-12-17 已補 Simular、Supabase 與 Cloady 官方來源。沒有十項服務串接成功或持續月成本的實測。
- **Reasoning**：一次性 credits 不能當作每月免費額度，各服務亦有限額與期限，故零成本主張未成立；token 集中給第三方的安全疑慮仍在，不能再以找不到 Cloady 為理由扣分。

---

## 3. 啟發與適用性評估

### 與本機防線對照

| 評估維度 | 結論 |
|---------|------|
| **安全性** | 把多服務 token 集中給 Muse 是最大風險點；需確認 Muse 的 token 儲存是否加密 |
| **Cloady 狀態** | 官方來源可確認平台與營運者；免費方案限地區及用量，未做整合或安全實測 |
| **OpenRouter 陷阱** | 付費 credit 低於 0 時 :free 模型也停用，需監控餘額 |
| **Simular Box** | 初始 credits 一次性且有期限；長期任務須估算扣點與付費成本 |
| **Sakupa** | MCP 路線有趣，30 天需手動更新，長期需付費或替換 Cloudflare Pages |
| **整體評估** | 為待實測構想，長期零成本未證實；token 集中管理有安全風險 |

---

### 評估結論與處置

**評分：⭐⭐（2/5）**（原 4/5；因「把 10 個服務 token 交給 Muse」與零機密原則衝突，且不安裝，故調降使評分與歸檔結論一致）

「用 AI Agent 指揮一群免費服務」這個概念說得通，但貼文本身只有清單與口號，沒有設定方法、沒有成果畫面，留言區也沒有人回報實作結果（2026-11-16 重看原貼文與留言後補）；以下的可行性判斷來自對各服務的另行查證，不是貼文提供的。
Simular Box（VM） + OpenRouter（模型） + Supabase（DB） + Cloudflare（邊緣+儲存） + GitHub Actions（排程）這五件是核心骨幹，組合可行性高。
Sakupa 的 MCP 部署流程是亮點（AI 聊天直接發布靜態站）。

**扣分點**（撤回 Cloady 無可查資訊這一理由；2/5 評分仍依其餘風險與缺乏實作證據保留）：token 集中管理安全風險未提及；Kaggle/Colab 不支援持久後台；貼文無任何實作證據，留言區大半是邀請碼互換。

**處置**：僅歸檔備查；不採用 token 集中給第三方 Agent 的作法，不衍生待辦（原核取清單因無可驗收 DoD 已刪除）。

---

## 4. 拆解待辦事項（Action Items）

無（零任務判斷：維持歸檔）。

**參考連結**：
- Simular Box：https://box.simular.ai
- OpenRouter 免費模型：https://openrouter.ai/models?order=newest&supported_parameters=free
- Sakupa MCP：https://www.npmjs.com/package/@sakupa/mcp
- Supabase 免費層：https://supabase.com/pricing
- Cloudflare R2：https://www.cloudflare.com/developer-platform/r2/
