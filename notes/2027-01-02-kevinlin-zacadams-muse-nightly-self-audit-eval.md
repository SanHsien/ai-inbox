---
id: "2027-01-02-kevinlin-zacadams-muse-nightly-self-audit-eval"
title: "Muse 夜間自審與十條維運規則（Zac Adams / Kevin Lin 轉介）：只報告不改檔、前置變更閘門與已處理清單"
source_url: "https://www.facebook.com/groups/1844411460113128/permalink/1861555198398754/"
source_urls:
  - "https://www.facebook.com/groups/1844411460113128/permalink/1861555198398754/"
  - "https://www.facebook.com/groups/metamusetips/posts/1481241103990005/"
  - "https://www.facebook.com/groups/metamusetips/posts/1481189893995126/"
  - "https://www.facebook.com/groups/1085689667580133/permalink/1170129352469497/"
  - "https://www.facebook.com/groups/1085689667580133/permalink/1170140029135096/"
source_platform: "Facebook (Muse AI 實作交流派 / Meta Muse Tips & Tricks)"
author: "Kevin Lin 轉介 / Zac Adams"
analyzed_at: "2027-01-02"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 1
cluster_role: "Muse夜間自審十則"
short_title: "Muse夜間自審十則"
source_review: partial
source_review_note: "以 ego-browser 完整讀取 Kevin Lin 主貼文全文、1 張附圖與全部 12/12 則留言（切換為「所有留言」才看見被過濾的作者來源連結留言）；另直連讀得 Zac Adams（1481241103990005）與 Téra（1481189893995126）原始英文全文。Muse Unlocked 社團兩則原貼文（Phillip Gibson 1170129352469497、Frank Kraft 1170140029135096）僅能讀到社團簡介，未取得原文，僅保留轉述標註。"
source_reviewed_at: "2027-01-02"
source_images: 1
source_replies: 12
tags:
  - muse
  - self-audit
  - memory-hygiene
  - token-guard
  - cron
  - facebook
---

# Muse 夜間自審與十條維運規則（Zac Adams / Kevin Lin 轉介）：只報告不改檔、前置變更閘門與已處理清單

