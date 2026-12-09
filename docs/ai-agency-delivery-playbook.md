# AI-Native 一人接案營運總綱（7 階段交付流水線與人工閘門規範）

> **來源任務**：`T-20261115-08`（對應筆記 `notes/2026-11-15-ai-native-agency-retainer-and-org-playbook.md`；總覽入口見 [`docs/ai-monetization-playbook-and-index.md`](./ai-monetization-playbook-and-index.md)）。
>
> **定位與邊界聲明**：
> 1. 本文件將本倉庫既有的**需求拆解、合約報價、全端建站、反罐頭前端、上線資安稽核、DoD 驗收與售後工單**範本串聯為端到端 7 階段流水線，作為維護者日後承接外部專案（網站建置、微 SaaS、AI 自動化工作流、網站轉 App）的標準作業總綱。
> 2. 文中涉及之報價、工期與 SLA 均採參數化設計（不預設虛構客戶或固定行情）；合約與合規提醒僅供工程與商務流程防呆參考，**非法律意見**，正式簽約前應依個案與當地法規審閱。

---

## 1. 端到端 7 階段流水線與 4 道人類必審閘門

單人接案若只靠單一對話框臨場發揮，極易陷入「需求沒拆清就報價 $\rightarrow$ 客戶順便加功能 $\rightarrow$ 結案標準吵不完 $\rightarrow$ 月費變無限加班」的虧損迴圈。本總綱將流程切為 **7 個執行階段**，並在對外產生法律、財務或資安責任的節點設立 **4 道不可委派給 AI 的人類閘門（Human Gates）**：

```text
[階段 1] 獲客與前置診斷（AI 初篩官網/痛點）
   │
   ▼  🛑 Gate 1：人類確認需求邊界與案型可行性
[階段 2] 需求解壓縮、雙階段報價與前提合約簽署
   │
   ▼  🛑 Gate 2：人類核定最終報價、合約條款與收訖頭期款
[階段 3] Research & Strategy（主體資產盤點與技術規格鎖定）
   │
   ▼
[階段 4] Developer & Designer 實作（全端建站 / 封裝 / 自動化）
   │
   ▼
[階段 5] 獨立 Reviewer & 確定性 QA（反罐頭掃描 + 資安稽核 + DoD 腳本）
   │
   ▼  🛑 Gate 3：人類終審驗收報告、實機抽測與正式環境放行
[階段 6] 正式交付、尾款結算與結案資產沉澱
   │
   ▼
[階段 7] 月費維運（Retainer）與工單分流 ──(超範圍/高風險)──▶ 🛑 Gate 4：人類核定變更單（CR）或例外升級
```

---

## 2. 七階段作業明細與既有資產綁定表

