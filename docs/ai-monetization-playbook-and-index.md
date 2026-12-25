# AI 變現（AI Monetization）筆記、任務與落地成果整合總覽

> **定位與目的**：本倉庫中與「AI 變現、接案交付、一人公司商業模式、流量分發與話術查證」相關的筆記、任務與工程產出，原本分散在 4 個知識集群與多個目錄。本文件將它們彙整為單一入口，方便盤點**哪些工具／範本已經可以直接拿來用**、**哪些商業模式經過查證**，以及**哪些任務目前暫緩不做**。
>
> **證據邊界聲明**：本文件所收錄之社群案例（收入數字、轉換率、訂閱數）多屬二手自述或單張截圖，除非另有註明「官方查證」或「本機實測」，均不視為已驗證的普遍獲利保證。

---

## 1. 全景分類與變現路線圖

```text
AI 變現相關資產（ai-inbox）
  ├── 路線 A：B2B / 專案接案交付（7 階段端到端營運與防坑交付鏈已落地）
  │     ├── 營運總綱   ──▶ docs/ai-agency-delivery-playbook.md（7 階段流水線 + 4 道人類必審閘門）
  │     ├── 需求解壓縮 ──▶ templates/client-requirement-decomposition-prompt.md
  │     ├── 雙階段提案 ──▶ templates/agency-retainer-proposal-template.md（一次性導入 + 月費 Retainer 邊界）
  │     ├── 合約與報價 ──▶ docs/freelance-contract-scope-and-prerequisites-spec.md
  │     ├── 建站與資安 ──▶ templates/fullstack-website-builder-skill.md + tools/audit_fullstack_security.py
  │     ├── 網站轉 App ──▶ docs/web-to-app-freelance-workflow.md
  │     └── DoD 驗收   ──▶ tools/generate_dod_verifier.py
  │
  ├── 路線 B：微 SaaS / 工具訂閱 / 生態分發 / 開源資助
  │     ├── 48h 預售驗證畫布          ──▶ templates/solopreneur-48h-validation-canvas.md
  │     ├── 實況調查（微 SaaS / 工具箱）──▶ mason276752、chia-hsun301、27ee（＋Deniz 8 路徑）筆記
  │     ├── 行銷策略與一人影音流      ──▶ raymond0917、yihui_indie（Higgsfield）筆記
  │     ├── 本地確定性腳本對帳        ──▶ sspai-120090 筆記
  │     ├── OpenAI Plugins 分發檢核   ──▶ docs/openai-plugin-submission-feasibility.md（結論：暫不開發）
  │     ├── 電商聯盟分潤查證          ──▶ amazon-associates-shopee-affiliate-fact-check 筆記
  │     └── 開源資助（Codex for OSS） ──▶ charliermarsh-openai-codex-for-oss-round2 筆記
  │
  └── 路線 C：內容與課程變現／誇大話術避坑查證
        ├── AI 網紅口播商用授權與成本查證 ──▶ docs/ai-influencer-claims-check.md
        ├── 8 條提示詞 90 天變現拆解      ──▶ jackiechin073 筆記
        ├── 8 步數位商品 Prompt 查核      ──▶ laeshaai 筆記
        ├── AI 短劇／漫劇課程導流話術查證 ──▶ ai-comic-drama、comfyui-seedance 筆記
        └── Pi Agent 付費課程分層拆解     ──▶ darkschen-ai-agent-school-curriculum-eval 筆記
```

---

## 2. 已落地工程成果總表（可直接調用之資產）

下列產出均已完成驗收並收錄於本倉庫：

