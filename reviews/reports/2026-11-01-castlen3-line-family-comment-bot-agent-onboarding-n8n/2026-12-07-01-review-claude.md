# 獨立審查報告：2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n

- reviewer: claude/opus-5.5@60104a30-0ffe-4da1-8878-9a1360d7af5b
- content_sha256: 3d8e7e3095beb60029e4971e031099a735abdcff1aabb5354050d570cbdd9e72
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-07
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 full）
- source_ref: claude-subagent@60104a30-0ffe-4da1-8878-9a1360d7af5b

---
# 獨立審查報告：2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n

- 審查日期：2026-12-07
- 範圍：`facts`、`evidence`、`task_impact`
- 審查對象：`notes/2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md`（內容雜湊 `3d8e7e30…cbdd9e72`）
- 一手來源：`castlen3/line-family-comment-bot`，`main` HEAD = `10be9bf`（2026-06-05，與產出檔查證時的 commit 相同）。用 `gh api` 讀了 README.md、README.en.md、AGENTS.md、docs/advanced-agent-deployment.md、docs/setup-llm.md、scripts/security-scan.sh、workflows/LINE_FAMILY_COMMENT_BOT.public.json（逐節點解析參數、程式碼、prompt 與 connections）、commit 清單、issue #1、PR #2。

## 結論

**changes_requested，3 處 blocking 更正。** 筆記描述工作流程時，有好幾處把 README 測試矩陣「預期會怎樣」寫成工作流程「實際就是這樣」。實際讀過 workflow JSON 後，以下三點跟程式不一致：意圖分流的架構（標題的核心主張）、Gatekeeper 處理貼圖和防洗版的方式，以及醫療免責聲明的「強制」程度。

---

## 1. 原始資料讀完度（`source`）

不在本次範圍。Threads 貼文和留言沒有重讀。`source_review` 沿用作者的聲明 `full`。

## 2. 事實查核（`facts`）

### 已確認正確

| 主張 | 結果 | 出處 |
| --- | --- | --- |
| repo `castlen3/line-family-comment-bot` 存在，MIT 授權，2026-04-27 建立 | 正確 | https://github.com/castlen3/line-family-comment-bot |
| 公開工作流程共 27 個節點 | 正確（實際解析為 27 個） | https://github.com/castlen3/line-family-comment-bot/blob/10be9bf31bbe9a4b6a682e462edda9c6dad35b64/workflows/LINE_FAMILY_COMMENT_BOT.public.json |
| `Simple Memory` 的 `contextWindowLength` 預設為 5 | 正確（JSON 裡的值是 5，README 寫「約 5 則」） | 同上；README.md |
| 醫療分支串接 Wikipedia 工具 | 正確（`Wiki Tool` 的 ai_tool 連到 `Medical Search Agent`） | 同上 |
| Image Throttle Gate 有圖片限流 | 正確（處理鎖 70 秒，每位使用者冷卻 30 秒） | 同上 |
| 測試矩陣是 `wolfgangyu` 在 issue #1 提議、由 PR #2 加入 | 正確（PR #2 於 2026-06-05 合併，即 commit `10be9bf`） | https://github.com/castlen3/line-family-comment-bot/issues/1 、 https://github.com/castlen3/line-family-comment-bot/pull/2 |
| README 建議的 agent 是 Codex、Claude Code、Gemini CLI | 正確 | README.md |
| AGENTS.md 的微步推進、密鑰只填在本機 n8n、建議先加好友測試再進群組 | 正確（工作原則 1–3、5、10） | https://github.com/castlen3/line-family-comment-bot/blob/10be9bf31bbe9a4b6a682e462edda9c6dad35b64/AGENTS.md |
| advanced-agent-deployment.md 把 n8n API／MCP 隔離成進階選項，並建議用短期 key、用完撤銷 | 大致正確（原文「最安全的進階流程」寫的是用完後撤銷；另一段寫「視情況撤銷」，筆記寫的「立即撤銷」語氣稍強，屬 minor） | https://github.com/castlen3/line-family-comment-bot/blob/10be9bf31bbe9a4b6a682e462edda9c6dad35b64/docs/advanced-agent-deployment.md |