| 階段 | 目標與輸入 | 綁定之本庫範本／工具／角色 | 標準產出物（Deliverables） | 放行條件 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 獲客與前置診斷** | 針對潛在客戶公開網站／流程盤點具體可量化缺口（如行動端破版、無明確 CTA、手工重複表單） | 唯讀瀏覽診斷 ＋（選配自研產品時）[`templates/solopreneur-48h-validation-canvas.md`](../templates/solopreneur-48h-validation-canvas.md) | 1 頁式具體問題診斷摘要或低成本客製樣品草圖（不直接推銷 AI 名詞） | 遵守下節 2.1 合規紅線；客戶回覆願意進入需求訪談 |
| **2. 需求拆解與簽約** | 將客戶口頭名詞解壓縮為三層規格，切開一次性導入與月費維運邊界 | 1. [`templates/client-requirement-decomposition-prompt.md`](../templates/client-requirement-decomposition-prompt.md)<br>2. [`docs/freelance-contract-scope-and-prerequisites-spec.md`](./freelance-contract-scope-and-prerequisites-spec.md)<br>3. [`templates/agency-retainer-proposal-template.md`](../templates/agency-retainer-proposal-template.md) | 1. 功能邊界與 Non-Goals 確認書<br>2. 單檔 HTML 互動原型<br>3. 含「時程前提條款」與「CR 流程」之雙階段提案／合約 | **Gate 1 & Gate 2 通過**：客戶書面簽認規格、合約並支付頭期款，且交齊前提素材 |
| **3. 研究與內容策略** | 盤點客戶真實獨特資產，杜絕無根據的 AI 空泛行銷文案 | [`templates/subject-inventory-argument-writing-prompt.md`](../templates/subject-inventory-argument-writing-prompt.md) | 8–12 項主體資產清單、`Claim + Proof` 頁面論證結構、資料表 Schema 定案 | 每個宣稱皆對應客戶真實素材或可驗證數據，無虛構案例 |
| **4. 開發與封裝實作** | 依案型執行全端開發、Serverless 部署或行動端封裝；多工時可拆單平行派工 | 1. 全端建站：[`templates/fullstack-website-builder-skill.md`](../templates/fullstack-website-builder-skill.md)<br>2. 前端視覺：[`docs/anti-ai-slop-frontend.md`](./anti-ai-slop-frontend.md)<br>3. 轉 App：[`docs/web-to-app-freelance-workflow.md`](./web-to-app-freelance-workflow.md)<br>4. 多 Agent 拆單：[`templates/team-dispatch-skill-template.md`](../templates/team-dispatch-skill-template.md) | 獨立專案倉庫程式碼、資料庫遷移檔、環境變數範本（`.env.example`） | 功能對應階段 2 第一層清單，無 `TODO` 空殼或寫死假資料 |
| **5. 獨立審查與 QA** | 由不同於撰寫者的檢查程序執行靜態掃描、資安稽核與客觀 DoD 驗證 | 1. 反罐頭掃描：[`tools/verify_no_slop.py`](../tools/verify_no_slop.py)<br>2. 全端資安稽核：[`tools/audit_fullstack_security.py`](../tools/audit_fullstack_security.py) ＋ [`docs/production-smoke-security-checklist.md`](./production-smoke-security-checklist.md)<br>3. 客觀 DoD 腳本：[`tools/generate_dod_verifier.py`](../tools/generate_dod_verifier.py) | 1. 零機密外洩與 RLS 稽核報告<br>2. 反罐頭檢查結果<br>3. `verify_delivery.py` 實跑輸出紀錄 | 所有自動化檢查結束碼為 `0`，且獨立 Reviewer 無未決阻斷項 |
| **6. 人類終審與交付** | 驗證正式環境運作、移交權限與金鑰保管責任、執行結案資產沉澱 | 見第 3 節 **Gate 3** 與第 4 節 **結案資產沉澱清單** | 上線驗收簽收單、管理員帳號／簽章金鑰移交紀錄、尾款請款單 | **Gate 3 通過**：客戶依客觀 DoD 清單完成驗收簽認 |
| **7. 月費維運與工單** | 在月費額度內執行例行健康檢查、小幅調整與報表；攔截超範圍需求轉為 CR | 1. 工單認領與客戶說明：[`templates/feedback-desk-agent-prompt.md`](../templates/feedback-desk-agent-prompt.md)<br>2. 邊界對照：[`templates/agency-retainer-proposal-template.md`](../templates/agency-retainer-proposal-template.md) | 每月維運健康與數據摘要、工單處理前後截圖說明、超範圍 CR 報價單 | 一般工單由 Agent 改至「待審核」交人類確認；超範圍觸發 **Gate 4** |

### 2.1 階段 1 獲客診斷之合規與資安紅線（B2B Outbound Guardrails）

國外常見之自動化開發信工具鏈（如區域商家名錄檢索、企業信箱驗證、多信箱預熱輪替等第三方付費服務，本庫不預設採購或綁定）若要使用，必須遵守以下硬性邊界：

1. **法規遵循**：
   - **台灣**：須符合《個人資料保護法》對公開工商／聯絡資訊之特定目的利用限制，禁止購買來路不明之個人名單，亦禁止對私人 LINE／社群帳號發送未經同意之批量推銷訊息。
   - **美國（CAN-SPAM）**：商業開發信必須包含真實有效的實體郵寄地址、誠實且不誤導的主旨、清楚的退訂機制，並於收到退訂請求後 **10 個工作天內**完成移除。
   - **英國與歐盟（UK GDPR / PECR / 各國電子通訊法）**：英國針對公司法人信箱（corporate subscriber）與個人／獨資信箱適用不同同意門檻，且凡涉及自然人識別資訊仍受 GDPR 約束；歐盟各成員國對 B2B 未經請求電子郵件規定不一，跨國寄送前須先確認目標國法規。
