---
id: "2027-01-01-gregisenberg-one-person-business-textbook-eval"
title: "Greg Isenberg《2027 AI Agent 一人公司教科書》10 頁圖卡評估：檔案化交付、盲測閉環與留言區 4 個反例"
source_url: "https://www.threads.com/@gregisenberg/post/Dhn-YmoGwFY"
source_platform: "Threads (@gregisenberg)"
author: "Greg Isenberg (@gregisenberg)"
analyzed_at: "2027-01-01"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 1
cluster_role: "一人公司AI教科書"
short_title: "Greg一人公司AI教科書"
source_review: partial
source_review_note: "主貼文與全部 10/10 張 1440×1800 輪播圖卡皆已完整讀取並逐頁轉錄；Threads 標示 52 則留言，未登入狀態讀得 23 則（含作者 1 則回覆 '!!!'），其餘 gated 於登入提示後；連結之 Spotify Podcast 頁面未開啟。"
source_reviewed_at: "2027-01-01"
source_images: 10
source_replies: 23
tags:
  - one-person-business
  - ai-agency
  - workflow
  - qa-loop
  - pricing
  - threads
---

# Greg Isenberg《2027 AI Agent 一人公司教科書》10 頁圖卡評估：檔案化交付、盲測閉環與留言區 4 個反例

