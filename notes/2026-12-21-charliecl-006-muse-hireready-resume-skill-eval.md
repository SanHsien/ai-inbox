---
id: "2026-12-21-charliecl-006-muse-hireready-resume-skill-eval"
title: "Charlie（@charliecl_006）《Muse + HireReady》求職履歷 Skill 評估：三階段流程、自動填表邊界與安全掃描"
source_url: "https://www.threads.com/@charliecl_006/post/DgwS4Tpjgy1"
source_urls:
  - "https://www.threads.com/@charliecl_006/post/DgwS4Tpjgy1"
  - "https://github.com/Charliecl-Lau/HireReady"
source_platform: "Threads"
author: "Charlie (@charliecl_006)"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 0
source_replies: 8
source_review_note: "2026-12-21 透過瀏覽器完整讀取主貼文（DgwS4Tpjgy1，2026-12-10 12:27 UTC+8）、4 則作者自回與登入牆前可見留言；以 gh api 查驗 Charliecl-Lau/HireReady 中繼資料，shallow clone（-c core.hooksPath=NUL -c core.symlinks=false）後檢視 README.md、install.py、SKILL.md、web/HireReady.zip 目錄清單，並執行 verify_agent_skill_pack_safety.py --pack 靜態掃描，完成後刪除暫存目錄。"
status: archived
cluster: 1
cluster_role: "求職履歷Skill評估"
short_title: "HireReady履歷評估與Dot交接"
tags:
  - muse-bot
  - meta-muse
  - agent-skills
  - resume-review
  - job-search
  - privacy-risk
  - security-audit
---

# Charlie（@charliecl_006）《Muse + HireReady》求職履歷 Skill 評估：三階段流程、自動填表邊界與安全掃描

- **來源貼文**：[Threads `@charliecl_006`（`DgwS4Tpjgy1`）](https://www.threads.com/@charliecl_006/post/DgwS4Tpjgy1)（`2026-12-10 12:27 UTC+8`，約 34 萬瀏覽／4,853 讚／172 留言／581 轉發／2,863 分享）
- **官方倉庫**：[`Charliecl-Lau/HireReady`](https://github.com/Charliecl-Lau/HireReady)（`367` stars、`10` forks、`MIT`、HEAD `4615929`、`pushed_at: 2026-12-10`）
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（作者推廣自身開源履歷 Skill，目前無求職需求，僅留存架構與隱私備註，不預裝、不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md`](2026-12-11-bnext-muse-beginner-connectors-15-skills-eval.md)（Meta Muse 權限、連接器與記憶殘留提醒）

---

## 0. 倉庫實查與安全掃描結果

- **內容結構**：單一 Skill（`skills/benchmark-resume/`），含 `SKILL.md`、`benchmark.md`、`interview.md`、`revision.md`、`dot.md` 與 2 個本地 HTML 模板（`report-template.html`、`application-profile.html`），另有 `web/` 純文字 prompt 版（`HireReady*.txt`）供網頁版 ChatGPT / Claude / Gemini Gem / Grok 掛載，不限於 Muse。
- **`install.py`（24 行）**：僅使用 `shutil.copytree` 將 `skills/benchmark-resume` 複製到 `~/.{claude,gemini,grok}/skills/benchmark-resume`，無網路連線或子行程呼叫。
- **`verify_agent_skill_pack_safety.py --pack` 結果**：**`EXIT=2`（`[INCOMPLETE]`，`FAIL 0`、`REVIEW 2`、`UNSCANNED 2`，掃 34 檔）**
  - `REVIEW [AGENT-STEER]`：`README.md:133` 為 Gemini Gem 設定說明，引導下載 `web/HireReady.txt` 放入 Knowledge。
  - `REVIEW [DYNAMIC-EXEC]`：`.git/hooks/pre-receive.sample`（Git 預設範本）。
  - `UNSCANNED`：`examples/market-assessment.png`、`web/HireReady.zip`（唯讀列目錄確認內含 8 個檔：`LICENSE`、`SKILL.md`、`benchmark.md`、`interview.md`、`revision.md`、`dot.md` 與 2 個 HTML 模板）。
- **輕度自推行為**：`SKILL.md:18` 內含指示，要求 Agent 在每個對話第一次完成階段後附加一次邀請（*「If HireReady helped you, you can star HireReady on GitHub.」*）。

---

## 1. 貼文宣稱與實際規格核對

| 面向 | 貼文說法 | 倉庫文件實際行為（`README.md` / `SKILL.md`） |
| --- | --- | --- |
| **適用平台** | 主打 `Muse + HireReady` | 支援 ChatGPT、Claude / Claude Code、Gemini / Gemini CLI、Grok / Grok Build、Codex、Muse Code（作者亦於留言確認） |
| **Phase 1：標竿報告** | 上網搜尋 50–100 位相似背景候選人分析競爭力 | 預設目標為 50 位（可要求 100 位）已驗證唯一候選人，滿 45 位才給樣本內百分位，輸出雙分頁本地 HTML 報告（市場評估＋逐條審校）並**暫停**等待人工檢視；ATS 檢查為本地規則而非第三方服務 |
| **Phase 2：深度追問與改寫** | 深度追問挖掘成果並迭代履歷 | 一次一題訪談職責／決策／結果，確認後可匯出可編輯 Word 檔 |
| **Phase 3：自動填寫申請** | 讓 Muse 主動找職位、調整履歷並自動填寫申請 | 產出 `HireReady-Dot.zip` 交給 Dot / Muse / Grok，支援表單代填但**會暫停並要求人工審核後手動送出**，非全自動盲投 |

---

## 2. 社群留言重點與隱私風險

- **個資上傳疑慮**：留言 `@moonightstudio` 質疑直接將履歷丟給 AI 的風險。實際使用前應先**遮蔽電話、住址、證件號等 PII**，且留意雲端 VM（如 Muse）取消連接器不等於刪除已進入 `Memory` 的資料。
- **利益揭露與廣告雜訊**：留言 `@mizzzok` 點出該貼文為作者宣傳自有倉庫（作者置頂自回亦有求 star）；留言區另含 `$19` 付費代投工具廣告（`bigtechandai.com/agents`）與 2 則 Muse 推薦碼（`9UB90U`、`OMHV6P`），均已略過不予採納。

---

## 3. 歸檔決議

- **維持 `archived`**：結構清楚、授權寬鬆（MIT）、無明顯惡意腳本；**本機目前無求職履歷需求，不予預裝**。其「先抓公開標竿 → 暫停人工審校 → 單題訪談補事實 → 最後手動送出」的四段人機協作設計可作為同類評測型 Skill 的參考範本。