2. **網域與帳號隔離**：嚴禁使用主力業務網域或主要個人信箱直接批量發送冷開發信，避免退信率或垃圾信投訴污染主網域信譽（SPF/DKIM/DMARC），進而阻斷正常客戶合約與帳務往來。
3. **破冰原則**：以公開可見的具體問題或低成本客製化樣品切入，不發送空泛罐頭群發信，亦不在未獲授權前對客戶網站進行任何弱點掃描或壓力測試。

---

## 3. 四道人類必審閘門（Human-in-the-Loop Gates）

以下 4 個決策點涉及契約義務、金流、生產環境風險與客戶關係，**嚴禁由 Agent 自動放行**：

| 閘門編號 | 觸發時機 | 人類必須親自核對的項目 | 禁止 AI 越權行為 |
| :--- | :--- | :--- | :--- |
| **Gate 1：需求邊界確認** | 階段 1 結束、進入正式報價前 | 1. 客戶痛點是否可由確定性工程解決（非幻想型全自動需求）<br>2. 階段 2 拆出的「本次不做（Non-Goals）」是否已涵蓋常見誤解（如 iOS 上架、多語系、舊資料清洗） | 禁止在未列明 Non-Goals 前直接給出統包口頭估價 |
| **Gate 2：報價與合約簽署** | 送出正式提案／合約前 | 1. 報價金額、付款期數與「時程前提條款（客戶遲交素材則工期順延）」<br>2. 商用授權歸屬、第三方 API／雲端費用由客戶自付之條款<br>3. 頭期款實際入帳確認 | 禁止自動對外發送報價單、承諾固定死線（Deadline）或在未收頭期款前啟動全量開發 |
| **Gate 3：上線安全與交付放行** | 階段 5 自動化 QA 通過、準備切換正式網域／移交客戶前 | 1. 複核 `audit_fullstack_security.py` 與 `production-smoke-security-checklist.md` 結果（確認 `.env`、金鑰、RLS、Webhook 簽章驗證到位）<br>2. 親自於真實瀏覽器／裝置抽測核心金流或表單閉環<br>3. 確認客戶端帳號與簽章金鑰移交清單無本機殘留私鑰 | 禁止跳過實機檢查直接宣告上線完成，禁止將維護者個人 API Key 留在客戶正式環境 |
| **Gate 4：例外升級與 CR 核定** | 開發中途需求變更、維運期超額工單、或客戶工單夾帶異常指令時 | 1. 依據合約「Bug vs. 新需求判定表」裁定免費修復或開立付費變更單（CR）<br>2. 審視 `feedback-desk` 攔截到的可疑要求（如要求匯出資料庫、修改權限、貼出環境變數） | 禁止 Agent 自行答應「順便免費加功能」，禁止將客戶工單直接標記為最終「已完成」結案 |

---

## 4. 結案資產沉澱清單（Post-Project Asset Extraction Checklist）

每次專案交付結案（階段 6）時，逐項執行以下檢核，讓接案經驗轉化為複利工程資產（全程嚴格執行**去識別化**，禁止將客戶名稱、私密商業邏輯、真實資料或金鑰帶入共用庫）：

- [ ] **1. 去識別化審查**：確認擬抽取的程式碼片段、Prompt 或檢核規則已完全移除客戶商號、網域、API 端點、真實訂單樣本與任何可識別資訊。
- [ ] **2. 需求拆解反哺**：本次客戶是否提出當初未預料到的邊界問題？若有，將該類型的「必問異常情境」與「預設 Non-Goals」補入 [`templates/client-requirement-decomposition-prompt.md`](../templates/client-requirement-decomposition-prompt.md)。
- [ ] **3. 建站與封裝模組更新**：本次實作的通用模組（如特定金流對帳狀態機、法規頁面結構、WebView 權限相容處理）是否可抽象為標準規則，補入 [`templates/fullstack-website-builder-skill.md`](../templates/fullstack-website-builder-skill.md) 或 [`docs/web-to-app-freelance-workflow.md`](./web-to-app-freelance-workflow.md)？
- [ ] **4. 踩坑轉機械檢查**：本次測試或上線後發現的 Bug，能否寫成 20 行內的純標準函式庫檢查規則，補入 [`tools/audit_fullstack_security.py`](../tools/audit_fullstack_security.py)、[`tools/verify_no_slop.py`](../tools/verify_no_slop.py) 或 [`tools/generate_dod_verifier.py`](../tools/generate_dod_verifier.py)？
- [ ] **5. 工時與定價校準**：對照「預估工時／Token 成本」與「實際耗用工時／返工次數」，記錄哪一個階段耗時超出預期，作為下一案調整 [`templates/agency-retainer-proposal-template.md`](../templates/agency-retainer-proposal-template.md) 報價錨點與維運配額的依據。

