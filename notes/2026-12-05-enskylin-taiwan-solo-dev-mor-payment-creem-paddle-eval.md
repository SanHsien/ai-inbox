---
id: "2026-12-05-enskylin-taiwan-solo-dev-mor-payment-creem-paddle-eval"
title: "enskylin《台灣一人開發者跨國金流（Creem / Paddle / Polar）實戰比較》評估：MoR 稅務邊界、Lemon Squeezy 退場對策與商業變現對接"
source_url: "https://www.threads.com/@enskylin/post/DgkWoHnEZvd"
source_platform: "Threads / Blog (ensky.tw)"
author: "Ensky Lin (@enskylin)"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-solomor"
revised_at: "2026-12-09"
status: done
cluster: 4
cluster_role: "台灣個人跨國金流"
short_title: "台灣個人MoR金流選型"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 8
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@enskylin/post/DgkWoHnEZvd，計 39 讚、15 留言、9,360 瀏覽）、作者置頂全文連結 ensky.tw/creem-payment-for-solo-devs/（含 24 項 2026-12-05 查閱之官方費率與法規腳註）以及全部 8 則可見回覆（含 umin.labs、terryl.in、noise_winston 推薦 Paddle 與 tasictig 補充 polar.sh）。"
tags:
  - payment
  - mor
  - creem
  - paddle
  - polar
  - solo-dev
  - monetization
  - saas
---

# enskylin《台灣一人開發者跨國金流（Creem / Paddle / Polar）實戰比較》評估：MoR 稅務邊界、Lemon Squeezy 退場對策與商業變現對接

