---
id: "2026-12-31-kevintsai-opensky-open-source-skydive-eval"
title: "凱文大叔介紹 Opensky：開源版 Skydive 桌面操控工具的查證、隱私邊界與可借鏡處"
source_url: "https://www.facebook.com/permalink.php?story_fbid=pfbid0vMvpxfDLC35iTv9kmyD3XQYCKu1oRTeT2xd4Q9AUZctY6LbEhDW1CcXHj6sBaYXil&id=61564137718583"
source_platform: "Facebook (凱文大叔教你寫程式) / GitHub"
author: "凱文大叔教你寫程式 (@kevintsai1202)"
analyzed_at: "2026-12-31"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: full
source_reviewed_at: "2026-12-31"
source_images: 2
source_replies: 2
status: pending
cluster: 1
cluster_role: "語音桌面操控"
short_title: "Opensky開源版Skydive"
tags:
  - opensky
  - skydive
  - computer-use
  - agent-desktop
  - human-in-the-loop
  - voice-control
  - facebook
revised_at: "2027-01-02"
revised_by: "claude/opus-5.6@41fc1339-13ed-4e2d-b26d-64fdcdf47da3"
---

# 凱文大叔介紹 Opensky：開源版 Skydive 桌面操控工具的查證、隱私邊界與可借鏡處