| 類別 | 檔案路徑 | 核心用途 | 來源任務 |
| :--- | :--- | :--- | :--- |
| **接案總綱** | [`docs/ai-agency-delivery-playbook.md`](./ai-agency-delivery-playbook.md) | 7 階段接案流水線對照表、B2B 獲客合規紅線、4 道人類必審閘門與結案資產沉澱清單 | `T-20261115-08` |
| **維運提案** | [`templates/agency-retainer-proposal-template.md`](../templates/agency-retainer-proposal-template.md) | 一次性建置導入＋月費維運（Retainer）雙階段提案、CR 變更計價邊界與領先／落後指標防呆條款 | `T-20261115-09` |
| **預售驗證** | [`templates/solopreneur-48h-validation-canvas.md`](../templates/solopreneur-48h-validation-canvas.md) | 一人公司 48 小時極速商業驗證（`Idea → Ask → Pre-sell → Build`）、Lean Canvas 與試水溫著陸頁生成規格 | `T-20261031-30` |
| **需求拆解** | [`templates/client-requirement-decomposition-prompt.md`](../templates/client-requirement-decomposition-prompt.md) | 接案初期將客戶模糊名詞解壓縮為三層功能邊界、資料模型與異常處理 | `T-20261026-32` |
| **合約與報價** | [`docs/freelance-contract-scope-and-prerequisites-spec.md`](./freelance-contract-scope-and-prerequisites-spec.md) | 時程前提條款、Scope 與 CR 變更單流程、Bug vs 新需求判定表、價值報價話術（非法律意見） | `T-20261026-33` |
| **自動驗收** | [`tools/generate_dod_verifier.py`](../tools/generate_dod_verifier.py) | 依客觀驗收條件產生獨立 `verify_delivery.py` 驗收腳本（附單元測試） | `T-20261026-34` |
| **全端建站** | [`templates/fullstack-website-builder-skill.md`](../templates/fullstack-website-builder-skill.md) | Next.js + Supabase 資料層守則（軟刪除、定價快照、事件流水帳）、訂單狀態機與 Webhook 對帳 | `T-20261017-23` |
| **上線資安** | [`docs/production-smoke-security-checklist.md`](./production-smoke-security-checklist.md) | 上線前 QA 與資安稽核檢核表（含 Cloudflare Wrangler 防洩漏），搭配 [`tools/audit_fullstack_security.py`](../tools/audit_fullstack_security.py) | `T-20261017-24`、`T-20261108-05` |
| **網站轉 App** | [`docs/web-to-app-freelance-workflow.md`](./web-to-app-freelance-workflow.md) | 網站轉 Android App 接案六步 SOP 與四大風險免責條款（前提實測見 [`docs/web-to-app-evaluation.md`](./web-to-app-evaluation.md)） | `T-20261023-03`、`T-20261023-04` |
| **商業短片** | `video-autopilot-kit`（跨倉實作） | Audio-First 節奏表＋綠幕角色解耦＋FFmpeg Chroma Key 17 秒商業廣告合成管線 | `T-20261115-11` |
| **通路檢核** | [`docs/openai-plugin-submission-feasibility.md`](./openai-plugin-submission-feasibility.md) | OpenAI Plugins（原 Apps SDK）上架與遠端 MCP 維運成本檢核表（現行結論：暫不開發） | `T-20261115-10` |
| **話術查證** | [`docs/ai-influencer-claims-check.md`](./ai-influencer-claims-check.md) | HeyGen / ElevenLabs / Meta IG AI 標籤之商用授權、肖像權與月費成本官方查證 | `T-20261024-05` |

---

## 3. AI 變現相關筆記總索引（依類型與集群）

### 3.1 接案交付、冷開發與營運模式

