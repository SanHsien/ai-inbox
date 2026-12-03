---
id: "2026-11-26-codex-plus-quota-reset-auto-wake-tool"
title: "社群實作評析：《Codex Plus 額度恢復自動喚醒可攜工具》——排程續跑需求、UI 焦點風險與原生 `codex queue` 對照"
source_url: "https://www.facebook.com/groups/1713764039757273/posts/1832510377882638/"
source_platform: "Facebook 社團（Codex 中文社群）"
author: "宋昀岱（Facebook 社團「Codex 中文社群」）"
analyzed_at: "2026-11-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen-tiered-high@93bbadab-f287-414e-b560-dbae2a4790f1"
revised_at: "2026-12-03"
source_review: full
source_images: 1
source_replies: 31
source_reviewed_at: "2026-12-03"
source_review_note: "貼文計數 32 則，平台顯示 31 則已全部讀完，差 1 則登入後也不顯示；依 2026-12-03 獨立審查報告補讀（未自行核對）。作者於留言區以 Google Drive 分享 Windows 可攜版 zip，未公開原始碼；本庫未下載、未檢驗。"
status: archived
cluster: 1
cluster_role: "Codex額度自動喚醒"
short_title: "Codex Plus額度自動喚醒"
tags:
  - codex
  - quota-reset
  - auto-wakeup
  - scheduling
  - agent-autoloop
---

# 社群實作評析：《Codex Plus 額度恢復自動喚醒可攜工具》——排程續跑需求、UI 焦點風險與原生 `codex queue` 對照

