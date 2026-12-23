---
id: "2026-12-06-agents-md-lean-rules-marcos-hernanz-astra-eval"
title: "X 與電腦王阿達雙源合併評估：Marcos Hernanz 60B-Token 極簡 AGENTS.md 與 OpenAI《GPT-6 Astra 規則瘦身》中文解析（歸檔備查，銜接 T-20261128-01／04）"
source_url: "https://x.com/MarcosHernanz/status/2083954734487212511"
companion_url: "https://www.kocpc.com.tw/archives/668795"
source_platform: "X (@MarcosHernanz) ＋ 電腦王阿達 (kocpc.com.tw)"
author: "Marcos Hernanz (@MarcosHernanz)；達小編（電腦王阿達轉述 OpenAI Eric Provencher）"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 6
source_replies: 95
source_review_note: "2026-12-23 補讀後共看過 6 張畫面或圖片、95 則留言／平台顯示 153。先前紀錄：2026-12-06 以無頭瀏覽器開啟 X 貼文，讀取主貼文全文與代碼截圖（1張）、作者自引貼文（2083011475346510240）及截圖（1張）、登入牆前可見之 3 則回覆（含作者補充免責聲明與規則圖 1 張，及 @Shelkeni 引介 DietrichGebert/ponytail 與預覽卡圖 1 張），共 153 則回覆的其餘部分受 X 未登入牆阻擋；另完整讀取電腦王阿達全文（2026-09-15，無留言區）及全部 2 張配圖，並查核 ponytail 當前 GitHub 星數（205,658 stars）。"
status: archived
cluster: 1
cluster_role: "AGENTS極簡規約"
short_title: "AGENTS.md瘦身與極簡範本"
tags:
  - agents-md
  - skills
  - gpt-6-astra
  - ponytail
  - yagni
  - lean-rules
  - archived-eval
---

# X 與電腦王阿達雙源合併評估：Marcos Hernanz 60B-Token 極簡 AGENTS.md 與 OpenAI《GPT-6 Astra 規則瘦身》中文解析（歸檔備查，銜接 T-20261128-01／04）

