# 書面評估的落實結果（2026-12-29）

範圍為 [23 篇筆記的任務覆核](task-audit-23-20261228.md)列出的評估文件。逐份找出「寫了建議但沒有實作」的項目，先對照各 repo 現有程式，再決定要不要做。

## 已實作

| repo 與提交 | 補上的缺口 | 觀念來源 | 驗證 |
|---|---|---|---|
| health-bank-toolkit `639d913` | 銀行帳號會被當成電話只遮一部分，改為整串遮蔽 | [data-deidentification](https://github.com/dean9703111/data-deidentification)（林鼎淵） | 87 項測試通過、1 項略過；新測試在舊程式上會失敗 |
| agent-relay `8e9f952` | 結束碼 0 但輸出是亂碼時加警告；重試或換執行者時，附上前一次失敗的說明 | claude-research-guard（MIT）、Codync（Apache-2.0） | 624 項測試通過；88 份既有工人紀錄沒有誤報 |
| agent-safety-checks `f2303c9` | CI 新增「故意改壞程式，測試必須失敗」檢查，補上找到的 3 個測試缺口 | [claude-skill-code-cleanup](https://github.com/Hao0321/claude-skill-code-cleanup)（MIT） | 改壞 19 處全部被抓到 |
| agent-safety-checks `b0bed80` | Windows 內建文字辨識把 `AKIA` 讀成 `AKlA`、在中文字間插空白時，截圖仍會放行；改為丟圖 | 實作下一列時用合成畫面測出 | Python 3.11 與 3.14 各 384 項，略過 4 項 |
| video-autopilot-kit `0ceaf58` | 螢幕錄影掃描金鑰、證號與敏感頁面，只列時間與類別 | [auto-edit-workspace](https://github.com/dean9703111/auto-edit-workspace)（MIT，林鼎淵） | 合成影片三處假個資的時間與類別都正確；測試、Ruff、system health 通過 |
| ai-inbox（與本文件同一提交） | 連結大小寫不符、非 UTF-8 檔案會判失敗；`verify_visual_qa.py` 新增 `--offline`，有對外請求就失敗 | 離線檢查來自 [cinematic-deck](https://github.com/romanticamaj/cinematic-deck)（MIT） | 瀏覽器實測本機頁通過、外連頁失敗 |

claude-research-guard 與 cinematic-deck 沒通過安全掃描。這兩項只參考觀念，程式自行撰寫，沒有安裝、執行或複製對方程式碼。感謝各作者。

## 原本就有，不重做

- 相同工作去重、優先順序、重試通知與「零項測試不算通過」：agent-relay。
- 黑畫面、凍結、響度與靜音檢查：video-autopilot-kit 的 `delivery_qa.py`。
- 技能版本漂移：agent-assets 的 `check_deployments.py`。
- `+886` 手機格式：agent-safety-checks `0333402`。

## 判斷不做

| 項目 | 理由 |
|---|---|
| 安裝 huashu-design、MarketingAgent、claude-research-guard | 掃描不完整或有 FAIL；用途已有現成技能或工具 |
| research-guard 的授權關鍵字掃描與訓練程式稽核 | 關鍵字誤報多，授權本來就由維護者決定；各 repo 沒有訓練程式 |
| Codync 其餘三項 | 現有額度檔與派工流程已涵蓋，或沒有實際案例 |
| 審查三輪上限標記 | 現行審查只覆核前次問題，一次修完 |
| 辦公文件去識別化、LINE MCP、pii-guard | 需要實際需求或另行授權 |

## 限制

- 錄影掃描靠文字辨識，小字、低對比、出現不到 0.5 秒的內容會漏。沒命中不代表乾淨，成片仍要逐格看過。
- 文字辨識補救只涵蓋實測過的兩種讀錯，其他讀錯仍會漏。
