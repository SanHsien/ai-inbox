---
id: "2027-01-01-krumjahn-treg-free-tool-registry-eval"
title: "Treg Free（superdesigndev/treg）：OpenRouter 式 Agent 工具代理閘道、:free 額度機制與授權限制評估"
source_url: "https://www.threads.com/@krumjahn/post/DhmwILsHJPg"
source_platform: "Threads (@krumjahn) / GitHub"
author: "Keith Rumjahn (@krumjahn) 轉介 / Superdesign Dev (superdesigndev/treg)"
analyzed_at: "2027-01-01"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 3
cluster_role: "Agent工具聚合代理"
short_title: "Treg工具代理與Free額度"
source_review: full
source_reviewed_at: "2027-01-01"
source_images: 1
source_replies: 4
source_review_note: "Threads 主貼文、1 張附圖、全部 4/4 則留言（含作者 2 則回覆連結預覽卡、@postlibk 提問與 @meta.ai 回覆）皆已完整讀取。官方 GitHub 倉庫 superdesigndev/treg 之 README.md、LICENSE 與公開 treg.to 文件摘要皆已查核。"
tags:
  - treg
  - tool-registry
  - mcp
  - credential-proxy
  - api-gateway
  - threads
---

# Treg Free（superdesigndev/treg）：OpenRouter 式 Agent 工具代理閘道、:free 額度機制與授權限制評估

- **來源貼文**：[Threads `@krumjahn`](https://www.threads.com/@krumjahn/post/DhmwILsHJPg)（`2026-12-31`，`1.0 萬` 瀏覽／`63` 讚／`4` 留言／`139` 分享）
- **官方入口**：[treg.to/free](https://treg.to/free)
- **官方開源 Repo**：[superdesigndev/treg](https://github.com/superdesigndev/treg)（建於 `2026-07-15`，最近推送 `2027-01-01`，2027-01-01 查為 `11,807` stars / `1,435` forks / `741` open issues）
- **分析日期**：`2027-01-01`
- **當前狀態**：`🗄️ 已歸檔（純工具與授權評估，尚未申請 key 或安裝技能，不開新 repo、不新增待辦）`
- **相關筆記**：[Greg 一人公司 AI 教科書](2027-01-01-gregisenberg-one-person-business-textbook-eval.md)（Slide 9 直接點名 `Treg or Firecrawl` 作為資料取得層）

## 結論

**`superdesigndev/treg` 的核心價值是「工具界的 OpenRouter + 伺服器端憑證注入代理」**：用單一 token 與 base URL 聚合數千個需要昂貴月費訂閱的商業 API（SEO、社群、公司／名單補齊、廣告庫、爬蟲），不讓各廠商 API Key 暴露在本機 Agent 環境中。`:free` 尾綴提供免綁卡硬上限保護，適合臨時調研；但**非純 Apache-2.0**（禁止作為對外託管 SaaS／商業轉售組件），且台灣公司官方登記資料仍以政府開放資料為準。

---

## 0. 原始資料盤點

- **主貼文與附圖（1 張 `1200×630`）**：介紹 `Treg Free` 一把 API key 每天免費呼叫 `350` 次商業資料、免開廠商帳號與綁卡；查公司信箱／驗證信箱每月各免費 `900` 次（分別串接 11 與 12 家資料商）；端點加 `:free` 達上限自動停止、不轉付費。附圖標註 `10,000 free API calls every month`（LinkedIn / Google / Instagram / YouTube / Meta / Reddit 圖示）。
- **作者回覆（2 則）**：回覆 1 附 `https://treg.to/free`；回覆 2 附個人 Skool 免費社群導流（`skool.com/keith-ai-3958`）。
- **網友與 `@meta.ai` 回覆（4/4 則全讀）**：`@postlibk` 問能否查台灣公司資料，`@meta.ai` 回稱可用 `treg.companies.search:free` / `treg.companies.enrich:free`（各 30 次／天，含在 350 次內），並提醒台灣官方登記統編／負責人／地址應改查經濟部／財政部開放資料 UBN API（`@meta.ai` 屬 AI 自動回覆，具體端點配額細節未逐一登入驗證，僅作參考）。

---

## 1. 官方倉庫與條款一手查核

| 項目 | 查核結果（`superdesigndev/treg` 與 `treg.to` 公開摘要） |
| --- | --- |
| **定位與架構** | 單一 URL + 單一 Token 聚合多廠商 API；**伺服器端注入憑證（Server-Side Credential Injection）**，讓團隊成員的 Agent 可呼叫共用 API 或 CLI 而金鑰不落地至本機。 |
| **`:free` 計費邊界** | 公開文件確認支援 `:free` 尾綴（`$0.00`），團隊免費上限為每天 `350` 次（每小時約 `50` 次）；另有 SEO（6 工具各 30/天）、Social（11 工具 200/天）、Ad Library、Company/Maps 等免費配額，超過停止而不自動扣款。 |
| **授權條款（重要）** | GitHub 標記 `NOASSERTION`，實讀 `LICENSE` 為 **Apache-2.0 + Additional Terms**：允許組織內部商用與自架給自己團隊用，但**禁止**將原版或修改版作為對外託管、受管或商業轉售產品／服務之組件（需 `dev@treg.to` 事前書面授權）。 |
| **隱私政策（`treg.to/privacy`）** | 公開摘要載明僅收註冊信箱、團隊與用量紀錄；憑證加密且不回傳客戶端、不販售、不用於訓練模型；另載入 Google `gtag.js`（拒廣告個人化 Cookie，但註冊／付費時會以雜湊 email 做 Google Ads Enhanced Conversions 轉換比對）。 |

---

## 2. 啟發與適用性評估

- **值得借鑑的架構**：
  - **`:free` 顯式防誤扣尾綴**：比「預設混跑免費與付費額度」更安全，適合接進 AI Agent 避免失控燒錢。
  - **Server-Side Credential Injection**：對應本機 `agent_secrets.py` 思路，把「金鑰不進 prompt／不落地到 agent 視界」做成閘道層屬性。
- **使用邊界**：
  - 若未來需查海外 B2B 公司、競品廣告庫或社群資料，可先以 `:free` 配額試跑（申請前避免放高敏業務查詢）。
  - 查台灣公司官方登記資料（統編、負責人、地址）仍優先用台灣政府開放資料 API，不依賴第三方商業彙整。
  - 若欲安裝倉庫內附之 `skills/`，須先通過 SkillSpector 與 `verify_agent_skill_pack_safety.py`。

---

## 3. 待辦事項

無（純工具與授權評估，設為 `status: archived`）。
