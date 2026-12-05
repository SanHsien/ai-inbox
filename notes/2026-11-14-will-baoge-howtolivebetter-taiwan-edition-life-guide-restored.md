---
id: "2026-11-14-will-baoge-howtolivebetter-taiwan-edition-life-guide-restored"
title: "Will 保哥改寫《高性價比人生指南》台灣版：772 條建議 + life-decision-guide skill（未逐條核完）"
source_url: "https://www.facebook.com/share/1BvwoVnL6f/"
source_platform: "facebook"
author: "Will 保哥（doggy8088）"
analyzed_at: "2026-11-14"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; codex/gpt-6.2-sol@01a21765-3f7c-7ed1-93a3-ae4311b8a38b"
revised_at: "2026-12-05"
status: archived
cluster: 3
cluster_role: "人生指南Skill"
short_title: "台灣版人生指南"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 1
source_replies: 31
tags:
  - howtolivebetter
  - doggy8088
  - life-guide
  - agent-skill
  - zh-tw
  - localization
  - opencc
  - cc-by-4-0
  - claude-code
  - codex
---

## 0. 原始資料盤點

> 2026-11-17 以未登入瀏覽器重看原貼文（發文 2026-11-07；693 個心情、33 則留言、200 次分享），讀到貼文全文與「最相關」排序下的 23 則留言。同日以登入狀態補讀：改用「所有留言」排序、捲到底並展開回覆串，共讀到 31 則（作者 14 則＋網友 17 則）；剩下 2 則平台不顯示。

- **作者圖片**：貼文本身沒有上傳圖片，只有線上版的連結預覽卡：標語是用最少的錢、時間和精力換回壽命、金錢和自由，下方四個徽章寫 772 條建議、A 級證據 478 條、2291 條原始文獻連結、可按性價比篩選。另看了作者在留言回覆裡附的 1 張截圖（計入 `source_images`）：線上版第 1 節第 2 條，標題已是「騎機車、電動腳踏車戴安全帽並扣好」，條目上有性價比高、證據 A 級、「11 月 4 日改過」等標籤，以及成本／收益／備註三欄與可展開的來源；左側有「我的情況」篩選（懷孕、有小孩、家有老人、年齡層）與章節目錄。
- **作者留言補充**：
  - 第一則留言放 repo 連結，說明歡迎先發 Issue 討論、直接發 PR 也可以但要講清楚意圖。
  - 對「AI 胡言亂語、數據與電話不準怎麼辦」的回應：每條建議都有來源；請發 Issue 一起改，不要只當網路警察。並貼出自己做的示範——Issue #1（全書電話號碼查證）與 PR #2（電話全數修好）。
  - 對用語問題：承認「確認無數次仍難免遺漏」，當場把「戴頭盔」改成「戴安全帽」並回報已改好。
  - README 第一段被指出還寫著依中國大陸現行規定，作者回覆已修正。
- **網友留言重點**：
  - **曾理碩**：README 第一段仍寫「按中國大陸的現行規定寫」（作者已修）。
  - **James Ho**：內容混有美國與中國的數據，問是否都做過事實查核。
  - **James Ho（登入補讀）**：進一步建議放免責聲明，說明資料可能過期，舉例「繫安全帶降四成」引的是 2005 年的日本資料，並附了台灣車輛安全資訊網站的頁面。作者回覆請他照 Issue #1 的方式回報。
  - **熊嘉權（登入補讀）**：指出用詞跟幣值幾乎都沒改到。作者先請他給連結（全書有 772 條），之後回覆幣值應該都改好了。
  - **李建勳**：在地化可以讓 agent 再審一輪，舉例「戴頭盔」在台灣應是「安全帽」（作者已修）。
  - **TR Wang**：指出一處用字（困→睏）。**Watson Chen**：AI 建議有風險。**Yich Lin**：給了原作者背景的懶人包（全端自由業者，用科學論證精神談價值觀）。其餘是道謝。
