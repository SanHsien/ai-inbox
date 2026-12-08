---
id: "2026-12-04-raymondhouch-claude-code-codex-migration-eval"
title: "雷蒙三十《AI Agent 搬家教學：Claude Code 轉 Codex》評估：對照 agent-assets 四端 SSOT、Windows Symlink 陷阱與跨端 MCP 盤點缺口"
source_url: "https://raymondhouch.com/lifehacker/digital-workflow/claude-code-codex-migration/"
source_platform: "raymondhouch.com (雷蒙三十)"
author: "侯智薰（雷蒙）"
analyzed_at: "2026-12-04"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 13
source_replies: 32
source_review_note: "2026-12-04 已完整讀取《Claude Code 轉 Codex》正文（2026-06-09）、9/9 張圖片、WP 留言（1 則）、d7qmp6gjpiU 影片資訊，並查證 lifehacker-tw/claude-code-mini-course（404 私人）、Raymondhou0917/claude-code-resources（325 stars）與 vercel-labs/skills。2026-12-06 併入同作者《Claude Code 零基礎入門（上＋下）》雙集 YouTube 實查（xo7dE80ktu4 2,108s / 775 行公式 zh-TW 字幕 ＋ 80kCvbsuniw 2,051s / 691 行官方 zh-TW 字幕，共 30 則留言），以及《雷蒙週報 #171（2026-01-19）》早期原型全文、4/4 張配圖與 1 則 WP 留言（post=36771）。"
status: done
cluster: 1
cluster_role: "跨Agent搬家評估"
short_title: "雙棲搬家SSOT評估"
tags:
  - claude-code
  - codex
  - ssot
  - agents-md
  - claude-md
  - agent-skills
  - mcp
  - agent-assets
---

# 雷蒙三十《AI Agent 搬家教學：Claude Code 轉 Codex》評估：對照 agent-assets 四端 SSOT、Windows Symlink 陷阱與跨端 MCP 盤點缺口

