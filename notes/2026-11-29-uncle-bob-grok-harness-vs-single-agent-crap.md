---
id: "2026-11-29-uncle-bob-grok-harness-vs-single-agent-crap"
title: "Uncle Bob「多 Agent 編排框架敗給單一 Grok Agent」實驗與 Levelsio Harness 泡沫論評估"
source_url: "https://x.com/unclebobmartin/status/2098432570887217520"
source_platform: "X／社群轉貼"
author: "社群分享（轉述 Uncle Bob & Pieter Levels）"
analyzed_at: "2026-11-29"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
source_reviewed_at: "2026-12-23"
source_images: 0
source_replies: 171
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 171 則，其餘未繼續讀。先前紀錄：建檔來源是純文字中文轉貼，該轉貼仍未找到；2026-12-23 補上並讀過 Uncle Bob 與 Levelsio 兩則一手 X 貼文，回覆未讀完，Uncle Bob 的影片版未看。"
tags:
  - multi-agent
  - harness
  - crap-score
  - bitter-lesson
  - software-engineering
status: archived
cluster: 1
cluster_role: "編排反模式省思"
short_title: "UncleBob單Agent對比編排"
---

# Uncle Bob「多 Agent 編排框架敗給單一 Grok Agent」實驗與 Levelsio Harness 泡沫論評估

