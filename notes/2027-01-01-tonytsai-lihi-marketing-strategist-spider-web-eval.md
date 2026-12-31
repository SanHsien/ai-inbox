---
id: "2027-01-01-tonytsai-lihi-marketing-strategist-spider-web-eval"
title: "lihi 行銷軍師與 spider-web：Playbook-as-MCP 發行模式、發散拷問狀態機與兩階段寫入保護"
source_url: "https://www.facebook.com/tony.tsai/posts/pfbid02J3UyxNzANKJSkYcQTJJh5c763SMiCdwGzQ5ZSiaVEtfcjtCZ54QSPryxnKVEeY5dl"
source_platform: "Facebook / GitHub"
author: "貝克菜 (tony.tsai / JardiniTsai)"
analyzed_at: "2027-01-01"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 3
cluster_role: "Playbook與寫入閘"
short_title: "lihi軍師與spider-web"
source_review: partial
source_review_note: "Facebook 未登入狀態僅顯示 19 則留言中的 5 則頂層留言，Miru Tsai 的 1 則作者回覆被底部登入橫幅遮蔽；留言附上的 http://lihiAgent.com/MarketingGuy 範例頁未開啟。主貼文全文、2 張附圖、作者置頂留言展開內容、Tony Huang 回覆串，以及核心開源 repo JardiniTsai/spider-web 原始碼皆已實讀。"
source_reviewed_at: "2027-01-01"
source_images: 2
source_replies: 5
tags:
  - mcp
  - agent-skills
  - spider-web
  - lihi
  - prompt-engineering
  - two-phase-commit
  - grilling
---

# lihi 行銷軍師與 spider-web：Playbook-as-MCP 發行模式、發散拷問狀態機與兩階段寫入保護