- **來源貼文**：[Facebook `凱文大叔教你寫程式`](https://www.facebook.com/permalink.php?story_fbid=pfbid0vMvpxfDLC35iTv9kmyD3XQYCKu1oRTeT2xd4Q9AUZctY6LbEhDW1CcXHj6sBaYXil&id=61564137718583)（2026-12-29，2 張圖、2 則留言）
- **專案**：[`saadkamal/opensky`](https://github.com/saadkamal/opensky)（MIT，JavaScript／Electron，2026-12-14 建立）
- **分析日期**：2026-12-31
- **當前狀態**：`🔴 未做 (Pending)`
- **相關筆記**：
  - [Vercel Labs agent-desktop：無障礙樹桌面操控](2026-11-01-vercel-labs-agent-desktop-accessibility-tree-computer-use.md)
  - [GPT-6 Astra Computer Use 與授權邊界](2026-11-26-guijilab-gpt-6-astra-computer-use-eval.md)

## 結論

Opensky 是給人用語音或文字操控電腦的桌面程式。**本機先不安裝**：agent 操作桌面已有 `SanHsien/agent-desktop`，而 Opensky 接雲端模型時會送出螢幕截圖。

值得借鏡的是它的「動手前先問」。它在本機讀按鈕名稱與所在 App，遇到付款、送出、刪除就要求確認，不只聽模型自己說這一步安不安全。`agent-desktop` 目前只擋危險的組合鍵，沒有檢查按鈕名稱，所以開一項任務補上。

---

## 0. 原始資料盤點

- **作者圖片**：
  - 圖 1：Opensky 宣傳圖，標語是用語音操控電腦，可用 ChatGPT 方案、自己的 API key 或本機 AI。
  - 圖 2：設定畫面「Choose your AI」，有四個選項：用 ChatGPT（標示適合多數人）、留在本機（下載 1.9 GB）、用 API key、連自己的伺服器。
- **作者留言補充**：Opensky 的 GitHub 連結。
- **網友留言重點**：一位網友說自己改過 freefall 還是很難用，打算改試 Opensky。沒有附上實測結果。
- **對分析的影響**：貼文是使用心得，沒有測試數據。以下功能與限制都改用官方 repo 查證。

---

## 1. 貼文說法查證

| 貼文說法 | 查證結果 |
| --- | --- |
| 提 PR 後成為共同作者 | 大致正確。[PR #1058](https://github.com/saadkamal/opensky/pull/1058) 沒有直接合併，維護者採用其中三個想法，在[提交 `3a114a3`](https://github.com/saadkamal/opensky/commit/3a114a3133bccfb68a75a41de0a1a74a3a335256) 把他列為共同作者，隨 0.9.20 發布 |
| 9,608 星、MIT、支援三大系統 | MIT 與三大系統正確。星數 2026-12-31 查為 10,091。[README](https://github.com/saadkamal/opensky#download) 列出 macOS（Apple Silicon）、Windows x64、Linux x64 |
| 看截圖判斷下一步，小按鈕會放大確認 | 正確，但不只看截圖。能在本機讀到按鈕名稱時會先用無障礙介面，不必送新截圖（[說明](https://github.com/saadkamal/opensky/blob/main/docs/commands.md#how-opensky-checks-a-target)） |
| 送出、購買、刪除會先問 | 預設如此，但使用者可以關掉。官方也寫明[可能漏掉](https://github.com/saadkamal/opensky/blob/main/SECURITY.md#when-opensky-asks-first)，例如網頁把危險按鈕取成無害的名字 |
| 可接 ChatGPT、OpenAI、Google、OpenRouter、DeepSeek、Ollama、LM Studio | 正確，見 [README 的連線選項](https://github.com/saadkamal/opensky#quick-start) |
| 地端 Whisper 沒顯卡很慢，之後會接 Groq | 尚未有此功能。作者提的 [issue #1060](https://github.com/saadkamal/opensky/issues/1060) 仍開啟中；「很慢」是作者個人經驗，本篇沒有實測 |

**補充：Skydive 已支援 Windows。** 貼文說的大廠產品是 OpenAI Skydive，2026-12-14 先在 macOS 推出，[12-18 加入 Windows](https://openai.com/zh-Hant/index/meet-skydive/)。使用資格是 ChatGPT Pro，或 Business 的 Premium 席位（[官方說明](https://learn.chatgpt.com/docs/features/skydive)）。Opensky README 的比較表仍寫 Skydive 只支援 macOS，已經過時。

---

## 2. 運作方式

```text
語音或文字
   |
   +-- 內建指令（捲動、開資料夾）--> 本機直接執行，不呼叫模型
   |
   +-- 其他要求 --> 模型看截圖，提出下一步
                        |
                        v
               本機檢查按鈕名稱與所在 App
                  |                 |
             一般動作        付款／送出／刪除／讀不到名稱且模型沒說無害
                  |                 |
                  |            顯示內容，等使用者允許
                  +--------+--------+
                           v
               動手前再確認目標沒變 --> 執行 --> 檢查畫面有沒有反應
```

檢查規則的重點（[SECURITY.md](https://github.com/saadkamal/opensky/blob/main/SECURITY.md#when-opensky-asks-first)）：

- 模型必須說明每一步會造成什麼。這個說明**只能增加詢問，不能取消詢問**。
- 按鈕名稱支援 16 種語言。所在 App 也算：在終端機按 Enter 等於執行指令，在聊天軟體按 Enter 等於送出。
- **讀不到按鈕名稱時，會改看模型的說明**。模型說「無害」就直接點擊，不詢問；官方承認被網頁欺騙的模型可能因此放行（[判斷程式 `cost.js`](https://github.com/saadkamal/opensky/blob/main/app/controls/cost.js)）。
- 24 秒沒有回答就當作不同意。
- 畫面有變化，不代表付款或存檔成功，仍要到 App 裡確認。

## 3. 隱私與使用限制

- **雲端模型看得到螢幕**：接 ChatGPT 或 API key 時會送出截圖。用 Gemini Live 時，即使沒講話，麥克風與畫面也會持續分享（[資料流向表](https://github.com/saadkamal/opensky/blob/main/SECURITY.md#what-leaves-your-computer)）。
- **ChatGPT 是透過本機的 Codex 程式連線**：[`app/codex.js`](https://github.com/saadkamal/opensky/blob/main/app/codex.js) 啟動 `codex app-server`，登入由 Codex 管理。官方說明指出 Codex 資料夾裡的 `AGENTS.md` 仍會送到 ChatGPT，而且用量算在使用者的方案內。
- **完全留在本機**：選本機模型時，語音與截圖都不外送，但要先下載 1.9 GB。
- **Windows 限制**：不能操作以系統管理員身分執行的程式。2026-12-31 仍有 Windows 相關問題未解，例如[編號選取在 Windows 11 失敗](https://github.com/saadkamal/opensky/issues/1169)。
- **更新很快**：12-26 到 12-30 發布了 0.9.17 到 0.9.22 共 6 版，而且預設自動更新，固定版本做安全檢查比較困難。

本篇只讀了公開文件與部分原始碼。沒有下載、安裝、執行，也沒有做完整安全掃描。

---

## 4. 適用性評估

| 項目 | 判斷 |
| --- | --- |
| 安裝 Opensky | 暫不採用。維護者要用語音操控電腦時再評估，屆時先選本機模型，並固定版本做安全掃描 |
| 讓 agent 改用 Opensky | 不採用。`agent-desktop` 已提供無障礙樹、過期目標檢查與送達狀態，較適合 agent 呼叫 |
| 依按鈕名稱判斷是否先確認 | **採用觀念**，補進既有的 `SanHsien/agent-desktop`，不新建也不 fork repo |
| 放大小按鈕再確認座標 | 不做。`agent-desktop` 以控制項編號操作，通常不必猜座標 |

---

## 5. 拆解待辦事項（Action Items）

- [ ] **`T-20261231-01`**｜**[優先級：中]** 為 agent-desktop 加上危險按鈕的點擊前確認
  - **目標範圍**：`SanHsien/agent-desktop`（既有 fork）
  - **具體做法**：
    1. 檢查範圍是以控制項編號操作的 `click`、`double-click`、`triple-click`、`right-click`，包含經由 `batch`、MCP 與 FFI `ad_execute_by_ref` 的呼叫。這些入口共用 `crates/core/src/commands/helpers.rs` 的流程，檢查放在那裡。送出前以控制項名稱比對付款、購買、送出、發布、刪除等繁中與英文用詞。
    2. 命中時預設不點擊，回傳 `POLICY_DENIED`、按鈕名稱與一組單次放行碼；使用者同意後，呼叫端帶放行碼重送才點擊。
    3. 讀不到名稱時同樣不點擊，原因寫「無法判斷」，也能用放行碼放行。這比 Opensky 嚴格，Opensky 此時會採信模型的說明。
    4. 放行碼綁定當次的控制項編號、名稱與動作，用過或目標改變就失效。每次 CLI 呼叫都是獨立程序，所以放行碼要存在 session 資料夾。`crates/core/src/commands/combo.rs` 只能參考拒絕時的錯誤格式：它的 `--force` 不記錄狀態，可以重複使用。
    5. MCP 目前一律拒絕 `force`（`src/mcp/restrictions.rs`），放行碼比照辦理，預設不開放給 MCP 用戶端。
    6. 按鈕名稱檢查的觀念出自 Opensky（MIT），單次核准的觀念出自 [NVIDIA NOCA](2026-12-31-otto-scope-nvidia-noca-computer-agent-eval.md)（Apache-2.0）。兩者都自行撰寫，並在 repo 註明出處與致謝。
  - **驗收標準（DoD）**：
    1. 單元測試涵蓋：四個點擊指令遇到繁中與英文危險按鈕都會被擋、一般按鈕不受影響、帶有效放行碼可點擊、名稱讀不到時不點擊並回報「無法判斷」、MCP 用戶端不能放行。
    2. 在 agent-desktop 的 `tests/fixture-app-windows` 測試視窗加一個「刪除」按鈕（同步更新 `agent-desktop/tests/e2e-windows/fixture-inventory.psd1`），在可獨占、沒有私人視窗的 Windows 桌面實際點一次，確認沒有放行時按鈕未被觸發，放行後只觸發一次。
    3. 測試涵蓋：同一組放行碼不能重複使用，也不能用在另一個按鈕或另一種動作。
    4. 文件寫明限制：按鈕取了無害的名字時仍會漏掉；座標點擊（`mouse-click`）、鍵盤送出（`press`）與 FFI 直接操作控制項不在檢查範圍；工具無法確認放行的是人還是 agent，呼叫端必須先問過使用者。
    5. 改動的產品檔案列入 agent-desktop 的差異清單（DIVERGENCE.md），該 repo 的 `check_divergence.py` 檢查通過。