| 筆記 | 集群 | 狀態 | 核心內容與結論摘要 |
| :--- | :---: | :---: | :--- |
| `notes/2026-10-26-ai-freelance-certainty-pricing-and-dod-spec.md` | 1 | `done` | 確定性接案交付工程：已落地需求解壓縮、合約條款與 DoD 驗證器三項資產 |
| `notes/2026-10-23-web-to-app-android-packaging.md` | 3 | `done` | WebToApp 打包實測可行，並已整理接案 SOP（註明原貼文行情數字不可直接當報價依據） |
| `notes/2026-10-17-hansun-fullstack-agent-deployment-manual.md` | 4 | `done` | Next.js + Supabase + Vercel 全端建站與上線資安稽核流程 |
| `notes/2026-11-08-ccckmit-cloudflare-wrangler-deploy-serverless-stack.md` | 4 | `done` | Cloudflare Workers/KV/D1/R2 免主機上線與 Wrangler 機密稽核 |
| `notes/2026-11-15-ai-native-agency-retainer-and-org-playbook.md` | 1 | `done` | 建置＋月費維運（Retainer）與一人 Agency 系統：已交付營運總綱與雙階段參數化提案範本 |
| `notes/2026-11-29-darkschen-claude-higgsfield-7day-agency-eval.md` | 2 | `archived` | 7 天冷開發打樣覆盤（影片作者自述 50 封信 3 家付款；含 Higgsfield 推廣連結且未計工時） |
| `notes/2026-12-20-sspai-120090-ai-local-script-reconciliation-eval.md` | 3 | `archived` | 一人電商營運之口徑文件、本地確定性腳本與雙版本逐行對帳工作流（提醒僅以 schema／假樣本給 AI，真實資料留在本地） |

### 3.2 一人公司變現實況、微 SaaS、分潤與生態資助

| 筆記 | 集群 | 狀態 | 核心內容與結論摘要 |
| :--- | :---: | :---: | :--- |
| `notes/2026-10-31-global-solopreneur-case-study-and-video-intelligence-pipeline.md` | 4 | `done` | 海外一人商業案例與驗證方法：已交付 48 小時極速商業驗證與試水溫著陸頁生成範本 |
| `notes/2026-11-28-mason276752-ai-automated-income-reality-check.md` | 4 | `archived` | Threads 百則討論串取樣：彙整微 SaaS（訂閱制）、接案（前端／SEO）、電商圖與自動化摩擦 |
| `notes/2026-11-16-chia-hsun301-ai-solo-operator-roi.md` | 3 | `archived` | `@chia.hsun301` 一人公司營收拆解（作者自述主力為電商 AI 工具箱月費訂閱，輔以課程與社群） |
| `notes/2026-11-15-chatgpt-apps-mcp-proactive-discovery-and-dsh.md` | 4 | `done` | OpenAI Plugins / MCP 主動推薦分發檢核（已交付可行性檢核表，結論暫不開發） |
| `notes/2026-11-15-amazon-associates-shopee-affiliate-fact-check.md` | 4 | `archived` | Amazon 聯盟與台灣電商分潤機制查證（高瀏覽量前提、Cookie 視窗與抽成上限） |
| `notes/2026-11-26-charliermarsh-openai-codex-for-oss-round2.md` | 4 | `archived` | OpenAI 第二輪 Codex for OSS 資助計畫（10,000 名額、半年 ChatGPT Pro 100 訂閱） |
| `notes/2026-12-19-raymond0917-bensonprobro-one-person-ai-newsroom-eval.md` | 2 | `archived` | 一人＋AI 建立專題影音工作流（核心價值在公開資料策展判斷；留言區提醒版權與肖像授權邊界） |
| `notes/2026-12-21-27ee-ai-monetization-cases-taiwan-eval.md` | 3 | `archived` | `27_e.e` 台灣討論串與 Raven 轉述 Deniz Sancar 8 種變現路徑查核（`$514,453.62 USD` 自述／未獨立查證；`Virlo` 與代理商早於 Claude） |
| `notes/2026-12-24-yihui-indie-higgsfield-marketing-indie-eval.md` | 3 | `archived` | Higgsfield 行銷討論串拆解：區分 VC 燒錢不可複製性、黑箱分發、爆款曝光與註冊轉換落差，建議按週迭代並先訂止損 |

### 3.3 變現話術查證與商業課程拆解

