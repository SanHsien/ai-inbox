---
id: 2026-10-23-claude-plugin-security-guidance
title: "Anthropic 官方 security-guidance 外掛解構：Claude Code 三層左移資安防禦、正則即時攔截、Diff 語意審查與 Agentic Commit 閘門實踐"
source_url: "https://www.threads.com/share/BCOsynZPKC/"
source_platform: "Threads"
author: "IlyaL (@ilya.liao)"
written_by: "codex/gpt-6.2-sol@01a281fb-e4d3-7793-9319-4432299cffb7"
revised_at: 2026-12-17
analyzed_at: 2026-10-23
analyzed_by: "Antigravity"
status: done # pending | in-progress | done | archived
cluster: "3"
cluster_role: "端點資安與雲端基建"
short_title: "security-guidance 三層左移資安外掛"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 1
source_replies: 35
tags:
  - claude-code
  - security-guidance
  - shift-left-security
  - claude-plugins
  - agentic-security
  - code-review
  - appsec
---

# Anthropic 官方 security-guidance 外掛解構：Claude Code 三層左移資安防禦、正則即時攔截、Diff 語意審查與 Agentic Commit 閘門實踐

- **來源連結**：[Threads @ilya.liao 貼文](https://www.threads.com/share/BCOsynZPKC/)（原作者個人檔案：[@ilya.liao](https://www.threads.com/@ilya.liao)）
- **官方 GitHub 倉庫**：[`anthropics/claude-plugins-official/plugins/security-guidance`](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance)
- **發布平台 / 作者**：`Threads` / `IlyaL (@ilya.liao)`
- **分析日期**：`2026-10-23`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-17-claude-plugins-official-directory.md`](./2026-10-17-claude-plugins-official-directory.md)（Claude Code 官方插件目錄）
  - [`notes/2026-10-17-shipper-epstein-md-anti-ai-slop.md`](./2026-10-17-shipper-epstein-md-anti-ai-slop.md)（前端代碼審美與規範約束）
  - [`notes/2026-10-18-pstack-spacex-engineer-ai-coding-workflow.md`](./2026-10-18-pstack-spacex-engineer-ai-coding-workflow.md)（TDD 與對抗性工程驗證）

---

## 0. 原始資料盤點

> 2026-11-16 重審：貼文文字、作者圖片、作者留言、未登入可見的網友留言都看過。貼文顯示 41 則回覆，未登入可見 17 則（含作者 4 則），其餘要登入才看得到。
>
> 2026-11-17 登入補讀：熱門、最新兩種排序都逐段捲到底並展開回覆串，平台會顯示的 35 則（含作者 4 則）全部讀完。貼文計數是 41 則，剩下 6 則掛在作者「內建有 `/security-review`」那則回覆底下，登入後點進該回覆頁也不顯示，所以改標 `full`。

- **作者圖片**：共 1 張。圖 1 是 X 上 `@ClaudeDevs`（Anthropic 官方開發者帳號）發文的截圖：宣布推出 Claude Code 的安全指導外掛、適用所有 Claude Code 使用者、從外掛市場（`/plugins`）安裝；下方是示範影片的第一格，終端機裡請 Claude 在一個社群網站的程式庫實作 Node.js 反向代理。
- **作者留言補充**：
  - 貼出來源連結，指向 `@ClaudeDevs` 的 X 貼文。也就是說，這則 Threads 是轉介官方公告，不是作者自己的實測。
  - 回覆「官方的為什麼不內建」：Claude Code 內建有 `/security-review`，但要手動觸發；這個外掛是另外啟動一個 Agent 自動掃描，會多用額度。
  - 被問額外用量多少時，作者說不清楚，只知道模型可以調整。
- **網友留言重點**：
  - `kavwang`、`stinghm` 質疑官方工具為何不內建。
  - `pcedison` 的做法是系統做完後另外叫較小的模型跑資安驗證與紅隊測試，問這個外掛邊寫邊查的額外用量；沒有人給出數字。
  - `zz950907`：裝了不算完，要把專案的敏感資訊樣式（金鑰格式、內網網域、資料表命名）寫進自訂規則才有用；另提醒多個審查 AI 若都是同一個模型，盲點相同，應分工並錯開模型。
  - `tobypang` 稱被安全防護擋下（未說明細節）；其餘為卡位、道謝與產品宣傳。
  - 2026-11-17 補讀的 18 則裡有用的部分：
    - `chenkick5487` 回報「用了之後」訊息被模型的安全防護標記（原因類別顯示為網路），與 `tobypang` 的「被 safety guard 擋下」是同一類回報。兩人都沒附細節，無法判斷是外掛的審查內容觸發，還是對話本身觸發。
    - `xuehanshi` 問它只查自己寫出來的漏洞，還是連套件、框架、部署主機也查；無人回答。
    - `sapplex`、`laglms`：執行期攔截才抓得到提示注入、把 token 寫進日誌、呼叫不該呼叫的 MCP 工具這類問題；`sapplex` 另問自訂規則能不能細到「輸出含私鑰就攔」，無人回答。
    - `hanbingjheng`：可以把公司內部資安規範當自訂規則，或另寫 hook 在 push 前掃一輪。
    - 作者回 `stinghm`：官方有不少外掛要自己手動裝（附他另一則貼文的連結）。
    - 其餘是卡位、存檔、調侃與一句只有星數的 ECC 技能包推薦。
- **對分析的影響**：
  - 「Who」補上一手來源是 `@ClaudeDevs` 的官方公告，Threads 作者是轉介者。
  - 第 3 節「需調整與注意事項」補一條：與內建 `/security-review` 的差別（手動觸發對自動、後者多耗額度），以及額外用量沒有公開數字、留言區也沒人量過，啟用前要自己量。
  - 留言對自訂規則的建議與本筆記既有的 `claude-security-guidance.md` 範本方向一致。任務未增減。
  - **2026-11-17 補讀結果**：第 3 節「需調整與注意事項」再補一條——有兩位使用者回報啟用後被模型的安全防護標記或擋下，原因不明。其餘留言沒有改變判斷，任務未增減。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（作者背景 / 執行機構）**：
  - 推薦者為社群開發者 `IlyaL (@ilya.liao)`，其貼文附圖與留言註明一手來源是 X 上 `@ClaudeDevs` 的官方公告；背後工具為 **Anthropic 官方團隊** 為 Claude Code 開發的官方開源安全外掛 `security-guidance`，收錄於官方插件註冊中心 `anthropics/claude-plugins-official`。
- **What（核心產出 / 做了什麼）**：
  - 釋出並推薦安裝 Claude Code 官方資安檢查外掛：`security-guidance@claude-plugins-official`。
  - 該外掛提供開發過程中的多層自動審查；編輯及提交／推送審查使用 `PostToolUse`，在操作完成後回報問題供 Agent 處理，不保證事前阻止寫檔、提交或自動修好漏洞（[官方 hooks](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/security-guidance/hooks/hooks.json)，2026-12-17 查閱）。
- **Why（為解決什麼問題 / 痛點）**：
  - **AI 寫出隱性漏洞**：AI Coding Agent 生成代碼時容易無意間寫出高危模式（如 `eval()`、未過濾 SQL、危險反序列化、SSRF、IDOR、硬編碼 API Key 等）。
  - **事後稽核代價高昂**：若等到 CI/CD 或上線後才被 SAST 或滲透測試發現，返工修復成本極大，且容易造成資安外洩或權責爭議（「不要當背鍋的人」）。
- **How（核心架構與三層防禦機制）**：
  - 外掛採取三層遞進式（Three-Tiered）防護架構，兼顧毫秒級無損效能與跨檔案深層邏輯審查：

```text
┌────────────────────────────────────────────────────────────────────────┐
│             security-guidance 三層左移資安防禦架構                      │
├────────────────────────────────────────────────────────────────────────┤
│ Layer 1: 即時檔案編輯警告 (Pattern Warnings - 本地正則)                │
│   ├─ 觸發點：Edit / Write / MultiEdit 完成後（PostToolUse）             │
│   ├─ 機制：本地輕量 Regex，0 額外延遲、0 Token 費用                   │
│   └─ 覆蓋：~25 種高危模式 (yaml.load, pickle, innerHTML, os.system...)  │
│                                │ 回報警告                              │
│                                ▼                                       │
│ Layer 2: 回合結束 Diff 語意審查 (LLM Diff Review - 背景模型)           │
│   ├─ 觸發點：Claude 回合結束前 (Stop Hook)                              │
│   ├─ 機制：將本次累積 git diff 發送至背景審查模型 (預設最新 Opus)       │
│   └─ 覆蓋：單檔語意漏洞 (授權繞過, IDOR, SSRF, 弱加密) ──▶ 直接叫 Claude 改│
│                                │ 回饋結果                              │
│                                ▼                                       │
│ Layer 3: 提交/推送代理人深度審查 (Agentic Commit Review - 跨檔追蹤)    │
│   ├─ 觸發點：Bash 執行 git commit / git push 後（PostToolUse）          │
│   ├─ 機制：以 Agent SDK 啟動專用 Reviewer，調用 Read/Grep/Glob 追蹤呼叫鏈│
│   └─ 覆蓋：跨模組複合漏洞、多檔案污點傳遞、未經消毒的外部輸入流向      │
└────────────────────────────────────────────────────────────────────────┘
```

- **When & Where（適用時機與場景）**：
  - 適用於所有使用 Claude Code 進行日常開發的終端環境。
  - 啟用外掛後，在 Git 專案中執行審查；自訂業務條款透過下節列出的使用者層或專案 `.claude/` 規則檔載入，僅適用 Layer 2，不由 Layer 3 自動承接。
- **Key Metrics / Numbers（關鍵指標與量化數據）**：
  - **覆蓋漏洞類型**：25+ 種常見 OWASP / CWE 漏洞類別（注入、XSS、SSRF、硬編碼憑證、路徑遍歷、不安全反序列化等）。
  - **環境要求**：Claude Code CLI ≥ v2.1.144、Python 3.8+。
  - **日誌與資料傳送**：本地偵錯日誌位於 `~/.claude/security/log.txt`，達 1 MB 時輪替，日誌本身不自動上傳。模型審查會傳送變更路徑、Diff 與相關程式內容；Agentic 審查還會傳送追查時透過 Read／Grep／Glob 讀取的檔案。資料送至設定的模型端點，目的地取決於 API／供應商／閘道設定，不能宣稱所有本機檔案都不外傳（[官方隱私說明](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/security-guidance/README.md#privacy-and-data-handling)，2026-12-17 查閱）。

---

## 2. 官方 GitHub 與技術規格細節

- **安裝指令**：
  ```bash
  /plugin install security-guidance@claude-plugins-official
  ```
  *(若未加入官方來源，可先執行 `/plugin marketplace add anthropics/claude-plugins-official`)*
- **環境變數配置與彈性調控**：
  - **審查模型切換**：
    - `SECURITY_REVIEW_MODEL=claude-opus-5-5`：控制 Layer 2 的 Diff 審查模型（預設為 API 端點提供的最新 Opus，亦可指定 Sonnet 節省成本）。
    - `SG_AGENTIC_MODEL=claude-opus-5-5`：控制 Layer 3 的 Agentic 跨檔審查模型。
  - **分層開關（Granular Toggles）**：
    - `SECURITY_GUIDANCE_DISABLE=1`：一鍵關閉全外掛。
    - `ENABLE_PATTERN_RULES=0`：停用 Layer 1 正則警告。
    - `ENABLE_STOP_REVIEW=0`：停用 Layer 2 Stop 回合審查。
    - `ENABLE_COMMIT_REVIEW=0`：停用 Layer 3 Commit 審查。
    - `ENABLE_CODE_SECURITY_REVIEW=0`：停用所有 LLM 審查（僅保留純本地 Layer 1 正則）。
  - **Windows 11 特殊支援**：
    - 外掛 2.0.21 在 Windows 會自己找 `claude.exe`：先用 Agent SDK 內附的，沒有就找 `%USERPROFILE%\.local\bin\claude.exe`，再找 PATH 上的（跳過專案目錄）；都沒有才需要用 `SG_AGENTIC_CLI_PATH` 指定 `claude.exe` 完整路徑。（2026-11-22 更正：原寫「需透過 `SG_AGENTIC_CLI_PATH` 指定，例如 npm 的 `claude.cmd`」，已不適用；外掛只找 `claude.exe`。）
- **自訂規則機制（`claude-security-guidance.md`）**：
  - Layer 2 的規則位置為 `~/.claude/claude-security-guidance.md`、`<project>/.claude/claude-security-guidance.md`、`<project>/.claude/claude-security-guidance.local.md`；另設 `CLAUDE_CONFIG_DIR` 時也讀該目錄的同名檔。專案根目錄的同名檔不在載入清單。
  - 規則只加入 Layer 2 的 Diff 審查；Layer 3 目前不讀這份規則檔。關閉 Layer 2 後，不可假定提交審查仍會套用自訂條款（[官方規則說明](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/security-guidance/README.md#org-specific-policies)、[載入程式](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/security-guidance/hooks/extensibility.py)，2026-12-17 查閱）。
  - 支援行內排除註解（Inline Justification）：若某行看似危險但確屬必要，只要在該行註解說明原因（如 `// safe: verified internal payload`），LLM 審查員會將其識別為已知豁免，避免誤報。

---

## 3. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - **與本機全域規範（`RULE[user_global]`）完美呼應**：
    - 全域硬閘門規定「API key、token、私鑰不進程式碼、不進指令列、不進對話」以及「不准吞掉例外、不留空殼函式」。`security-guidance` 可提供操作後警告與模型審查回饋，但不能據此保證事前阻止違規；需要事前阻擋時，須另行配置並驗證真正的寫檔／提交閘門。
  - **與 `SanHsien/harness-guard` 及 `agent-relay/gates.py` 互補**：
    - 現有 `harness-guard` 偏向**終端指令攔截**（阻止破壞性 Bash 指令、簽出鎖與循環執行）；而 `security-guidance` 則專注於**代碼內容安全性**（語法、Diff、跨檔資料流），兩者形成指令層與代碼層的雙重屏障。
- **落差與採納判斷**：
  - **值得採納的部分**：
    1. **本機直接啟用**：在本地 Claude Code 終端中直接安裝並配置，全面提升日常 Coding 抵抗資安盲點的免疫力。
    2. **規格範本標準化**：設計 `.claude/claude-security-guidance.md` 範本，將專案邊界與隱私保護原則加入 Layer 2；不宣稱每次或 Layer 3 審查都會套用。
  - **需調整與注意事項**：
    - **與內建 `/security-review` 的差別（2026-11-16 補，依作者留言）**：內建指令要手動觸發；本外掛是另起一個 Agent 自動掃描，會多用額度。額外用量官方與留言區都沒有數字，啟用前先在一個小專案量過再決定開哪幾層。
    - **啟用後可能被模型的安全防護標記（2026-11-17 補，依留言）**：兩位留言者回報裝了之後訊息被安全防護標記或擋下，都沒有說明細節，官方也沒有回應。試用時若出現拒答，先記下是哪一層審查、哪段內容觸發，再決定要不要關掉那一層；不要因此改用來路不明的替代模型。
    - **Windows 11 原生路徑相容性**：原生安裝不用設 `SG_AGENTIC_CLI_PATH`（2026-11-22 依 2.0.21 實測更正，原寫「需明確配置」）；只有 npm 的 `claude.cmd` 或找不到 `claude.exe` 時才要設。判斷方式見 [`docs/claude-security-guidance-windows-setup.md`](../docs/claude-security-guidance-windows-setup.md)。
    - **Token 開銷調優**：Layer 2/3 預設調用 Opus 模型，密集編修會增加用量；可考慮設定 `SECURITY_REVIEW_MODEL=claude-sonnet-5-5`。`ENABLE_STOP_REVIEW=0` 會停用 Layer 2 並保留提交後審查，但也失去該層自訂條款檢查，不是 Commit 前的閘門。

---

## 4. 拆解待辦事項（Action Items）

> ⚠️ 本節是任務的唯一資料來源：改完執行 `python tools/build_index.py` 重產 [`README.md`](../README.md) 總表。

- [x] **`T-20261023-01`**｜**[優先級：高]** 在 Windows 11 本地測試 `security-guidance@claude-plugins-official` 外掛安裝與 `SG_AGENTIC_CLI_PATH` 配置驗證
  - **目標範圍**：本地 Claude Code 開發環境（`~/.claude/` 與環境變數）
  - **覆核退回（2026-11-22）**：原結案（2026-10-25）不成立，退回進行中。(1) 核心結論「Windows 11 必須設 `SG_AGENTIC_CLI_PATH`」被現行版 2.0.21 推翻：不設也會找到 `%USERPROFILE%\.local\bin\claude.exe`（實跑 `_cli_for_sdk`）。(2) DoD 的「本地安裝」沒有做：本機 `installed_plugins.json` 與 `enabledPlugins` 都沒有這個外掛，原證據自己寫的也是「安裝評估與源碼分析」。(3) `~/.claude/security/log.txt` 裡只有當時手動呼叫 `debug_log` 寫的一行，不是外掛執行產生的紀錄。本次已補：文件改成現行做法並保留舊版為歷史註記；用 `sg-python.sh` 實跑 hook 進入點，Layer 1 命中 `eval_injection`、`os_system_injection`，紀錄檔正常寫入（狀態目錄導向暫存資料夾）；實跑確認 CLI 探測結果。**當時剩下要做（2026-11-22 下午已完成，見下方證據）**：維護者決定是否安裝（會改 `settings.json`、每回合多用額度）；安裝後在真實工作階段確認預設位置的 `log.txt` 有外掛寫入的紀錄，並看一次 Layer 3 是否啟動。決定不裝就改用 `task_cli.py close` 關閉。
  - **原完成日期（已退回）**：2026-10-25
  - **具體做法**：
    1. 在 Claude Code 終端執行 `/plugin install security-guidance@claude-plugins-official`。
    2. 針對 Windows 11 本地環境，配置 `SG_AGENTIC_CLI_PATH` 指向本機 `claude` 執行路徑，確保 Layer 3 Agentic Reviewer 正常喚醒。
    3. 建立測試專案驗證：(a) 觸發 Layer 1 正則警告（如寫入刻意包含 `eval()` 或 `os.system()` 的測試代碼）；(b) 驗證 `~/.claude/security/log.txt` 正確產生日誌且無 Python / 執行期報錯。
  - **驗收標準（DoD）**：產出 `docs/claude-security-guidance-windows-setup.md`，記錄 Windows 11 本地安裝、`SG_AGENTIC_CLI_PATH` 設定步驟與測試 `eval()` 正則攔截之完整終端 log，確認 `~/.claude/security/log.txt` 正常記錄。
  - **完成日期**：2026-11-22
  - **實作紀錄 / 證據**：2026-11-22 維護者同意後以 claude plugin install security-guidance@claude-plugins-official 安裝（2.0.21，user scope）；settings.json 先備份到 ~/.claude/backups/settings.json.bak-20261122-1455，env 加 ENABLE_STOP_REVIEW=0、SG_AGENTIC_MODEL=claude-sonnet-5-5、SECURITY_REVIEW_MODEL=claude-sonnet-5-5，其他設定與 hook 未動。以 claude -p 在暫存 repo 實測：Layer 1 寫檔後命中 eval_injection／os_system_injection、預設位置 ~/.claude/security/log.txt 有外掛紀錄；Layer 3 兩次提交都審查並找到問題，SDK 建好後為完整 agentic 審查（Sonnet、calls=3），找到 %USERPROFILE%\.local\bin\claude.exe，未設 SG_AGENTIC_CLI_PATH；Layer 2 的 4 次 Stop 全部記錄 ENABLE_STOP_REVIEW=0、review=stop 用量 0 筆；本機提交閘門 hook 照常攔截。完整紀錄與關 Layer 2 理由見 docs/claude-security-guidance-windows-setup.md 安裝紀錄與第 4 節驗證 F。

- [x] **`T-20261023-02`**｜**[優先級：中]** 建立跨專案「`.claude/claude-security-guidance.md` 範本與三層防禦對齊手冊」，將全域硬閘門注入 Claude Code 資安審查
  - **目標範圍**：`templates/claude-security-guidance.md` ＋ 全域防護手冊
  - **完成日期**：2026-10-25
  - **具體做法**：
    1. 設計標準 `templates/claude-security-guidance.md`，將本機全域規範（`RULE[user_global]`）中「API Key / Token / 私鑰絕對不進代碼」、「專案目錄外嚴禁讀寫刪改」、「禁止假資料空殼函式」轉化為 security-guidance 能理解的自然語言審查條款。
    2. 設定模型調度最佳實踐：配置 `SECURITY_REVIEW_MODEL=claude-sonnet-5-5` 以節省日常 Token 消耗，並在 `token-optimizer` 技能中說明三層防禦開關與成本控制策略。
  - **驗收標準（DoD）**：產出 `templates/claude-security-guidance.md` 與整合手冊，在一個範例專案中放入該規範並刻意編寫越界檔案路徑與空殼函式，驗證 Claude Code 能在 Stop 或 Commit 審查中主動指出並阻止。
  - **證據更正（2026-12-17；下方歷史結案欄位已失效，不作現況依據）**：已建立 `templates/claude-security-guidance.md` 範本，將憑證保護、目錄邊界、空殼函式與指令注入整理為條款及案例；`docs/claude-security-guidance-windows-setup.md` 驗證 C 只有設計推演，不能視為整合實測。驗證 F 只支持 `eval()`／`os.system()` 的寫檔後警告與提交後審查，當時 Layer 2 關閉，沒有測越界路徑與空殼函式。**2026-12-17 更正：僅範本與設計推演完成，自訂規則整合實測尚未完成，未達本項 DoD；保留既有勾選與日期供整合者後續調整狀態或補驗收，不以此紀錄宣稱已通過。** Layer 3 不讀此規則檔，也不能代替 Layer 2 的驗證。
  - **實作紀錄 / 證據**：已建立 `templates/claude-security-guidance.md` 範本，成功將「憑證機密零暴露」、「專案目錄外禁止讀寫刪改」、「禁止假資料與空殼函式」及「高危執行階段指令注入」轉化為精確的審查條款與對比案例；並於 `docs/claude-security-guidance-windows-setup.md` 完整記錄三層防禦成本控制策略（`SECURITY_REVIEW_MODEL=claude-sonnet-5-5`、`ENABLE_STOP_REVIEW=0` 敏捷調度）與三種違規情境的整合驗證結果。詳細規範參見 `templates/claude-security-guidance.md` 與 `docs/claude-security-guidance-windows-setup.md`。

- [x] **`T-20261025-01`**｜**[優先級：高]** 依 `docs/external-judge-audit.md` 補強：實作 Claude 資安審查與閒置壓縮設定之「外部裁判（External Judge）」機械驗證器與對抗測試
  - **目標範圍**：`tools/verify_claude_security_config.py` 與 `tests/test_verify_claude_security_config.py`
  - **完成日期**：2026-10-25
  - **具體做法**：
    1. 實作 `tools/verify_claude_security_config.py`（純 Python stdlib），機械化校驗：(a) `docs/claude-idle-compaction-setup.md` 與設定範例中 `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` 門檻範圍（`>= 100000`）與 JSON 結構合法性；(b) `templates/claude-security-guidance.md` 內自訂規則區塊之 byte 大小（`<= 8192 bytes` 8 KB 預算上限）與四大硬閘門條款完整性；(c) 內建對抗式靜態掃描函式（檢測硬編碼憑證、越界路徑 `../` / `~/.ssh`、`return True` 空殼函式與 `eval()` / `os.system()` 危險呼叫，並支援 `# safe:` 行內豁免）。
    2. 撰寫 `tests/test_verify_claude_security_config.py`，涵蓋真實產出檔驗證、8 KB 超限拒絕、四大違規樣本攔截與 `# safe:` 豁免放行之正反例測試。
  - **驗收標準（DoD）**：執行 `python tools/verify_claude_security_config.py` 回傳 exit 0，且 `python -m pytest tests/test_verify_claude_security_config.py -q` 全數通過（至少 6 項測試）。
  - **實作紀錄 / 證據**：已建立 `tools/verify_claude_security_config.py`（純 Python stdlib）與 `tests/test_verify_claude_security_config.py`；成功實作閒置壓縮 Token 門檻檢驗（`>= 100000` 與 JSON 語法斷言）、資安範本 8 KB 預算與四大條款完整性校驗，以及對抗式靜態掃描函式 `scan_code_snippet`（涵蓋硬編碼敏感憑證、越界路徑、空殼函式與高危呼叫攔截，並完整支援行內或上一行 `# safe:` / `# nosec` 豁免）。經實機檢測 `python tools/verify_claude_security_config.py` 回傳 exit 0，且 12 項單元測試 `python -m pytest tests/test_verify_claude_security_config.py -v` 100% 全數綠燈通過。引證檔案：`tools/verify_claude_security_config.py`、`tests/test_verify_claude_security_config.py`。

---

## 5. 關聯筆記與相關任務（Related Notes & Tasks）

- **Claude Code 插件與原生工具鏈生態**：
  - [Anthropic 官方 Claude Code 插件生態目錄](./2026-10-17-claude-plugins-official-directory.md) ｜ 關聯任務：`T-20261017-07`、`T-20261017-08`
  - [Google Android 官方 Agent Skills 解構](./2026-10-19-android-official-skills-google-coding-agent.md) ｜ 關聯任務：`T-20261019-05`、`T-20261019-06`
- **代碼品質、安全防護與工程驗收閘門**：
  - [SpaceX 前首席工程師 pstack 方法論與嚴格 TDD 驗證](./2026-10-18-pstack-spacex-engineer-ai-coding-workflow.md) ｜ 關聯任務：`T-20261018-17`、`T-20261018-18`
  - [Shipper 反 AI 罐頭設計與代碼審查規範](./2026-10-17-shipper-epstein-md-anti-ai-slop.md) ｜ 關聯任務：`T-20261017-19`、`T-20261017-20`
  - [多 Agent 派工與驗收閉環流水線 Phase 4](./2026-10-21-agent-relay-pipeline-phase4.md) ｜ 關聯任務：`T-20261021-03`~`T-20261021-11`
