---
id: "2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval"
title: "維護者整理與凱文大叔（@cai.chengkai）Threads 整合：《Muse @muse.ai 信箱攻略、muse-find-a-way 台灣換路技能與 Humanizer-zh-TW 去 AI 味／口播提示詞》"
source_url: "https://www.threads.com/@cai.chengkai/post/Dg1chkskg36"
source_urls:
  - "https://www.threads.com/share/BAVDgYCW1F"
  - "https://www.threads.com/@cai.chengkai/post/Dg1chkskg36"
  - "https://www.threads.com/@cai.chengkai/post/Dg1dit2EkBX"
  - "https://github.com/kevintsai1202/muse-find-a-way"
  - "https://github.com/kevintsai1202/Humanizer-zh-TW"
source_platform: "Threads (@cai.chengkai) / GitHub / local-maintainer-guide"
author: "凱文大叔 (@cai.chengkai / kevintsai1202) ＋ 維護者提供（本機整理稿）"
analyzed_at: "2026-12-13"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4; antigravity/gemini-4-carbon@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "codex/gpt-6@01a24595-db69-7382-b4ee-ea8e4308054a"
revised_at: "2026-12-27"
source_reviewed_at: "2026-12-23"
source_images: 0
source_replies: 61
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 61 則／平台顯示 91，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-13 完整讀取維護者提供之兩份本機 Markdown 檔（`Muse_實用功能_應用場景與__muse.ai_信箱全攻略.md` 93 行；`humanizer-zh-tw-整合提示詞.md` 260 行，整合自 2026-12-12 唯讀稽核後安裝之 MIT 授權 `humanizer-zh-tw` 技能並排除浮水印清理功能，全文收錄於 `templates/muse-humanizer-zh-tw-prompt.md`）。同日並透過瀏覽器完整讀取凱文大叔（@cai.chengkai）Threads 雙段串文（Part 1 `Dg1chkskg36` 於 2026-12-12 12:28 +08:00 發布，7.6 萬瀏覽、427 讚、68 留言；Part 2 `Dg1dit2EkBX` 於 2026-12-12 12:37 +08:00 發布，17 讚、1 留言；正文 0 附圖，受未登入牆限制僅讀取頂部 3 串共 11/69 則留言與回覆），並對兩座推薦 GitHub 倉庫進行隔離唯讀檢閱與靜態安檢：`kevintsai1202/muse-find-a-way`（HEAD `1cd80f6f1790eb74ad7983b1a5e10422246b69e9`，MIT，`verify_agent_skill_pack_safety.py --pack` EXIT=0、22 檔、FAIL 0、REVIEW 2）與 `kevintsai1202/Humanizer-zh-TW`（HEAD `51d4c48f9469ac35d30d9aae35bb82690c9593f9`，MIT，EXIT=0、35 檔、FAIL 0、REVIEW 2）。"
status: done
cluster: 1
cluster_role: "Muse攻略與雙技能"
short_title: "Muse攻略與換路去AI味"
tags:
  - muse-bot
  - meta-muse
  - muse-mail
  - muse-find-a-way
  - humanizer-zh-tw
  - prompt-engineering
  - zhtw-vocab
  - threads
---

# 維護者整理與凱文大叔（@cai.chengkai）Threads 整合：《Muse @muse.ai 信箱攻略、muse-find-a-way 台灣換路技能與 Humanizer-zh-TW 去 AI 味／口播提示詞》