- **來源貼文**：[Facebook 貝克菜](https://www.facebook.com/tony.tsai/posts/pfbid02J3UyxNzANKJSkYcQTJJh5c763SMiCdwGzQ5ZSiaVEtfcjtCZ54QSPryxnKVEeY5dl)（原始分享短鏈：`https://www.facebook.com/share/1EGhgK6nrt/`）
- **核心開源 Repo**：[JardiniTsai/spider-web](https://github.com/JardiniTsai/spider-web)（MIT，`VERSION: 1.1.1`，最近推送 `2026-12-28`，2027-01-01 查為 7 stars / 0 forks）
- **行銷變體**：[`skills/spider-web-lihi-marketing-zh/SKILL.md`](https://github.com/JardiniTsai/spider-web/blob/main/skills/spider-web-lihi-marketing-zh/SKILL.md)（`VERSION: 0.2.3`，frontmatter `lihi-marketing-strategist`）
- **官方 MCP 端點**：`https://app.lihi.io/mcp/v1/tools`（Streamable HTTP + OAuth 2.1，免費帳號可用）
- **分析日期**：`2027-01-01`
- **當前狀態**：`🗄️ 已歸檔（純觀念與實作方法學習，不開新 repo、不強湊待辦）`
- **相關筆記**：[AI 野心四維框架與深度四問](2026-10-24-felix-rieseberg-how-to-be-more-ambitious.md)、[模擬行銷顧問會](2026-12-31-vincentyeh-marketing-council-skill-eval.md)

## 結論

實作價值在於**兩層分離架構**：通用方法論 Skill（`JardiniTsai/spider-web`）加上薄 MCP 寫入閘門（`lihiAgentMCP`）。伺服器不呼叫任何 LLM API，所有推理交由使用者自備的 AI 執行，後端只負責快取並派送 `SKILL.md` Playbook、提供唯讀查詢，以及用 `dry_run` + `confirm_token` 保護批次寫入。

維護者已表明以學習實作觀念與方法為主，本篇歸檔留存設計模式，不另開新 repo、不新增待辦。

---

## 0. 原始資料盤點

- **主貼文內容**（`11小時`前，101 心情／19 則留言／22 次分享）：介紹將 `spider-web` 技能調校為「lihi 行銷軍師」綁上 `lihiAgentMCP`（已上架 ChatGPT 套件目錄）。強調採「非框架式」做法：先盤點資源與目標定位，再給 2–3 套可執行策略、文案、追蹤細節與供應商建議，提供中醫診所、情人節檔期、幼兒玩具副業、餐廳、保險個人品牌、古董賣家等範例提問句。
- **作者圖片（共 2 張）**：
  - **圖 1（主貼文圖）**：標題「`lihi 行銷軍師 支援`」，列出 `ChatGPT`、`Grok`、`Codex`、`Muse` 為綠勾；下方黃框標示 `Claude`「可使用，但是不支援自動呼叫」，並附帶作者個人立場文字（屬主觀評論，不採信為技術因果；技術層面 `agents/openai.yaml` 明確設定 `allow_implicit_invocation: false`）。
  - **圖 2（Tony Huang 回覆附截圖）**：AI 聊天回應對照表，區分「lihi 免費帳號使用 MCP（支援）」與「ChatGPT Free 直接新增自訂 MCP（不支援）」，指出依 OpenAI 現行文件自訂 MCP 開放予 Business / Enterprise / Edu 工作區；並提醒該段對話先前僅查到帳號狀態、網域、短網址等工具，不等於完整行銷軍師（截圖標註來源 `app.lihi.io`）。
- **作者留言補充**：置頂留言展開後含 `http://lihiAgent.com/MarketingGuy`（範例與企劃頁，本次未開啟）與 `https://lihi.marketing/spiderweb`（指向 `JardiniTsai/spider-web`），並註明「ChatGPT 可直接在套件目錄中搜尋 `lihi`」。
- **網友留言重點**：討論是否需開啟思考模式（作者回稱用 `sol` 跑即可）；多人實測確認 ChatGPT 免費版無法直接加自訂 MCP，作者建議改從內建 plugin directory 搜尋 `lihi`，Sabrina Lin 回報可切換至 Codex 或外掛區新增。其餘（Miru Tsai 的 1 則回覆遭登入橫幅遮蔽、郭起超離題留言、Cara Wu 好評）無新增技術細節。
- **對分析的影響**：貼文本身偏行銷介紹，真正可學習的實作設計全部來自作者連結的 [`JardiniTsai/spider-web`](https://github.com/JardiniTsai/spider-web) 原始碼（`README.zh-TW.md`、`AGENTS.md`、`skills/spider-web-zh/SKILL.md`、`skills/spider-web-lihi-marketing-zh/SKILL.md`、`agents/openai.yaml`）與 `lihi.io` 公開 MCP 文件。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（作者背景）**：`貝克菜`（`tony.tsai` / GitHub `JardiniTsai`），短網址與行銷追蹤服務 `lihi.io` 團隊。
- **What（核心產出）**：
  1. 開源 Skill repo [`JardiniTsai/spider-web`](https://github.com/JardiniTsai/spider-web)（MIT），含中英文核心版（`1.1.1`）與 `lihi` 行銷變體版（`0.2.3`）。
  2. 遠端 MCP 服務 `lihiAgentMCP`（`https://app.lihi.io/mcp/v1/tools`，OAuth 2.1 免 API Key）。
- **Why（為解決什麼痛點）**：一般向 AI 提問行銷或產品問題時，AI 容易鎖死在第一個解法並輸出共用同一假設的罐頭建議；同時若直接將批次建立短網址等不可逆操作交給 LLM，易發生誤建、UTM 衝突、重複建立或額度超用。
- **How（核心架構與關鍵機制）**：

```text
+-------------------------------------------------------------------+
|  User's AI Client (ChatGPT / Codex / Claude / Cursor / ...)       |
|  - 負責所有推理、發散、逐題拷問、文案生成（lihi 端零模型成本）     |
+-------------------------------+-----------------------------------+
                                | MCP (Streamable HTTP + OAuth 2.1)
                                v
+-------------------------------------------------------------------+
|  lihi MCP Server (app.lihi.io/mcp/v1/tools)                       |
|                                                                   |
|  [Playbook 發行層]                                                 |
|  - 伺服器端抓取並快取 GitHub 上的 SKILL.md                         |
|  - 透過 MCP prompts / get_playbook 注入（客戶端不直連 GitHub）     |
|                                                                   |
|  [唯讀查詢層]                                                      |
|  - account_status / domain_options                                |
|                                                                   |
|  [兩階段寫入層]                                                    |
|  - batch_create_links(dry_run: true)  --> 檢查 + 發行 confirm_token|
|  - batch_create_links(dry_run: false, confirm_token) --> 實際寫入 |
+-------------------------------+-----------------------------------+
                                |
                                v
                   [GitHub SSOT: JardiniTsai/spider-web]
                   core (1.1.1) / lihi-variant (0.2.3) 獨立版號
```

- **When & Where（適用場景）**：
  - 核心 `spider-web`：在選定解法前需要先展開實質不同可能性、再進入 `grill-me` / `grilling` 收斂的規劃任務；僅於明確呼叫 `$spider-web` 時啟動。
  - 變體 `lihi-marketing-strategist`：中小商家規劃活動／新品／廣告，最終要落成帶 UTM 的 `lihi` 短網址批次清單。
- **Key Metrics / Numbers**：
  - `batch_create_links` 單次上限 `20` 條，確認憑證 `confirm_token` 有效期約 `15` 分鐘。
  - 無效能基準或轉換率提升數據（技能鐵則 1 亦明禁編造轉換率提升數字）。

---

## 2. 六個可學習的實作觀念與方法

### 2.1 Playbook-as-MCP-Prompt：零模型成本 + 集中熱更新
依 `skills/spider-web-lihi-marketing-zh/agents/openai.yaml` 註解，內容由 lihi 伺服器自 GitHub 抓取並快取後，透過 MCP prompts 與 `get_playbook` 提供，使用者 AI 不直連 GitHub：
- **算力歸零**：MCP Server 不代叫 LLM API，只供應狀態機規格給使用者自備的 AI。
- **解耦更新**：修訂流程只要改 GitHub `SKILL.md` 與 `VERSION`，伺服器重新快取即全體生效，無須重審 plugin 或要求用戶重裝。
- **版號分離與防重名衝突**：根目錄 `VERSION`（`1.1.1`）管通用核心，變體資料夾各自放 `VERSION`（`0.2.3`）並共用 frontmatter `lihi-marketing-strategist`；`AGENTS.md` 明定中英文核心版不可同時安裝，避免同名衝突。

### 2.2 先發散、再檢顆粒度、再拷問、停在定稿（反罐頭狀態機）
上游靈感引用 Felix Rieseberg Slush 演講 [“Be More Ambitious”](https://www.youtube.com/watch?v=ig6qrUzLd1c)（四方向、先立外部判準）與 Matt Pocock [`grill-me` / `grilling`](https://github.com/mattpocock/skills)：

```text
對齊起點 (真實硬限制 vs 未驗證假設分離)
   |
   v
廣度優先展開完整網絡 (穩定節點編號 A1/D1/S1/R1, C3/O2)
   |  * 全部節點與證據狀態呈現完畢後才准推薦
   |  * 不設固定數量配額，以「只剩小變體＝趨飽和」收尾
   v
顆粒度檢查閘門
   |  * 所選若仍屬高層策略（如「做 LINE」），先問再展開一層還是進 grilling
   v
重寫任務 + 逐題拷問 (grill-me / grilling)
   |  * 一次一題、附推薦答案、等回覆
   |  * 同時對齊「後勤條件」與「方案內容本身」
   v
完整定稿 (停在審閱)  !=  執行授權
   |
   v
dry_run 清單確認 (重新取得明確同意) --> 寫入
```

關鍵設計是切割「說了『好』」的作用域：審閱定稿時的「好」，**不得**沿用為執行建立連結的同意。

### 2.3 抽象維度轉譯為領域語言 + 三態證據標記
- 核心版使用 **Speed / Altitude / Depth / Range** 四方向；Depth 要求先訂外部判準再做事，明言「同一對話自評不算證據，另一模型同意也不自動構成證據」。
- 變體版轉譯為中小商家好懂的六面向：`C` 管道、`A` 受眾、`T` 檔期、`O` 優惠鉤子、`M` 內容與素材、`R` 跨界借鏡。
- 每個節點強制帶「可觀察訊號」與三態標記：`用戶提供的事實` / `推論` / `待驗證假說`（假說須寫明缺什麼資料與怎麼推翻）。

### 2.4 寫入型 MCP 工具防誤寫契約（`dry_run` + `confirm_token` + 結構化錯誤碼）
`batch_create_links` 的規範可直接作為自建寫入型 MCP Tool 的範本：
- **封鎖旁路工具**：鐵則 13 明禁在軍師流程內呼叫單條建立的 `site_create` / `lihi-shorten`，強制走有確認閘門的批次介面。
- **兩階段無狀態確認**：`dry_run: true` 做伺服器端校驗並回傳 `final_url` 與約 15 分鐘 TTL 的 `confirm_token`；`dry_run: false` 須帶回一致清單與憑證。
- **過期零摩擦重驗**：`CONFIRM_EXPIRED` 時用同清單重跑 `dry_run`；逐欄完全一致即自動用新憑證建立並回報 `confirmation_revalidated: true`，任一欄不同則退回重新確認。
- **部分失敗不整批重送**：只修正並重送失敗條目，避免重複建立不可刪除的資源。
- **錯誤碼即 Control Flow**：

| 錯誤／狀態碼 | 工具定義的 LLM 處理規則 |
|---|---|
| `UTM_CONFLICT` | 禁止擅自刪改原 URL 的 UTM，詢問沿用（`no_utm: true`）或換網址 |
| `MIXED_DOMAIN` | 若刻意使用不同網域則自動拆批；誤混則修正後重跑 `dry_run` |
| `QUOTA_INSUFFICIENT` / `QUOTA_EXCEEDED` | 平常靜默不提額度，觸發錯誤才揭露並給縮減／分批／升級三選項 |
| `NAME_NORMALIZED` / `NAME_TRUNCATED` | 一句話告知後台將顯示清理後的標籤 |

### 2.5 誠實邊界寫進鐵則（反幻覺與防越權）
- 無讀取點擊數 API → 明禁承諾「幫你追蹤成效」。
- 無刪除／修改 API → 明禁以「重建一條」冒充修改。
- 無產業基準數據 → 明禁編造「轉換率提升 X%」。
- 高風險宣稱（抽獎／醫療／保健／食品）→ 只提醒用戶自查法規，不做法律判斷。
- 隱私衛生：UTM 命名禁放姓名、電話、Email 等個資。
- 啟動防誤觸：`allow_implicit_invocation: false`；核心版啟動前另做唯讀、非阻塞的 GitHub `VERSION` 檢查，有新版先問、不靜默覆寫。

### 2.6 跨回合與壓縮後的最小狀態恢復規格
`spider-web-zh/SKILL.md` 規定摘要或中斷恢復時，須重建五項狀態：目前階段、已選分支、已回答決策、**實際問出且仍待答的問題原文**、授權邊界；且「只有實際向使用者呈現過的具體問題才能記為待答」，避免壓縮後誤把 AI 推薦當成使用者已選定。

---

## 3. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - 本機已安裝的 `grilling` 技能：可直接吸收 `spider-web` 的「顆粒度檢查閘門」與「待答原文／推薦不等於選定」規則作為前置發散補強。
  - `SanHsien/agent-assets`（私有）：未來新增共用技能時，可參考「`allow_implicit_invocation: false` + 唯讀非阻塞 `VERSION` 檢查 + 核心與變體版號分離」。
  - `SanHsien/agent-safety-checks` 與未來自建寫入型 MCP 工具：可參考 `dry_run` + `confirm_token`（TTL + 摘要一致重驗）+ 結構化錯誤碼控制流，以及禁止旁路工具的設計。
- **落差與採納判斷**：
  - **值得採納**：上述 6 個架構與提示詞設計模式。
  - **不採納**：不安裝行銷變體 `lihi-marketing-strategist`（與目前開發／任務管理場景不直接對應）；不另開新 repo 封裝單一技巧；不引用貼文附圖對他家平台行為的主觀歸因作為技術結論。

---

## 4. 待辦事項

無（純實作觀念與方法學習筆記，依維護者偏好與 `AGENTS.md` 規範直接設為 `status: archived`）。
