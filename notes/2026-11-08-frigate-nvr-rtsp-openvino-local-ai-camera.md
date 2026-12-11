---
id: 2026-11-08-frigate-nvr-rtsp-openvino-local-ai-camera
title: "Frigate 開源本地 AI NVR 架構解析：RTSP 舊鏡頭改造、Intel OpenVINO 內顯加速、語意搜尋與 ClearCam 對照"
source_url: "https://www.threads.com/share/_9AFeXBZH"
source_platform: "Threads (@roboa.ai) / YouTube / GitHub (blakeblackshear/frigate)"
author: "Roboa.ai (@roboa.ai) / Blake Blackshear"
analyzed_at: 2026-11-08
analyzed_by: "Antigravity"
written_by: "legacy/unknown@pre-review; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
status: done
cluster: "3"
cluster_role: "螢幕感知與瀏覽器代理"
short_title: "Frigate開源本地AI監視器NVR"
source_review: full
source_reviewed_at: 2026-11-17
source_images: 18
source_replies: 99
tags:
  - frigate
  - smart-nvr
  - rtsp
  - go2rtc
  - openvino
  - semantic-search
  - edge-ai
  - home-assistant
  - video-transcript
---

# Frigate 開源本地 AI NVR 架構解析：RTSP 舊鏡頭改造、Intel OpenVINO 內顯加速、語意搜尋與 ClearCam 對照

> [!NOTE] 資料來源：以 `tools/video_transcript.py`（`yt-dlp` 下載音訊 + `faster-whisper` CUDA `float16` 轉寫）取得 Threads 46 秒短片與留言區 6 分鐘完整版 YouTube（`https://youtu.be/c0bBVL5cVsA`，375 秒）逐字稿；轉寫有誤聽（例如 `Frigate` 聽成 `Freegate`、`Tapo` 聽成 `Topo`、`RTSP` 聽成 `RTS Key`、`Claude` 聽成 `Cloud`）。初次分析時影片畫面未看；2026-11-16 已補看兩支影片的畫面（抽格）、YouTube 說明欄與留言，見第 0 節。