- **來源素材**：
  1. 維護者本機整理稿 `Muse_實用功能_應用場景與__muse.ai_信箱全攻略.md`（`93` 行）：補充 `@muse.ai` 專屬信箱、Apple Watch／WhatsApp 入口、多視窗記憶互通、8 大應用場景與收費額度。
  2. 維護者本機整理稿 `humanizer-zh-tw-整合提示詞.md`（`260` 行）：整合自 `2026-12-12` 唯讀稽核後安裝之 `humanizer-zh-tw`（MIT 授權），排除浮水印清理功能，新增台灣華語旁白規範，全文已收錄為範本 [`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md)。
  3. 凱文大叔（`@cai.chengkai`）Threads 雙段串文：[Part 1 `Dg1chkskg36`](https://www.threads.com/@cai.chengkai/post/Dg1chkskg36)（短網址 `https://www.threads.com/share/BAVDgYCW1F`，`2026-12-12 12:28 +08:00`）、[Part 2 `Dg1dit2EkBX`](https://www.threads.com/@cai.chengkai/post/Dg1dit2EkBX)（`2026-12-12 12:37 +08:00`）。
  4. 推薦開源倉庫：[`kevintsai1202/muse-find-a-way`](https://github.com/kevintsai1202/muse-find-a-way)（`v1.5`，HEAD `1cd80f6f1790eb74ad7983b1a5e10422246b69e9`，MIT，fork 自 `sanshao85/muse-find-a-way`）與 [`kevintsai1202/Humanizer-zh-TW`](https://github.com/kevintsai1202/Humanizer-zh-TW)（HEAD `51d4c48f9469ac35d30d9aae35bb82690c9593f9`，MIT，fork 自 `op7418/Humanizer-zh`）。
- **分析日期**：`2026-12-13`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-12-11-bnext-fc-muse-hands-on-soul-eval.md`](2026-12-11-bnext-fc-muse-hands-on-soul-eval.md)（`Soul` 對話約定 vs `Connectors` 硬邊界、排程與 `Library` Artifacts）
  - [`notes/2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md`](2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md)（台灣 `11` 家合作夥伴、自訂連接器與記憶殘留提醒）
  - [`notes/2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md`](2026-12-10-magic-ai-art-meta-muse-ai-taiwan-launch-eval.md)（台灣上線實測之免費影片生成與中文口播缺陷）
  - [`docs/speak-human-tw-assessment.md`](../docs/speak-human-tw-assessment.md)（前期 `Raymondhou0917/speak-human-tw` 詞彙與 38 類痕跡唯讀評估）
  - [`notes/2026-10-17-agent-reach-social-intelligence.md`](2026-10-17-agent-reach-social-intelligence.md)（`templates/agent-reach/SKILL.md` 多平台公開檢索路由與 Cookie 警訊）

---

## 0. 原始資料盤點（本機攻略、Threads 串文與雙 GitHub 倉庫唯讀稽核）

### 0.1 Muse 實用功能、應用場景與 `@muse.ai` 信箱全攻略

- **跨平台入口與多工記憶**：支援 iOS、Android、Web、WhatsApp 及 **Apple Watch 語音指令／預訂進度查看**；可開多視窗分頭交辦，各視窗間記憶互通，話題丟錯視窗會自動轉移。
- **權限與地區限制補充**：
  - 依審查引用的[官方權限文件](https://www.meta.com/help/superintelligence/1385290430137537/)，購買須每次核准；寄信、刪信與取消訂閱等其他操作依權限設定執行，持續授權可能免除後續詢問，不能一概視為逐次確認；**直接付款功能目前僅限美國，台灣尚未開放**。
  - 可自訂權限（僅讀信、不寄信）並於「設定 → 資料控制」關閉對話訓練。
  - 台灣在地服務 `11` 家夥伴（momo、PChome、蝦皮購物、91APP、ASUS；長榮航空；Agoda、KKday、Klook；FunNow、inline）與先前 `bnext-93450` 一致。
- **`@muse.ai` 專屬信箱（Muse Mail，關鍵隔離模式）**：
  - **設計價值**：配置獨立 `<自訂名稱>@muse.ai` 信箱，**無須交出個人 Gmail／Outlook 收件匣 OAuth 權限**即可讓 AI 處理信件。
  - **開通三步驟**：對話輸入「幫我設定 Muse Mail」或頭像右上角信封建立 → 搶註 `@muse.ai` 名稱（**建立後不可更改**；傳送者姓名可隨時改）→ 驗證個人 Email，讓 Muse 辨識本人轉寄的指示。
  - **四大實戰用法**：轉寄交辦待辦／行事曆、以助理身分對外寄信（寄出前預覽核准）、電子報與帳單集中站、多人信件往來 CC 協作。
- **8 大應用場景增量細節**：
  1. 平日定時晨間簡報（行程＋天氣＋新聞一句話摘要）。
  2. 專屬旅遊／專案空間＋`Library` 結構化 `Artifacts`（表格／PDF）。
  3. 免費影片生成：適合作為短劇／MV **墊檔畫面**，節省 Kling、Seedance、Wan 等付費額度。
  4. IG 收藏 Reels 轉購物清單／旅遊餐廳貼文轉多日行程 PDF、串接 IG/FB 廣告與 Google 商家檔案。
  5. 個人信箱清理（刪前確認並留紀錄）與特定來信監控。
  6. 行事曆排程自動計算通勤並預留 **15 分鐘緩衝車程**、出門天氣帶傘提醒。
  7. 全網比價／降價通知／送禮建議／定期扣款訂閱健檢與取消。
  8. 運動訓練計畫＋遊戲化角色打卡。
- **收費方案與每週 Token 額度**：
  - **免費版**：`\$0`（日常額度充足，註冊後 `48` 小時內輸入有效邀請碼雙方可得額外代幣）。
  - **Power**：`\$20 USD / 月`，每週 `5 億` Token。
  - **Maximum**：`\$100 USD / 月`，每週 `30 億` Token（台灣實際價格以 App 內顯示為準）。

### 0.2 `Humanizer-zh-TW` 溯源與整合提示詞（台灣繁中去 AI 味＋台灣華語旁白）

- **上游來源與靜態安檢（`2026-12-13` 查證）**：
  - 對應 `@cai.chengkai` Threads Part 2 推薦倉庫 [`kevintsai1202/Humanizer-zh-TW`](https://github.com/kevintsai1202/Humanizer-zh-TW)（HEAD `51d4c48f9469ac35d30d9aae35bb82690c9593f9`，`1,009` stars / `63` forks，MIT 授權，fork 自 `op7418/Humanizer-zh`）。
  - 隔離淺層 clone 執行 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <目錄>` 結果：`EXIT=0`，掃描 `35` 檔、`FAIL 0`、`REVIEW 2`（`.git/hooks/pre-receive.sample` 及測試樣本 `tests/fixtures/cases.json` 第 `/17/input` 條提及「視為同意」）。
  - 上游 HEAD `51d4c48f` 新增之第 5 條編輯約束（「回覆陌生人時，不要假裝認識對方」）已同步收錄於維護者整理版提示詞；上游另附 `text-watermark-cleaner-zh-tw/` 子目錄與 Python/PowerShell 腳本，本庫依維護者明確指示**完全排除、不納入亦不安裝**。
- **本庫收錄與硬邊界**：
  - [本庫旁白範本](../templates/muse-humanizer-zh-tw-prompt.md) 於 2026-12-27 補上來源、修改說明及[固定版本的完整 MIT 著作權與許可聲明](https://github.com/kevintsai1202/Humanizer-zh-TW/blob/51d4c48f9469ac35d30d9aae35bb82690c9593f9/LICENSE)。第 9 節是本庫為台灣華語旁白加入的規範。
  - **硬邊界（第 0 節）**：僅做文字潤飾；**明確禁止安裝或執行 `text-watermark-cleaner-zh-tw`、禁止檢查不可見 Unicode／zero-width 字元或 AI 浮水印，完成後亦不主動詢問浮水印**，且不將「去 AI 味」混同為「通過 AI 偵測」。
  - **核心規則（第 1–8 節）**：5 項優先序編輯約束（保留事實與確定程度、不擅自擴寫、貼合作者聲音等）、台灣繁體中文全形標點與「」／『』規範、5 步工作流、A–F 共 `31` 條模式線索、檔案／程式碼區塊保護、交付前 7 項核對與選配 `50` 分制品質評分。
  - **台灣華語旁白新增規範（第 9 節）**：針對影片旁白、Podcast 與 AI 語音生成補齊腔調（輕化捲舌、少兒化音、台灣讀音）、台灣用語對照（`影片／軟體／行動電話／機車／公車／捷運／超商／訂閱／貼文` vs 大陸慣用詞）、語調氣口、格式符號不唸出與數字口語唸法，補上 `2026-12-10-magic-ai-art` 實測所見的 Muse 中文口播／用詞缺陷。**比較前提更正**：「手機」與「行動電話」均可使用；依審查引用的[教育部辭典](https://dict.concised.moe.edu.tw/dictView.jsp?ID=45231&la=0&powerMode=0)，「手機」不是應避免的大陸用語。2026-12-27 已修正範本第 9.2 節，兩者都保留，不自動替換。

### 0.3 凱文大叔（`@cai.chengkai`）Threads 串文與 `kevintsai1202/muse-find-a-way` 唯讀稽核

- **Threads 串文與可見留言（`partial`）**：頁首 `source_review_note` 記載 2026-12-13 未登入時讀到 11／69 則，當時有 58 則未讀。文末「補讀紀錄（2026-12-23）」記載登入後累計讀到 61 則，平台顯示 91 則。下列為首讀紀錄。
  - **Part 1（`Dg1chkskg36`）**：分享給 Muse 使用的台灣化防放棄技能 [`kevintsai1202/muse-find-a-way`](https://github.com/kevintsai1202/muse-find-a-way)，貼文中反白安裝指令要求只把 `skills/find-a-way` 放進自訂技能目錄，並把 `AGENTS-addon.md` 加到 `AGENTS.md` 末尾且強調「加之前先給我看」。
  - **Part 2（`Dg1dit2EkBX`）**：補充去 AI 味技能 `kevintsai1202/Humanizer-zh-TW`。
  - **頂部 3 串（`11` 則）可見留言實況**：
    - `@sugar_0319` 詢問用途，作者回覆專治 Muse 被網站擋住就直接放棄的毛病並補強台灣常用網站檢索；同時提到可貼網址或請其撰寫技能。
    - `@tobyamit` 詢問第二步如何將 `AGENTS-addon.md` 併入 `AGENTS.md`。
    - **`@dingyuan_17` 與作者關於 `AGENTS.md` 權限的關鍵對話**：`@dingyuan_17` 提醒有些 Muse 會擋改動 `AGENT`（`AGENTS.md`）檔案、遭遇安全檢查失敗須自行去系統檔案修改；作者 `@cai.chengkai` 回覆「**我是把權限都開給它自己改了😂**」。
- **`kevintsai1202/muse-find-a-way` 一手倉庫稽核（HEAD `1cd80f6f1790eb74ad7983b1a5e10422246b69e9`）**：
  - **基本資料與安檢**：fork 自 `sanshao85/muse-find-a-way`（三少科技），`v1.5` 台灣繁體中文版（`9` stars / `2` forks，MIT 授權），全倉僅含 7 個純文字／Markdown 檔案、**無任何可執行程式碼**。隔離淺層 clone 執行 `verify_agent_skill_pack_safety.py --pack` 結果：`EXIT=0`，掃描 `22` 檔、`FAIL 0`、`REVIEW 2`（`.git/hooks/pre-receive.sample` 及 `skills/find-a-way/vetting.md` 第 10 行示警「有沒有 `curl ... | bash` 這類一行裝好的寫法？」屬防禦提醒而非執行指令）。
  - **實測數據歸屬邊界**：上游 README 記載「三少科技於 `2026-12-11` 以 `24` 道常見任務測試（無技能時 `15` 做好、`5` 做一半、`4` 直接放棄），開發集 `11` 題放棄率自 `45%`（`5` 題）降至 `0` 題（`v1.2`），留出集 `14` 題做成數自 `10` 升至 `13`（`v1.3`）」——**明確標註為上游作者單次執行自述、具隨機性且本庫未獨立重現**。
  - **三條核心規則與兩份清單架構（`SKILL.md` / `routes.md` / `vetting.md`）**：
    1. **先換路，再交回**：說「做不到」前至少嘗試 3 條不同路線（同網址重試不算）；關鍵是區分使用者拒絕遙測請求（如 `microsoft.com`）時的「**換路**」（改走完全不聯絡該域名的公開路徑繼續）與「**繞過**」（換個方式把同資料送往被拒目標，嚴禁）。
    2. **只走正門**：僅拿公開內容，不繞付費牆、不破解、不代登入；`v1.4` 明文把付費文章的轉載、鏡像站、網頁封存與閱讀模式全文列為繞付費牆並禁止讀取。
    3. **交付前防編造對帳**：針對 `v1.2`/`v1.3` 實測發現的編造缺陷（假引文、將 A 內容配 B 連結、對被摺疊或未載入的留言腦補內文）規定：引號只放原文逐字複製、內容與連結須出自同一次讀取、交付前隨機抽 2 條回原文複核、未見內文只許寫「內文沒讀到」。
    4. **`routes.md`（6 類常見卡點）**：針對「連結打不開／影片逐字稿／訂餐廳買東西／查價格資料／檔案 OCR／裝新工具」補齊台灣在地公開入口（Threads/IG/FB/Dcard/PTT/Mobile01/巴哈姆特/痞客邦/方格子、中央社等台灣媒體、inline/EZTABLE/KKTIX/拓元/ibon、蝦皮/momo/PChome/飛比/比價王、`data.gov.tw`、中央氣象署、台鐵高鐵、591/104）。其中提及第三方唯讀檢視器與外部閱讀代理（如 `r.jina.ai`）時，本庫須加註零信任與外傳網址隱私邊界。
    5. **`vetting.md`（6 項第三方程式碼檢查）**：要求檢查來源、LICENSE、是否讀 Cookie/金鑰或修改 `AGENTS.md`、安裝進獨立資料夾並徵得使用者點頭後方可執行。

---

## 1. 對現有系統的啟發與安全邊界

1. **郵件權限隔離首選 `@muse.ai` 轉寄模式**：在既有的「不把個人主力 Gmail/Outlook 讀寫權限交給閉源雲端 SaaS」原則下，`@muse.ai` 專屬信箱提供了一個實用的中繼隔離層——僅手動轉寄或以特定電子報／帳單分流，不交出主收件匣 OAuth。
2. **免費影片生成僅作墊檔，中文口播交給提示詞約束與本機流程**：Muse 影片僅當墊檔畫面節省付費額度；講稿與口播規則可直接套用 [`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md) 第 9 節。
3. **防編造對帳與「拒絕單一請求＝換路而非棄案」可直接借鏡**：`muse-find-a-way` 的「只許在引號內放逐字原文」、「沒讀到留言內文就明說沒讀到」、「抽 2 條回原文核對」與本庫 [`docs/source-review-sop.md`](../docs/source-review-sop.md) 精神完全同向；台灣常用公開平台清單則可補強偏重中國大陸平台的 [`templates/agent-reach/SKILL.md`](../templates/agent-reach/SKILL.md)。
4. **嚴禁放開 Agent 自動改寫 `AGENTS.md` 權限（反模式警示）**：留言區 `@cai.chengkai` 提及「把權限都開給它自己改 `AGENTS.md`」，實務上等於讓代理或外部技能提示詞得以任意篡改長期行為準則與安全規則（連 `muse-find-a-way` 自身的 `vetting.md` 第 3 項都警示不可任意改動 `AGENTS.md`）。本庫與本機環境維持人工／審查核准制，絕不常態開放 `AGENTS.md` 自動寫入權限。
5. **台灣用語對照表可反哺 `SanHsien/zhtw-vocab-guard`**：`templates/muse-humanizer-zh-tw-prompt.md` 第 9.2 節列出多組高頻台灣／大陸用詞對照（如 `機車／摩托車`、`公車／公交`、`捷運／地鐵`、`超商／便利店`、`貼文／帖子`），值得對照既有 [`docs/speak-human-tw-assessment.md`](../docs/speak-human-tw-assessment.md) 評估是否納入保守候選清單。

---

## 2. 可執行待辦任務

- [x] **`T-20261213-01`**｜**[優先級：低]** 比對 `templates/muse-humanizer-zh-tw-prompt.md`（對應 `kevintsai1202/Humanizer-zh-TW` `51d4c48f`）第 9.2 節台灣用語與 31 條模式，和 `docs/speak-human-tw-assessment.md` 的 47 組詞表差距，產出 `docs/muse-humanizer-zhtw-vocab-diff.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\muse-humanizer-zhtw-vocab-diff.md`（收錄於集群 1；只做唯讀比對與誤殺風險評估，不自動修改 `SanHsien/zhtw-vocab-guard` 或全域技能；若摘錄實質內容須保留上游完整 MIT 授權聲明，且依維護者要求嚴禁納入 `text-watermark-cleaner-zh-tw` 相關條目）
  - **具體做法**：
    1. 先修正輸入範本第 9.2 節：允許「手機」與「行動電話」，不得將「手機」列入自動替換候選；並先取得上游原文，於範本或明確隨附的授權檔補齊完整 MIT 著作權與許可聲明、來源及修改說明（2026-12-27 已補齊）。完成後才抽出第 9.2 節詞彙對照與第 5 節（31 條模式）中具台灣用語／標點特徵的規則（對照 `kevintsai1202/Humanizer-zh-TW` commit `51d4c48f`）。
    2. 對照 `docs/speak-human-tw-assessment.md` 第 4 節 47 組詞表，標註「已覆蓋」「新增候選」「需語境人工審查（防誤殺專名／技術詞）」。
    3. 依結果寫入 `docs/muse-humanizer-zhtw-vocab-diff.md`，附 MIT 授權聲明供後續決定是否轉入 `SanHsien/zhtw-vocab-guard`。
  - **驗收標準（DoD）**：完成 `docs/muse-humanizer-zhtw-vocab-diff.md`，含完整對照表、反例邊界說明與 MIT 授權聲明，未更動外部倉庫設定或納入浮水印模組，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-18
  - **實作紀錄 / 證據**：首版比對文件 `docs/muse-humanizer-zhtw-vocab-diff.md` 由 84b42f1 合併。2026-12-27 將「手機」與「行動電話」並列於 `templates/muse-humanizer-zh-tw-prompt.md` 第 9.2 節，補上來源、修改說明與固定版本的完整 MIT 授權。未改外部詞表或全域設定。

- [x] **`T-20261213-02`**｜**[優先級：低]** 唯讀評估 `kevintsai1202/muse-find-a-way`（`1cd80f6f`）之「換路 vs 繞過」規則、台灣公開來源路由與防編造對帳清單，對照 `templates/agent-reach/SKILL.md` 與 `docs/source-review-sop.md` 產出 `docs/muse-find-a-way-fallback-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\muse-find-a-way-fallback-eval.md`（收錄於集群 1；若摘錄實質內容須保留 `sanshao85` 與 `kevintsai1202` 之完整 MIT 授權聲明；嚴禁納入繞過付費牆、反爬驗證碼、讀取瀏覽器 Cookie 或放開 `AGENTS.md` 自動改寫權限之做法）
  - **具體做法**：
    1. 對照 `skills/find-a-way/SKILL.md`、`routes.md`、`vetting.md` 與本庫 `templates/agent-reach/SKILL.md`（偏重中國大陸平台）及 `docs/source-review-sop.md`。
    2. 盤點可借鏡之台灣在地公開檢索路由（Dcard/PTT/台灣新聞/政府資料開放平臺/比價站等）、拒絕遙測時的「換路 vs 繞過」決策樹，以及防假引文／防腦補摺疊留言的交付前對帳規則。
    3. 明確列出與本庫硬閘門衝突或需限縮處（第三方唯讀 viewer 零信任與外傳網址隱私風險、`r.jina.ai` 外傳限制、禁止自改 `AGENTS.md`）。
  - **驗收標準（DoD）**：完成 `docs/muse-find-a-way-fallback-eval.md`，含台灣公開路由對照表、防編造對帳檢核項、安全紅線分析與完整 MIT 授權聲明，未更動全域 `AGENTS.md` 或外部倉庫，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-18
  - **實作紀錄 / 證據**：84b42f1 合併 `docs/muse-find-a-way-fallback-eval.md`，已比對固定版本、換路條件、防編造與權限限制。第三方程式僅唯讀檢閱，未實測 Muse。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 61 則／平台顯示 91，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- 作者 @cai.chengkai 回覆 @tobyamit：併入 AGENTS-addon.md「只是保險，不加其實也沒關係」
- 作者 @cai.chengkai 回覆 @stnlee_sw：技能裝好後，寫入 agent.md 時會要求再確認一次，需明確允許才寫入
- @dingyuan_17 追問權限怎麼開，回報一直遇到安全檢查失敗（子串未見回覆）
- 作者 @cai.chengkai 回覆 @wu.bingsheng（Part 2 子串）：不同模型的 Humanizer 技能需微調，且要強制在產文前先檢查
- 以上留言內容為個人說法，未另行查證。