---

## 產品探索前期檢核：MECE 框架與雙鑽石推導清單（`T-20261206-10`）

> 參考出處：`notes/2026-12-06-mrpm-mece-and-product-planning-skill-eval.md`（概念啟發自 Mr. PM 下午先生之 MECE 框架與 Double Diamond 產品企劃實作；因上游倉庫未附 `LICENSE`，以下為原創改寫之方法論檢核清單，不複製上游 `SKILL.md` 原文）。

在進入開發報價或實作前，若客戶需求尚處於模糊想法階段，依以下四步驟補齊前期探索與驗證：

### 1. MECE 問題拆解四類工具箱（不重疊、無遺漏）
1. **二分／N 分法**：質化 vs. 量化、固定 vs. 變動成本、主動 vs. 被動、可控 vs. 不可控、上／中／下或分位切分。
2. **流程時序切分**：事前／事中／事後、Input／Process／Output、決策旅程（首次接觸 → 評估猶豫 → 最終轉換）。
3. **嚴謹公式分解**：將北極星指標拆成可量測乘積項（如 `營收 = 流量 × 轉換率 × 客單價`、`漏斗產出 = 初始量 × 各階段轉換率`）。
4. **成熟分析矩陣**：導入評估採「人／流程／技術」、異常排查採「人／機／料／法／環」、成長與留存採 `AARRR`／`RFM`／品質-成本-交期（QCD）。

### 2. 雙鑽石（Discover → Define → Develop → Deliver）防盲點自檢
- **任務動機切分 Persona**：禁止僅按年齡、性別、地區切客群；改依「核心待完成任務與使用動機」切出互斥且窮盡（MECE）的客群，並以「客群規模 × 痛點重要度／現有滿足度」收斂核心與次要目標受眾（TA）。
- **精簡訪談篩選**：前期驗證訪綱控制在 **8 題以內**（兼顧主客群與尚未購買的擴圈對象），以真實情境故事還原行為，避免誘導式封閉問題。
- **情緒粒度與三軌需求防漏檢核**：
  - 記錄使用者旅程感受時，要求具體情緒詞與強度（`1–5` 分），避免只寫籠統「不滿」或「焦慮」（Barrett 情緒粒度原則）。
  - 檢視痛點與解法是否涵蓋三軌：**功能性（CBT，修正流程／認知障礙）**、**情緒性（EFT，安全感／被理解／無壓力回饋）**、**意義性（ACT，身分認同與長期價值）**；若清單全屬功能性，須覆核是否遺漏深層動機。
- **結論先行與可讀性規約**：交付探索摘要時，將「最佳切入點結論＋推導邏輯鏈」置頂，機會評估表須寫出 Persona 全名與簡明短標，禁止只列 `P1`/`HMW1` 代號。

### 3. 低成本前置驗證表（Validation Table，進入開發報價前必填）

| 驗證假設項目 | 目標客群（TA） | 低成本測試方式 | 量化通過門檻（範例） | 未達標處置 |
| :--- | :--- | :--- | :--- | :--- |
| 核心痛點與願付價格 | 核心 TA（依任務動機定義） | 著陸頁／問卷收集可接受單價上限＋`1–7` 分購買意願量表 | 平均意願 `>= 5.0` 且目標定價低於中位數願付上限 | 調整價值主張或縮減 MVP 範圍，不直接進開發 |
| 關鍵流程轉換意願 | 核心 TA＋擴圈未購者 | 靜態原型／人工代跑（Concierge MVP）實測 | 關鍵步驟完成率達預設下限且無高頻卡關點 | 重排流程時序或補足情緒／信任元件後重測 |
