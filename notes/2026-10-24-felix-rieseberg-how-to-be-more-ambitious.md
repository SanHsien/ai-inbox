---
id: 2026-10-24-felix-rieseberg-how-to-be-more-ambitious
title: "Felix Rieseberg〈How to be more ambitious〉解構：速度／高度／深度／廣度四維 AI 野心框架、深度四問與外部裁判原則，及對本地 Agent 工作流的落地"
source_url: "https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/"
source_post_url: "https://www.facebook.com/shuansmile/posts/pfbid0xxPvfCvGRnKrQxusuuWnywHThuDzvfXtKaNfXpvysF9fB7byFPvhr8azqxt2Umazl"
source_platform: "Blog（社群轉貼：Facebook 張瑋軒「老軒筆記」）"
author: "Felix Rieseberg (Anthropic)"
written_by: "codex/gpt-6.2-sol@01a281fb-e4d3-7793-9319-4432299cffb7"
revised_at: 2026-12-17
analyzed_at: 2026-10-24
analyzed_by: "Antigravity"
status: done # pending | in-progress | done | archived
cluster: "3"
cluster_role: "高槓桿思維與工作流"
short_title: "AI 野心四維框架與深度四問"
source_review: full
source_reviewed_at: 2026-11-18
source_images: 1
source_replies: 8
tags:
  - anthropic
  - prompt-engineering
  - ambition
  - verification
  - workflow
  - felix-rieseberg
---

# Felix Rieseberg〈How to be more ambitious〉解構：速度／高度／深度／廣度四維 AI 野心框架、深度四問與外部裁判原則，及對本地 Agent 工作流的落地

- **來源連結**：[原文：How to be more ambitious: A tutorial for humans with models](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)（作者網站標示發布日 2026-10-13；本次由「老軒筆記」貼文轉述觸發分析，貼文未附原文連結，連結由我在作者網站首頁查得）
- **發布平台 / 作者**：作者個人網站 / `Felix Rieseberg`（Anthropic 工程經理，帶過 Claude.ai、Cowork、Claude Code Desktop 的工程團隊）
- **分析日期**：`2026-10-24`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-18-pstack-spacex-engineer-ai-coding-workflow.md`](./2026-10-18-pstack-spacex-engineer-ai-coding-workflow.md)（嚴格 TDD 與對抗式驗證）
  - [`notes/2026-10-23-claude-plugin-security-guidance.md`](./2026-10-23-claude-plugin-security-guidance.md)（外部機械閘門）

---

## 0. 原始資料盤點

> 2026-11-18 補讀：**找回觸發分析的轉貼貼文**。用 Facebook 貼文搜尋找到張瑋軒 2026-10-19 的貼文（文末標 `#老軒筆記`）：<https://www.facebook.com/shuansmile/posts/pfbid0xxPvfCvGRnKrQxusuuWnywHThuDzvfXtKaNfXpvysF9fB7byFPvhr8azqxt2Umazl>，連結另記在 frontmatter 的 `source_post_url`。`source_url` 維持作者原文，因為原文才是分析對象。同一天「老軒——人生筆記與常談」粉專轉貼了這一則，只加一句「可以存起來」。
>
> - **貼文文字**：中文摘要原文的四個面向（速度、高度、深度、廣度）、季度業務檢討的三級範例、「需要開會討論的事就該拉高高度」、深度四問、名詞換成動詞、組夢幻團隊與紅隊、不要只叫 AI 扮演角色而要它做專家真正會做的事，最後整理成開工前自問的四題。貼文沒有附原文連結。
> - **作者圖片**：0 張。
> - **留言**：貼文計數 13 則，「由新到舊」排序捲到底，顯示 8 則已全部讀完（5 則留言加 3 則作者回覆，回覆只有貼圖），差 5 則不顯示。內容是感謝與「馬上來用」，一則談 AI 會逐漸理解人的意圖；沒有實測、反駁或更正。
> - **對分析的影響**：貼文是原文的忠實摘要，沒有與原文衝突或原文沒有的主張；本筆記以原文為準的做法不變，沒有需要改正的地方。

