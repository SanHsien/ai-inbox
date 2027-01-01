---
id: "2027-01-01-krumjahn-seo-audit-skill-eval"
title: "jakezward/seo-audit-skill：共用工單號串聯四件套報告、457 唯一檢查 ID 與 SSRF 缺口評估"
source_url: "https://www.threads.com/@krumjahn/post/Dhokw5ZkcwI"
source_platform: "Threads (@krumjahn) / GitHub"
author: "Keith Rumjahn (@krumjahn) 轉介 / Onsite (jakezward)"
analyzed_at: "2027-01-01"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 4
cluster_role: "SEO體檢與修復管線"
short_title: "seo-audit-skill體檢評估"
source_review: partial
source_review_note: "Threads 標示 9 則留言，未登入狀態讀得 8 則（含作者 2 則回覆）；主貼文與範例封面圖已檢視。核心倉庫 jakezward/seo-audit-skill 的 README.md、LICENSE、SKILL.md、crawl.py 關鍵函式與 references/checks-*.md 檢查 ID 計數皆已實讀核對。"
source_reviewed_at: "2027-01-01"
source_images: 1
source_replies: 8
tags:
  - seo
  - ai-search
  - agent-skills
  - crawl
  - ssrf
  - threads
---

# jakezward/seo-audit-skill：共用工單號串聯四件套報告、457 唯一檢查 ID 與 SSRF 缺口評估

- **來源貼文**：[Threads `@krumjahn`](https://www.threads.com/@krumjahn/post/Dhokw5ZkcwI)（`2027-01-01`，`1.1 萬` 瀏覽／`112` 讚／`9` 留言）
- **核心開源 Repo**：[jakezward/seo-audit-skill](https://github.com/jakezward/seo-audit-skill)（建於 `2026-12-11`，最近推送 `2026-12-15`，2027-01-01 查為 `49` stars / `5` forks / `2` open issues；Demo：[jakezward.github.io/seo-audit-skill](https://jakezward.github.io/seo-audit-skill/)）
- **分析日期**：`2027-01-01`
- **當前狀態**：`🗄️ 已歸檔（純工具架構與風險評估，未安裝至本機、不開新 repo、不新增待辦）`
- **相關筆記**：[搜尋關鍵字缺口檢查](2026-12-31-andreisaioc-search-console-keyword-gap-eval.md)

## 結論

亮點不是「480 項檢查表」，而是**用共用工單號（`J01, J02...`）把簡報式 HTML、9 分頁試算表、說明文件與 AI 修復 Prompt 四檔互連**，解決「報告很長但不知先修哪三項」的痛點。同時須注意兩點：此倉庫亦為付費服務 `Onsite` MCP 的導流入口，且 `crawl.py` **無私有 IP／SSRF 阻擋**，僅適合用於自有公開網域。

---

## 0. 原始資料盤點

- **主貼文與作者回覆**：貼文介紹「18 個免費 skill、最多 480 項 SEO 與 AI 搜尋體檢」；作者回覆 1 附 GitHub，回覆 2 附個人 Skool 免費社群導流。
- **附圖（1 張）**：`example.com` 範例報告封面（`SEO health 40, at risk`、`AI visibility readiness 69, needs work`）。
- **網友留言重點（讀得 8 / 9 則）**：
  - `@afagaming.tw` 問「會檢查多語系結構嗎？」→ 實讀 `crawl.py` 與 `checks-experience.md` 確認有檢查 `lang` 與 `hreflang`。
  - `@loi671105` 擔心「清單太長不知先修哪三件」→ 該 skill 透過合併同模板問題並依商業影響排 `J01, J02...` 處理。
  - `@sl5613_jw` 質疑是否真免費 → 18 個 skill 與離線爬蟲／CSV 模式免費，進階自動化帳號資料接 `Onsite` MCP 才需付費。

---

## 1. 一手查證結果

| 查核項目 | 實測／原文核對結果 |
| --- | --- |
| 「480 項檢查」數量 | 掃描 `skills/seo-audit/references/checks-*.md` 的 `XXX-000` 編號：`checks-access.md` `142`、`checks-ai.md` `25`、`checks-experience.md` `50`、`checks-pages.md` `125`、`checks-trust-and-site-types.md` `140`。**各檔合計 `482`，跨檔去重後為 `457` 個唯一檢查 ID**。 |
| 多語系 `hreflang` | `crawl.py` 解析 `lang` 與 `<link rel="alternate" hreflang=...>`（上限 `50` 筆）；`checks-experience.md` 含 `14` 處 `hreflang` 相關條目（`checks-access.md` `3`、`checks-pages.md` `2`、`checks-trust-and-site-types.md` `1`）。 |
| 授權條款 | **`CC BY-NC-SA 4.0` + 商業工作附加條款**（非純 MIT）：允許於公司或接案中使用並販售**產出報告**，禁止販售、授權或收費提供 skill 本身及其修改版。報告內嵌 Vercel `Geist` / `Geist Mono` 字型為 `SIL OFL 1.1`。 |
| 商業導流預設 | 無 Onsite MCP 時，預設於 HTML 報告加入 `locked` 投影片與 Onsite/Known 導流尾頁；`SKILL.md` 註明需使用者要求 `"cta": false`、`"miniCta": false` 才關閉。 |
| **資安缺口（SSRF）** | `crawl.py` 以標準庫 `urllib.request.urlopen` 手動跟隨轉址，**未見私有 IP / loopback / link-local / cloud metadata 位址過濾**。雖 `SKILL.md` 聲明網頁文字只作資料，但爬不可信網址仍有 SSRF 風險。 |

```text
crawl.py (整站 + robots.txt + sitemap) [+ 選配 GSC/GA4 CSV 或 Onsite MCP]
   |
   +--> seo-audit-<domain>.html      (簡報式報告，預設含 Onsite 尾頁)
   +--> seo-audit-<domain>.xlsx      (9 分頁試算表，無 openpyxl 降級 CSV)
   +--> seo-audit-<domain>-doc.html  (白話說明 + 可勾選清單)
   +--> fix-prompt-<domain>.txt      (指向精確試算表列號的 AI 修復指令)
   (四檔共用工單號 J01, J02... 互相連結)
```

---

## 2. 啟發與適用性評估

- **值得借鑑的設計**：多檔共用工單號（`J01, J02...`）與精確試算表列號串聯「報告 → 試算表 → AI 修復 Prompt」，以及無外部資料時明標「`Not checked` + 不編造數字」的誠實邊界。
- **不直接安裝原因**：目前無頻繁整站 SEO 稽核需求；若未來需要安裝，須先跑 SkillSpector 與 `verify_agent_skill_pack_safety.py`，且僅用於自有公開網域（或先為 `crawl.py` 補上 SSRF 防護）。

---

## 3. 待辦事項

無（純工具架構與風險評估，設為 `status: archived`）。