- **對分析的影響**：
  - **原稿寫「Facebook 全文被截斷，只取得 og 摘要」，這次已讀到全文與留言**，資料來源說明已改。貼文另外寫明授權是 CC-BY-4.0 與 MIT，並說修改意見會經討論與投票後補入。
  - **留言印證了原稿的主要疑慮，而且給了具體例子**：發文當下 README 還留著大陸語境的句子、正文還有大陸用語、電話有錯。「內容由大陸語境轉換而來、可信度要打折」不是推測。
  - **但修正速度比原稿描述的快**：以 GitHub API 查（2026-11-17），台灣版 repo 從發文當天到 11-10 共開了 24 個 Issue／PR，全部已關閉，內容包括全書電話查證（26 支號碼，24 支正確、1 支過時、1 份文件整篇仍是大陸版）、制度數字第一輪查核、人民幣成本欄全面改台灣價格、11-08 全書掃描修 12 處錯誤、常備藥用語、育兒文件改寫為台灣版。自動化檢查雖涵蓋急難電話、地域說明、部分制度殘句、結構與引用/統計檢查，仍不等於逐條事實查核，法規與制度正確性仍須人工校訂。風險表與結論已補上這段。
  - **「譯者自述全書還沒逐條核完」仍然有效**：`其他語言.md` 台灣列 2026-11-17 仍是這句話。評分與處置不變。
  - **登入補讀多一個疑慮：引用的資料年份偏舊**。留言舉的例子是 2005 年的日本數據；「每條都有來源」不等於來源夠新。台灣版 README 開頭現在有一段說明（2026-11-17 查）：內容可能過時或有錯，辦事、看病、打官司以當地機關、醫師與律師說法為準。風險表「未驗證」列原本就涵蓋證據等級未逐條查核，不另加列；幣值一項與上面「成本欄改台灣價格」的 Issue 紀錄相符。評分與處置不變。
  - 星數更新：台灣版 120 stars、17 forks（2026-11-17）。

---

## Executive Summary

**Will 保哥的技術交流中心**（Facebook）宣布把網路廣傳、擁有 74.1K stars 的《高性價比人生指南》改寫為台灣版：把中國大陸的法規與生活習慣改成台灣資訊。貼文語氣是「請認真看，不要叫 AI 看」。

資料來源說明：建檔時 Facebook 全文被截斷，只取得 og 摘要；2026-11-17 已用瀏覽器讀到貼文全文與留言（見第 0 節）。貼文沒有技術細節，以下內容仍以 GitHub 倉庫實讀為準。

核心事實：

- **原專案**：`eternity4719/HowToLiveBetter`，**75,646 stars、6,703 forks**（貼文時為 74.1K），CC-BY-4.0，2026-09-07 建立，2026-11-12 仍在更新，open issues 17。
- **台灣版**：`doggy8088/HowToLiveBetter`（fork，預設分支 `zh-tw`），116 stars、16 forks，2026-11-04 建立，線上版 `how-to-live-better.gh.miniasp.com`。
- **個人維護 Fork**：`SanHsien/HowToLiveBetter`（fork 自 `doggy8088/HowToLiveBetter`，root upstream 為 `eternity4719`），本地路徑 `C:\GitHub\HowToLiveBetter`。
- 內容：772 條建議，每條標「花掉什麼、換回什麼、證據等級 A/B/C」，主要引用期刊論文與官方文件（少數案件依規則可收錄署名原創新聞報導並附存檔）；書分 30 多節（不要早死、不要浪費錢、法律紅線、緊急情況、租房與買房、看病、出國等）。
- **譯者自述「全書還沒逐條核完」**（`其他語言.md` 台灣列），內容可信度需打折。

---

## 技術架構深挖

### 倉庫結構（台灣版 `zh-tw` 分支）

```
doggy8088/HowToLiveBetter (zh-tw)
├── book/01..33+-*.md            # 正文，每節 20–180 KB
├── docs/*.md、docs/核實記錄/     # 長文與核實記錄
├── skills/life-decision-guide/   # AI skill 正本（Claude Code + Codex 共用）
├── .claude/skills/life-decision-guide/SKILL.md   # 薄殼，指向正本
├── AGENTS.md / CLAUDE.md (123 KB) # 改書規則（檔名 CLAUDE.md 只是歷史原因）
├── index.html                    # 線上檢索頁 + 性價比篩選 + 生活自查
├── .github/workflows/{book,links,zh-tw-locale}.yml
├── tools/check-zh-tw-locale.mjs  # 檢查急難電話、地域說明與大陸制度殘句（審限、跨省就醫、ICP、公積金等）
└── LICENSE (CC BY 4.0) + LICENSE-CODE
```