- **來源連結**：[Threads 原文分享 (@roboa.ai)](https://www.threads.com/share/_9AFeXBZH) ｜ [貼文永久網址 (@roboa.ai)](https://www.threads.com/@roboa.ai/post/DfRx2oUk-Vv) ｜ [完整 6 分鐘 YouTube 影片](https://youtu.be/c0bBVL5cVsA) ｜ [許哲維 (@takyhill) 實測與 RCE 漏洞拆解（2026-11-08 同日整併）](https://www.threads.com/share/BAX-zHTFS8) ｜ [方格子完整圖解](https://vocus.cc/article/6ae9f056fd8978000135818e) ｜ [GitHub (blakeblackshear/frigate)](https://github.com/blakeblackshear/frigate) ｜ [官方文件 (docs.frigate.video)](https://docs.frigate.video/)
- **核心作者**：Roboa.ai（`@roboa.ai` 教學分享）／ 許哲維（`@takyhill` 實測拆解）／ Blake Blackshear（Frigate 專案作者）
- **分析主題**：解構開源本地 AI 監視器 NVR 標竿專案 **Frigate**（`blakeblackshear/frigate`，37,313 Stars（快照日 2026-11-08）、v0.18.2），剖析如何以「支援 RTSP 的傳統網路攝影機 + 8GB RAM / Intel 第 6 代以上舊電腦 + Docker + AI 輔助排錯」零月費（不含舊電腦全天運轉的電費，見第 0 節留言）替代每月 \$10～\$20 美元的商用雲端 AI 攝影機訂閱（Google Nest Aware / Ring / Arlo），並整合許哲維 `v0.18.2` Docker/OpenVINO 張量踩雷、攝影機相容邊界及兩項 Critical Root RCE（`GHSA-93xj-hg88-ffg7`、`GHSA-qjjw-3v66-279f`）防護分析，與 [`clearcam`](./2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl.md) 進行架構對照。
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl.md`](./2026-10-31-clearcam-open-source-ai-nvr-yolov9-qwen3-vl.md)（clearcam 開源智慧 NVR：tinygrad YOLOv9 + OC-SORT + Qwen3 VL 事件摘要）
  - [`notes/2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md`](./2026-11-01-castlen3-line-family-comment-bot-agent-onboarding-n8n.md)（Agent 引導非技術使用者部署開源專案與安全護欄）
  - [`docs/video-transcript-howto.md`](../docs/video-transcript-howto.md)（影片逐字稿 GPU 轉寫 SOP）

---

## 0. 原始資料盤點

> 2026-11-16 以未登入的內建瀏覽器重看：Threads 貼文文字與 46 秒短片（抽 7 格）、Threads 留言 23 則（含作者 7 則；貼文標示 86 則回覆，其餘要登入才看得到；留言是捲到才載入，逐段捲動收集）；YouTube 6 分鐘完整版（抽 11 格）、說明欄全文、留言 17 則（全部，含作者回覆 5 則，以 `yt-dlp` 讀取）。

- **作者圖片／影片畫面**（共 18 格）：
  - Threads 短片 7 格：片頭「舊監視器也做得到」配一張停車場畫面，上面畫著人、車、機車、狗的偵測框；分類標籤（人、車、機車、貓、狗）；事件清單可按類別篩選；三樣準備（搜尋型號加 RTSP、8GB 與 Intel 第六代以後、請大型 AI 一步步教）；片尾導向 YouTube 完整版。**每一格角落都標「AI 生成示意」或「示意畫面」**。
  - YouTube 完整版 11 格：開場提問；Google 最高級方案月費 20 美元的價格卡（標示美國價）；預訓練就認得的日常類別；夜間街景上「AI 多問一句：動的是什麼」的說明；最低規格檢查表（8GB、Intel 第六代以後、AVX、AVX2）；文字描述畫面屬進階功能、本地要有顯示卡；能不能自己訓練；提示詞範本（填入監視器型號、電腦規格，要求照 Frigate 官方文件一步步教）；三條紅線（密碼與家裡網址不要貼給線上 AI 等）；結尾三個前提。全片都是簡報式動畫與素材圖，**沒有任何一格是 Frigate 實際介面或實機安裝畫面**。
- **作者留言補充**：
  - Threads：作者在留言貼完整版 YouTube 連結；回覆網友 Mac mini 可以跑（裝 Docker 加 Frigate 的 Apple 偵測器，想用文字搜尋最好 16GB）。
  - YouTube 說明欄：列出價格與規格的來源清單與查核日期（2026-11-02，價格為美國官方方案價）；提醒人臉與車牌辨識牽涉他人個資、家用不建議開；提醒 Ultralytics YOLO 是 AGPL-3.0、商用要看授權；聲明畫面是示意、偵測框與文字是後製合成、其中 4 個畫面是 AI 生成、旁白是 AI 語音、腳本有 AI 協作並經人工審定。
- **網友留言重點**：
  - Threads `sam_lung2077`（51 讚）：搭配 go2rtc 可以讓私有協議的監視器也交出畫面，自己就是這樣配 Frigate（與本筆記對 go2rtc 的描述一致，多一則使用者實證）。
  - Threads `zuola`：嫌 Frigate 臃腫不好用，自己用 Go 寫了一個收 RTSP 的 NVR（錄影、警報、自動剪短片），並附自己的站台連結與一段 20 秒示範影片（未細看）。
  - Threads `misty.e.victor`：自己接的是 YOLOv8s 模型，第四代 i5 的 CPU 也跑得順，偶爾誤判再手調（比影片說的「第六代以後」更低的實例，單一使用者自述）。
  - Threads `zeonmodo` 問有沒有人臉辨識，作者回覆有、但比較吃電腦，拍到路人也要小心。
  - Threads `ammolitelife`：Frigate 搭 Home Assistant 很佔記憶體，用到最後 HA 當機，問有沒有解法（無人回答）。
  - Threads `jiang360`：拿淘汰的手機裝現成的監視 App 連 Wi-Fi 就能錄影與遠端看，作者也認同這更省事。
  - YouTube `@ericlu2101`：只要拿得到畫面都能 RTSP 接 YOLO，只是很耗電腦；作者回覆同意，並說**舊電腦長時間跑，電費也要算進去**。
  - YouTube 其他：有人問文字描述功能要多高階的電腦（作者未回）；有人問只有 IP Cam 加 PoE 交換機行不行，作者回覆一定要有一台電腦當主機跑 Frigate；有人說類比監視器經主機 HDMI 擷取卡接電腦理論上也可以，作者回覆只要電腦抓得到影像來源就行。
- **2026-11-17 登入補讀（Threads）**：登入後以「熱門」「最新」兩種排序各捲到底、子回覆全部點開，另開 `sam_lung2077` 那串的獨立頁面讀完 9 則子回覆，共看到 81 則（含作者 12 則）；首輪讀到的 `zuola` 那則這次已不顯示，合計讀過 82 則。貼文標示 86 則，其餘 4 則平台不顯示。加上 YouTube 留言 17 則，共 99 則。新讀到的重點：
  - **go2rtc 不是萬用**：`zmxdev` 追問沒有 RTSP 的鏡頭 go2rtc 也沒辦法吧，並自己補充小米舊款的做法是 Home Assistant 加小米整合先把畫面要出來、再交給 go2rtc，等於影像先上小米雲端再拉回本機，繞一大圈，他的結論是直接換一顆鏡頭最划算。`f29468788` 也問小米監視器行不行。兩串的回答都來自 `meta.ai`（Meta 的 AI 帳號，AI 生成，內含的瓦數、型號與價格都沒有出處，不採用），但「完全封閉的鏡頭 go2rtc 自己解不開」這一點與 go2rtc 是協定轉接器的定位一致。`small_pinker` 補充 go2rtc 也能把鏡頭接進 Apple HomeKit。
  - **對「自架比較好」的反駁**：`zmxdev` 連續幾則認為這個方案不會比專業 NVR 好——多一台電腦的耗電、硬體與可靠度都是問題；貓狗人車辨識市售 NVR 也做得到；多數人沒能力自己訓練模型，所以「可自訂模型」對一般人是假需求；真要自架，Python 加 YOLO 跑在樹莓派上可能就夠。他也補了一句持平的話：自架放在公網才有額外資安問題，純內網加 VPN 相對安全。作者沒有回應這幾則。
  - **實際安裝回報**：`kazuakitsoi` 先說交給 AI 助理一分鐘就在 Home Assistant 設定好，隨後自己更正：有 bug，還是多花了半小時設定。
  - **通知疲勞**：`victor_149131` 提醒要先想清楚要它通知什麼，提醒一多就沒人看；作者建議先從店門口進出這個情境開始，通知少也最有感。
  - 其餘約 40 則是「存」「留」與作者的道謝。
- **對分析的影響**：
  1. **影片不是實測證據**：兩支影片的畫面全是示意與後製合成，作者在說明欄也這樣聲明。本筆記 2.1 節各項「成立」的依據是 Frigate 官方文件，不是影片示範；在 2.1 節表格下方加註。
  2. **訂閱價的註記更正**：原筆記寫「訂閱價為貼文自述，未查證」。YouTube 說明欄其實列了各家官方價格頁與查核日期（2026-11-02，美國價），已改寫 1.1 節該列；本筆記仍未自行逐一點開核對。
  3. **「零月費」要補電費**：留言與作者回覆都提到舊電腦全天跑的電費，已在分析主題那一行補上。
  4. **補兩個風險提醒**：人臉／車牌辨識的個資問題、YOLO 的 AGPL-3.0 授權，補在 2.1 節表格下方。
  5. **補兩則使用回報**：有人在比影片門檻更舊的 CPU 上跑得動；也有人回報 Frigate 搭 Home Assistant 記憶體吃緊到當機。兩者都是單一留言，未查證，但說明 2.1 節 C1「8GB 即可穩定運行」要看同機還跑了什麼。已在 2.1 節表格下方的補充加一句。
  6. 已完成的 `T-20261108-01`（Threads 影片下載與轉寫）不受影響；無新增任務。
  7. **2026-11-17 補讀後再補兩點**（已寫進 2.1 節表格下方的補充）：(a) go2rtc 只能轉接鏡頭肯交出來的串流，完全封閉的鏡頭（留言舉小米舊款）要先靠 Home Assistant 整合從雲端把畫面要回來，影像會先上雲，與「完全本地」的賣點相抵；(b) 留言有成段的反方意見（耗電、可靠度、市售 NVR 已內建人車辨識），加上一則「一分鐘裝好」隨後更正為還要半小時除錯的回報，說明「免費、簡單」只在已有合適鏡頭與閒置電腦時成立。結論方向不變。

---

## 1. 核心內容摘要：5W1H 初篩與商用 AI 攝影機三層能力解構

### 1.1 5W1H 結構化初篩

| 維度 | 核心內容 |
| :--- | :--- |
| **Who（主體）** | 內容創作者 `@roboa.ai`（教學者）與開源專案 **Frigate**（`blakeblackshear/frigate`，MIT License，37.3K Stars（快照日 2026-11-08），最新穩定版 `v0.18.2` 於 2026-10-15 發布）。 |
| **What（核心方案）** | 用「支援 RTSP 的舊監視器 + 8GB RAM / Intel 6 代以上舊電腦 + 開源 Frigate NVR」在區域網路自建本地 AI 監視器，並以單月訂閱大型 AI（ChatGPT / Claude / Gemini）輔助撰寫設定檔與排錯，裝好即退訂。 |
| **Why（解決痛點）** | 1. 傳統監視器僅靠像素差（Motion Detection）觸發，風吹樹葉、車燈、飛蟲皆誤報。<br>2. 商用 AI 攝影機（Google Nest + Gemini \$20/月、Ring \$19.99/月、Arlo 單鏡 \$9.99/月起；訂閱價出自影片，YouTube 說明欄列有各家官方價格頁與查核日期 2026-11-02、為美國價；本筆記未逐一核對）硬體便宜但長期訂閱昂貴，且私人影像須上傳第三方雲端。 |
| **Where（部署環境）** | 家庭／工作室區域網路（Linux Docker 為官方主力支援路線；支援 Intel OpenVINO 內顯加速、Apple Silicon Detector、Google Coral TPU、NVIDIA TensorRT、AMD ROCm、Rockchip NPU）。 |
| **When（觸發時機）** | 欲將既有 RTSP / ONVIF 傳統攝影機（如 TP-Link Tapo 插電款，或透過 `go2rtc` 橋接私有協議鏡頭）升級為具備物件分類、區域過濾、語意搜尋與事件摘要之智慧 NVR 時。 |
| **How（運作流水線）** | RTSP 串流輸入 → FFmpeg 硬體解碼 → 移動偵測框選局部區域 → 5 FPS 抽幀送入本地物件偵測模型（YOLO / OpenVINO / MobileNet）→ ROI 區域過濾與事件歸檔 →（選配）CLIP 語意嵌入搜尋與 GenAI 多模態文字摘要。 |

### 1.2 商用雲端 AI 監視器 vs. Frigate 本地開源方案三層能力對照

```text
┌──────────────────────────────────────────────────────────────────────────────────────────┐
│                 AI 監視器三層核心能力與 Frigate 本地硬體門檻拓撲                         │
├──────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                          │
│  [前置關卡] 攝影機交出畫面：支援 RTSP 直播串流（如 Tapo 插電款）或經 go2rtc 協定轉換      │
│      │                                                                                   │
│      ▼                                                                                   │
│  [第一層：物件分類] 分辨人、車、機車、貓、狗、包裹（取代風吹草動就亂叫的傳統移動偵測）   │
│      ├─ 技術核心：移動區域裁剪 + 本地物件偵測（5 FPS 抽幀，OpenVINO / YOLO / Coral）    │
│      └─ 硬體門檻：8GB RAM + Intel 第 6 代（Skylake）以上處理器（支援 AVX/AVX2 + 內顯）  │
│      │                                                                                   │
│      ▼                                                                                   │
│  [第二層：空間與事件收斂] 劃定門口 ROI 偵測區（忽略馬路車流）+ 全天錄影轉結構化事件清單  │
│      ├─ 技術核心：多邊形 Zones / Masks + 物件軌跡追蹤 + SQLite 事件索引                  │
│      └─ 邊界調優：Frigate+ 負樣本微調（收集約 100 張日夜誤判畫面）或自訓 50~100 張新類別 │
│      │                                                                                   │
│      ▼                                                                                   │
│  [第三層：進階 AI 檢索與描述] 一句話找錄影（Semantic Search）+ 事件文字描述（GenAI VLM） │
│      ├─ 語意搜尋：圖文嵌入向量比對（建議 16GB RAM，完全本地運行）                        │
│      └─ 畫面描述：v0.18 多 Provider GenAI 架構（本地接獨顯跑 VLM，或接雲端 API 但畫面外傳）│
└──────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. CQR（Claim - Evidence - Reasoning）論證檢驗與官方專案深挖

### 2.1 影片核心宣稱與官方規格查核

| 宣稱項目（Claim） | 官方文件與 GitHub 查證證據（Evidence） | 推論與邊界評估（Reasoning） |
| :--- | :--- | :--- |
| **C1：8GB RAM + Intel 第 6 代以上免獨顯即可跑 Frigate 物件偵測** | 查核 `blakeblackshear/frigate` 官方文件（[偵測器文件](https://docs.frigate.video/configuration/object_detectors/)、[硬體文件](https://docs.frigate.video/frigate/hardware/)）：OpenVINO 支援第 6 代 Intel 平台（Skylake）起之 CPU 與 iGPU；Frigate 僅在偵測到像素位移時裁剪局部畫面，預設以 `5 fps` 送入偵測器。 | **硬體相容性成立，容量與穩定性待實測**。官方文件證實第 6 代 Intel 平台起具備 OpenVINO 後端相容性，且 5 FPS 動態局部推論可降低算力需求，但這不等於「8GB RAM + 第 6 代內顯可穩定運行單至數路鏡頭」的通用效能保證；本筆記未提供對應鏡頭數、解析度、模型與持續負載實測，該規格僅可作為評估起點，實際容量與穩定性須實測驗證。 |
| **C2：支援「用一句話找錄影」但建議 16GB RAM** | Frigate 自 v0.15 起內建 Semantic Search（[v0.15.0 發布紀錄](https://github.com/blakeblackshear/frigate/releases/tag/v0.15.0)、[官方文件](https://docs.frigate.video/configuration/semantic_search/)）（基於 Jina CLIP v1 / MobileCLIP 視覺與文字嵌入模型），v0.18 將 `embeddings` 納入多角色 GenAI / 本地模型架構；啟用本地 CLIP 模型常駐記憶體約需額外數 GB RAM。 | **成立**。8GB 主機若同時跑系統、Docker、多路 FFmpeg 解碼與 CLIP 模型易發生 OOM，留言區與影片建議升至 16GB RAM 符合實際工程經驗。 |
| **C3：v0.18 支援 AI 文字描述畫面，但需獨顯或外接雲端 API** | 查核 GitHub `v0.18.0`～`v0.18.2` Release Notes 與 [GenAI 設定文件](https://docs.frigate.video/configuration/genai/genai_config/)（2026-09～10）：`genai` 設定改為多 Provider 映射並支援 `roles`（`object descriptions`、`review summaries`、`embeddings`、`chat`），快照全面改存無標註 `.webp`（`<camera>-<id>-clean.webp`）。 | **成立**。多模態 VLM（如 Ollama 本地跑 Qwen-VL / LLaVA）在純內顯舊電腦上延遲過高，需獨立 GPU 或外接 Gemini / OpenAI API（後者需取捨隱私）。 |
| **C4：請大型 AI 當裝機師傅時的三條資安鐵律** | 影片第 `05:27`～`05:40` 明確警告：<br>1. 監視器 RTSP 帳號密碼與內網網址不可貼給線上 AI；<br>2. AI 給的終端機指令先看懂再執行；<br>3. 若 AI 建議將監視器連接埠直接開到外網（Port Forwarding），立即停下。 | **高度吻合本庫資安規範**。RTSP 串流為明文或弱鑑權協議，直接暴露公網極易遭 Shodan 掃描入侵；遠端查看應走 Tailscale / WireGuard 或 Home Assistant 加密通道。 |

> 補充（2026-11-16）：上表的「成立」依據是 Frigate 官方文件。影片畫面全是示意與後製合成（作者在 YouTube 說明欄聲明），不算實測。另外兩點是說明欄提醒、原筆記沒寫到的：人臉與車牌辨識牽涉他人個資，家用不建議開；Ultralytics YOLO 為 AGPL-3.0，個人家用無妨，商用要看授權。留言另有一則回報 Frigate 與 Home Assistant 同機時記憶體不足導致當機（單一使用者、未查證），8GB 的結論以單跑 Frigate 為前提。
>
> 補充（2026-11-17，登入補讀留言）：go2rtc 是協定轉接器，前提是鏡頭本身肯交出某種串流；完全封閉的鏡頭（留言舉小米舊款為例）要先用 Home Assistant 的廠商整合從雲端把畫面要回來再轉給 go2rtc，影像會先上廠商雲端，延遲與隱私都打折，留言者的結論是直接換一顆支援 RTSP／ONVIF 的鏡頭比較划算。另有網友成段反駁「自架比較好」：多一台全天運轉的電腦在耗電與可靠度上不如專用 NVR，市售 NVR 也已內建人車寵物辨識，自訂模型對多數人用不到。這些是留言意見、未經本筆記實測，但提醒本節的「成立」只代表技術上做得到，不代表對每個人都划算。

### 2.2 本庫雙雄對照：`Frigate` vs. `ClearCam`（`2026-10-31` 筆記）

| 比較維度 | Frigate (`blakeblackshear/frigate`) | ClearCam (`roryclear/clearcam`) | 選型建議 |
| :--- | :--- | :--- | :--- |
| **社群規模與成熟度** | **37,313 Stars**、3,801 Forks，最新 `v0.18.2`（2026-10-15） | 2,200+ Stars，輕量新興專案 | 重視長期維護、Home Assistant 深度整合選 **Frigate** |
| **推論框架與硬體後端** | OpenVINO (Intel iGPU)、Coral TPU、TensorRT、ROCm、RKNN、Apple Silicon | `tinygrad`（Metal / AMD / NVIDIA CUDA） | 舊款 Intel 內顯電腦（無獨顯）選 **Frigate (OpenVINO)**；Apple Silicon / 極簡單機選 **ClearCam** |
| **串流協定相容性** | 原生內建 **`go2rtc`**（支援 RTSP、WebRTC、HomeKit、部分私有協議轉接） | 標準 RTSP 串流 + FFmpeg | 攝影機協議複雜或需低延遲 WebRTC 預覽選 **Frigate** |
| **多模態語意與檢索** | CLIP 語意搜尋 + 多 Provider GenAI（描述、摘要、對話）+ Frigate+ 微調 | YOLOv9 + OC-SORT + Qwen3 VL 事件摘要 | 需「一句話跨時間軸搜圖」選 **Frigate**；需極簡開箱即用 VLM 摘要選 **ClearCam** |

### 2.3 許哲維（`@takyhill`）`v0.18.2` 設定契約、實測踩雷與 Critical Root RCE 整併（原 2026-11-08 同日筆記整併）

> 原獨立筆記 `2026-11-08-takyhill-frigate-tapo-c200-openvino-pitfalls`（Threads `12/12` + 方格子 `6/6` + `12` 張截圖，`source_review: full` 2026-11-18）已於 2026-12-06 整併至此，原檔案移除並登記於 `reviews/removed.json`。

- **實測邊界更正**：實測環境為 8 核純 CPU Docker（`ghcr.io/blakeblackshear/frigate:0.18.2-cfa08c5`）+ 本機轉播格拉斯哥街景測試片（`rtsp://127.0.0.1:18554/street` 單串流兼負 `detect`/`record`，640x360 @ 5 fps，推論 `2.56 ms` / 偵測器 CPU `81.8%`），`Tapo C200`、雙串流寫法（`stream1`/`stream2`）、`required_zones` 與 `/dev/dri` GPU 加速均無實機截圖、屬依官方文件未實測建議；Tapo 電池款（C410/C420/C425/D230）深睡眠不支援常駐 RTSP，小米／米家需靠 `go2rtc` 轉接。
- **三大設定踩雷契約**：
  1. `docker-compose.yml` 依[官方安裝文件](https://docs.frigate.video/frigate/installation/)應按偵測鏡頭數與偵測解析度估算 `shm_size`（官方基準如雙鏡 720p 偵測約 210MB 加最高 50MB 系統開銷；`"512mb"` 為設定範例，預設 64MB 觸發 `Bus error` 限定於實際負載超出 64MB 之測試環境，如許哲維實測回報），並建議將 `/tmp/cache` 掛載 `tmpfs`（屬官方建議，非所有部署之固定強制條件）；僅映射 `:8971`（TLS+登入）與 `:8554`，**嚴禁暴露內部無鑑權 `:5000` 埠**。
  2. `config/config.yml` 啟用 OpenVINO（`/openvino-model/ssdlite_mobilenet_v2.xml`）必須顯式宣告 `model:`（`width: 300`、`height: 300`、`input_tensor: nhwc`、`input_pixel_format: bgr`），否則套用預設 `320x320` 報 `buffer is too small`。
  3. **Background Calibration 死鎖**：若測試影片從頭到尾人車持續移動，無法完成背景校準導致偵測數維持 `0`，需含短暫靜態片段。
- **`v0.18.2` Critical / Medium 安全漏洞查核（GitHub Security Advisories）**：
  - [`GHSA-93xj-hg88-ffg7`](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-93xj-hg88-ffg7)（Critical，影響 `0.18.0`～`0.18.1`，`v0.18.2` 已修補）：已登入的最低權限 `viewer` 帳號亦可透過受驗證的 WebSocket 路徑（`/live/mse/api/ws`、`/live/webrtc/api/ws`、`/api/go2rtc/webrtc`，經 nginx `/auth` 直接轉發至 `go2rtc` 而未經來源過濾）在容器內取得 root 程式執行能力；須升級至 `v0.18.2+` 修補此路徑，限制／關閉內部無鑑權 `5000` 埠僅能隔離未經鑑權的內部存取，**不能取代升級**。
  - `GHSA-qjjw-3v66-279f`（Critical, `<0.18.2`）：`go2rtc` 複合 source scheme 繞過 `exec:` 過濾（需 admin 認證）之 Root RCE。
  - `GHSA-3cxh-fj2f-h497`（Medium, `<0.18.2`）：Nginx `/auth` raw path vs normalized path 鑑權繞過（PR `#24662` 修補）。結論：務必使用 `v0.18.2+` 並限內網部署。

---

## 3. 對現有環境與專案的價值評估

1. **轉寫工具鏈實戰缺口修補（`tools/video_transcript.py`）**：
   - 本次分析 `@roboa.ai` 的 Threads 影片時，直接執行 `python tools/video_transcript.py "https://www.threads.com/@roboa.ai/post/DfRx2oUk-Vv"` 觸發了兩個真實工程斷點：
     1. `yt-dlp` 原生不支援 `threads.com` / `threads.net` 網址（報 `ERROR: Unsupported URL`）；
     2. Threads SSR HTML 內嵌的 `video_versions` 直連 `.mp4` 為單一音視訊合併軌，舊版 `video_transcript.py` 寫死 `-f bestaudio` 導致 `yt-dlp` 報 `Requested format is not available`。
   - **立即落地價值**：在 `tools/video_transcript.py` 內建 `_resolve_threads_video_url()` 自動從 Threads 貼文 SSR HTML 萃取 `video_versions` 直連 `.mp4` 並將格式參數升級為 `-f bestaudio/best`，讓後續所有 Agent 遇到 Threads 影片貼文時皆可一行指令直接完成 GPU 逐字稿轉寫。
2. **Agent 引導非技術用戶裝機的三條資安底線**：
   - 可與 [`docs/agent-driven-onboarding-and-security-spec.md`](../docs/agent-driven-onboarding-and-security-spec.md) 互補：RTSP 帳密脫敏、禁止對攝影機開公網 Port Forwarding、先用本地播放器（如 VLC）做最小可行性驗證（Smoke Test）再進 Docker 部署。

---

## 4. 拆解待辦事項（Action Items）

- [x] **`T-20261108-01`**｜**[優先級：高]** 升級 `tools/video_transcript.py` 支援 Threads 影片貼文 SSR 串流自動萃取與 `bestaudio/best` 格式降級
  - **目標範圍**：`tools/video_transcript.py`、`tests/test_video_transcript.py`、`docs/video-transcript-howto.md`
  - **具體實作步驟**：
    1. 在 `tools/video_transcript.py` 新增 `_resolve_threads_video_url(url)`：當網址網域屬於 `threads.com` 或 `threads.net` 時，發送帶 `User-Agent: facebookexternalhit/1.1` 與 `Accept: text/html,application/xhtml+xml` 之請求，從 SSR HTML 解析 `"video_versions"` 區塊或非靜態資源之 `.mp4` 直連網址；若貼文不含影片則拋出明確 `RuntimeError`。
    2. 將 `download_audio()` 呼叫 `yt_dlp` 的 `-f` 參數由 `"bestaudio"` 改為 `"bestaudio/best"`，使單軌合併之 `.mp4` 直連串流亦可正常下載轉寫。
    3. 於 `tests/test_video_transcript.py` 新增單元測試驗證 Threads `video_versions` 萃取、`bestaudio/best` 參數傳遞與無影片貼文錯誤處理，並更新 `docs/video-transcript-howto.md` 踩坑表。
  - **驗收標準（DoD）**：
    - `python -m unittest tests/test_video_transcript.py -v` 全數通過。
    - 實際對本篇 Threads 貼文網址 `https://www.threads.com/@roboa.ai/post/DfRx2oUk-Vv` 執行 `python tools/video_transcript.py` 成功產出逐字稿且 exit 0。
  - **完成日期**：2026-11-14
  - **實作紀錄 / 證據**：修正（2026-11-14）：Threads 解析只取網址 post ID 對應的目標貼文影片，推薦與引用貼文的影片不會被選中；排除 rsrc.php；schema 無效或找不到目標回 RuntimeError。新增 4 項測試，刪除 rsrc.php 排除條件的 mutation 會讓測試變紅。真實 Threads 下載本輪未重跑。 **補驗（2026-11-21 結案稽核）**：以現行程式實跑 DoD 指令 `python tools/video_transcript.py https://www.threads.com/@roboa.ai/post/DfRx2oUk-Vv --out <暫存目錄>`，exit 0，下載 46 秒音訊（device=cuda，yt-dlp 2026.10.26、faster-whisper 1.2.1），逐字稿內容是本篇 Frigate 監視器影片；暫存音訊與逐字稿已刪，未提交。