- **來源連結（雙源同題合併歸檔）**：
  - X 原貼文（`2026-08-03`，`2,068,073` 瀏覽、`153` 回覆、`19,948` 書籤）：[Marcos Hernanz (@MarcosHernanz)《After doing ~60B tokens, this is my full AGENTS.md》](https://x.com/MarcosHernanz/status/2083954734487212511)
  - 中文整理報導（`2026-09-15`，作者：`達小編`，無留言區）：[電腦王阿達《GPT-6 Astra 變強了，OpenAI 官方反而建議你把 Skills、AGENTS.md 瘦身：描述越長，AI 越不會用》](https://www.kocpc.com.tw/archives/668795)（轉述 `2026-09-11` OpenAI Developers Blog 原文 [`rethinking-skills-and-prompts-for-gpt-6-astra`](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) 與 `r/codex` 討論）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（OpenAI Astra 官方文章本體與 `Ponytail` 減法規則已分別由既有 `pending` 任務 **`T-20261128-01`** 與 **`T-20261128-04`** 承接，此篇補充實戰極簡條文邊界與 API 討論脈絡，不另開重複任務）
- **相關交叉參照**：
  - [`notes/2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra.md`](./2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra.md)（`pending`、`T-20261128-01`：OpenAI 原文一手完整分析）
  - [`notes/2026-11-29-ponytail-yagni-decision-order-eval.md`](./2026-11-29-ponytail-yagni-decision-order-eval.md) & [`notes/2026-11-28-shuhao-chang-four-claude-plugins-skillspector.md`](./2026-11-28-shuhao-chang-four-claude-plugins-skillspector.md)（`T-20261128-04`：唯讀檢閱 `DietrichGebert/ponytail`，`2026-12-06` 實查已達 **`205,658` stars**）
  - [`docs/anti-overengineering-agent-rules-spec.md`](../docs/anti-overengineering-agent-rules-spec.md)（防過度設計 8 條白話規約）

---

## 0. 原始資料盤點（Marcos Hernanz 貼文逐字還原＋電腦王阿達增補資訊）

### 0.1 Marcos Hernanz（`@MarcosHernanz`，前 Vercel Next.js 成員）`AGENTS.md` 原文還原

- **主貼文圖片（7 條核心規則）**：
  1. `Do not preserve backward compatibility. Remove obsolete paths instead of adding compatibility layers, fallbacks, or migrations.`
  2. `Choose the simplest implementation that fully meets the current requirements. Avoid speculative abstractions, configuration, and indirection.`
  3. `Grow the system in layers. Start from the smallest version that works end to end, and add each new capability on top of a product that already works. Never trade a working product for unfinished complexity.`
  4. `Keep components modular and concerns clearly separated.`
  5. `Prefer established, well-maintained libraries when they reduce overall complexity or improve reliability. Do not reimplement common functionality without a clear reason.`
  6. `Lean on the dependencies already in the project before writing your own implementation or adding packages. Do not assume a library lacks a capability without checking its documentation and types.`
  7. `Make architectural decisions for the long term. Do not accept a stopgap that only works for now and is meant to be replaced later.`
- **作者自引與補充回覆（`3` 則可見回覆＋兩點關鍵補充）**：
  - **規則 8（補充回覆 `2084060569045541027`）**：`Study how established products solve the problem before designing a solution. Adopt their proven patterns and conventions rather than inventing an approach from scratch.`
  - **作者親筆免責警告（回覆 `2083966981762687246`）**：> *"Disclaimer: I only use this for side projects. Don't use it in production if you don't want to destroy your codebase."* ——核心原因即第 1 條「不保留向後相容、直接刪舊路徑」，雖適合個人快速實驗避免 AI 堆出冗餘相容層，但在生產系統極易造成破壞性回歸或資料遷移事故。
  - **社群交叉連結（`@Shelkeni`）**：留言指出 [`DietrichGebert/ponytail`](https://github.com/DietrichGebert/ponytail) 已涵蓋其中多數原則。

### 0.2 電腦王阿達（`kocpc.com.tw/archives/668795`）覆蓋與唯一新增脈絡

- **主體重疊**：文章主幹完全轉述 `2026-09-11` OpenAI Developers Blog《Rethinking skills and prompts for GPT-6 Astra》（`skills` 短描述／漸進揭露／別寫死食譜、`AGENTS.md` 按需閱讀、取消過度保守問句、前置定義 DoD），已於 [`2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra`](./2026-11-28-openai-devs-rethinking-skills-prompts-gpt-6-astra.md) 完整覆蓋並開立任務 `T-20261128-01`（另原文兩張配圖 `kocpc_1.jpg` 與 `kocpc_2.jpg` 之 Bad/Good Postgres migration 範例亦確認與該筆記相符）。
- **額外帶出的 `r/codex` 社群背景（未見於 OpenAI 原文，屬討論轉述）**：
  - Reddit `r/codex` 討論提及 GPT-6 Astra API 不再支援 `temperature`、`top_p`、`top_logprobs` 等取樣參數並轉向 Responses API，以及 2026-09 期間社群反映 `$200` Pro 方案曾暫停新訂閱與以 `Sol` 當預設、需要時再切 `Astra` 的省額折衷做法。

---

## 1. 對既有任務的補充價值與採用邊界（不另建任務）

1. **「先查既有依賴的官方文件與型別定義」條款可直接強化 `T-20261128-04`**：
   - Marcos 第 6 條（*Do not assume a library lacks a capability without checking its documentation and types*）精準命中 Coding Agent 常犯毛病——沒看懂專案裡現成套件的 API 就自己重寫一輪，建議在執行 `T-20261128-04` 整合 `ponytail` 到 `docs/agent-memory-and-prompting-best-practices.md` 時一併納為檢核條文。
2. **「禁留向後相容層」必須加上生產環境開關**：
   - 不可將 Marcos 第 1 條直接放進全域常駐規則，僅適合標註為「Side Project／原型重構階段才明確啟用之局部策略」，否則與「避免單向門破壞風險」衝突。
3. **兩組來源皆無須重複開票**：技術落地分別銜接既有 **`T-20261128-01`**（`docs/cross-platform-skill-spec.md`）與 **`T-20261128-04`**（`docs/agent-memory-and-prompting-best-practices.md`）。

## 補讀紀錄（2026-12-23）

- 範圍：補讀後共看過 6 張畫面或圖片、95 則留言／平台顯示 153。
- 影響：補強原結論，未推翻。
- @samvfolo、@SpinFlowStudio、@redpasture12675 指出規則彼此打架（第2條對第7條、第1條對第3條），矛盾指令會污染脈絡
- @SlavaOPs：讓自主 agent 自行刪「過時路徑」很危險，它認定的過時可能仍有東西依賴
- @MarcosHernanz 追問回覆的三條心得：不必逐行看完所有程式碼、迭代很便宜、品味為王
- 其餘多為附和、要文字版、推自家工具；未見實測數據