> 2026-11-16 重審：作者網站的原文全文（約 8 分鐘閱讀量）這次逐段讀完，並與本筆記的轉述比對；文首 1 張圖看過。原文頁面沒有留言區。觸發分析的「老軒筆記」貼文當時沒有留下連結，無從回看其圖片與留言。

- **作者圖片**：共 1 張。圖 1 是文首題圖，哥雅（Francisco Goya）的版畫〈Modo de volar〉（飛行的方法），畫面是幾個人綁著翅膀在黑暗中飛；文末有註明出處。純題圖，沒有資訊圖表。
- **作者留言補充**：無留言區。原文裡本筆記先前沒收的內容：
  - 高度的限制：適合追求明確結果的工作，對創作類較不適用；作者舉例現階段對模型說「去賺錢」還行不通。要做到高度，通常得先改工作流程——作者為了讓模型自己維持 App 不當機，先讓它拿得到當機報告、對得上版本與 commit、能用三種作業系統的電腦重現與驗證。
  - 深度另有三個做法：堅持用業界頂尖的工具（模型拿 markdown 表格出來時，要求改用資料庫與統計模型）；用原始資料對抗式檢查既有假設；進一步要求產出新知識（例：用紀錄建模擬、找出還不知道的最早流失訊號，並在沒看過的資料上驗證）。
  - 廣度「把名詞換成動詞」出自《The Art of Innovation》（Tom Kelley、Jonathan Littman）；「組隊」的例子含分析師、記者、編輯、動態與聲音設計師，以及放空者、鑑識會計當紅隊。
  - 前提條件：以上做法都需要模型有一台能裝軟體的電腦，並能存取相關資料（MCP 連接器或其他方式）。
  - 最後一節談為何需要野心：心理學的自我效能（self-efficacy）、Locke 與 Latham 的目標設定研究（具體而困難的目標表現優於「盡力就好」），以及三個歷史案例。
  - 作者自述現職：Anthropic 工程經理，帶過 Claude.ai、Cowork、Claude Code Desktop 的工程團隊。
- **網友留言重點**：無（原文無留言區；轉貼貼文無連結）。
- **對分析的影響**：
  - 原筆記的提醒寫「逐字範例是否與原文一致，未逐段比對」。這次比對結果：QBR 簡報、客戶流失、網站載入 200 毫秒、外星人毀滅地球四個範例，以及深度四問的元提示，都確實出自原文；已把該提醒改成「已比對」。
  - 第 1 節補上高度的適用限制與「先改工作流程」的前提、深度的另外三個做法；第 2 節補上「需要可執行環境與資料存取」的前提；作者欄補上 Cowork。
  - 任務未增減；2026-12-17 對照產出後更正：既有範本及案例的四問為本地延伸，尚未忠實落地原文深度四問，見 `T-20261024-01` 證據修訂。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：Felix Rieseberg；轉述者為「老軒筆記」。
- **What**：把「對 AI 的野心」拆成四個可練習的面向。

```text
 速度 Speed     同一件事做更快                  ← 多數人停在這
   │
 高度 Altitude  不交辦步驟，直接索要「結果」     ← 目標背後的目標
   │
 深度 Depth     用專家的「工具與原始材料」        ← 不是專家的口吻
   │
 廣度 Range     名詞換動詞，組「夢幻團隊」並行    ← 跨領域現在請得起
```

- **Why**：作者觀察到使用落差巨大；瓶頸往往不在模型能力，而在人敢不敢提出更大的要求。
- **How（可直接套用的技巧）**：
  - **高度**：例「修這個當機」→「讓我們的 App 保持不當機」。判斷訣竅：最後需要「開會討論」的事，就把高度拉高。限制：對創作類工作較不適用；而且通常要先改工作流程，讓模型拿得到資料、能自己重現與驗證（原文以當機報告與多平台測試機為例）。
  - **深度**：不要叫 AI「扮演專家」（只換用語）；要求「使用專家實際的工具與方法」，並**找外部裁判**，不讓 AI 自己給自己打分。原文另列：模型拿表格交差時要求改用資料庫與統計模型、用原始資料對抗式檢查既有假設、要求產出新知識並在沒看過的資料上驗證。深度四問：①頂尖專家會多做什麼我沒要求的事；②從什麼最原始的材料開始；③用哪些具體方法與工具；④除了你我之外，什麼能客觀證明結果正確。
  - **廣度**：把任務名詞換成動詞，再問「各領域專家實際會『做』什麼」；同樣避免純角色扮演，要求做真正會做的動作（查證數字、找最脆弱假設）。
