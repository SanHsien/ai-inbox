---
id: "2026-12-06-kocpc-open-design-claude-design-oss-eval"
title: "電腦王阿達／GitHub 實查《Open Design（nexu-io/open-design）》：111K Stars 開源設計代理工作區、151 套 DESIGN.md 與 HyperFrames"
source_url: "https://www.kocpc.com.tw/archives/641080"
github_repo: "https://github.com/nexu-io/open-design"
source_platform: "電腦王阿達 (達小編) ＋ GitHub 一手倉庫實查"
author: "達小編（電腦王阿達）；Tom Huang (@tuturetom) / nexu-io"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2027-01-01"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 3
source_replies: 0
source_review_note: "2026-12-06 已完整讀取電腦王阿達全文（2026-04-30 發布、2026-10-21 更新，無留言區）與全部 3/3 張非裝飾圖片（官網特色圖、4 格工作流程操作圖、4 種交付成品預覽圖）；並透過 GitHub API 核對 nexu-io/open-design 現行公開數據（111,236 stars、Apache-2.0、2026-12-06 最新提交）及完整 README.md。"
status: done
cluster: 2
cluster_role: "開源設計代理平台"
short_title: "OpenDesign開源設計工作區"
tags:
  - open-design
  - design-md
  - hyperframes
  - claude-design
  - anti-ai-slop
  - mcp
  - agent-skills
---

# 電腦王阿達／GitHub 實查《Open Design（nexu-io/open-design）》：111K Stars 開源設計代理工作區、151 套 DESIGN.md 與 HyperFrames

