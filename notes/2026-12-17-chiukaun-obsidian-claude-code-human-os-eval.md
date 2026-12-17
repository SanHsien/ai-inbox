---
id: "2026-12-17-chiukaun-obsidian-claude-code-human-os-eval"
title: "周加恩（chiukaun）《Obsidian＋Claude Code 個人作業系統與 19-Agent 世紀帝國監控台》評估：純文字 SSOT、客製 UI 與技術債警訊"
source_url: "https://www.facebook.com/100080067891410/posts/1176023698409882/?rdid=gw94m9790bBbeRI6"
source_urls:
  - "https://www.facebook.com/share/1516gSG28Hv/"
  - "https://www.facebook.com/100080067891410/posts/1176023698409882/?rdid=gw94m9790bBbeRI6"
source_platform: "Facebook (周加恩 chiukaun)"
author: "周加恩 (chiukaun)"
analyzed_at: "2026-12-17"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-17"
source_images: 8
source_replies: 7
source_review_note: "2026-12-17 透過已登入瀏覽器完整讀取主貼文全文（2026-12-15 09:28 發表，1,428 心情、57 留言、475 分享）、全部 8/8 張截圖與作者留言補充（含 3 張迴紋針精靈截圖、成本與 19 個 Agent 規模說明）；無外部 GitHub 開源倉庫。"
status: archived
cluster: 3
cluster_role: "ObsidianOS"
short_title: "Obsidian＋CC個人OS"
tags:
  - obsidian
  - claude-code
  - multi-agent
  - github-issues
  - ssot
  - visualization
  - technical-debt
  - facebook
---

# 周加恩（chiukaun）《Obsidian＋Claude Code 個人作業系統與 19-Agent 世紀帝國監控台》評估：純文字 SSOT、客製 UI 與技術債警訊

- **來源貼文**：[周加恩 Facebook 貼文](https://www.facebook.com/100080067891410/posts/1176023698409882/?rdid=gw94m9790bBbeRI6)（短網址 `https://www.facebook.com/share/1516gSG28Hv/`，`2026-12-15 09:28` 發表；`1,428` 心情、`57` 則留言、`475` 次分享）
- **分析日期**：`2026-12-17`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（純工作流與客製 UI 案例分享，無開源實作可檢驗；其「GitHub Issues＋本地 Markdown SSOT」精神已由 `ai-inbox`／`agent-assets` 覆蓋，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-15-wang-jieli-muse-grok-github-secretary-handoff-eval.md`](2026-12-15-wang-jieli-muse-grok-github-secretary-handoff-eval.md)（以 GitHub Repo 作為跨 Agent 規則與交班 SSOT）
  - [`notes/2026-12-14-darkschen-muse-mcp-tailscale-memory-hub-eval.md`](2026-12-14-darkschen-muse-mcp-tailscale-memory-hub-eval.md)（資料留在自己身上再對外開放之本地知識架構）

---

## 0. 系統組成與五大客製實踐（`Obsidian 80% + GitHub 10% + Python 10%`）

作者以獨立 Mac mini 運行名為 `Artifex` 的 19-Agent 團隊，透過 Claude Code 直接改寫 Obsidian CSS／JS 外掛與 Python 腳本，打造可控的本地個人作業系統（庫內約近萬張筆記，截圖顯示 `129,719 words`）：

1. **規則與默契檔控管行為（非黑箱雲端代理）**：建立《000 員工守則》、《Z.工作原則》、《000 系統規則：卡片筆記》、《關於加恩》（記錄交通、語音工作環境偏好等歷次低級錯誤教訓），並搭配 `artifex-discord.py`、`artifex-staff-task.py` 要求員工開單前先確認目的與收單標準。
2. **Obsidian Canvas 與打字機模式改造**：以 Claude Code 為內建白板補上可拉直角轉折與水平／垂直吸附的箭頭、地圖式滑鼠操作（左鍵移動、中鍵框選、滾輪縮放）、縮小時顯示卡片標題，以及寫作時游標永遠置中的打字機模式。
3. **GitHub 工單雙向投影（`ticket-cards.py`）**：將 GitHub Issues 同步回 Obsidian 任務線文件，依工作大小與狀態繪製黃／藍／綠折疊票卡，並加總「已完成時數 ÷ 全部時數」進度條；改 Obsidian 任務線檔名會反向同步更新 GitHub 工單。
4. **人生儀表板（互動式 Markdown＋`gcal-dashboard-cache.py`）**：整合今日行程、組間休息倒數器、番茄鐘、飲食／蛋白質／熱量赤字／腰圍趨勢、加密記帳、三週 Road Map 與等回票清單，勾選畫面項目直接寫回原始 Markdown 行程檔。
5. **19-Agent《世紀帝國》等距像素戰情圖**：把專案對應為國家／領地、工單為地基／施工中／完工建築、等外部回覆為停泊港口船隻、Agent 為站立建築前的小人，以遊戲狀態面板一次掌握大量並行任務卡點（但作者實測已出現卡頓，屬 Obsidian 渲染極限）。

---

## 1. 工程啟發與真實代價檢視

| 面向 | 值得借鏡處 | 實測代價與警訊（作者自陳與留言確認） |
| --- | --- | --- |
| **本地可控性與錯誤累積** | 把偏好與踩坑記錄成《關於加恩》默契檔、要求開單前對齊收單標準、工單打包完整脈絡讓另一 Agent 接手，與 `agent-assets` 教訓回寫原則高度一致。 | 即使規則細緻，特助仍常犯低級錯誤；作者實務消耗「每月兩個 NT\$6,000 Claude 帳號」維運（純重現介面約需 NT\$3,000/月）。 |
| **UI 與資料分離的邊界** | Obsidian 閱讀模式＋局部 Python 腳本讓 Markdown 兼具人讀與機械解析雙重優勢，免去另外建置資料庫與後端。 | 作者自承目前已陷入「牽一髮動全身的系統地獄」，成為 **full-time 技術債清掃員**——原因正是高度客製的 JS/CSS 外掛與同步腳本（如改檔名反向改 GitHub、世紀帝國像素渲染）耦合過深且缺乏自動化契約測試保護。 |

---

## 2. 結論

- **不追求重度手搓 UI**：該案例清楚驗證「用 AI 無限客製個人桌面 OS」雖然自由度極高，但維護複雜度會隨腳本與外掛數量指數上升；在現有 `ai-inbox`／`agent-assets` 工作流中，維持**純 Markdown 契約＋自動化測試（`unittest` + `verify_inbox.py`）＋精簡 CLI／摘要檢視**，遠比引入重度 UI 外掛或遊戲化儀表板更穩健永續。