- **When & Where**：任何準備開會討論、或要交辦給 Agent 的中大型任務；開始下指令前先自問四個問題。

> [!NOTE]
> 貼文中的範例（QBR、客戶流失、載入 200 毫秒、外星人毀滅地球）出自轉述。2026-11-16 已逐段比對原文：四個範例與深度四問都確實出自原文，內容一致。

---

## 2. 技術規格與可執行細節

- 原文提供的深度元提示（meta-prompt）概念：先請模型回答深度四問，再讓它**重寫你的指令**，然後才執行。
- 前提（2026-11-16 補，依原文）：這些做法都假設模型有一台能安裝軟體的電腦，並能存取相關資料（MCP 連接器或其他方式）；沒有執行環境時只剩口頭建議。
- 驗證原則：外部裁判須是模型「能實際執行」的工具（測試、原始資料比對、獨立稽核程序），而非模型自評。
- 廣度提示範本（轉述）：「這個任務如果用動詞描述，是在『做』什麼？列出 5 個能帶來獨特視角的領域，說明每個領域的專家實際會做哪些分析，然後依序執行。」

---

## 3. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - 與全域硬閘門「回報完成前要真的執行過檢查並貼輸出」同一精神（外部裁判），本框架可補強「派工前如何寫出更高野心的任務」這一端。
  - 與 `verification-protocol`、`blind-review`、`ai-review` 互補：這些偏事後驗證，本框架偏事前指令設計。
  - 本 repo 的任務拆解也可套用：DoD 本身就是「外部裁判」。
- **落差與採納判斷**：
  - **值得採納**：把深度四問與動詞化做成可重用範本，並在一個真實任務上實測。
  - **需調整**：「設定不合理目標」這類做法在派工時要搭配 DoD 與停損，避免無限迭代。
  - **不採納**：不把「野心」寫成每次必跑的強制流程；小事（改錯字、查單一事實）不適用。

---