| 筆記 | 集群 | 狀態 | 核心內容與結論摘要 |
| :--- | :---: | :---: | :--- |
| `notes/2026-11-06-threads-facebook-post-income-claim-fact-check.md` | 4 | `archived` | 社群高收益宣稱查證與證據標準 |
| `notes/2026-11-08-jackiechin073-claude-youtube-8-prompts-vs-agent-skills.md` | 2 | `archived` | 「Claude 8 條提示詞 90 天 YouTube 變現」爆款文破綻拆解 |
| `notes/2026-11-15-ai-comic-drama-novel-adaptation-fact-check.md` | 4 | `archived` | 「小說改編 AI 真人短劇全流程」課程導流話術查證 |
| `notes/2026-11-26-comfyui-seedance-ai-comic-drama-fact-check.md` | 4 | `archived` | 「ComfyUI + Seedance 2.5 全流程自動化 AI 漫劇」私域引流查證 |
| `notes/2026-11-29-darkschen-ai-agent-school-curriculum-eval.md` | 3 | `archived` | AI Agent 自學網（Pi Agent）五階段課綱與一次買斷四層定價結構拆解 |
| `notes/2026-12-18-laeshaai-8-prompts-digital-product-fact-check.md` | 3 | `archived` | 8 步數位商品提示詞鏈查核：屬純文字行銷框架，關鍵瓶頸在真實需求驗證與分發（`100% free` 僅指提示詞本身） |

---

## 4. 任務狀態總帳與不重複開發項目說明

- **已完成任務（15 項）**：`T-20261017-23`、`T-20261017-24`、`T-20261023-03`、`T-20261023-04`、`T-20261024-05`、`T-20261025-03`、`T-20261026-32`、`T-20261026-33`、`T-20261026-34`、`T-20261031-30`、`T-20261108-05`、`T-20261115-08`、`T-20261115-09`、`T-20261115-10`、`T-20261115-11`（驗收證據見第 2 節與 `README.md` 已做總表）。
- **維持「⚪ 不做」之重複／低效益項目**：
  - `T-20261031-28`、`T-20261031-29`：影音字幕提取與經營診斷已有 `tools/video_transcript.py` 與 `business-diagnosis` Skill 覆蓋，不重複造輪子；其中最具實戰價值的 48 小時驗證畫布已由 `T-20261031-30` 獨立完成。
  - `T-20261031-10`、`T-20261031-11`、`T-20261031-12`（Dan Koe 視角切角系列）：經先前獨立審查確認，原文核心概念（雙軌看板、5 切角）已完整保留於筆記內，無須另拆固定套句 CLI 工具。

---

## 5. 維護者實戰啟用順序（端到端最小閉環）

1. **商業模式避坑與 48 小時驗證**：自研微型產品前先填 [`templates/solopreneur-48h-validation-canvas.md`](../templates/solopreneur-48h-validation-canvas.md) 取得真實預購／意向，並對照 [`docs/ai-influencer-claims-check.md`](./ai-influencer-claims-check.md) 核對商用授權與固定成本。
2. **接案總控與雙階段簽約**：依 [`docs/ai-agency-delivery-playbook.md`](./ai-agency-delivery-playbook.md) 啟動 7 階段流程，先用 [`templates/client-requirement-decomposition-prompt.md`](../templates/client-requirement-decomposition-prompt.md) 拆解需求，再套用 [`templates/agency-retainer-proposal-template.md`](../templates/agency-retainer-proposal-template.md) 與 [`docs/freelance-contract-scope-and-prerequisites-spec.md`](./freelance-contract-scope-and-prerequisites-spec.md)（或 [`docs/web-to-app-freelance-workflow.md`](./web-to-app-freelance-workflow.md)）鎖定建置前提與月費維運邊界。
3. **開發與上線稽核**：依 [`templates/fullstack-website-builder-skill.md`](../templates/fullstack-website-builder-skill.md) 建置，並執行 `python tools/audit_fullstack_security.py`、`python tools/verify_no_slop.py` 與 [`docs/production-smoke-security-checklist.md`](./production-smoke-security-checklist.md)。
4. **客觀驗收與月費維運**：使用 `python tools/generate_dod_verifier.py` 產出專案驗收腳本實跑結案；進入維運期後透過 [`templates/feedback-desk-agent-prompt.md`](../templates/feedback-desk-agent-prompt.md) 分流例行微調與付費變更單（CR）。


## 6. 台灣一人開發者 MoR 選型與送審檢核

