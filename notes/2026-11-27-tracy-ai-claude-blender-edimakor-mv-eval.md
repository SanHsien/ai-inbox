---
id: "2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval"
title: "Tracy AI小妹：Claude＋Blender＋Edimakor AI 電影與音樂 MV 工作流實測評估"
source_url: "https://www.youtube.com/watch?v=KEPovpoio9U"
source_platform: "YouTube (@Tracy_AI-Channel)"
author: "Tracy AI小妹"
analyzed_at: "2026-11-27"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; codex/gpt-6.2-sol@01a23d51-21b1-7552-95e1-b7158d98d2bb; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8; claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2027-01-01"
source_review: full
source_reviewed_at: "2026-11-27"
source_images: 11
source_replies: 2
tags:
  - ai-video
  - blender
  - bpy
  - edimakor
  - music-video
  - prompt-engineering
  - workflow
status: archived
cluster: 2
cluster_role: "Blender灰盒控片"
short_title: "Claude+Blender控片教學"
---

# Tracy AI小妹：Claude＋Blender＋Edimakor AI 電影與音樂 MV 工作流實測評估

- **來源連結**：[完全不會 Blender 也能做 AI 電影？Claude＋Blender＋Edimakor 完整教學，輸入歌曲和人物圖片，3分鐘打造專屬音樂MV](https://www.youtube.com/watch?v=KEPovpoio9U)
- **發布平台 / 作者**：`YouTube` / `Tracy AI小妹 (@Tracy_AI-Channel)`（訂閱 1.45 萬，2026-09-12 發布，片長 `09:17`，觀看 2,726 次，按讚 39）
- **分析日期**：`2026-11-27`
- **當前狀態**：`⚪ 已封存 (Archived)`

---

## 0. 原始資料盤點

> 透過 `tools/video_transcript.py`（`CUDA`、`small` 模型）完整轉寫 557 秒音訊逐字稿，並以無頭瀏覽器開啟原頁面讀取完整資訊欄、時間軸、2 則公開留言（0 則網友回覆），並檢視 11 個時間點畫面截圖。

- **影片關鍵畫面截圖（11 個時間點）**：
  - `0:57`、`1:21`：Claude 免費版網頁介面生成 Blender Python（`import bpy`、`import math`）腳本（Artifact `Parkour character PY` / `Parkour obstacle course`，含 `COURSE` 動作清單 `"run"`、`"vault"`、`"gap"`、`"wall"`），並附操作步驟（貼入 `Blender → Scripting → Run Script (Alt+P)` 並輸出 `FFmpeg / MPEG-4`）。
  - `1:53`：Edimakor 官網介紹頁（主打 `AI 數位人`、`圖片轉影片`、`自动字幕` 與 `Veo 3.1` 試用）。
  - `2:14`、`2:48`：HitPaw Edimakor 桌面端 `AI影片 → 影片參考` 介面，右上提示 `Wan 3.0 已上線!`，選用 `MiniMax H3 HOT`；`參考媒體（影片 1/3、圖片 1/9、音訊 0/3）` 同時上傳 4 秒灰模 Blender 跑酷片段與多視角粉髮角色資料卡，輸出 `768P` / `2K` 災難逃生風格影片。
  - `3:43`：文生影片示範畫面，對應資訊欄「中國水墨畫＋日系地下雜誌編輯風格」實驗性 2D MV 提示詞（含朱紅印章、書法直排條幅）。
  - `4:38`：AI 模仿音樂生成段（B-roll 示意畫面，並引導觀看頻道先前影片）。
  - `5:55`、`6:30`：`Edimakor.ai` 網頁版 `AI 音樂影片` 介面：可選 `敘事型影片` 或 `演唱型影片`、上傳 `10秒–180秒` 含人聲音訊（`MP3/AAC/M4A/WAV`，不支援純音樂）、最多 7 張角色圖、比例（`9:16`、`16:9`、`1:1`、`4:3`、`3:4`）與解析度（`540p`/`720p`/`1080p`）；並展示港風夜晚車內雨景敘事 MV 片段。
  - `8:22`：HitPaw Edimakor 桌面端 `AI影片 → AI 舞蹈`，選用 `Kling 3.0 Motion Control`，上傳單張全身人像照搭配舞蹈模板。
  - `9:00`：HitPaw Edimakor 個人版台幣定價表（Windows）：1 個月 `NT$580`（原價 `NT$890`，300 點/月）、1 年 `NT$1,580`（原價 `NT$1,880`，終身免費升級＋10,000 AI 點數/永久）、永久版 `NT$2,180`（原價 `NT$2,880`，終身免費升級＋10,000 AI 點數/永久，1 台電腦）。
- **作者資訊欄補充**：
  - 提供 Edimakor 導流短網址（`reurl.cc/zOQeNe`）、Blender 官方下載頁、相關評測影片連結（Genspark、Genki AI、Edimakor `GPT Image 2 + Seedance 2.0`、Focal AI、Freebeat AI），以及文末完整的「30 秒 16:9 中國水墨畫×日系地下雜誌風格實驗性音樂 MV」中文提示詞（含鼓點硬切、鈸響定格、高潮拼貼堆疊等節奏提示）。未附任何 GitHub repo。
- **留言區重點（共 2 則）**：
  - 置頂留言與第二則留言皆為頻道主 `@Tracy_AI-Channel` 本人發布，分別放 Edimakor 下載短網址與與資訊欄相同的 13 段章節時間軸；無其他網友實測回覆或勘誤。
- **對分析的影響**：
  - 確認本片屬 **HitPaw Edimakor 商業推廣／導流教學**（無開源專案或可審查程式碼）；片中示範「免費版 Claude 生成 `bpy` 灰盒跑酷片 → 作為 Video-to-Video 運鏡參考輸入」在 Edimakor 內的接法，移植至其他模型或工具仍待驗證。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：YouTube 創作者 `Tracy AI小妹`（`2026-09-12` 發布，含 HitPaw Edimakor 產品下載導流連結，是否涉及分潤尚未確認）。
- **What**：示範一條結合「LLM 生成 Blender Python 腳本」與「商業 AI 剪輯軟體 HitPaw Edimakor（桌面端＋`Edimakor.ai` 網頁端）」的影片／音樂 MV 製作流程。
- **Why**：單純靠文字提示詞難以精準控制 AI 生成影片的運鏡與角色動態；作者主張先用 Blender 產出低門檻灰盒（graybox）動作與鏡頭參考片，再交由影片生成模型重繪風格與場景。
- **How**：
  ```text
  [免費版 Claude 網頁] ──生成 bpy 腳本──▶ [Blender Scripting (Alt+P)] ──算圖 MP4──┐
                                                                                 ├──▶ [Video-to-Video 模型 (MiniMax H3)] ──▶ 2K/4K 增強
  [GPT Image 角色資料卡 (多視角)] ───────────────────────────────────────────────┘

  [AI 參考音樂翻唱/改編] + [AI 歌詞] + [角色圖 1–7 張] ──▶ [Edimakor.ai 網頁版] ──▶ 敘事型 MV / 對嘴演唱型 MV
  ```
- **When & Where**：適合零 3D 基礎、想快速驗證「動態運鏡草圖 → AI 風格化重繪」或低門檻試作短影音／MV 雛形的個人創作者。
- **Key Metrics / Numbers**：
  - 影片生成長度：片中示範 `Wan 3.0` 最長可生成 30 秒單段影片；`Edimakor.ai` AI 音樂影片支援 `10–180 秒` 含人聲音訊、最多 7 張參考圖、最高 `1080p`，單次產生等待約 `3–5 分鐘`。
  - 授權與點數：桌面終身版 `NT$2,180`（1 台電腦、含 10,000 永久 AI 點數），官方方案表估計上限為「AI 文字/圖片轉影片約 63 次、Auto-Pick 自動配素材約 667 次」（兩者為不同功能之方案估計上限，實際扣點依功能與設定而異）。

---

## 2. CQR 深入論證檢驗（宣傳宣稱核對）

- **Claim（影片標題與敘事主張）**：「完全不會 Blender 也能做 AI 電影」「輸入歌曲和人物圖片，3 分鐘打造專屬音樂 MV」。
- **Evidence（片中實際呈現）**：
  - Blender 跑酷骨架確實由免費版 Claude 寫出 `bpy` 並成功在視口跑動，但作者在口白（`01:16`）自行承認目前做出來的效果「還比較粗糙」。
  - `06:10` 口白說明光是在 `Edimakor.ai` 按下產生後就要「等待 3 到 5 分鐘」，尚未計入 Blender 腳本除錯、音樂翻唱、歌詞與角色圖生成時間。
  - 模型效果僅以單一提示詞展示片段成片，無多組對照實驗或失敗率統計。
- **Reasoning（推論局限與商業偏誤）**：
  - 標題後半段寫「輸入歌曲和人物圖片，3 分鐘打造專屬音樂 MV」（對應片中第二條獨立的 `Edimakor.ai` 網頁版歌曲 MV 路徑，該路徑本身不需經過前半段的 Blender 建模）；即便僅看該網頁版 MV 步驟，作者口白亦說明按下產生後約需等待 `3–5 分鐘`（尚未計入前置準備音樂、歌詞與角色圖時間，完整端到端製作耗時片中未實際計時）。
  - 片中將 `MiniMax H3`、`Wan 3.0`、`Kling 3.0 Motion Control`、`GPT Image` 包裝在 HitPaw Edimakor 桌面授權／桌面 AI 點數與 `Edimakor Online`（官方購買頁另列試用及月費續訂條款；桌面買斷與線上方案之費用或點數是否互通尚未確認）下推廣；對已具備獨立模型／API 或本機工具鏈的開發者而言，能否以既有工具鏈取代 Edimakor 的相關功能仍待驗證。「終身 10,000 點」仍屬消耗型點數，高消耗功能例如轉影片估計可用約 63 次。

---

## 3. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - [`docs/3d-gui-agent-control-bridge.md`](../docs/3d-gui-agent-control-bridge.md)（已涵蓋 `blender-mcp` / `CLI-Anything` 控制路徑）
  - [`notes/2026-11-15-higgsfield-mcp-opus55-video-review-report.md`](./2026-11-15-higgsfield-mcp-opus55-video-review-report.md)（已定義全身三視角色表作為一致性參考）
  - [`SanHsien/code-as-video-studio`](https://github.com/SanHsien/code-as-video-studio)（本庫獨立出去的程式化影片與分鏡工作室）
- **落差與採納判斷**：
  - **值得評估／待驗證的移植方向**：
    1. **免 MCP / 零訂閱「`bpy` 灰盒運鏡參考片」搭配多模態參考輸入（待實測）**：不部署 `blender-mcp` 或 `CLI-Anything`，改由 LLM 輸出一次性 `bpy` 腳本在 Blender 算圖出灰盒動態片，再搭配「角色資料卡」餵給**同時支援參考影片與參考圖片輸入**的影片生成模型——片中僅為 Edimakor 內 `MiniMax H3` 的單次無對照展示，在其他獨立模型／API 上的輸入契約與實際鏡頭控制效果仍待本機實測驗證。
    2. **音樂 MV 提示詞的節奏錨點寫法**：資訊欄示範的「每記鼓聲觸發硬切／快速變焦、鈸響定格、高潮隨滾奏堆疊拼貼」可作為 `code-as-video-studio` 音畫同步分鏡提示詞的參考語彙。
  - **不適用 / 不採納的部分**：
    - **不採納 HitPaw Edimakor 軟體與其點數方案**：屬閉源商業包裝且含產品下載導流連結（是否涉及分潤尚未確認），不列入採購或部署待辦。以獨立模型 API 或開源／本機工作流取代相關功能屬推算，仍待驗證參考影片與參考圖片能否同時輸入，以及實際鏡頭控制效果。

---

## 4. 拆解待辦事項（Action Items）

- [ ] **`T-20261127-01`**｜**[優先級：低]** 在 `docs/3d-gui-agent-control-bridge.md` 補充「免 MCP 之 `bpy` 灰盒運鏡參考片 → Video-to-Video 雙輸入控片」輕量替代路徑
  - **狀態**：⚪ 不做（Edimakor 商業剪輯軟體 MV 工作流非本機核心開發需求）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\3d-gui-agent-control-bridge.md`（收錄於集群 2）
  - **具體做法**：於文件既有 Blender 控制章節補充一節，說明何時不需架設 `blender-mcp` / `CLI-Anything`，直接由 LLM 產生一次性 `bpy` 腳本產出灰盒運鏡 MP4，並搭配多視角角色資料卡餵給 Video-to-Video 模型（參考影片示範，註明 Edimakor 以外的模型能否同時接收參考影片與參考圖片，以及實際鏡頭控制效果，仍待驗證）。
  - **驗收標準（DoD）**：`docs/3d-gui-agent-control-bridge.md` 完成增補，且執行 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：
  - **實作紀錄 / 證據**：

---

## 5. 補充案例：先向 45 支教學學流程，再指揮 agent（2026-12-31 併入）

- **來源**：[Threads `@kartersworld`](https://www.threads.com/@kartersworld/post/DhlLqwFpUXo)（1 段 5 秒影片；讀到 28 則回覆，含作者 7 則，貼文標示 31 則；已逐一打開回覆頁）
- **為何併入**：與本篇是同一套做法，也就是先用 Blender 灰模決定動作與鏡頭，再交給影片模型重繪。它補上了本篇缺少的實際取捨。

**作者怎麼做**：把 [45 支教學的播放清單](https://youtube.com/playlist?list=PLaBRvKn0cNko)交給 agent，整理成可重複使用的技能，並教自己流程與術語。作者說仍不會 Blender，但已能說清楚要改什麼。

**影片畫面**：上半是 Blender 灰模（老鷹飛越森林與城市），下半是 Seedance 重繪的夜景。抽看的 6 格中，飛行方向與翅膀姿勢大致跟著灰模，但前兩格的老鷹輪廓模糊，城市位置與大小也和灰模不同。

**後來的轉折**：貼文標題寫了 Magnific，但作者在留言表示不滿意 AI 生成結果，也覺得 Seedance 花費太高，已改為全部在 Blender 完成。

```text
灰模 --> 影片模型重繪：畫面華麗，但細節會跑掉，重試要花錢
灰模 --> 直接在 Blender 完成：可控制，但模型、材質、燈光都要做完
```

**對本篇的影響**：

1. 灰模能引導動作與鏡頭，**不能保證**外形與場景一致。這支影片是另一個模型的單次展示，支持第 3 節「仍待驗證」的判斷。
2. 不熟 3D 時，先學會流程與術語再下指令，比直接要求成品有用。這是作者與多位留言者的經驗，沒有對照測試。
3. 教學要先篩選。播放清單標題顯示，其中有 Three.js、Unreal Engine、室內設計等不同主題，也有重複題材；留言也提醒 Blender 選單常變，舊教學可能過時。
4. 留言補充一個可行方向：讓 AI 直接寫 Blender 外掛，補上自己需要的操作按鈕；也能搭配 MediaPipe 之類的本機動作捕捉，用手機拍下自己的動作來帶動角色。這是留言者的建議，本篇沒有實測。
5. 作者沒有公開技能檔、提示詞、花費金額或 Blender 檔案，因此無法重現。

**處置**：維持歸檔，不新增任務。

---

## 6. 補充案例：完全用程式做出 10 秒曼哈頓（2027-01-01 併入）

- **來源**：[Threads `@prithvivinay2010`](https://www.threads.com/@prithvivinay2010/post/DhmXSvkHSIX)（10 秒影片抽看 12 格、圖片 2 張；標示 32 則回覆，讀到 30 則，其餘平台沒有顯示）、[`cinematic-city-blender`](https://github.com/Prithvi-Web/cinematic-city-blender)（MIT，2027-01-01 查為 800 星）
- **為何併入**：前面兩個案例用灰模引導影片模型，這個案例則全程留在 Blender，並公開程式、技能與 15 章教學。

**實際成本**（官方數字，未重現）：

| 項目 | 數字 |
| --- | --- |
| 影片 | 10 秒、240 格、8K |
| AI | 21 個 Claude agent，約 670 萬 tokens |
| 算圖 | MacBook Air M5，17.5 小時 |
| 較小的示範 | 單張雪村 31 分鐘、港口 23 分鐘，各用 1 個 agent |

**這不是原創構圖。** 官方文件寫明，城市配置與鏡頭是重現 [Abrar Ahmed 的《CINEMATIC CITY》](https://www.youtube.com/watch?v=4nPSwmwsa7g)，部分招牌文字也相同。留言有人批評抄襲。MIT 只涵蓋這個 repo 的程式碼，不代表取得原作品的權利。

**值得採用的做法**：

```text
灰色方塊 --> 鏡頭與光線正確 --> 加細節 --> 原尺寸檢查 --> 先看第一格 --> 整夜算圖
```

1. **鏡頭與光線先對，再加細節。** 順序反了，細節會白做。
2. **整夜算圖前，先打開第一張成品。** 他們因此在 11 分鐘後發現材質遺失，沒有浪費一整晚。
3. **用原尺寸分區檢查，不只看縮圖。** 4 個審查 agent 在一張 8K 畫面中找到 50 個問題。

**限制**：官方只在 macOS 測試，Windows 使用者要另讀說明。專案需要 Blender 5.3 以上，完整場景下載為 1.2 GB。

**處置**：維持歸檔，不安裝，不新增任務。要試也應先從單張畫面開始，並先通過技能安全檢查。
