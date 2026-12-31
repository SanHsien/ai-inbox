---
id: "2026-12-31-otto-scope-nvidia-noca-computer-agent-eval"
title: "NVIDIA NOCA 電腦操控 Agent 研究框架：五項安全控制、Windows 限制與可借鏡處"
source_url: "https://www.threads.com/@otto.scope/post/DhnElnllJbJ"
source_platform: "Threads (@otto.scope) / GitHub"
author: "Otto Scope (@otto.scope) 轉介 / NVIDIA"
analyzed_at: "2026-12-31"
analyzed_by: "claude-code"
written_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: full
source_reviewed_at: "2026-12-31"
source_images: 1
source_replies: 2
status: archived
cluster: 1
cluster_role: "Agent安全與沙盒隔離"
short_title: "NVIDIA NOCA安全控制"
tags:
  - nvidia
  - noca
  - openshell
  - computer-use
  - agent-sandbox
  - human-in-the-loop
  - threads
---

# NVIDIA NOCA 電腦操控 Agent 研究框架：五項安全控制、Windows 限制與可借鏡處

- **來源貼文**：[Threads `@otto.scope`](https://www.threads.com/@otto.scope/post/DhnElnllJbJ)（1 段 13 秒影片、2 則留言）
- **專案**：[`NVIDIA/NOCA`](https://github.com/NVIDIA/NOCA)（Apache-2.0；2026-12-31 查為 15,179 星）
- **分析日期**：2026-12-31
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關筆記**：
  - [Opensky：危險按鈕的動手前確認](2026-12-31-kevintsai-opensky-open-source-skydive-eval.md)
  - [agent-desktop：無障礙樹桌面操控](2026-11-01-vercel-labs-agent-desktop-accessibility-tree-computer-use.md)

## 結論

NOCA 是**給研究人員做實驗的工具**，不是裝好就能替人操作電腦的助理。**本機不安裝**：Windows 要透過 WSL2 執行，還得另外準備一台 Ubuntu 桌面當操作對象。

值得借鏡的是它的核准方式：**一次核准只對應一個確切動作，畫面變了就作廢。** 這一點已併入 Opensky 筆記的既有任務 `T-20261231-01`，不另開任務。

---

## 0. 原始資料盤點

- **作者影片**：抽看 6 格。上方是官方示範（同時建立 8 個沙盒、從照片找地點、看教學影片重建零件），下方是三個賣點：安全沙盒、跨應用執行、行為分析。畫面註明取自官方 repo。
- **作者留言補充**：附 GitHub 連結與先前的介紹貼文。
- **網友留言重點**：一則認為權限邊界比功能多寡重要，但主要在推銷另一個 AI 助理的邀請碼，不採用。
- **對分析的影響**：貼文主要在講星數，沒有實測。技術內容都改用官方 repo 與 NVIDIA 文章查證。

---

## 1. 貼文說法查證

| 貼文說法 | 查證結果 |
| --- | --- |
| 星數從 8,726 增為 1.5 萬，多了 72% | 目前約 1.5 萬正確，換算也相符；一週前的數字未查證 |
| 可操作桌面、瀏覽器與終端機 | 正確（[README](https://github.com/NVIDIA/NOCA#readme)） |
| 「安全地」操作 | 要保留。官方稱它是**實驗性**研究工具，並寫明 agent 仍擁有目標帳號的全部權限 |
| Apache-2.0 | 正確 |

官方公布 OSWorld 1.0 全部完成率 88.1%、OSWorld 2.1 為 44.4%，都使用 Claude Opus 5.5。這是 NVIDIA 自己跑的結果，本篇沒有重跑。兩版差距很大，表示較難的任務仍常失敗。

---

## 2. 架構與五項控制

```text
操作者 --> NOCA CLI（保管金鑰、轉送模型請求）
              |
              v
        OpenShell 沙盒裡的 agent（拿不到金鑰）
              |  提出動作
              v
        目標電腦上的控制服務（檢查畫面是否仍相同）
              |
              v
        執行 --> 留下紀錄 --> 有證據才算完成
```

依 [NVIDIA 2026-12-18 的說明](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)整理：

| 控制 | 白話說明 |
| --- | --- |
| 權限分離 | 金鑰不進沙盒；agent 只能連指定的目標與網址 |
| 動作綁定畫面 | 動作附上當時畫面的版本；畫面變了就拒絕執行，重新觀察 |
| 不盲目重試 | 斷線後不知道有沒有成功時，先查看現況；看不出來就問人，不直接重做 |
| 核准綁定確切動作 | 核准的是「這個動作加這些參數」，目標改變後核准失效 |
| 有證據才算完成 | 每項要求都要引用執行時留下的觀察紀錄 |

**官方承認的限制**：

- 限制一個入口，不代表擋住同樣的效果。例如擋了終端機服務，agent 仍可能在桌面上打開終端機。
- 後三項屬於 NOCA 自己的執行流程。換成其他 agent 直接呼叫控制服務時，不會自動套用。
- 證據檢查只確認「有引用合格紀錄」，紀錄能否證明完成，仍由模型判斷。

---

## 3. 適用性評估

| 項目 | 判斷 |
| --- | --- |
| 在本機安裝 NOCA | 不採用。[官方步驟](https://github.com/NVIDIA/NOCA/blob/main/hosted_docs/docs/quickstart/index.mdx)要求 WSL2、Docker 與另一台可用 SSH 連線的 Ubuntu 桌面；目前版本是 v0.0.2 |
| 核准綁定確切動作 | **採用觀念**，併入 `T-20261231-01`：放行只對當次目標有效，而且只能用一次 |
| 動作綁定畫面 | 不另做。`agent-desktop` 已檢查過期目標 |
| 不盲目重試 | 不另做。`agent-desktop` 已回報動作是否送達，呼叫端應先查現況再決定 |
| 有證據才算完成 | 不另做。既有工作規則已要求完成必附證據 |

本篇只讀公開文件，沒有下載、安裝、執行，也沒有做完整安全掃描。
