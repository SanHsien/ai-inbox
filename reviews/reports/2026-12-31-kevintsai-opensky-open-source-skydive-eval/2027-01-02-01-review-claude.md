# 獨立審查報告：2026-12-31-kevintsai-opensky-open-source-skydive-eval

- reviewer: claude/opus-5.6@41fc1339-13ed-4e2d-b26d-64fdcdf47da3
- content_sha256: d105dc27280987162aa526fe41b2b8aa4f29bee91e15f9e331bc07df38da7825
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2027-01-02
- verdict: pass；corrections: 3；source_review: full（作者聲明 full）
- source_ref: claude session 41fc1339-13ed-4e2d-b26d-64fdcdf47da3

---
## 本次修改範圍

```diff
--- notes/2026-12-31-kevintsai-opensky-open-source-skydive-eval.md
+++ notes/2026-12-31-kevintsai-opensky-open-source-skydive-eval.md
@@ -23,6 +23,8 @@
   - human-in-the-loop
   - voice-control
   - facebook
+revised_at: "2027-01-02"
+revised_by: "claude/opus-5.6@41fc1339-13ed-4e2d-b26d-64fdcdf47da3"
 ---
 
 # 凱文大叔介紹 Opensky：開源版 Skydive 桌面操控工具的查證、隱私邊界與可借鏡處
@@ -81,7 +83,7 @@
                         v
                本機檢查按鈕名稱與所在 App
                   |                 |
-             一般動作        付款／送出／刪除／無法判斷
+             一般動作        付款／送出／刪除／讀不到名稱且模型沒說無害
                   |                 |
                   |            顯示內容，等使用者允許
                   +--------+--------+
@@ -93,6 +95,7 @@
 
 - 模型必須說明每一步會造成什麼。這個說明**只能增加詢問，不能取消詢問**。
 - 按鈕名稱支援 16 種語言。所在 App 也算：在終端機按 Enter 等於執行指令，在聊天軟體按 Enter 等於送出。
+- **讀不到按鈕名稱時，會改看模型的說明**。模型說「無害」就直接點擊，不詢問；官方承認被網頁欺騙的模型可能因此放行（[判斷程式 `cost.js`](https://github.com/saadkamal/opensky/blob/main/app/controls/cost.js)）。
 - 24 秒沒有回答就當作不同意。
 - 畫面有變化，不代表付款或存檔成功，仍要到 App 裡確認。
 
@@ -124,13 +127,15 @@
 - [ ] **`T-20261231-01`**｜**[優先級：中]** 為 agent-desktop 加上危險按鈕的點擊前確認
   - **目標範圍**：`SanHsien/agent-desktop`（既有 fork）
   - **具體做法**：
-    1. 點擊類指令送出前，以控制項的名稱比對付款、購買、送出、發布、刪除等繁中與英文用詞。
-    2. 命中時預設不點擊，回傳明確的錯誤碼與按鈕名稱；使用者同意後，呼叫端才能以明確參數放行。做法可參考既有的危險組合鍵檢查 `crates/core/src/commands/combo.rs`。
-    3. 讀不到名稱時要回報「無法判斷」，不能當成安全。
-    4. 放行只對當次確認的那個按鈕有效，而且只能用一次；目標或畫面改變後要重新確認。
-    5. 按鈕名稱檢查的觀念出自 Opensky（MIT），單次核准的觀念出自 [NVIDIA NOCA](2026-12-31-otto-scope-nvidia-noca-computer-agent-eval.md)（Apache-2.0）。兩者都自行撰寫，並在 repo 註明出處與致謝。
+    1. 檢查範圍是以控制項編號操作的 `click`、`double-click`、`triple-click`、`right-click`，包含經由 `batch`、MCP 與 FFI `ad_execute_by_ref` 的呼叫。這些入口共用 `crates/core/src/commands/helpers.rs` 的流程，檢查放在那裡。送出前以控制項名稱比對付款、購買、送出、發布、刪除等繁中與英文用詞。
+    2. 命中時預設不點擊，回傳 `POLICY_DENIED`、按鈕名稱與一組單次放行碼；使用者同意後，呼叫端帶放行碼重送才點擊。
+    3. 讀不到名稱時同樣不點擊，原因寫「無法判斷」，也能用放行碼放行。這比 Opensky 嚴格，Opensky 此時會採信模型的說明。
+    4. 放行碼綁定當次的控制項編號、名稱與動作，用過或目標改變就失效。每次 CLI 呼叫都是獨立程序，所以放行碼要存在 session 資料夾。`crates/core/src/commands/combo.rs` 只能參考拒絕時的錯誤格式：它的 `--force` 不記錄狀態，可以重複使用。
+    5. MCP 目前一律拒絕 `force`（`src/mcp/restrictions.rs`），放行碼比照辦理，預設不開放給 MCP 用戶端。
+    6. 按鈕名稱檢查的觀念出自 Opensky（MIT），單次核准的觀念出自 [NVIDIA NOCA](2026-12-31-otto-scope-nvidia-noca-computer-agent-eval.md)（Apache-2.0）。兩者都自行撰寫，並在 repo 註明出處與致謝。
   - **驗收標準（DoD）**：
-    1. 單元測試涵蓋：繁中與英文危險按鈕會被擋、一般按鈕不受影響、明確放行後可點擊、名稱讀不到時會回報。
-    2. 在 Windows 用本機測試視窗實際點一次「刪除」按鈕，確認沒有放行時按鈕未被觸發。
-    3. 測試涵蓋：同一次放行不能重複使用，也不能用在另一個按鈕。
-    4. 文件寫明限制：按鈕取了無害的名字時仍會漏掉。
+    1. 單元測試涵蓋：四個點擊指令遇到繁中與英文危險按鈕都會被擋、一般按鈕不受影響、帶有效放行碼可點擊、名稱讀不到時不點擊並回報「無法判斷」、MCP 用戶端不能放行。
+    2. 在 agent-desktop 的 `tests/fixture-app-windows` 測試視窗加一個「刪除」按鈕（同步更新該 repo 的 `tests/e2e-windows/fixture-inventory.psd1`），在可獨占、沒有私人視窗的 Windows 桌面實際點一次，確認沒有放行時按鈕未被觸發，放行後只觸發一次。
+    3. 測試涵蓋：同一組放行碼不能重複使用，也不能用在另一個按鈕或另一種動作。
+    4. 文件寫明限制：按鈕取了無害的名字時仍會漏掉；座標點擊（`mouse-click`）、鍵盤送出（`press`）與 FFI 直接操作控制項不在檢查範圍；工具無法確認放行的是人還是 agent，呼叫端必須先問過使用者。
+    5. 改動的產品檔案列入 agent-desktop 的差異清單（DIVERGENCE.md），該 repo 的 `check_divergence.py` 檢查通過。
```