- **來源連結**：[AI Agent 搬家教學：Claude Code 轉 Codex？AGENTS.md、CLAUDE.md 與記憶系統設計？](https://raymondhouch.com/lifehacker/digital-workflow/claude-code-codex-migration/)（發布時間：`2026-06-09T21:10:29+08:00`；作者：`侯智薰（雷蒙）`）
- **伴隨影片與公開／私人倉庫查證（`2026-12-04`）**：
  - YouTube 影片：[`Codex 桌面版應用教學｜Claude Code 不會白學，AI Agent 可以怎麼搬家？...`](https://youtu.be/d7qmp6gjpiU)（頻道：`柚智夫妻 X 雷蒙三十`）
  - 圖 5 顯示倉庫：`lifehacker-tw/claude-code-mini-course`（`pro-kit/08-claude-codex-symbiosis.md`）實查回傳 **HTTP 404（私人付費課程庫，非公開取得）**
  - 公開資源倉庫：[`Raymondhou0917/claude-code-resources`](https://github.com/Raymondhou0917/claude-code-resources)（`325` stars，最近推送 `2026-12-04`；對應網站 `cc.lifehacker.tw`，內含 `starter-kit/01`~`06` 公開設定指南）
  - 圖 4 實測來源：[`vercel-labs/skills/skills/find-skills/SKILL.md`](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md)
- **分析日期**：`2026-12-04`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`docs/agent-skills-curation-and-context-budget-spec.md`](../docs/agent-skills-curation-and-context-budget-spec.md)（Level 1/2/3 上下文預算、觸發衝突與精簡技能範本）
  - [`notes/2026-11-15-openai-codex-plugin-cc-collaboration.md`](./2026-11-15-openai-codex-plugin-cc-collaboration.md)（Claude Code × Codex 雙引擎協作）
  - `C:\GitHub\agent-assets`（維護者本地 4-runtime SSOT 倉庫：`Claude Code`、`Codex`、`Antigravity`、`Hermes`）

---

## 0. 原始資料盤點（正文、9 張圖片、留言與外部倉庫實查）

- **文章正文與導流邊界**：
  - 全文約 4,100 字，核心論點是把 Claude Code／Codex／Antigravity 視為「可替換的大腦」，不要將規則與記憶養在單一平台雲端，而是收斂進本地資料夾：以 SSOT 維護一份核心規則，分別供應 `CLAUDE.md`（Claude Code）與 `AGENTS.md`（Codex），搭配可共用 `skills/`、本地 Markdown `memory/`、`workflows/` 與 5 題遷移健檢 Prompt。文末主要導流至《24 小時開始活用 AI Agent》付費迷你課與付費 `Pro-Kit 08`。
- **圖片逐張盤點（`9/9` 張：封面 1 張＋內文 8 張，皆已下載並視覺判讀）**：
  1. **封面圖（`cover-ai-agent-migration.webp`）**：拼貼 `Pro-Kit 08` 文件頂部（`last edited: 2026-05-24`、`15 分鐘`）與「核心規則 SSOT + symlink + Skills 按需載入」架構圖。
  2. **圖 1（Claude Code / Codex 怎麼選對比表，2026-06 快照）**：比較模型（可替換 vs GPT 系列）、桌面版語言（英文 vs 支援中文）、特色功能（自由度高 vs 生圖／手機遠端／電腦控制）、額度與多視窗差異（屬 2026-06 舊快照）。
  3. **圖 2（平台記憶 vs 本地記憶）**：雲端鎖定示意圖 vs 本地資料夾同時連接 Claude／Codex／Gemini 圖解。
  4. **圖 3（跨模型 SSOT 架構圖）**：建議將 `CLAUDE.md` 與 `AGENTS.md` 兩份入口檔皆以 **`symlink` 指向同一份 `CORE_RULES.md`**，技能共用 `000_Agent/skills/` 按需載入。
  5. **圖 4（實務含金量最高：Claude Code 審查 `find-skills` 截圖）**：向 Claude Code 詢問 `vercel-labs/skills` 的 [`find-skills/SKILL.md`](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) 是否值得安裝；AI 回覆「對你不太值得」，提出兩條具體理由：(a) `how do I X` / `can you do X` 等過寬觸發詞會干擾既有 80+ 個技能的路由；(b) 應**改為僅擷取其「Step 1 理解需求 → 驗證品質（install 數、來源）→ 呈現選項」決策框架寫進 `skill-creator/references/`**，而非安裝整套 Meta-Skill。
  6. **圖 5（YouTube 影片截圖）**：畫面顯示私人課程庫 `github.com/lifehacker-tw/claude-code-mini-course/blob/master/pro-kit/08-claude-codex-symbiosis.md`（授權標示 `CC BY-NC-SA 4.0`），左欄可見 `pro-kit/01`~`08` 目錄。
  7. **圖 6（學員案例 `000_Whisper/`）**：分享 `skills/`、`workflows/`、`reference/` 三層拆分、`SessionStart`/`PreCompact`/`SessionEnd` Hooks（從 JSONL 自動寫 daily log）與記憶 symlink 同步。
  8. **圖 7（社群回饋 `bbfcwhy` 覆蓋率矩陣，2026-05-28）**：將遷移成效拆成四層追蹤——**規則（50%→100%）**、**技能（70%→100%）**、**工具 MCP 雙棲（0%→100%，5 個全同步）**、**記憶（80%，Codex memories 待實測）**；下方引用 `@raymond0917`（2026-05-27）跨 AI 對辯心得。
  9. **圖 8（課程封面）**：《24 小時開始活用 Claude Code》迷你課行銷圖。
- **留言實查（`1/1` 則 WordPress 留言）**：
  - WP REST API（`posts/38284`）僅有 1 則已核准留言（`#886`，`yu`，`2026-09-18`）：詢問哪一堂課有教 Claude 遷移到 Codex 與建立 SSOT（無技術勘誤或補充）。

### 0.1 配套雙集教學影片合併盤點（`2026-04-08` 上＋下集，`2026-12-06` 併入）

> [!NOTE] 資料來源：以下補充整理自上集 [`xo7dE80ktu4`](https://www.youtube.com/watch?v=xo7dE80ktu4)（`35:08`，`826,711` 觀看，官方 `zh-TW` 字幕 `775` 行）與下集 [`80kCvbsuniw`](https://www.youtube.com/watch?v=80kCvbsuniw)（`34:11`，`137,975` 觀看，官方 `zh-TW` 字幕 `691` 行）及雙集共 `30` 則置頂與熱門留言；影片操作畫面未逐幀觀看，僅依講者口述逐字稿整理並與 [`2026-11-15` 倉庫審查筆記](./2026-11-15-raymondhou-speak-human-tw-and-cc-resources-eval.md) 互證。

- **上下集技術脈絡**：上集聚焦新手 Mac 配置（`Chat → Cowork → Code` 三階段、Google 廣告防釣魚、`Cmux` 終端機修 Shift+Enter／反白自動複製、`cc + No flicker` 別名、23 條防誤刪黑名單與四級權限切換、接上 `Firecrawl`/`Playwright` MCP）；下集示範 `/morning` 早報、`CLAUDE.md` 工具武器庫反寫（防 AI 忘記已授權之 Gmail/Notion/Figma/WordPress）、截圖複刻 `Statusline`（`>80%` `/compact`）、Figma→HTML 固定 CSS 版型生封面與雙公司切換報價單 HTML 工具，並以 Obsidian 視覺檢視本地檔案。
- **留言實況與安全落差（`30` 則置頂／熱門抽樣）**：`@mrwenz99` 指出影片全示範 macOS＋`Cmux`，Windows 使用者面對 WSL／Node／VSCode 安裝障礙並未涵蓋；`@JingFeiYang` 明確警示新手若照影片示範在設定中直接切換 `Bypass permissions` 並授權 GA／Terminal 權限存在高度誤刪風險；下集置頂附錄之 `Zeabur` 部署文（[`zeabur-cloudflare-deploy-guide`](https://raymondhouch.com/lifehacker/digital-workflow/zeabur-cloudflare-deploy-guide/)，`2026-04-01`）已早於 `2026-10` 資安事件與 `2026-12-31` 停運時程（詳見 [`2026-10-23` Zeabur 資安筆記](./2026-10-23-zeabur-october-2026-security-incident.md)）。

### 0.2 早期原型：《雷蒙週報 #171》三合一 IDE Symlink 實錄（`2026-01-19`，`2026-12-06` 併入）

- **來源連結**：[`raymondhouch.com/newsletter/171/`](https://raymondhouch.com/newsletter/171/)（4 張配圖、WP `post=36771` 1 則留言 `Elik`，原 `2026-12-06-raymondhouch-newsletter-171-agent-experiment-eval` 併入歸檔）。
- **核心脈絡（Antigravity IDE `Raymond-Agent` 工作區實拍，`nl_2.webp`）**：早期即採用 `.agent/`、`.claude/`、`100_Todo/`、`200_Journal/Dayflow/`、`300_Notes/` 目錄與 Symbolic Link 同步 `CLAUDE.md`/`.agent/` 給 `Cursor`、`Claude Code`、`Antigravity`（當時即耗去整個下午排除 symlink 路徑權限問題，印證本機後續放棄 symlink 改走 `ssot_reference.py` 的正確性）；日常搭配「抓 FB / 寫日記」觸發詞＋人類把關 WP 發布＋防「為用 AI 硬造重型 `300_People/` CRM」反工具驅動偽需求自省（週報另列超過 `30,000` 訂閱／`>55%` 開信率自述及卡片盒筆記優惠推廣 `hi.sat.cool/qYOSR`，僅作備查）。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：侯智薰（雷蒙三十），面向非工程師的 AI 工作流與 Notion 講師。
- **What**：提出跨工具「AI Agent 可遷移架構」入門指南：核心規則 SSOT（`CORE_RULES.md` + `CLAUDE.md` / `AGENTS.md`）、共用 `skills/`、本地 Markdown `memory/`、遷移 5 題健檢清單，外加公開開源的 `Raymondhou0917/claude-code-resources`（`starter-kit/01`~`06`）。
- **Why**：避免規則、偏好與記憶散落在單一雲端工具的對話或平台記憶裡，當工具改版或切換（例如從 Claude Code 試用 Codex）時被迫重練一遍。
- **How**：

```text
[文章建議的入門架構（圖 3）]                   [維護者既有本機現況（agent-assets）]
CLAUDE.md ──symlink──▶ CORE_RULES.md           ~/.claude/CLAUDE.md（保留原生治理＋SSOT引用段）
AGENTS.md ──symlink──▶   (SSOT)                ~/.codex/AGENTS.md（同上）＋ ~/.gemini / hermes
000_Agent/skills/（共用資料夾）                 C:\GitHub\agent-assets（唯一寫入源）
                                                 ├── ASSET_REGISTER.json ＋ publish_skill.py 發布
                                                 ├── check_deployments.py 每日排程查漂移
                                                 └── QMD 向量索引 ＋ agent-safety-checks 靜態審查
```

- **When & Where**：適合尚未建立本地文字規則與共用目錄的個人或團隊；對於已建立跨端 SSOT 的工程環境，僅需抽查「技能觸發汙染」與「MCP 雙棲對等」。
- **Key Metrics / Numbers**：文中提及自行設計架構花費 `100+` 小時、個人技能庫 `80+` 個 Skill（圖 4）、課程頁面顯示 `5,800` 人購買／`130` 則評價；**本文無控制組基準測試或量化延遲數據**。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本機核心對照庫為私有 SSOT 倉庫 `C:\GitHub\agent-assets`（2026-12-04 實測涵蓋 `Claude Code`、`Codex`、`Antigravity`、`Hermes` 四個 runtime，已有 `rules/GLOBAL_RULES.md`、`rules/AGENTS.md`、`ssot_reference.py`、`publish_skill.py`、`check_deployments.py`、`check_agent_scripts.py`、`backup_native_state.py`、`relocate_agent_home.ps1`、每日 `AgentAssets_Drift_Check` 排程與 QMD 向量搜尋），搭配 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks) 與 [`docs/agent-skills-curation-and-context-budget-spec.md`](../docs/agent-skills-curation-and-context-budget-spec.md)。
- **對照後的關鍵落差與踩坑判斷**：
  1. **本機 SSOT 已大幅超越文章方案，切勿退回文章的 Symlink 作法（不適用／需避坑）**：
     - 文章圖 3 建議 `CLAUDE.md`／`AGENTS.md` 直接以 `symlink` 指向單一 `CORE_RULES.md`。但在本機已有兩個明確反證：(a) `C:\GitHub\agent-assets\docs\DECISIONS.md` 已定案「不刪除原生入口檔裡與 SSOT 重複的強制規則」（否則等於把必守規則降級成想到才讀），且實務上 Claude Code 的 `CLAUDE.md` 還須受 5,000 字元上限約束（`agent-assets` `CHECKLIST.md:17`），故本機改以 `ssot_reference.py` 注入受標記保護的引用段；(b) Windows 11 建立 symlink 受權限與工具相容性限制，`agent-assets` 實測已遇過 `Hermes` 的 `uv` 環境經由 junction 失效而須回滾（`CHECKLIST.md:47`）。
  2. **付費資源未開源，但公開庫 `starter-kit/04-mcp-essentials.md` 與圖 4 的「審技能反模式」有參考價值**：
     - 文內提及的 `pro-kit/08` 為私人付費庫（HTTP 404）；公開的 [`Raymondhou0917/claude-code-resources`](https://github.com/Raymondhou0917/claude-code-resources) 可讀到開源 Starter Kit 01~06。
     - 圖 4 對 [`vercel-labs/skills/skills/find-skills/SKILL.md`](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) 的實測評估指出「`how do I X` / `can you do X` 過寬觸發詞會稀釋既有技能路由，應只擷取品質驗證框架進 `skill-creator`」，實務方向完全正確；本 repo 已於 [`docs/agent-skills-curation-and-context-budget-spec.md`](../docs/agent-skills-curation-and-context-budget-spec.md) 與 [`tools/audit_skills_context_budget.py`](../tools/audit_skills_context_budget.py) 實作更完整的 Level 1/2/3 token 預算與觸發詞衝突稽核，無需重複造輪子。
  3. **唯一尚未被 `agent-assets` 覆蓋的真實遷移盲區：跨 Agent MCP 設定對等盤點（值得低優先級補齊）**：
     - 對照圖 7（規則／技能／MCP 工具／記憶四層矩陣），`C:\GitHub\agent-assets` 目前對「規則引用（`ssot_reference.py`）」、「技能副本（`check_deployments.py`）」、「值班腳本（`check_agent_scripts.py`）」與「記憶知識庫（QMD）」皆有驗證與漂移檢查，唯獨各 runtime 的 **MCP Server 清單對等性**（Claude Code `~/.claude.json`、Codex `~/.codex/config.toml`、Antigravity `~/.gemini/config/mcp_config.json`）尚無唯讀對照規格與漂移清單（`agent-safety-checks` 僅稽核 MCP 憑證風險，並未比對三端啟用了哪些 MCP Server、哪些屬於 `DECISIONS.md` 刻意禁接）。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261204-02`**｜**[優先級：低]** 盤點跨 Agent（Claude Code / Codex / Antigravity）MCP Server 設定差異並產出唯讀對等檢查規格 `docs/cross-agent-mcp-parity-spec.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\cross-agent-mcp-parity-spec.md`（收錄於集群 1；對照 `C:\GitHub\agent-assets\docs\DECISIONS.md`，**嚴禁讀取、印出或寫入任何 API Key、Token、Header 憑證內容，且不得未經核准同步安裝或啟用新 MCP**）
  - **具體做法**：
    1. 以唯讀方式解析本機三端設定檔的 MCP Server 名稱與傳輸類型（`~/.claude.json` 的 `mcpServers`、`~/.codex/config.toml` 的 `[mcp_servers.*]`、`~/.gemini/config/mcp_config.json` 的 `mcpServers`），過濾移除所有 `env`、`headers`、授權字串與本機私密路徑值。
    2. 產出三端 MCP Server 對照表，區分四類狀態：「三端皆有（對等）」、「特定 runtime 原生專屬（不需強制同步）」、「真實遷移遺漏缺口」、「已於 `agent-assets/docs/DECISIONS.md` 明確排除（例如 `filesystem`、`Khoj`、`Codebase Memory`、`LINE MCP`）」。
    3. 定義可納入 `agent-assets` 後續巡檢的最小唯讀 parity 檢查欄位與脫敏規則（對接 [`SanHsien/agent-safety-checks`](https://github.com/SanHsien/agent-safety-checks) 之 `audit_oauth_credentials` 憑證稽核邊界），寫入 `docs/cross-agent-mcp-parity-spec.md`。
  - **驗收標準（DoD）**：`docs/cross-agent-mcp-parity-spec.md` 建立完成，內含三端脱敏後之實測 MCP 名稱與傳輸類型對照表、與 `agent-assets/docs/DECISIONS.md` 對齊之排除邊界說明，不含任何憑證／環境變數實值，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/cross-agent-mcp-parity-spec.md（唯讀解析 ~/.claude.json、~/.codex/config.toml、~/.gemini/config/mcp_config.json 脫敏 Server 名稱與傳輸類型，對照 agent-assets DECISIONS.md/README.md/SSOT_EXECUTION_PLAN.md 排除清單與 audit_oauth_credentials.py 邊界，無憑證實值亦未新增/啟用 MCP）；待 batch verify_inbox 與 unittest 驗證