- **來源連結**：[Uncle Bob](https://x.com/unclebobmartin/status/2098432570887217520) ｜ [Levelsio](https://x.com/levelsio/status/2099098086035382334)（建檔時只有純文字轉貼摘要）
- **發布平台 / 作者**：`社群轉貼` / `社群分享`（轉述 Robert C. Martin / Uncle Bob 與 Pieter Levels / Levelsio）
- **分析日期**：`2026-11-29`
- **當前狀態**：`📦 已歸檔 (Archived)`

---

## 0. 原始資料盤點

> 2026-12-23 補來源：[Uncle Bob 原推文](https://x.com/unclebobmartin/status/2098432570887217520)與[Levelsio 原推文](https://x.com/levelsio/status/2099098086035382334)（2026-09-13）都已開頁讀過。Uncle Bob 原話：代理能力進步後，自己的嚴格 harness 已不需要；一項大任務放著 40 分鐘就會做完，CRAP、覆蓋率與變異測試都達標，但**他仍保留單元測試、CRAP 與變異測試**。推文**沒有**提到 3–4 小時、CRAP 門檻 12 或移除 Gherkin；這些數字見於[西班牙文整理文](https://www.dominicode.com/posts/harness-multiagente-vs-un-solo-agente)，屬二手轉述。Levelsio 的「software is mostly dead and hardware it is」與「客製 harness 可能由前沿模型公司直接提供」是本人原話；引用串顯示他的發言接在 Uncle Bob 影片的討論之後。以下標「未查證」的對應段落以此為準。

- **轉貼正文（二手轉述，未附原文連結且未獨立核實）**：收錄對比實驗轉述（宣稱多 Agent 嚴格編排＋CRAP ≤ 6＋Gherkin 耗時 `3–4` 小時 vs. 單一 Grok Agent 放寬 CRAP ≤ 12＋無 Gherkin 耗時 `40` 分鐘且自發壓到 CRAP < 6）與 Pieter Levels（Levelsio）對 YC 梯次充滿 harness 與硬體新創的評論（「軟體基本上已經死了，硬體才是未來」）。
- **作者圖片 / 留言**：無（純文字轉貼）。
- **背景與工具脈絡（公開檢索摘要，未附原實驗產物或發言永久連結，細部說法列為未查證）**：
  - **Uncle Bob（Robert C. Martin）AI 開發工具鏈**：
    - [`unclebob/swarm-forge`](https://github.com/unclebob/swarm-forge)：基於 `tmux` 與隔離 `git worktrees` 的多 Agent 編排工具，Uncle Bob 本人回覆確認這就是他說的 harness（切分 Specifier、Coder、Cleaner、Architect、Hardener、QA 等角色並傳遞交接）。
    - [`unclebob/ub-mode`](https://github.com/unclebob/ub-mode)：Agent Skill（`SKILL.md`），強制執行「First Make it Work → Then Make it Right」循環，並主張以確定性工具取代易受「lost in the middle」影響的長篇 Prompt。
    - 確定性品質閘門套件：**[`unclebob/crapper`](https://github.com/unclebob/crapper)**（計算 CRAP 分數 = $CC^2 \times (1 - \text{coverage})^3 + CC$）、**[`unclebob/dryer`](https://github.com/unclebob/dryer)**（結構重複偵測）與 **[`unclebob/mutator`](https://github.com/unclebob/mutator)**（變異測試）。
  - **Pieter Levels（Levelsio）背景（發言已於 2026-12-23 讀到原推文，見上方補來源；YC／QM 官方來源仍未查證）**：轉述稱其於 `2026-09` 在 X 評論 YC 梯次大量出現 AI Agent harness 與硬體新創，提出 *"software is mostly dead and hardware it is"*；至於客製化 harness 最終會被基礎模型廠商原生吸收的延伸論點，以及 YC 是否開源多人 Agent harness **QM**，均尚未補齊一手出處，亦未證實其發言與 Uncle Bob 實驗存在直接承接關係。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（核心人物）**：Clean Code 作者 **Robert C. Martin（Uncle Bob）**、獨立開發者 **Pieter Levels（Levelsio）**。
- **What（二手轉述之實驗對照與巨觀推論）**：
  - **微觀實驗（二手轉述、未獨立核實）**：轉述稱同一個 Grok 底層模型（Uncle Bob 本人回覆用的是最新的 grok 與 codex，未附實驗產物），在複雜多 Agent 交接框架（Gherkin 規格、CRAP ≤ 6）下耗時 `3–4` 小時；改用單一 Agent 搭配簡短 Prompt、放寬 CRAP ≤ 12、移除 Gherkin 後，據轉述僅花 `40` 分鐘且品質勝出、自發達到 CRAP < 6（無品質評分方法與原始實驗連結）。
  - **巨觀推論（未查證發言轉述＋分析者延伸）**：轉述稱 Levelsio 指出 YC 近期幾乎只剩 harness 與硬體新創；「純軟體套殼／客製編排終將被基礎模型廠商原生能力吸收」屬概念性延伸推論（未附本人發言永久連結）。
- **Why（可能解釋，對照條件未固定）**：除多角色交接可能切碎上下文（協調稅）外，該轉述案例中 Gherkin、提示詞與 CRAP 門檻亦同時改變，故不能單獨將耗時與結果差異歸因為編排框架造成的損耗，僅列為可能解釋之一。
- **How（架構分界示意）**：
  ```text
  重型編排（可能引入協調稅）：多角色切分 + 繁瑣交接 + Gherkin 儀式 ──▶ 轉述耗時 3–4h（條件未固定）
  薄型閘門（較精簡假設）：單一強模型 + 簡短目標 + 確定性測試/CRAP 檢查 ──▶ 轉述 40m 收斂
  ```
- **When & Where（適用場景）**：評估 AI coding harness 複雜度、多 Agent 派工與單 Agent 邊界設計。
- **Key Metrics / Numbers**：二手轉述數字（未核實）：多 Agent 框架 `3–4` 小時（CRAP ≤ 6）vs. 單一 Grok Agent `40` 分鐘（放寬門檻至 12，轉述稱結果 < 6）。

---

## 2. CQR 深入論證檢驗

- **Claim（核心主張）**：
  1. 複雜多 Agent 編排框架限制了同一底層模型的推理能力，單一 Agent 去繁就簡反而更快更好。
  2. 所有軟體套殼／客製 harness 終將被通用 AI 進展消滅，軟體已死、硬體才是未來。
- **Evidence（既有證據與邊界）**：
  - 轉貼文字對 Uncle Bob 實驗的二手轉述（3–4 小時 vs. 40 分鐘、Grok 模型、CRAP 結果；缺原始連結與產物，未獨立核實）。
  - Levelsio 對 YC 梯次結構的評論（原推文連結見上方補來源）。
- **Reasoning（推論邏輯與潛在局限）**：
  - **可能解釋與不確定性**：在單一任務上過度切分角色確實可能引入協調損耗，但因轉述案例中編排方式、Gherkin、提示詞與 CRAP 門檻同時改變，不能據此分離編排的單一因果影響。
  - **過度泛化之處**：
    1. **混淆「重型多角色編排」與「確定性驗證閘門」**：Uncle Bob 自身在 `ub-mode`／`crapper`／`mutator` 的核心立場是「不逐行讀碼，改靠確定性測試與複雜度閘門把關」；單 Agent 在這場實驗仍保有「CRAP ≤ 12 指標與測試」作為外部驗收邊界，並非完全零約束裸跑。
    2. **單任務不等於長週期多倉工程**：跨多 repo 平行開發與工作目錄／分支隔離（`git worktree`——註：依 [Git 官方說明](https://git-scm.com/docs/git-worktree#_description)，`worktree` 僅分開工作目錄與部分狀態、共用儲存庫資料，本身不建立存取權限隔離，若需權限隔離須另配沙箱或作業系統權限設定）仍需輕量協調層，不能由單次 40 分鐘實驗推導出「所有 harness 皆無價值」或「軟體已死」。

---

## 3. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - [`ai-inbox`](../README.md) 與 `agent-assets` 全域規範：現行設計已避開「重型多角色儀式（無 Gherkin 強制分工）」，改採**「單一主執行線＋薄型確定性閘門」**（`verify_inbox.py`、`quality-loop`、真實執行驗證與 `REVIEW.md` 回註），與實驗中「保留客觀驗收閘門、精簡編排摩擦」的方向一致。
- **落差與採納判斷**：
  - **值得採納的原則**：派工與設計 Skill 時應定期剪枝（pruning）不再必要的提示詞與多步交接儀式；將精力留在**確定性驗收工具**（單元測試、契約檢查、複雜度／覆蓋率閘門），而非把模型當成需要微觀管理的初級外包。
  - **不採納的部分**：不因「單 Agent 勝出」而撤除確定性驗證閘門（`verify_inbox.py`、真實測試執行與防偷渡檢查），也不採信「軟體已死」的極端結論。

---

## 4. 拆解待辦事項（Action Items）

- **待辦事項**：無（現行 `ai-inbox` 與 `agent-assets` 已採薄型確定性閘門路線，本篇作為多 Agent 編排反模式與 Bitter Lesson 思維參考，歸檔至集群 1 備查）。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 171 則，其餘未繼續讀。
- 影響：與原文說法牴觸，正文已依此修正。
- @unclebobmartin：他說的 harness 就是自己的 swarm-forge；用的模型是最新的 grok 與 codex；品質靠自己讀程式碼
- @unclebobmartin：正在想怎麼分流變異測試點（有些不值得補、有些關鍵），或讓 agent 從候選清單挑
- @jatingargiitk：測試也是 agent 寫的，覆蓋率與 CRAP 可以一次寫出就自然達標，只有變異測試真的會頂回來
- @levelsio：懷疑大廠模型夠大、通用產品就能吃掉垂直 harness（像是功能而不是新創）；@theo 反指這只適用不到一半的 YC 公司
- 兩串各讀約 85 則後停止（Levelsio 顯示 160 則回覆；Uncle Bob 總數未取得）
- 以上留言內容為個人說法，未另行查證。