### Blocking 更正

**F1：意圖分流的架構寫錯（筆記標題、2 節架構圖、2.1 節「Intent Judge」那一段）**
- 筆記說：Intent Judge 判斷文字屬於「日常關懷」「健康諮詢／轉傳謠言查證」或「雜訊閒聊」，再分流到 Normal Chat Agent 或 Medical Search Agent。架構圖也畫成從 13 號 Intent Judge 分岔到 16 號和 17 號。
- 實際：
  - 是否走醫療分支，由 `Gatekeeper Code` 裡的**關鍵字正規表示式**決定：`isMedicalCandidate = /[醫藥病痛診癌感血糖壓眠]/.test(text)`。
  - `Branch Switch` 依序分成三路：圖片 → 醫療關鍵字 → 其他文字。命中醫療關鍵字的訊息**直接送進** `Medical Search Agent`，不經過白名單、@ 判斷，也不經過 Intent Judge。
  - `General Chat Intent Judge` 只在一般文字分支裡判斷「該不該插話」，輸出 `{"allow": true/false}`，不做三類意圖分類，也不會把訊息送去醫療分支。
- 另外，筆記 2.2 節照抄 README 測試矩陣的「流鼻水」模糊邊界案例，說成是 LLM 判斷意圖。但「流鼻水」不會命中上面那組關鍵字，實際走的是一般聊天路徑；README 測試矩陣的假設本身就和工作流程不一致。
- 出處：上述 workflow JSON（`Gatekeeper Code`、`Branch Switch`、`General Chat Intent Judge` 的 prompt、`connections`）。

**F2：Gatekeeper 會擋貼圖、防連發洗版（2 節架構圖「過濾貼圖、防連發洗版」、2.1 節 Gatekeeper 那一段）**
- 實際：整份 workflow JSON 裡 `sticker` 出現 0 次。`Gatekeeper Code` 只做這些事：處理 webhook 驗證事件、取出訊息欄位、判斷有沒有被 @、算出 sessionKey、比對醫療關鍵字。它沒有處理貼圖，也沒有防連發。
- 貼圖訊息會掉到 `Branch Switch` 的 fallback，進入一般聊天路徑。如果發話者是白名單長輩，仍會呼叫 Intent Judge 的 LLM。所以「不觸發 LLM」這件事程式沒有保證。
- 唯一的限流是**圖片分支**的 Image Throttle Gate。「貼圖安全跳過」只是 README 測試矩陣列出的期望，不是 Gatekeeper 已經實作的功能。
- 出處：同上（`Gatekeeper Code` 的 jsCode、`Branch Switch` 的規則）。

**F3：醫療回覆「強制附帶非診斷免責聲明」「杜絕醫療幻覺」（2.1 節、3 節表格「雙層防護」）**
- 實際：`Medical Search Agent` 只在 prompt 裡寫「若涉及醫療，請提醒對方這不是正式診斷……應詢問醫師或藥師」。這是給模型的條件式指示，沒有任何後處理節點去檢查或補上免責聲明，所以談不上「強制」，更不能說「杜絕」幻覺。
- 而且醫療分支沒有 @ 或白名單的門檻（見 F1）：群組裡任何人只要提到「痛」「感」等字就會觸發。這和「長輩優先、閒聊不回」的描述也有落差。
- 出處：同上（`Medical Search Agent` 的 prompt text、`connections`）。
- 依 SOP 第 2 項，安全相關說法必須以程式碼為準，所以列為 blocking。

### Minor（不計入 corrections）