- **轉介貼文**：[Facebook Muse AI 實作交流派 — Kevin Lin](https://www.facebook.com/groups/1844411460113128/permalink/1861555198398754/)（分享短鏈：`https://www.facebook.com/share/p/1FqBvTpHar/`，`2027-01-01 18:08`，`52` 讚／`12` 留言／`17` 分享／`1` 張附圖）
- **核心原始貼文（已直讀）**：
  - [Zac Adams — A FIX FOR MUSE SLOWDOWN AND FORGETFULNESS](https://www.facebook.com/groups/metamusetips/posts/1481241103990005/)（`Meta Muse Tips & Tricks`，含完整十條規則與 Prompt 原文）
  - [Téra — 臥床經營寵物禮品小店](https://www.facebook.com/groups/metamusetips/posts/1481189893995126/)（`Meta Muse Tips & Tricks`）
- **未取得原文之轉述連結**：`Phillip Gibson`（`1170129352469497`）、`Frank Kraft`（`1170140029135096`），位於 `Muse Unlocked` 社團，當前帳號未讀取到原文。
- **分析日期**：`2027-01-02`
- **當前狀態**：`🗄️ 已歸檔（純維運與記憶治理模式參考，不開新 repo、不新增待辦）`
- **相關筆記**：[Seed 雷達法差集觸發省算力](2026-12-25-imchars-seed-radar-cdc-polling-eval.md)、[Muse 先問才做十四條安全規則](2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)、[Papercuts 跨會話踩坑日誌](2026-11-26-claude-md-global-papercuts-log-pattern.md)

## 結論

中文轉介貼文只摘錄了 Zac Adams 做法的 1–3 條（圖卡另帶第 7 條「10% 額度停下問」）；**直讀英文原貼文後取得完整 10 條維運規則**，價值遠高於單純「排凌晨 2:10 自審」——核心是**把低成本腳本閘門、已處理 ID 清單、長期記憶與工作日誌分離、只報告不自刪**組合成防記憶膨脹與防誤刪閉環。

---

## 0. 原始資料盤點

- **轉介貼文與附圖（1 張）**：彙整 4 則國外 Muse 真人案例（Zac Adams 夜間自審、Phillip Gibson 規矩書做 Podcast、Téra 臥床顧小店、Frank Kraft 72 歲兩週上手）。附圖標題為「`它半夜會自己檢查自己 — 凌晨 2:10 自審，先報告，不先動手`」，並補了一條主文沒寫的重點：「`單一任務吃超過 10% 額度就停下來問`」。
- **留言區（12/12 則）**：
  - 切換「`所有留言`」（含被過濾項目）後才讀到 Kevin Lin 的第一則 4 條來源連結留言（在 `最相關` 與 `由新到舊` 皆被 Facebook 過濾隱藏）。
  - 多數留言投「夜班 +1」；唯一實戰警示來自 `Sam Chou`：「`每次硬體自我檢查 記憶體都嚴重不足`」（呼應低記憶體 VM 跑全量自審的真實限制）。
- **一手案例核對**：
  - `Zac Adams` 原文完整載明 10 條規則與可直接貼給 Muse 的 Prompt（見第 1 節）。
  - `Téra` 原文確認為免費版使用者，為保額度主動停掉部分排程，請 Nyx 協助寫部落格、清空分類信箱、盯廠商回信與商品上架。
  - `Phillip Gibson` 與 `Frank Kraft` 原文未能讀取，本篇不把轉述細節當成已查證事實。

---

## 1. Zac Adams 完整十條自審與維運規則（整理自英文原文）

```text
[排程前置]  #5 Cheap Gate (小腳本先問「有沒有變化？」) --無變化--> 立刻靜默結束
                |
                | 有變化
                v
[執行時]    #6 Seen-List (已處理 ID 清單，不重複讀/報)
            #7 Token Guard (單一任務耗用 > 10% 可用額度 --> 停下詢問)
                |
                v
[記憶分層]  #10 Memory is not a diary (長期事實 vs 依日期歸檔工作日誌)
                |
                v
[凌晨自審]  #1 每日 ~02:10 重讀記憶、規矩、身分檔與排程，找重複/過期/矛盾/廢棄排程
            #2 只寫報告，不自行刪改 (等人工核准具體條目)
            #4 Protected List (標註「保留」者永久不再建議刪除)
                |
                | 人工核准後
                v
[安全套用]  #3 先備份並驗證複本 + 留變更紀錄 --> 才執行編輯
            #8 每週雙處備份身分/記憶/規矩 (各留最新 3 份)
            #9 絕不靜默改動人格、身分、規矩或排程
```

---

## 2. 限制與對既有體系的對照

- **限制（提示詞 ≠ 硬保證）**：
  - **#7 的「10% 額度上限」**：若執行環境沒有回傳精確餘額的 API，模型本身無法可靠自算「10%」，必須靠外部配額監控或腳本攔截才算硬閘門。
  - **#1 夜間全量重讀的成本與記憶體**：若記憶檔已膨脹或排程過多，每晚全量塞進 Muse（低 RAM VM）反而會消耗 Token 或觸發記憶體壓力（見留言 `Sam Chou`）；須先做好 #10 分層與 #5 腳本差集閘門。
  - **缺乏獨立實測數據**：Zac 僅述「省下大量 Token、擋掉所有災難」，未附前後數據對照。
- **與維護者既有體系對照**：
  - #5（Cheap Gate）與 #6（Seen-List）對應 [Seed 雷達法差集觸發](2026-12-25-imchars-seed-radar-cdc-polling-eval.md)。
  - #2（只報告不改檔）＋ #3（改前備份）＋ #10（記憶與日誌分離）對應維護者既有 SSOT 規範（`C:\AgentData\memory\` 與 `daily log`／`change_outcomes` 分離）。
  - #1 的夜間自審精神亦呼應 `agent-assets` 每小時事實修正與治理稽核，差別在於本機採確定性 Python 腳本而非每晚喚醒 LLM 全讀。

---

## 3. 待辦事項

無（純維運與記憶治理模式參考，設為 `status: archived`）。