- **來源**：[Facebook 社團「Codex 中文社群」貼文](https://www.facebook.com/groups/1713764039757273/posts/1832510377882638/)（作者：宋昀岱；發文日期：`2026-09-21`；作者於留言區以 Google Drive 分享 Windows 可攜版 zip，未公開原始碼；依審查報告，未自行核對）
- **分析日期**：`2026-11-26`
- **當前狀態**：`⚪ 歸檔參考 (Archived — 不另開工單)`
- **相關交叉參照**：
  - [`notes/2026-11-10-darkschen-claude-code-5-hour-limit-self-wakeup-loop.md`](./2026-11-10-darkschen-claude-code-5-hour-limit-self-wakeup-loop.md)（Claude Code 5 小時額度限制自我喚醒迴圈評估）
  - [`notes/2026-11-08-agent-autoloop-event-sourcing-zero-cost-suspend.md`](./2026-11-08-agent-autoloop-event-sourcing-zero-cost-suspend.md)（Agent-Autoloop 零消耗掛起與 TTL 熔斷防線）
  - [`docs/agent-autoloop-event-sourcing-and-ttl-spec.md`](../docs/agent-autoloop-event-sourcing-and-ttl-spec.md)（本庫自動喚醒與 TTL 規格）

---

## 0. 原始內容拆解

> **2026-12-03 修訂說明**：依 [`2026-12-03-03-review-claude.md`](../reviews/reports/2026-11-26-codex-plus-quota-reset-auto-wake-tool/2026-12-03-03-review-claude.md) 修正 `source_url`、`source_review`（含圖數、留言數與 `source_review_note`）、作者與發文日期（`2026-09-21`）、補充圖片與留言重點，並更正第 1 節「未提供原始碼或執行檔」之敘述（以下補讀內容均依審查報告，未自行核對）。

- **使用痛點**：Plus 方案開發時常遇用量上限暫停，額度恢復時常在深夜或睡前，希望免人工回電腦手動續跑。
- **核心做法**：由 Codex 協助製作一套可攜版排程喚醒小工具——預先排程要輸入的訊息，時間一到自動送給 Codex，讓暫停任務繼續執行或中途調整方向（作者認為其比 Codex 內建排程更貼合個人續跑習慣；原文另提及已實測可正常運作並打包成可攜版可複製到其他電腦，依審查報告，未自行核對）。
- **原始資料盤點（依 2026-12-03 獨立審查報告補讀，未自行核對）**：
  - **貼文與圖片（1 張）**：原貼文發於 `2026-09-21`；附圖 1 張為視窗標題「Codex Wake Scheduler」的介面，欄位有任務名稱、指定 Codex（下拉選單顯示工作名稱加 UUID 形式 ID，附「選擇」鈕）、日期／時間、操作內容；按鈕有新增排程、設定、重新整理、立即測試、編輯、取消、修復排程；下方清單欄位為任務、時間、Codex 工作、狀態、結果。
  - **留言區重點（貼文計數 32 則，平台顯示 31 則已全部讀完，差 1 則登入後也不顯示；依 2026-12-03 獨立審查報告補讀）**：
    - **Codex 內建排程討論（網友說法，未查證）**：多位網友指出 Codex 本身可排程／自動喚醒；作者回覆是想用自己喜歡的工具、邊做邊學。
    - **內建排程失效回報（網友說法，未查證）**：有網友（`TruthfulPelican9164`）回報試過 Codex 排程，設定成功但隔天沒有真的執行，另有網友附和排程常放鳥。
    - **可攜版下載分享**：作者於留言區以 Google Drive 分享 Windows 可攜版 zip（檔名 `CodexWakeScheduler-win-x64.zip`），稱三台 Win11 可用、Mac 版未改，並曾於載點失效後補上新連結；未公開原始碼，本庫未下載、未檢驗。
    - **其餘留言**：包含建議轉 Pro、購買多個 Plus 帳號、致謝與詢問下載處等。

---

## 1. 評估結論與不另開工單理由

1. **需求真實，本機可評估以原生 CLI 與排程規格組裝替代方案（尚未整合部署驗證）**：
   - **區分「排入訊息」與「恢復執行」（2026-11-29 依審查更正）**：本機 `codex queue -C <repo> --thread <ID> --message "..."` 預設僅將訊息排入佇列，需加上 `--resume` 才會嘗試喚醒並恢復執行緒，且即使恢復失敗，排入動作本身仍可能回傳成功——因此若組裝自動續跑方案，驗收時必須另行檢查執行緒實際推進證據，不能只看指令結束碼。
   - **候選整合元件（尚未串聯部署）**：本機另有 `codex-reset-checker --json`、`agent-relay` 以及 [`docs/agent-autoloop-event-sourcing-and-ttl-spec.md`](../docs/agent-autoloop-event-sourcing-and-ttl-spec.md)（該規格目前定義離線快照檢查與事件跳數 `TTL`，本身不負責執行派工或 Windows 排程）；日後若需落地夜間自動喚醒，可評估將上述元件與 Windows 工作排程器整合，在未完成部署與續跑實測前不宣稱已覆蓋該需求。
   - **原工具機制未查證**：作者於留言區以 Google Drive 分享 Windows 可攜版 zip，未公開原始碼；本庫未下載、未檢驗（依審查報告，未自行核對），無法確認其定時送訊機制與安全性；僅做條件式提醒——**若**該類可攜工具採用模擬鍵盤滑鼠之 GUI 自動化，可能存在視窗焦點漂移誤送訊息的風險。
2. **無人值守夜間喚醒的設計防線建議**：
   - 設計夜間自動續跑時，應分別設定**事件跳數上限（TTL）、排程有效時間窗與遇到再次限流（429）即停的最大重試次數上限**，避免無界限重試迴圈（至於反覆撞上 429 本身是否實際扣減配額，未經實測不作斷言）。
3. **不另開工單理由**：作者於留言區以 Google Drive 分享 Windows 可攜版 zip，未公開原始碼；本庫未下載、未檢驗（依審查報告，未自行核對），目前亦無立即部署夜間無人自動喚醒之排程需求，故保留上述整合邊界與 `codex queue --resume` 驗收注意事項，採 `archived` 歸檔知悉。