- 2.1 節「稱呼對照表（如『林媽媽』『阿公』）」：實際只有 `ELDER_A`、`ELDER_B` 兩組顯示名稱與稱呼設定。範例稱呼是筆記自己舉的例子。
- 2.2 節「LM Studio / Ollama」：AGENTS.md 和 setup-llm.md 寫的本地路線只有 LM Studio。Ollama 只出現在 README 測試矩陣的「自訂替換」備註裡。
- 3 節「`Simple Memory` 窗口動態調校」：實際是固定值 5，由人工依 README 的建議調整，不是動態調整。
- 2.3 節把 `scripts/security-scan.sh` 稱為「自動清洗工具」：它只會**掃描並列出**可疑檔案和疑似金鑰字串，不會清洗或刪除。腳本也沒有「禁止提交」的機制。
- 架構圖的節點編號（01、02…26）是筆記自己編的。圖上也漏了 `Fetch LINE Profile`、`Merge Profile Name`、`Reply Image Fallback`、`Image Throttle Switch` 等節點。
- 作者「HengYu Lin」：GitHub 帳號 `castlen3` 的公開 profile 沒有填姓名，從 GitHub 無法查證，只能從 Threads 顯示名稱判斷（不在本次讀取範圍）。列為無法查證，不算錯誤。

## 3. 證據分級（`evidence`）

| 主張 | 分級 | 筆記的語氣是否相符 |
| --- | --- | --- |
| 27 節點、記憶預設 5、Wiki 工具、圖片限流 | 一手已確認（workflow JSON） | 相符 |
| AGENTS.md 協作原則、進階部署隔離 | 一手已確認 | 相符 |
| 測試矩陣各情境的行為（貼圖不觸發 LLM、流鼻水歸健康類、閒聊靜默） | 二手：是 PR #2 貢獻者在 README 寫的期望，未經 workflow 驗證，部分與程式不符 | **不符**，筆記寫成工作流程的實際能力（併入 F1、F2） |
| 「強制免責」「杜絕醫療幻覺」 | 推算，程式不支持 | **不符**（F3） |
| 留言區 3 例安裝結果 | 二手（網友自述），筆記已註明樣本只有 3 例、不能當成功率 | 相符 |
| Gemini 免費層 | 一手（repo 的 setup-llm.md 轉述 Google 官方文件，並提醒額度常變） | 大致相符 |

## 4. 已完成任務的產出檔（`task_impact`）

- **T-20261101-10** → `docs/agent-driven-onboarding-and-security-spec.md`
  - 內容主要建立在 AGENTS.md、advanced-agent-deployment.md、security-scan.sh 的一手讀取上，沒有沿用 F1–F3 的錯誤前提。第 98 行「27 個節點、開頭是 Webhook」與實際一致。
  - **受影響的一句（第 22 行）**：「commit 顯示為 `wolfgangyu`」。實際上只有最新一筆 `10be9bf` 的作者是 `wolfgangyu`（PR #2）。前 5 筆 commit 的作者是 `castlen3`，另外 2 筆是 `M4pro`。這句會讓讀者以為整個 repo 的 commit 作者都是 wolfgangyu，建議改成「commit 作者有 castlen3、M4pro、wolfgangyu（最新一筆，來自 PR #2）」。出處：https://github.com/castlen3/line-family-comment-bot/commits/main
  - 補充（非錯誤）：第 4 節表格說「驗證回饋閉環」對應原專案「測試完成標準」9 項，這點正確。但如果之後要引用 README 測試矩陣，需要注意它和工作流程不一致（見 F1、F2）。