## 4. 拆解待辦事項（Action Items）

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261024-01`**｜**[優先級：中]** 建立「AI 野心升級檢查表」範本（高度／深度四問／廣度動詞化），並用一個真實任務實測前後差異
  - **目標範圍**：`templates/ambition-prompt-checklist.md`
  - **具體做法**：
    1. 把四個面向整理成可勾選檢查表：目標背後的目標、深度四問、名詞換動詞與 5 領域提示、外部裁判。
    2. 從本 repo 的未做任務中挑一個，先寫原始指令，再套用檢查表改寫成高野心版本。
  - **驗收標準（DoD）**：產出 `templates/ambition-prompt-checklist.md`，含四個面向各至少 2 個勾選項與一段「改寫前／改寫後」對照（取自真實任務，註明任務編號）；以 `Select-String -Pattern '改寫前|改寫後'` 驗證兩者皆存在。
  - **完成日期**：2026-10-25
  - **證據更正（2026-12-17；下方歷史結案欄位已失效，不作現況依據）**：已透過外部 Claude Session (agent-relay 20261024T155802447Z-1a658f) 建立 `templates/ambition-prompt-checklist.md`，共 19 個勾選項，並以 T-20261024-05 完成「改寫前／改寫後」對照。**2026-12-17 更正：範本面向二及案例的「下一步、重用成果、迴避問題、同行挑剔點」四問是本地延伸，不是[原文深度四問](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)（專家方法、原始材料、具體工具、獨立驗證）。** 範本雖有材料與工具勾選項，仍不能宣稱已對齊原文；目前僅完成本地改寫範例，範本與案例的標示或四問內容待整合者修訂。本次保留既有任務勾選及日期；結構驗證通過也不能證明四問忠實或任務效果已實測。
  - **實作紀錄 / 證據**：已透過外部 Claude Session (agent-relay 20261024T155802447Z-1a658f) 建立 templates/ambition-prompt-checklist.md，涵蓋目標背後的目標、深度四問、廣度動詞化（含 5 領域視角）與外部裁判四大面向（共 19 個勾選項），並以 T-20261024-05 完成「改寫前／改寫後」對照實測。

- [x] **`T-20261024-02`**｜**[優先級：低]** 稽核現有任務與技能是否具備「外部裁判」，列出缺口
  - **目標範圍**：`docs/external-judge-audit.md`（只讀盤點 ai-inbox 內的 DoD，不修改任務）
  - **具體做法**：
    1. 抽查 ai-inbox 內 10 項未做任務的 DoD，標註其驗證是否來自自身以外的檢查（測試、腳本、外部工具）。
    2. 對只靠「文件存在」或自評的 DoD 列為缺口並建議補強方式。
  - **驗收標準（DoD）**：產出 `docs/external-judge-audit.md`，含 10 列表格（任務編號、驗證方式、是否外部裁判、建議）與缺口統計一行；表格列數以 `Select-String -Pattern '^\| T-'` 計數為 10。
  - **完成日期**：2026-10-25
  - **實作紀錄 / 證據**：已建立 docs/external-judge-audit.md 盤點 10 項未做任務之 DoD 外部裁判狀態與補強建議，通過 Select-String 計數 10 列與 verify_inbox.py 驗證。

- [x] **`T-20261025-02`**｜**[優先級：高]** 依 `docs/external-judge-audit.md` 補強：實作合規清單、宣稱查證與對照矩陣之「外部裁判」結構驗證器
  - **目標範圍**：`tools/verify_compliance_and_matrix_docs.py` 與 `tests/test_verify_compliance_and_matrix_docs.py`
  - **具體做法**：
    1. 實作 `tools/verify_compliance_and_matrix_docs.py`（純 Python stdlib），取代單純的 `Select-String` 行數統計，機械化解析並驗證：(a) `docs/ai-persona-compliance-checklist.md` 五大類別各有 `>= 3` 個 `- [ ]` 勾選項，且所有 `https://` 官方連結語法有效、無重複；(b) `docs/ai-influencer-claims-check.md` 三項宣稱區塊皆明確標註法定結論（`官方證實` / `官方未提及` / `與官方矛盾`）並附官方來源連結；(c) `docs/feedback-desk-vs-agent-relay.md` 對照表至少 8 個維度列、每列欄位數一致且無空白格；(d) `templates/ambition-prompt-checklist.md` 四大面向勾選項與「改寫前／改寫後」實例完整。
    2. 撰寫 `tests/test_verify_compliance_and_matrix_docs.py`，涵蓋真實文件通過測試，以及缺漏分類、無效結論、空白表格單元格之反例攔截測試。
  - **驗收標準（DoD）**：執行 `python tools/verify_compliance_and_matrix_docs.py` 回傳 exit 0，且 `python -m pytest tests/test_verify_compliance_and_matrix_docs.py -q` 全數通過（至少 6 項測試）。
  - **完成日期**：2026-10-25
  - **實作紀錄 / 證據**：已實作 `tools/verify_compliance_and_matrix_docs.py` 提供純 stdlib 結構驗證器，解析並驗證四大文件之五大分類、勾選項、URL 合法性、法定結論、對照矩陣完整性與改寫前後對照實例；建立 `tests/test_verify_compliance_and_matrix_docs.py` 共 9 項 pytest 測試（涵蓋真實文件檢驗與各類反例攔截），執行驗證器 exit 0 且 pytest 9 項測試全數綠燈通過。

---

## 5. 關聯筆記與相關任務（Related Notes & Tasks）

- **工程驗收與驗證**：
  - [SpaceX 前首席工程師 pstack 方法論與嚴格 TDD 驗證](./2026-10-18-pstack-spacex-engineer-ai-coding-workflow.md) ｜ 關聯任務：`T-20261018-17`、`T-20261018-18`
  - [Anthropic 官方 security-guidance 外掛解構](./2026-10-23-claude-plugin-security-guidance.md) ｜ 關聯任務：`T-20261023-01`、`T-20261023-02`