# 獨立審查：Opensky 筆記

結論：專案識別、版本與貼文查證大致正確。有 3 處會誤導實作，都已修正，判定 `pass`。

## 1. source

不在本次範圍。沒有重讀 Facebook 貼文、圖片與留言，所以「貼文說法」欄是否忠於原文未查證。

## 2. facts

以 2027-01-02 的官方 repo 與文件核對。

| 項目 | 結果 |
| --- | --- |
| 授權、語言、建立日 | 正確：MIT、JavaScript、2026-12-14（[repo](https://github.com/saadkamal/opensky)）。今天 10,335 星，筆記的 10,091 是 12-31 的數字，無法回查，但量級合理 |
| PR #1058、提交 `3a114a3`、0.9.20 | 正確。[PR](https://github.com/saadkamal/opensky/pull/1058) 未合併，維護者留言採用三項並列為共同作者 |
| issue #1060、#1169 | 正確，兩者仍開啟 |
| 0.9.17 到 0.9.22 共 6 版 | 正確，12-26 到 12-30（[releases](https://github.com/saadkamal/opensky/releases)） |
| 平台、連線選項、1.9 GB | 正確（[README](https://github.com/saadkamal/opensky#quick-start)） |
| 16 種語言、24 秒、說明只能增加詢問、可關閉 | 正確（[SECURITY.md](https://github.com/saadkamal/opensky/blob/main/SECURITY.md#when-opensky-asks-first)） |
| Gemini Live 持續分享、Codex 連線、`AGENTS.md` 外送、算方案用量 | 正確（同檔的資料流向表、`app/codex.js`、README） |
| Skydive 12-14 先上 macOS、12-18 加入 Windows | 正確（[OpenAI 公告](https://openai.com/zh-Hant/index/meet-skydive/)）；Opensky 比較表仍只寫 macOS |
| 無法判斷時一律詢問 | **錯誤，已修正**，見更正 1 |

## 3. evidence

- 貼文說法、官方文件與未實測的部分有分開寫，連結指向一手來源。
- 「很慢」標為作者個人經驗，合適。
- NOCA 的內容只核對了 repo 內那篇筆記與引用一致，沒有重查 NVIDIA 原文。

## 4. task_impact

核對本機 `C:/GitHub/agent-desktop`，提交 `19e2b297`。

- `crates/core/src/commands/combo.rs` 存在，也確實只處理組合鍵。程式中沒有按控制項名稱擋點擊的功能，所以沒有重複做。
- 上游曾在 jev-desktop 加過 `--confirm-destructive`（[issue #243](https://github.com/vercel-labs/agent-desktop/issues/243)），那是由模型評分，而且本機副本搜尋不到，不算重複。
- 任務原本的做法有兩處不能直接照做，見更正 2、3。
- 任務沒有已完成的產出檔，其他檔案不受影響。

## 更正

1. **讀不到按鈕名稱時，Opensky 不一定會問。** 官方寫明此時改看模型的說明；`cost.js` 只在模型沒有標示無害時才列為 `unknown`。已改流程圖並補一條規則。
2. **`combo.rs` 的做法做不出「只能用一次」。** 它的 `--force` 不記錄狀態，可以重複使用，而且 MCP 一律拒絕 `force`。已改成存在 session 資料夾的單次放行碼，並寫明 MCP 的處理。
3. **「點擊類指令」與「名稱讀不到時會回報」無法判斷是否通過。** `mouse-click` 只有座標、沒有名稱，FFI 也有繞過共用流程的入口；原文也沒說讀不到時要不要點。已列出涵蓋的指令、不涵蓋的入口，並定為不點擊。

## 審查者的假設

以下是審查者為了讓任務可驗收所做的選擇，不是維護者的要求：

- 檢查範圍定為四個以編號操作的點擊指令，不含座標點擊與鍵盤。
- MCP 用戶端預設不能放行，比照現有的 `force`。
- 放行碼存在 session 資料夾。

## Minor（不計入更正）

- 驗收標準補上測試視窗的位置、需要獨占桌面（`docs/fork/DECISIONS.md` 2026-12-28 因無法確認桌面隔離而暫緩實機驗收），以及 `docs/DIVERGENCE.md` 的同步要求。
- 「目前只擋危險的組合鍵」略為簡化：MCP 另外預設關閉 `launch`、`batch` 等工具。就點擊而言，結論不變。
- 測試視窗已有「Remove row」按鈕。用詞表若收錄 remove，現有 E2E 測試要一併調整。
- 二手報導提到 Plus 在 2027-01-02 前有限時試用，讀到的兩個官方頁面沒有提到，所以沒有寫進筆記。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": 2,
  "source_replies": -1,
  "corrections": 3,
  "scope": ["facts", "evidence", "task_impact"],
  "findings": [
    {
      "kind": "fact",
      "claim": "流程圖：付款／送出／刪除／無法判斷 → 顯示內容，等使用者允許",
      "problem": "讀不到按鈕名稱時，Opensky 改看模型的說明；模型標示無害就不詢問，並非無法判斷就一律詢問",
      "evidence": "https://github.com/saadkamal/opensky/blob/main/SECURITY.md#when-opensky-asks-first ；https://github.com/saadkamal/opensky/blob/main/app/controls/cost.js",
      "fix": "流程圖改為「讀不到名稱且模型沒說無害」，並在檢查規則補上讀不到名稱時的實際行為與風險",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "呼叫端才能以明確參數放行。做法可參考既有的危險組合鍵檢查 crates/core/src/commands/combo.rs",
      "problem": "combo.rs 的 --force 不記錄狀態、可重複使用，做不到任務要求的單次放行；MCP 用戶端也一律不能使用 force",
      "evidence": "SanHsien/agent-desktop 19e2b297：crates/core/src/commands/combo.rs、src/mcp/restrictions.rs",
      "fix": "改為綁定控制項、名稱與動作的單次放行碼，存於 session 資料夾；combo.rs 只供參考錯誤格式，並寫明 MCP 的處理",
      "fixed": true
    },
    {
      "kind": "fact",
      "claim": "點擊類指令送出前，以控制項的名稱比對；名稱讀不到時會回報",
      "problem": "mouse-click 只有座標、沒有控制項名稱，FFI 也有繞過共用流程的入口；原文沒說讀不到名稱時要不要點擊，驗收無法判定",
      "evidence": "SanHsien/agent-desktop 19e2b297：crates/core/src/commands/mouse_click.rs、crates/core/src/commands/helpers.rs、crates/ffi/src/actions/execute.rs",
      "fix": "列出涵蓋的四個指令與共用檢查位置，定為讀不到名稱就不點擊，並把不涵蓋的入口寫進文件限制",
      "fixed": true
    }
  ],
  "task_impact": []
}
```