- **T-20261101-11**、**T-20261101-12**：狀態是「不做」，沒有產出檔。需要注意的是，T-11 的具體做法（Gatekeeper 跳過貼圖、Intent Router 判斷長輩關懷／健康常識、「流鼻水」模糊邊界）正好建立在 F1、F2 的錯誤前提上。如果日後重新啟用，必須先改正這些前提。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 0, "source_replies": -1, "corrections": 3, "scope": ["facts", "evidence", "task_impact"], "findings": [{"kind": "fact", "claim": "Intent Judge 判定文字意圖為「日常關懷」「健康諮詢／轉傳謠言查證」或「雜訊閒聊」並分流至 Normal Chat／Medical Search Agent（標題、2 節架構圖、2.1 節）", "problem": "醫療分流其實是 Gatekeeper Code 的關鍵字正規表示式 /[醫藥病痛診癌感血糖壓眠]/，由 Branch Switch 直接送進 Medical Search Agent，不經白名單、@ 判斷和 Intent Judge；General Chat Intent Judge 只輸出 allow true/false 決定一般閒聊要不要插話，不做三類意圖分類。「流鼻水」不會命中關鍵字，README 測試矩陣的假設與工作流程不一致", "evidence": "https://github.com/castlen3/line-family-comment-bot/blob/10be9bf31bbe9a4b6a682e462edda9c6dad35b64/workflows/LINE_FAMILY_COMMENT_BOT.public.json（Gatekeeper Code、Branch Switch、General Chat Intent Judge、connections）", "fix": "架構圖改成 Branch Switch 三路分流（圖片／醫療關鍵字／其他文字）；一般文字路徑依序是白名單或 @ → Intent Judge（allow/skip）→ Normal Chat Agent；標題的「意圖分流」改為「關鍵字＋LLM 插話判斷的分流」；註明測試矩陣是 README 的期望，不是已驗證的行為"}, {"kind": "fact", "claim": "Gatekeeper Code 對 Sticker 貼圖直接忽略或給予免調用回應；架構圖註記 Gatekeeper「過濾貼圖、防連發洗版」", "problem": "workflow JSON 裡 sticker 出現 0 次；Gatekeeper 沒有處理貼圖、也沒有防連發。貼圖會掉到一般聊天的 fallback，發話者是白名單長輩時仍會呼叫 Intent Judge 的 LLM。唯一的限流是圖片分支的 Image Throttle Gate", "evidence": "https://github.com/castlen3/line-family-comment-bot/blob/10be9bf31bbe9a4b6a682e462edda9c6dad35b64/workflows/LINE_FAMILY_COMMENT_BOT.public.json（Gatekeeper Code jsCode、Branch Switch）", "fix": "刪除 Gatekeeper 會過濾貼圖、防洗版的描述；改寫成 Gatekeeper 負責解析事件、判斷 @、比對醫療關鍵字，防噪靠白名單、@ 判斷與 Intent Judge，限流只用在圖片；「貼圖安全跳過」標成 README 測試矩陣的期望（二手），程式未實作"}, {"kind": "evidence", "claim": "Medical Search Agent 強制附帶非診斷免責聲明，杜絕醫療幻覺；3 節表格「雙層防護」", "problem": "只是 prompt 裡的條件式指示（若涉及醫療，請提醒不是正式診斷），沒有任何節點強制或檢查；「杜絕幻覺」沒有一手依據。醫療分支也沒有 @ 或白名單門檻，任何人提到關鍵字就會觸發", "evidence": "https://github.com/castlen3/line-family-comment-bot/blob/10be9bf31bbe9a4b6a682e462edda9c6dad35b64/workflows/LINE_FAMILY_COMMENT_BOT.public.json（Medical Search Agent prompt、connections）", "fix": "改成「prompt 要求涉及醫療時提醒非正式診斷、建議詢問醫師或藥師（模型指示，非硬性檢查）」；刪除「強制」「杜絕」；補一句醫療分支繞過白名單與 @ 門檻"}], "task_impact": [{"task": "T-20261101-10", "file": "docs/agent-driven-onboarding-and-security-spec.md", "issue": "第 22 行「commit 顯示為 wolfgangyu」：只有最新一筆 10be9bf 是 wolfgangyu（PR #2），前 5 筆是 castlen3、另 2 筆是 M4pro；建議改寫為多位作者。其餘內容沒有沿用 F1–F3 的錯誤前提"}, {"task": "T-20261101-11", "file": "（不做，無產出檔）", "issue": "具體做法的 Gatekeeper 貼圖跳過、Intent Router 長輩關懷／健康常識、流鼻水邊界，建立在 F1、F2 的錯誤前提上；若重新啟用須先修正"}]}
```
