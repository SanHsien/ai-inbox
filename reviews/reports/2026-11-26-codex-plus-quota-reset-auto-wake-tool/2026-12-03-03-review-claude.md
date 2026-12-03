# 獨立審查報告：2026-11-26-codex-plus-quota-reset-auto-wake-tool

- reviewer: claude/opus-5.5@f06cb376-dd00-4bb2-996d-0f6e46b7886c
- content_sha256: 0468744ce89cae53dcbda222d2c0f2d3f716c638e8cbd86f983dcd2502ecaada
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-12-03
- verdict: changes_requested；corrections: 3；source_review: full（作者聲明 unavailable）

---
# 獨立審查報告：2026-11-26-codex-plus-quota-reset-auto-wake-tool

- 審查道：chrome／角色 review／範圍 source
- 審查日：2026-12-03

## 1. 原始資料讀完度（source）

筆記 `source_url` 指向本 repo 本身、`author` 寫「未具名（使用者提供）」、`source_review: unavailable`，並寫「無可攜版執行檔或 GitHub 原始碼」。

依 SOP 先查 Facebook：搜尋 `Codex Plus 額度 自動喚醒` 命中原貼文。

- 原文：Facebook 社團「Codex 中文社群」，宋昀岱，2026-09-21：https://www.facebook.com/groups/1713764039757273/posts/1832510377882638/
- 貼文文字與筆記第 0 段的痛點、做法、「比內建排程更貼合個人習慣」完全對得上；另有一句說已實測可正常運作、已打包成可攜版可複製到其他電腦。
- 圖片 1 張（已放大看）：視窗標題「Codex Wake Scheduler」，欄位有任務名稱、指定 Codex（下拉選單顯示一個工作名稱加一串 UUID 形式的 ID，附「選擇」鈕）、日期／時間、操作內容；按鈕有新增排程、設定、重新整理、立即測試、編輯、取消、修復排程；下方清單欄位是任務、時間、Codex 工作、狀態、結果。
- 留言：貼文計數 32。照 SOP 重新載入→排序切「所有留言」→真滾輪捲到底→逐一展開所有「查看回覆」（含巢狀），畫面上已無可展開按鈕，讀到 31 則，差 1 則登入後也不顯示。重點：
  - 多位網友指出 Codex 本身可排程／自動喚醒（卓坤慶、謝皓雲、Bruce Wang、Andrew Han 的 Workflow、Nai Jian Siong 的固定時間觸發重置窗口）；作者回覆是想用自己喜歡的工具、邊做邊學。
  - TruthfulPelican9164 說試過 Codex 排程，回報設定成功但隔天沒有真的執行；另一位附和排程常放鳥。
  - 作者在留言區三次分享 Google Drive 下載連結，檔名 `CodexWakeScheduler-win-x64.zip`，說三台 Win11 可用、Mac 版未改；7 週前有人說載點失效，作者補上新連結。
  - 其他：建議轉 Pro、買多個 Plus 帳號、致謝、詢問哪裡下載等。
- 下載檔未下載、未執行（外部執行檔，依規則只讀不跑）。

判定：原貼文找到，Facebook 單一排序「所有留言」已捲到底、回覆全展開，圖片看完，應為 `full`（第 0 段寫差額：貼文計數 32 則，平台顯示 31 則已全部讀完，差 1 則登入後也不顯示）。

## 2. 事實查核（facts）

不在本次範圍。

## 3. 證據分級（evidence）

不在本次範圍。

## 4. 已完成任務的產出檔（task_impact）

筆記狀態 archived、「不另開工單」，無已完成任務產出檔，不回報。

## 結論

changes_requested，更正 3 處。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": 31, "corrections": 3, "scope": ["source"], "findings": [{"kind": "source", "claim": "source_review: unavailable；source_url 指向本 repo、source_images 0、source_replies 0", "problem": "原貼文在 Facebook 找得到，圖 1 張、留言 32 則（平台顯示 31）可讀完", "evidence": "https://www.facebook.com/groups/1713764039757273/posts/1832510377882638/", "fix": "source_url 改原貼文網址，source_review 改 full，source_images 1、source_replies 31，第 0 段寫差額 1 則並補留言重點（多人指 Codex 內建可排程、有人回報內建排程設定成功卻沒執行）"}, {"kind": "source", "claim": "author: 未具名（使用者提供）", "problem": "原貼文作者可辨識：宋昀岱，發在 Facebook 社團「Codex 中文社群」，2026-09-21", "evidence": "https://www.facebook.com/groups/1713764039757273/posts/1832510377882638/", "fix": "author 改為宋昀岱（Codex 中文社群），補發文日期"}, {"kind": "source", "claim": "source_review_note「無可攜版執行檔或 GitHub 原始碼」；第 1 節「原文未提供原始碼或執行檔」", "problem": "作者在留言區分享了可攜版執行檔 CodexWakeScheduler-win-x64.zip（Google Drive，曾失效後補上）；沒有的只是原始碼", "evidence": "https://www.facebook.com/groups/1713764039757273/posts/1832510377882638/（作者回覆 TruthfulPelican9164、Heung Pak、艺雄郭、Facy Full 的留言）", "fix": "改寫為「作者於留言區以 Google Drive 分享 Windows 可攜版 zip，未公開原始碼；本庫未下載、未檢驗」"}], "task_impact": []}
```