- **來源貼文**：[Threads `@gregisenberg`](https://www.threads.com/@gregisenberg/post/Dhn-YmoGwFY)（原始分享短鏈：`https://www.threads.com/share/BsdN0QBwdU`，`2026-12-31`，`16 萬` 瀏覽／`2,517` 讚／`52` 留言／`326` 轉發／`1,621` 分享）
- **附帶連結**：[The Startup Ideas Podcast（Spotify）](https://open.spotify.com/show/6aB0v6amo3a8hgTCjlTlvh)（未開啟）；無 GitHub repo。
- **分析日期**：`2027-01-01`
- **當前狀態**：`🗄️ 已歸檔（純商業與工作流方法論參考，不開新 repo、不新增待辦）`
- **相關筆記**：[AI 一人接案 Agency](2026-11-15-ai-native-agency-retainer-and-org-playbook.md)、[AI 接案確定性與價值報價](2026-10-26-ai-freelance-certainty-pricing-and-dod-spec.md)、[一人公司 AI 產能月報](2026-11-16-chia-hsun301-ai-solo-operator-roi.md)

## 結論

這套 10 頁圖卡把「用 AI Agent 經營一人 B2B 服務公司」濃縮成可執行 SOP，**最有價值的是四個工程紀律**：先錄影講判斷再寫 prompt（`judgment.md`）、盲測過關才收費、把客戶每次修改轉為一條 `rules.md` 規則，以及用純文字資料夾保存服務與客戶知識以免被單一工具綁死。同時須搭配留言區指出的現實成本：**一人 QA／on-call 瓶頸與 Token 帳本**。

---

## 0. 原始資料盤點

- **主貼文**：僅一行標題 `how to build a 1 person business with ai agents in 2027`，無長文續串。
- **附圖（10/10 張全讀，`1440×1800`）**：教科書 PDF 風格圖卡（Cover + Chapter 2–10），含完整表格、Prompt、資料夾結構與 8 條原則（見下節）。
- **網友留言（讀得 23 / 52 則，含作者對休假卡關回 `!!!`）**：
  - `@arthur_nimets`（稱做過 300+ app）：建置不再是瓶頸，2027 瓶頸是審查與支援（「一人公司加 Agent 本質上是一人 QA 部門」）。
  - `@bb.systems`、`@revealwire`、`@iamsanaafreen`：半夜故障或四個 Agent 同時卡住等決策時，還是只有你一個人要接手。
  - `@dragon.5254889`：漏算 Token 費與盯盤時間；**可批次處理的活（調研、初稿、資料清洗）淨賺，需即時回應的客服最容易被成本吃回去**。
  - `@edalmanov`：第一課其實還是「先找到第一個客戶」。
  - `@reserved77777777` 夾帶 Muse 邀請碼 `RC1RNV`，屬推廣留言、無技術增量。

---

## 1. 核心架構與 8 條原則

```text
1. 選題（Rule 1–3）: 結束於一份檔案 + 每月重複 + 可用公開資料先做出樣本
   └── 來源：寄件備份出現 >10 次的信 / 爬 300 則職缺找高頻痛點 / 7×4 矩陣（先選「月報」類最易驗收）
           |
           v
2. 教會 Agent（Rule 4）: 不要空手寫長 Prompt
   └── 自己邊做邊錄影講出每個判斷 -> 逐字稿 -> checklist.md + judgment.md（記錄「為何這樣選」）
           |
           v
3. 品質閉環（Rule 5）: 沒過盲測前不收費
   ├── 盲測：舊自由工作者 3 份 + Agent 3 份混在一起給客戶挑，挑中才收費
   └── 回饋：比較「寄出稿 vs 客戶實際採用版」-> 每次修改轉成 1 條規則寫進 rules.md
           |
           v
4. 定價與獲客（Rule 6–7）: 對齊人類舊價、靠速度贏（例：$400/份，7 天變 1 天）
   └── 開發信不貼履歷：每天掃職缺，用公開資料先把對方第一份成品做好附上，由本人按寄出
           |
           v
5. 擴張順序與資料夾結構（Rule 8）: 先橫向賣同一客戶的第 2 種檔案，再縱向賣同行
   └── agency/
         ├── <service>/checklist.md, judgment.md, examples/
         └── customers/<client>/rules.md   （純文字擁有，可隨時換工具）
```

### 10 頁圖卡重點摘要
- **Slide 2（Three ways in）**：依現況（自有事業／有技能／冷啟動）決定第一位客戶與樣本來源；寄件備份超過 10 次的信就是第一個產品。
- **Slide 3–4（Pick the work / The map）**：以 300 則職缺做市場調查（篩 `ongoing`、`monthly`、`last freelancer`）；7 類客戶 × 4 類檔案矩陣（月報／內容／資料清洗／名單）。
- **Slide 5–6（Teach & Quality loop）**：錄影口述 → `checklist.md` + `judgment.md`；盲測 + 每次客戶改稿沉澱為 `rules.md`（下一次生成先讀 `rules.md`）。
- **Slide 7–8（Price & Customers）**：舉例階梯定價 `$400/月`（月報）、`$900/月`（週報）、`$1,800/月`（3 份檔案）；`FINDER-AGENT.MD` 僅起草附樣品之 3 行信，**不自動寄出**（60 天內不重寄）。
- **Slide 9（The stack）**：工具可替換（Claude Code / Codex / Antigravity、T3 Code、Grok Bot / Dots / Duet / Muse / OpenClaw / Hermes、Treg / Firecrawl），核心資產在純文字資料夾。
- **Slide 10（How it gets big）**：先一格（單一檔案）→ 一列（同客戶多檔案）→ 一欄（單一 Agent 賣多產業）；圖卡註明價格與工具為 2026-12 範例，非收入保證。

---

## 2. 啟發與適用性評估

- **可借鑑的做法**：`checklist.md` + `judgment.md` + `rules.md` 的純文字客戶知識分離設計，與維護者現有 Git SSOT 思維一致；`FINDER-AGENT.MD`「只起草、本人按寄出」符合既有對外授權邊界。
- **保留判斷**：圖卡中關於單人可輕鬆取代 12 人代理商的對比偏行銷簡化，實務上須先算清「單案 Token 成本 + 人工審查時間 + 異常值班風險」，並優先挑可批次處理而非即時客服類型的任務。

---

## 3. 待辦事項

無（純方法論與反例評估，設為 `status: archived`）。