- **報導來源**：[電腦王阿達《Open Design：5K Stars高度好評 Claude Design 逆向開源專案，任何模型都可以使用》](https://www.kocpc.com.tw/archives/641080)（`2026-04-30` 發布、`2026-10-21` 更新，無留言區）
- **GitHub 一手實查（`2026-12-06`）**：[`nexu-io/open-design`](https://github.com/nexu-io/open-design)（**`111,236` stars**、**`Apache-2.0` 授權**、最後推送 `2026-12-06T06:18:04Z`；與文章寫作時 5K stars 快照相比已成長逾 20 倍）
- **分析日期**：`2026-12-06`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-29-huashu-design-and-notebooklm-py-eval.md`](./2026-11-29-huashu-design-and-notebooklm-py-eval.md)（`alchaincyf/huashu-design`，原文反 AI-slop 靈感來源之一）
  - [`notes/2026-11-29-agent-video-edit-and-design-md-eval.md`](./2026-11-29-agent-video-edit-and-design-md-eval.md)（`T-20261129-03`：`browser-use/video-use`、`VoltAgent/awesome-design-md`、`huashu-design`）
  - [`docs/anti-ai-slop-frontend.md`](../docs/anti-ai-slop-frontend.md)（本庫反 AI 廉價感前端規範）

---

## 0. 原始資料盤點（文章快照 vs `2026-12-06` GitHub README 一手實測）

- **圖片盤點（`3/3` 張，視覺檢視）**：
  1. 圖 1（`1002x564`）：Open Design 首頁看板（Apache 2.0／Local-first／BYOK；早期標示 `71` design systems、`19` composable skills、`06` coding agents）。
  2. 圖 2（`1002x668`）：四步驟操作拼圖——入口選 Skill＋Design System → 初始化問卷表單（30 秒鎖定 `surface/受眾/調性/品牌上下文`）→ 5 種精選方向單選（Monocle / Modern Minimal / Tech Utility / Brutalist / Soft Warm）→ 卡片化實作 Todo 進度與即時渲染中介入糾偏。
  3. 圖 3（`1002x715`）：四類輸出成果示例——`dating-web` 儀表板原型、`digital-eguide` 電子書雙頁版面、`email-marketing` 促銷信、`gamified-app` 三屏行動端原型。
- **報導時間快照 vs 一手倉庫最新現況對照（關鍵演進）**：

| 維度 | 電腦王阿達文內快照（`2026-04` 發布） | GitHub `nexu-io/open-design` 現行實查（`2026-12-06`） |
| :--- | :--- | :--- |
| **熱度與授權** | 5,000+ stars（72 小時 18,700 行啟動） | **`111,236` stars**、`Apache-2.0`、支援 macOS／Windows (`x64`) 桌面端、Docker 與 `od mcp install` |
| **Skill 與設計系統量** | `19` 核心 Skills（由 30+ 精簡）、`71` 套 `DESIGN.md` | `skills/` 目錄含 **`171` 個條目**（官方稱 100+ 功能技能＋渲染模板）、`design-systems/` **`154` 項（`151` 品牌套組，含 `manifest.json`/`tokens.css`）** |
| **支援 Coding Agents** | Claude Code / Codex / OpenCode / Cursor / Gemini CLI / Qwen / Copilot 等 | 官方文件明確列出 **`26` 種代理介面**（含 `Claude Code`、`Codex CLI`、`Antigravity`、`Hermes`、`Cursor`、`DeepSeek Harness` 原生執行器與內建 SSRF 防護 BYOK proxy） |
| **影音生成整合** | 提及輸出 HTML/PDF/PPTX/ZIP | 整合 HeyGen Apache-2.0 的 **`HyperFrames`**（Agent 寫 HTML+CSS+GSAP → 無頭 Chrome＋FFmpeg 轉確定性 MP4），內含 `11` 套 HyperFrames 模板＋`93` 現成提示詞 |

---

## 1. 六大架構設計亮點與反 AI-slop 機制

1. **「不自造 Agent，只編排本機既有 CLI（stdio / MCP / Skills）」**：透過自動偵測 `PATH` 上的 `claude` / `codex` / `antigravity` / `hermes`，以 `Brief → Plugin → Direction → DESIGN.md → Artifact → Handoff → Memory` 推進，將 `.od/projects/` 產出落地為可繼續工程化的 HTML/CSS 原始檔。
2. **結構化提示詞堆疊與雙階段收斂**：
   - 第一輪「只填問卷、不思考、不調工具」（鎖定場景、受眾、限制，宣稱避免 80% 返工）。
   - 無品牌時提供 5 選 1 方向單選表單；有圖／網址時先執行 5 步品牌規格提取再寫 CSS，不憑記憶猜色票。
   - 生成前先過「概念／層級／執行／具體性／克制力」1–5 分自評（`< 3` 分強制重寫）、`P0/P1/P2` 檢核清單與禁忌黑名單（禁紫色漸層、左右圓角配側色塊、Inter 當主標等）。

---

## 2. 與本專案現有架構的對照與風險評估

- **值得深挖的缺口**：本庫 [`T-20261129-03`](../notes/2026-11-29-agent-video-edit-and-design-md-eval.md) 僅涵蓋 `browser-use/video-use`、`VoltAgent/awesome-design-md` 與 `alchaincyf/huashu-design`，尚未納入成長至 `111k` stars 且採 `Apache-2.0` 的 `nexu-io/open-design`；其 **`HyperFrames`（HTML+CSS+GSAP → MP4）** 與本庫 `SanHsien/code-as-video-studio` 直接形成技術路線對照，且 **`design-systems/`（`manifest.json` + `tokens.css` + `DESIGN.md`）** 比純 `DESIGN.md` 更適合程式化稽核。
- **嚴格安全紅線（採納前必守）**：
  - 官方 README 提供 `curl -fsSL https://open-design.ai/install.sh | sh -s <agent>` 及預編譯桌面安裝檔；依本機零信任規範，**嚴禁直接執行遠端管線腳本或未審計的 `od mcp install`**，須先唯讀 clone 過 `verify_agent_skill_pack_safety.py --pack` 與 `SkillSpector` 靜態檢驗，並核對 `deploy/`、`apps/daemon/` 及遠端遙測開關。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261206-08`**｜**[優先級：中]** 唯讀檢閱並安檢 `nexu-io/open-design`（`Apache-2.0`，111k stars），萃取 `DESIGN.md + tokens.css` 契約、問卷前置收斂與 `HyperFrames` GSAP→MP4 管線評估至 `docs/open-design-readonly-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\open-design-readonly-eval.md`（收錄於集群 2；僅以 `-c core.hooksPath=NUL -c core.symlinks=false` 唯讀 clone 至隔離沙盒目錄檢閱並執行 `verify_agent_skill_pack_safety.py --pack`，**嚴禁執行 `curl|sh`、`pnpm dev`、桌面安裝檔或 `od mcp install`**）
  - **具體做法**：
    1. 對 `nexu-io/open-design`（紀錄檢閱 commit）執行靜態安全掃描與人工複核（重點檢查 `apps/daemon`、`scripts/`、BYOK proxy 與遙測設定）。
    2. 對比本庫 `T-20261129-03` 對象（`huashu-design`／`video-use`）與 `docs/anti-ai-slop-frontend.md`，評估其「問卷表單優先＋五維自我評分」及 `HyperFrames`（GSAP→MP4）對 `code-as-video-studio` 與本機 HTML Artifact 產出的可借鏡設計。
  - **驗收標準（DoD）**：完成 `docs/open-design-readonly-eval.md`（含檢閱 commit、安全掃描結果與架構取捨結論），並通過 `python tools/verify_inbox.py`。
  - **完成日期**：2026-12-09
  - **實作紀錄 / 證據**：docs/open-design-readonly-eval.md；SHA 7a50edc86d8bfc64dd702b3ebf33b438c4c22ac5；安檢 exit 1 (13539 檔/155 FAIL/104 REVIEW/794 UNSCANNED)；待 build_index 與 verify_inbox 驗證

---

## 4. 補充：Fil 創作畫布（2027-01-01 併入）

- **來源**：[Threads `@mengto`](https://www.threads.com/@mengto/post/Dhh0rrajM7y)（66 秒影片抽看 12 格；標示 41 則回覆，讀到 33 則，其餘平台沒有顯示）、[`MengTo/fil`](https://github.com/MengTo/fil)
- **為何併入**：與 Open Design 一樣，都是能連接 Claude Code、Codex 的開源設計工作區，適合放在一起比較。

**Fil 是什麼**：把提示詞、圖片、影片、3D 與網頁放在同一張畫布上，再交給不同 AI 模型製作。2027-01-01 查為 386 星、AGPL-3.0，建立於 2026-12-25，還很新。

| 項目 | Open Design | Fil |
| --- | --- | --- |
| 強項 | 網頁、簡報與設計系統 | 圖片、影片、3D 與素材流程 |
| 授權 | Apache-2.0 | AGPL-3.0；修改後提供他人使用，要依同一授權公開原始碼 |
| 費用 | 依使用的 AI 工具而定 | 軟體免費，但要自備 API 金鑰並付費給各家模型商 |

**貼文容易讓人誤會的地方**：

- 「完全開源」不包含線上版的全部功能。官方說明寫明，本機版**沒有**團隊協作、留言、社群發文、自動化與網站代管。
- 「API 按成本計價」不是免費。每次產生圖片、影片仍要付費。

**安全設計**：

- 只在自己的電腦上開啟，不應放到公開網路，因為它沒有登入功能。
- 金鑰會加密保存，但能讀取同一使用者檔案的程式仍可能取得。
- agent 連線前要先同意，預設每日花費上限為 5 美元。執行前會顯示預估費用，實際費用以模型商帳單為準。

**留言補充**：多人追問怎麼記錄素材是由哪個 agent、哪段提示詞產生，以及哪個版本已核准，作者沒有回答。這也是同類工具最需要確認的地方。

**處置**：不安裝，不新增任務。目前沒有需要付費製作的 3D 或影片素材；以上只讀官方文件，沒有執行或做完整安全掃描。