- **來源連結**：
  - Threads 串文：[enskylin Threads 貼文（@enskylin/post/DgkWoHnEZvd）](https://www.threads.com/@enskylin/post/DgkWoHnEZvd)（短網址 `https://www.threads.com/share/BAeYUQ2HUW`）
  - 原文長文：[台灣一人開發者跨國金流怎麼選？為什麼我從 Lemon Squeezy 換到 Creem（ensky.tw）](https://ensky.tw/creem-payment-for-solo-devs/)（`2026-12-05` 發表）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/ai-monetization-playbook-and-index.md`](../docs/ai-monetization-playbook-and-index.md)（AI 商業變現索引與交付路徑）
  - [`docs/saas-subscription-and-api-defense-spec.md`](../docs/saas-subscription-and-api-defense-spec.md)（SaaS 訂閱計費與 Webhook 防禦規格）
  - [`docs/web-to-app-freelance-workflow.md`](../docs/web-to-app-freelance-workflow.md)（接案與產品化交付規格）

---

## 0. 原始資料盤點（貼文、長文 24 條腳註與網友回覆）

- **貼文與原文（`ensky.tw` 完整讀取）**：
  - 作者記錄無海外公司的台灣一人開發者在「台灣金流等 1.5 個月無下文」與「`Lemon Squeezy` 退場」後，將三個產品（`Kokodot`、`LessonTwo`、`Note Bridge`）改接 **`Creem`** 的真實費用、出金與 KYC 審核經驗。
  - 原文附 24 項 `2026-12-05` 當日查閱的一手官方文件註腳，關鍵時效事實包括：
    1. **Lemon Squeezy 退場時程**：`2026-11-16` 已停止新註冊，預定 `2027-03-31` 完全停服；官方建議搬去 **Stripe Managed Payments**，但後者亞太僅開港、日、星、澳，**不支援台灣**。
    2. **台灣在地三大金流個人戶限制**：綠界、藍新、PAYUNi 個人賣方近 30 日信用卡收款上限均為 **NT$ 20 萬元**（且綠界國外卡／定期定額限特約賣家），達門檻須辦稅籍與商業登記；且均非 MoR，不處理海外 VAT/GST。
- **網友回覆重點（`8` 則可見回覆）**：
  - `umin.labs`、`terryl.in`、`noise_winston` 均補充推薦 **Paddle**（支援台幣標價定價、代處理跨國稅務、網站審核卡關時客服回覆仔細，且開立收據／稅務合規成熟）。
  - `tasictig` 補充 **Polar**（[`polar.sh`](https://polar.sh/)）作為另一家開發者導向 MoR 備選（本文未拆測，台灣個人戶支援與出金條件待另行核對）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`Ensky Lin (@enskylin)`，台灣一人公司／獨立開發者（營運 3 個 SaaS 產品）。
- **What**：比較台灣無海外公司一人開發者可用的 6 種收款路徑，並實測 **Creem** 與 **Lemon Squeezy** 的真實費率、出金流程與商店審核細節。
- **Why**：Stripe 與 Stripe Managed Payments 不支援台灣個人／公司；直接用一般刷卡通道收海外訂閱，一人開發者無法負擔數十國 VAT/GST 申報，因此必須仰賴 **Merchant of Record（MoR，代收代付商）** 外包海外稅務。
- **How（六方案核心對照）**：

| 方案 | 公開費率 | MoR 海外代報稅 | 出金方式與週期 | 定價幣別 / 繁中結帳 | 關鍵限制 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **Creem** | `3.9% + US$0.40` | ✅ (50+ 國) | 電匯（`US$7` 或 `1%`）／Polygon USDC（`2%`），月 2 次（門檻 US$50） | 僅 USD/EUR / ✅ 台灣繁中 | 首筆約等 3 週；2024 新創；**被拒即最終決定** |
| **Paddle** | `5% + US$0.50` | ✅ (各支援國) | 電匯／Payoneer，月 1 次（門檻 US$100） | 33 幣別含台幣 / ✅ 繁中 | 費率略高、出金幣別不含台幣、門檻較高 |
| **Polar.sh** | *（待核）* | ✅ | *（待核）* | *（待核）* | 留言區補充備選，尚未驗證台灣個人支援度 |
| **Stripe（美司）** | `2.9% + US$0.30` 起 | ❌ | 美國銀行帳戶 | 135+ 幣別 / ✅ 繁中（Checkout `locale` 支援 `zh-TW`/`zh-HK`；原文附註 11 誤寫為僅簡中） | 需先花 US$500 設美國公司且每年維運 |
| **PayPal（台灣）** | 跨國 `4.4% + 固定費` | ❌ | 玉山台幣／美元戶 | 含台幣 / ✅ 繁中 | 商業帳戶需商業登記、換匯高（3–4%） |
| **台灣在地金流** | 國內 `2.75–2.8%`、國外 `3.5%` | ❌ | 7–10 日撥款台幣 | 僅台幣結算 / ✅ 繁中 | 個人戶月限 20 萬台幣；無海外稅務處理 |

- **When & Where**：台灣一人開發者開發海外 SaaS／AI 工具／數位產品收款選型時。
- **Key Metrics / Numbers**（作者以 `Note Bridge` 單筆 <US$10 訂單、2026 年 5–7 月實測）：Lemon Squeezy 實質交易手續費 `10.09%`、含出金與換匯總成本約 **`14.9%`**（且每兩週被強制 SWIFT 匯台幣進銀行須臨櫃簽名）；改用 Creem + Polygon USDC 出金後，實質交易費降至 `7.97%`、總成本降至約 **`9.8%`**（其中 2% 換匯價差為未驗證估算）。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本庫 [`docs/ai-monetization-playbook-and-index.md`](../docs/ai-monetization-playbook-and-index.md) 與 [`docs/saas-subscription-and-api-defense-spec.md`](../docs/saas-subscription-and-api-defense-spec.md) 已有變現產品化與訂閱計費後端防禦規格，但**完全缺少「台灣個人／無海外公司開發者該接哪家海外 MoR」的實務選型與送審前置檢核**。
- **值得採納的實戰細節**：
  1. **選型分流規則**：賣全球且可接受 USD 定價 → **Creem**（手續費最低、可避開台灣銀行 SWIFT 臨櫃）；必須台幣標價或重視老牌穩定度 → **Paddle**；只做台灣本地客戶 → **藍新／PAYUNi／綠界**。
  2. **Creem 送審防拒四件事**（被拒即永久終局）：(a) 已上線產品 + 獨立網域 + 公開定價 + 條款/隱私頁 + 同網域客服信箱；(b) 官網上的任何成績數字都必須備妥可匯出的去識別化原始對帳表（不接受純截圖）；(c) 每則客戶推薦語備妥去個資原始授權證據；(d) 拒絕提供外部單位正式環境唯讀帳號，改交去識別化報表。
  3. **稅務邊界**：MoR 只處理海外買家端 VAT/GST，**收入匯回台灣後的個人所得稅與稅籍申報仍須另詢台灣會計師**。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-10`**｜**[優先級：低]** 將台灣一人開發者跨國金流（Creem／Paddle／Polar／台灣在地金流）選型決策樹、Creem 審核前置檢核清單與海外所得邊界補入 `docs/ai-monetization-playbook-and-index.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\ai-monetization-playbook-and-index.md`（收錄於集群 4；僅作架構選型與合規檢核文件補充，**不提供避稅建議，台灣端稅務聲明明確標示須諮詢專業會計師**）
  - **具體做法**：
    1. 核對 `Polar.sh` 目前對台灣個人開發者之 MoR 支援與費率，補全 `Creem` vs `Paddle` vs `Polar.sh` vs 台灣在地金流對照表，並標註 `Lemon Squeezy` 已於 `2026-11-16` 停收新戶／`2027-03-31` 停服。
    2. 將文章整理的「送審前四項準備（獨立網域、去識別化數據佐證、推薦語同意證據、拒絕正式環境後台授權）」納入變現上線前檢核清單，銜接 `docs/saas-subscription-and-api-defense-spec.md` 之 Webhook 驗簽與訂閱狀態保護。
  - **驗收標準（DoD）**：`docs/ai-monetization-playbook-and-index.md` 新增「台灣一人開發者 MoR 選型與送審檢核」專節，含 `Polar.sh` 一手核對結果與台灣稅務邊界警語，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-11
  - **實作紀錄 / 證據**：docs/ai-monetization-playbook-and-index.md；依任務信改為唯讀檢閱；未開戶／交易；Creem／Paddle 台灣個人資格、在地費率未查證；稅務須會計師判斷；整批驗證見 docs/evidence/relay-20261211-readonly-tasks.md