2026-12-11 唯讀核對；T-20261205-10。MoR（名義銷售方）處理買方端銷售稅，不代表替台灣開發者處理所得稅。未開戶、未送審、未交易實測。來源筆記：`notes/2026-12-05-enskylin-taiwan-solo-dev-mor-payment-creem-paddle-eval.md`。

| 路線 | 官方價格快照（USD） | 台灣個人／限制 |
| --- | --- | --- |
| [Creem](https://www.creem.io/pricing) | 3.9%＋0.40／成功交易，無月費 | 官網明示 MoR；本次價格頁未足以證明台灣個人必過審，資格與出金未查證 |
| [Paddle](https://www.paddle.com/pricing) | 5%＋0.50／Checkout 交易，量大另議 | MoR；台灣個人開戶資格與個案審查未查證 |
| [Polar](https://polar.sh/resources/pricing) | Starter 5%＋0.50；Pro 月20、3.8%＋0.40；Growth 月100、3.6%＋0.35；Scale 月400、3.4%＋0.30 | [支援國家](https://polar.sh/docs/merchant-of-record/supported-countries) 明列 Taiwan，Stripe Connect Express 可向個人／企業出金；仍需 KYC 與商品審核，不能等同 Stripe Payments 台灣可直接開戶 |
| 台灣在地金流 | [綠界](https://www.ecpay.com.tw/)／[藍新](https://www.newebpay.com/)：依商店契約，本文未查證費率 | 適合國內付款／發票整合需求；不得假設代負全球 MoR 義務，海外銷售稅需自行安排 |

Polar 的非美國卡另加 1.5%；出金及換匯另計。舊 Early Member 4%＋0.40（訂閱另0.5%）只適用 2026-05-27 前建立的組織，不可套用新戶。以上為價格頁快照，不是最低總成本保證，退款、爭議與出金按當期條款核算。

[Lemon Squeezy 官方遷移公告](https://docs.lemonsqueezy.com/migration)：2026-11-16 停新用戶／新商店註冊；2027-03-31 停處理交易（含訂閱續扣），不提供延長。既有用戶需規劃遷移，不能假設 Stripe Managed Payments 自動符合台灣資格。

```text
主要客戶在台灣、要本地付款／發票 -> 比較在地金流與會計流程
全球數位產品、要外包買方銷售稅   -> 比較 MoR
 +-- 台灣個人出金條件可核對     -> Polar 可列候選，仍須個案審核
 +-- Creem／Paddle              -> 先確認資格與商品，再算總費用
 +-- 任何路線無法證明資格        -> 保留未查證，不先上正式收款
```

### 送審前四項準備（文章經驗整理，非官方保證）

- 獨立網域：產品、定價、聯絡方式、服務條款、隱私與退款政策一致。
- 數據佐證：只交去識別化使用量／訂單與必要證據，保留取得來源，不能偽造營收。
- 推薦語：留同意範圍、日期與可撤回方式；不把私人訊息直接當公開證言。
- 後台授權：拒絕提供正式環境管理權、密碼或 API key；改用遮蔽畫面、唯讀 demo 或合成資料。

正式開通前銜接 `docs/saas-subscription-and-api-defense-spec.md`：Webhook 以原始 body 驗簽、重播時窗與 event ID 去重；訂閱權益只由伺服器可信事件更新，不能由 return URL／前端金額決定；漏單、亂序與退款需對帳。這是設計檢核，本次沒有測交易。

### 台灣稅務邊界

境外付款、美元或 MoR 匯款本身不能證明是海外所得。[財政部來源所得認定原則](https://law-out.mof.gov.tw/LawContent.aspx?id=FL050237) 仍看服務行為與所得性質；[海外所得定義](https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-q-and-a/national/individual-income-tax/basic-tax-question/oversea-income/ZrPmV2V) 排除中華民國及大陸來源所得。保存 gross sales、平台代扣稅／費用、退款、出金、匯率與契約，不能只以銀行淨入帳算營收。台灣所得分類、稅籍／發票、基本稅額與申報須諮詢專業會計師；本文不提供避稅建議，也不判定個案所得來源或應納稅額。