下載格式：PDF、EPUB、離線單檔 HTML、Anki 牌組（`epub-latest` release）。

### 台灣化流程（由 commit 與 workflow 還原）

```
上游 main（簡體，大陸語境）
   │  同步（例：「zh-tw: 同步上游 36c7856 並重產繁體中文版」）
   ▼
重產管線：opencc tw2 繁簡與用語轉換 + PROTECT 檔名（避免 文件名↔檔名 震盪）
   ▼
人工校訂：SKILL.md「法律支持你」審限、急難電話、制度內容
   ▼
   ├── zh-tw-locale.yml：只檢查急難電話、地域與制度用語及 skill 結構
   └── book.yml：檢查引用與統計並建置 EPUB、PDF、離線 HTML、Anki
          └── 非 pull_request 事件以 GitHub token 發布到 epub-latest
```

**自動檢查的範圍**包含急難電話、地域說明、部分制度殘句（如審限、跨省就醫、ICP、公積金）及結構、引用與統計。法規、健保、勞保仍需人工逐條核對，譯者表示尚未全部核完。流程依固定版本的 [台灣化檢查](https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/.github/workflows/zh-tw-locale.yml) 和 [電子書建置](https://github.com/doggy8088/HowToLiveBetter/blob/5f9301639680acb6723131e2e071501c96c9986b/.github/workflows/book.yml)。電子書流程宣告 `contents: write`，發布步驟使用 `github.token`。

### 上游寫作規則（CLAUDE.md 節錄，值得借鏡）

- 每條必答兩題：花掉什麼、換回什麼；四種資源（壽命、時間精力、金錢、人身自由）**分開算，不互相折算**。
- 證據分級 A（薈萃分析/大型佇列/RCT，有具體數字）、B（有研究但難量化）、C（作者經驗或共識）；有爭議者必須標「爭議」並列反方證據。
- 只引原始文獻（DOI/PubMed、WHO/CDC/官方機構）；禁止知乎、公眾號等二手轉述；一手媒體報導僅在五個條件滿足時收錄，且不得用來撐收益量級或上調證據等級。
- 寫「法律支持你」必須同時寫過程成本（要不要打官司、多久、誰出律師費）。
- 涉及他人時依受益人四檔（自己、直系親屬、朋友同事、陌生人）分開算，寫陌生人時必須寫風險面。

### `life-decision-guide` skill 設計（實讀）

| 設計 | 內容 |
|------|------|
| 觸發詞 | 該不該、值不值、要不要、划不划算、怎麼選、幫我決定、這樣犯法嗎、能領什麼、先做什麼、性價比 |
| 核心規則 | **沒查到就別答**：每個數字、法條、結論必須指回某節某條；指不回去就直說書裡沒寫，常識判斷需標明是常識；不得憑記憶補數字、DOI、法條款號 |
| 第 0 步 | 先判斷是否要馬上停下：急症、火場、溺水 → 先說 119；犯罪暴力 → 110；自殺念頭且人清醒 → 1925 安心專線；已發生危險 → 119（必要時加 110），不要只給 1925 |
| 在地化 | 明確寫「不要把 120、12356 當成台灣電話」；119/110/1925 附官方頁連結與查閱日（2026-11-07） |
| 取得正文 | 隨包 `references/book/`（離線）→ 本地倉庫 → 遠端 `git clone --depth 1`，或 `curl` 取 raw 檔 |
| 輸出 | 按成本、收益量級、證據等級排序，並標「出自第幾節第幾條」 |

---

## 風險與疑點

| 項目 | 評估 |
|------|------|
| **內容未逐條核完** | 譯者自述全書未逐條核對（2026-11-17 仍是這句）；醫療、法律、保險、緊急處置條目可能殘留大陸制度或轉換錯誤。留言區有實例：README 殘留大陸語境句子、「頭盔」用語、電話有誤，皆已修 |
| **查核進度** | 發文後四天內 24 個 Issue／PR 全數關閉：電話全書查證、制度數字第一輪、成本欄改台灣價格、全書掃描修 12 處等。屬抽查與主題式查核，不是逐條 |
| **高風險領域** | 內容涉及急救、用藥、法律責任、投資與保險，錯誤成本高；屬參考資料，不構成專業意見 |
| **自動轉換風險** | opencc 用語轉換有已知震盪（commit 已修一例），僅靠人工校訂補洞 |
| **遠端取得正文** | skill 在無本地副本時以 `git clone` 或 `curl` 抓遠端檔案作為回答依據；來源是作者個人倉庫的活分支（`zh-tw`），內容會變動，屬可變來源 |
| **規模** | `book/` 每節 20–180 KB、CLAUDE.md 123 KB；整包載入 context 成本高，skill 靠 `index.tsv` 與節定位來避免 |
| **授權** | 書 CC-BY-4.0（需署名）；程式 `LICENSE-CODE`；fork 屬合法再創作，需保留署名 |
| **上游敏感性** | 上游收錄境外一手媒體報導與敏感法律條目，內容立場需自行判斷 |
| **未驗證** | 條目的證據等級、DOI、台灣法規現行性均未逐條查核；僅確認倉庫結構、skill 規則與 fork 關係 |

---

## 與本機防線對照

- **來源明確**：作者 Will 保哥（doggy8088）長期經營台灣技術社群，倉庫與 Facebook 貼文互相對得上；上游身分為 `eternity4719`。
- **本地 Fork 與安全配置**：本機已完成個人維護 fork（`SanHsien/HowToLiveBetter`）並 clone 至標準路徑 `C:\GitHub\HowToLiveBetter`。遠端防線將 `origin` 設為 `SanHsien/HowToLiveBetter`，並將 `upstream`（`doggy8088`）與 `upstream-root`（`eternity4719`）之 push URL 設為 `DISABLE`，可阻止經指定 `upstream` remote 名稱的一般 Git 推送；但 GitHub CLI（`gh pr create`）仍可另選 PR 目標倉庫，開立 PR 時仍須明寫 `--repo SanHsien/HowToLiveBetter` 並核對建立後 URL。
- **零信任**：skill 為只讀指引，不含 hook 或安裝腳本；唯一的外部取得是 `git clone`/`curl` 抓 Markdown。若要採用，直接使用本地 `C:\GitHub\HowToLiveBetter` 離線副本，避免讓 agent 即時抓外部活分支。
- **可借用的設計**：「沒查到就別答、每條指回出處」與本機「回報前要實跑」的原則同源，可移植到本機知識庫型 skill。
- **不建議**：以此 skill 取代專業醫療或法律意見；任何涉及用藥、急救、訴訟的結論都要回到官方原文核對。

---

## 評估結論與處置

**評分：⭐⭐⭐（3/5）**

作為「引用導向」的知識庫與 skill 設計範例，品質高：證據分級、來源規範、在地化急難電話與「沒查到就別答」都做得扎實。扣分：內容由大陸語境轉換而來，**譯者自述未逐條核完**，高風險領域的可信度無法保證；貼文本身是推薦與宣傳，沒有新的技術細節。

**處置**：本機已 fork 並 clone 至 `C:\GitHub\HowToLiveBetter`，具備獨立維護與離線查閱環境。若要查閱正文或試用 skill，應直接引用本地 clone 正文目錄（`C:\GitHub\HowToLiveBetter\book\`；若要使用壓縮包內的 `references/book/` 配置，須先建置並解開離線 skill 包），切勿讓 agent 聯網即時抓外部活分支；高風險條目（健保、勞保、租賃、急救電話）須先抽樣對照台灣法規官方原文再決定是否採納。

**參考連結**：
- 個人 Fork：https://github.com/SanHsien/HowToLiveBetter
- 台灣版：https://github.com/doggy8088/HowToLiveBetter
- 台灣版事實查核紀錄（示範用的第一則）：https://github.com/doggy8088/HowToLiveBetter/issues/1
- 線上版：https://how-to-live-better.gh.miniasp.com/
- 上游：https://github.com/eternity4719/HowToLiveBetter
