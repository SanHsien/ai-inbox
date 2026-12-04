---
id: "2026-11-16-darkschen-open-weights-google-drive-backup"
title: "Facebook 貼文與留言評估：陳盟升（Darkschen）兩顆 5TB Google Drive 邊載邊傳備份開源大模型"
source_url: "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l"
source_platform: "Facebook"
author: "陳盟升 (@darkschen)"
analyzed_at: "2026-11-16"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1; antigravity/gemini-4-hydrogen-tiered-high@fbc35608-6a8f-48b8-b481-b3644d355a95; codex/gpt-6.2-sol@01a23639-1b13-7c61-bd23-7ba81632610c; codex/gpt-6.2-sol@01a23d08-40e8-70c2-aca4-5a9459ba1b51"
revised_at: "2026-12-04"
source_review: full
source_images: 1
source_replies: 93
source_reviewed_at: "2026-11-30"
source_review_note: "2026-11-30 已於先前修訂盤點 1 張作者圖與 93 則可見留言；2026-12-01 未重讀 Facebook 原始貼文與留言，本次三處更正（第 2 節冷備份判斷歸屬、第 0/1/3 節 ModelScope 用語、第 3 節迷你電腦空間不足與 Mac Studio 關係）均依審查報告（reviews/reports/2026-11-16-darkschen-open-weights-google-drive-backup/2026-12-01-05-review-claude.md）修訂，未自行核對原文，僅自行核對筆記全文一致性。"
status: archived
cluster: 3
cluster_role: "開源模型雲端冷備"
short_title: "開源大模型Drive備份"
tags:
  - open-weights
  - google-drive
  - backup
  - mlx
  - huggingface
  - facebook
---

# Facebook 貼文與留言評估：陳盟升（Darkschen）兩顆 5TB Google Drive 邊載邊傳備份開源大模型

- **來源貼文**：[Facebook 陳盟升（Darkschen）貼文（`1674159111012251`）](https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l)（原分享連結 `https://www.facebook.com/share/1FVdjzaJP1/`）
- **發布平台 / 作者**：`Facebook` / `陳盟升 (@darkschen)`（`2026-11-16`）
- **分析日期**：`2026-11-16`
- **當前狀態**：`⚪ 封存 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-10-21-strata-consumer-gpu-large-llm-inference.md`](./2026-10-21-strata-consumer-gpu-large-llm-inference.md)（消費級硬體大模型推論邊界分析）
  - [`notes/2026-11-10-darkschen-claude-code-5-hour-limit-self-wakeup-loop.md`](./2026-11-10-darkschen-claude-code-5-hour-limit-self-wakeup-loop.md)（同作者 Agent 自動化工作流分析）

---

## 0. 原始資料盤點

> 2026-11-17 補上本段：照範本格式整理本筆記既有的盤點內容（原本寫在第 1 節），沒有重開瀏覽器，也沒有新增資料。
> 2026-12-01 修訂：本次未重讀 Facebook 原始貼文與留言，第 0、1、2、3 節的三處更正（第 2 節冷備份判斷歸屬、第 0／1／3 節 ModelScope 描述、第 3 節迷你電腦空間不足與 Mac Studio 關係）均依審查報告（`reviews/reports/2026-11-16-darkschen-open-weights-google-drive-backup/2026-12-01-05-review-claude.md`）修訂，未自行核對原文；僅自行核對筆記全文（標題、第 0～4 節）一致性。
> 2026-12-02 修訂：依第 07 號審查報告（`reviews/reports/2026-11-16-darkschen-open-weights-google-drive-backup/2026-12-01-07-review-claude.md`），調整 AI Pro 容量來源的歸屬，並修正第 0、1 節對工具與 Agent 的轉述。
> 2026-12-04 修訂：依第 08 號審查報告（`reviews/reports/2026-11-16-darkschen-open-weights-google-drive-backup/2026-12-03-08-review-codex.md`），補計 DeepSeek REAP192-L3 執行必需的 Engram 資料，並將三款無審查屬性未確認的版本移出無審查候選比較。

- **作者圖片**（1 張）：兩顆 5TB Google Drive 的備份清單與進度表。第一顆是無審查版（5 個項目，194GB～423GB），第二顆是官方原版（7 個項目，328GB～854GB，含 753B 與 MLX 格式）；各項標示已完成、傳輸中或排隊中。逐項清單見第 1 節。
- **作者留言補充**：作者在回覆裡說明動機是輝達內部異動、網路上有人擔心開源環境可能有變，以及自己有閒置空間，主要是先備份，也剛好為之後到貨的 Mac Studio 512GB 做準備（預計一月中到貨，並考慮另買 20TB 硬碟、之後發正式備份清單；清單另有 756GB、854GB、595GB 三項檔案大小超過 512GB）；被問到取回成本時，作者回應手邊沒有空的 HDD，而且只是掛著跑、不急（沒有直接回應日後取回的耗時）；作者說不用特別工具，都叫 Agent 處理。網友 `KT Thomas Wong` 提到 `HammerSpace`（網友說法，未查證），作者回覆沒聽過。
- **網友留言重點**（2026-11-16 原盤點 15 串共 38 則；2026-11-30 補盤點：貼文計數 94 則，平台顯示 93 則〔35 則主留言、58 則回覆〕已全部讀完，差 1 則登入後也不顯示）：
  - 動機與監管討論：`Yen Yun-Chen`、`簡楷易` 談及監管與管制風險（網友說法，作者回簡楷易只說先入袋為安）。
  - 反駁與風險提醒：`林恆宇`指出雲端冷備份日後抓回本地很耗時，不如實體 HDD；`Guo Ting`點出中華電信光世代的大流量限流門檻；`Po Huang`、`Died Liu`、`樂燁電腦` 提醒 Google 可能掃描或處理使用者檔案（網友說法，未查證；作者回 Po Huang 說該買大硬碟了，`Aiao Fj Sa` 提議先壓縮加密碼，作者表示知道）；`霍伊森` 說無審查清單裡除了千問 3.8 Flash Next BF16 之外都是舊版，可以重新下載（網友說法，未查證）。
  - 替代方案：`山下 くるな`建議用 Google Colab 掛載 Google Drive 抓取（仍受帳號上傳配額〔作者採每日 750GB 假設，個人 AI Pro 條款待確認〕與 Colab 執行時長限制）；`KT Thomas Wong` 提到先前用過 `HammerSpace`，另稱 WhatsApp 備份由該公司處理、向量資料庫備份與一般資料庫不同（網友說法，未查證）。
  - 補充：有網友提到模型網站已陸續下架部分版權 LoRA／Embedding，以及網友劉宇城提到的中國模型平台 ModelScope（網友說法，未查證；依審查報告，未自行核對）。
- **對分析的影響**：只看主貼文會以為是一般開源小模型備份；看了截圖與留言才確定目標權重是 194GB～854GB，主要是先備份，也剛好為之後到貨的 Mac Studio 512GB 做準備（且部分官方原版項目超過 512GB），同時看出「家用寬頻限流」、「雲端取回耗時」、「平台掃描／處理檔案風險（網友提醒，未查證）」與「無審查清單多為舊版（網友說法，未查證）」等限制。結論維持封存、不開任務。

---

## 1. 原始資料盤點（主文、作者截圖與 93 則可見留言）

- **主貼文核心**：作者準備兩顆 5TB Google Drive，讓 Agent 設定「邊下載邊上傳」（避免迷你電腦本機空間不足），並以作者採用的 **8 MB/s** 限速掛機全天傳輸，藉此試圖貼近而不觸發其假設的 Google Drive 單日 **750 GB** 上傳配額上限（個人 AI Pro 帳號實際適用條款待確認，且限速不能保證避開配額鎖定）。
- **作者上傳截圖（1 張，兩顆 5TB 備份清單與進度表）**：
  - **第一顆（無審查版清單）**：包含 `Orca 千問 3.8 Flash Next 無審查 BF16`（360GB，已完成）、`DeepSeek V4.1 Flash 1017 無審查 MLX`（423GB，已完成）、`GLM-5.3 Flash 無審查 MLX 8bit`（346GB，傳輸中 226GB）、`MiniMax M3 無審查 Q5`（317GB，排隊中）、`千問 3.8 Heretic 無審查 Q8`（194GB，排隊中）。
  - **第二顆（官方原版清單）**：包含 `千問 3.8 Flash Next 官方`（360GB，已完成）、`DeepSeek V4.1 Flash 1017 官方`（510GB，已完成）、`GLM-5.3 Flash 官方`（328GB，傳輸中 129GB）、`GLM-5.3 官方 (753B)`（756GB）、`MiniMax M3 官方`（854GB）、`Kimi K2.6 官方`（595GB）、`Kimi K2.6 MLX 3.6bit`（459GB）。
- **網友回應與作者回覆摘要（貼文計數 94 則，平台顯示 93 則已全部讀完，差 1 則登入後也不顯示）**：
  1. **動機補充（陳重光／劉宇城／Yen Yun-Chen／簡楷易／So Nadameru Agaru）**：作者於回覆中說明動機為輝達內部異動、網路上有人擔心開源環境可能有變、自己有閒置空間，主要是先備份，也剛好為之後到貨的 **Mac Studio 512GB** 做準備（預計一月中到貨，並考慮另買 20TB 硬碟；清單另有 `756GB`、`854GB`、`595GB` 三項檔案大小超過 512GB）；監管與管制則為網友 `Yen Yun-Chen`、`簡楷易` 的說法（作者回簡楷易只說先入袋為安）。網友另補充模型網站已陸續下架部分版權 LoRA/Embedding，以及網友劉宇城提到的中國模型平台 ModelScope（`https://www.modelscope.cn/models`；網友說法，未查證；依審查報告，未自行核對）。
  2. **技術路徑反駁、風險提醒與替代方案（林恆宇／Guo Ting／山下 くるな／KT Thomas Wong／Po Huang／Died Liu／樂燁電腦／Aiao Fj Sa／霍伊森）**：
     - **取回成本與家用頻寬瓶頸**：`林恆宇`指出雲端冷備份日後抓回本地極耗時，不如實體 HDD；`Guo Ting`點出中華電信光世代大流量限流門檻；作者回應目前手邊沒有空的 HDD，而且只是掛著跑、不急（沒有直接回應日後取回的耗時）。
     - **平台掃描風險與清單時效（網友說法，未查證）**：`Po Huang`、`Died Liu`、`樂燁電腦` 提醒 Google 可能掃描或處理使用者檔案（作者回 Po Huang 說該買大硬碟了；`Aiao Fj Sa` 提議先壓縮加密碼，作者表示知道）；`霍伊森` 說無審查清單裡除了千問 3.8 Flash Next BF16 之外都是舊版，可以重新下載。
     - **Colab 中繼提速**：`山下 くるな`建議用 Google Colab 掛載 Google Drive 抓取（比家用寬頻快；惟實務上仍受帳號上傳配額〔作者以 750GB 規劃，個人帳號條款待確認〕與 Colab runtime 時長限制，並非完全無上限）。
     - **AI 儲存架構補充**：`KT Thomas Wong` 提到先前用過 `HammerSpace`，另稱 WhatsApp 備份由該公司處理、向量資料庫（Vector DB）備份與一般資料庫不同（網友說法，未查證）。作者說不用特別工具，都叫 Agent 處理。網友 `KT Thomas Wong` 提到 `HammerSpace`（網友說法，未查證），作者回覆沒聽過。
  3. **容量來源**：網友 `Sam Lin` 提到訂閱 AI Pro（網友說法，未查證），作者回覆兩個 5T 都來自 PRO。
- **原始資料如何改變分析結論**：若只看主貼文會以為作者只是「一般開源小模型備份」；但核對截圖與留言後，才明確看見其目標權重高達 **194GB～854GB（含 753B 與 MLX 格式）**，主要是先備份，也剛好為之後到貨的 **Mac Studio 512GB** 做準備（部分項目超過 512GB），同時暴露出「家用寬頻限流」、「雲端取回耗時」與「平台可能掃描／處理檔案（網友提醒，未查證）」等限制。

---

## 2. 對現有系統的啟發與落差評估

- **硬體定位差異**：本機環境為 Windows 11 開發機（無 512GB 統一記憶體工作站），主要仰賴雲端多模型協作（Claude / Codex / Gemini）與輕量本地工具模型，沒有囤積數 TB 級別 753B/BF16 原版權重的實務需求。
- **可借鏡的操作技巧**：
  - **邊載邊傳（Streaming）＋限速估算與配額邊界（2026-11-28 依審查更正）**：作者做法是以 `8 MB/s` 限速串流傳輸（理論上連續跑滿 24 小時約 `691.2 GB` 十進位流量，低於 `750 GB` 數字）；惟依 [Google Workspace 官方儲存與上傳限制說明](https://knowledge.workspace.google.com/admin/drive/storage-and-upload-limits-for-google-workspace)，每日 `750 GB` 上限**合併計算同一使用者的所有上傳與雲端複製流量**，且該官方文件適用對象為 Google Workspace（Google AI Pro 個人帳號是否適用完全相同條款尚待確認），因此單靠 `8 MB/s` 限速**不能保證必能避開配額鎖定**。若改用 Colab 掛載寫入，同樣計入該帳號當日上傳／複製總量。
  - **備份前先分清「冷備份」與「熱推論」**（2026-12-01 依審查報告更正，未自行核對）：本筆記判斷：Google Drive 可當防下架的冷備份之一，惟須留意日後取回耗時（網友林恆宇說法，未查證）以及平台仍可能掃描或處理使用者檔案（網友說法，未查證；若存放敏感或特定內容應考慮壓縮加密或本地硬碟）；若經常需要載入本地推論，仍應以本地 NVMe/HDD 為優先。

---

## 3. 評估結論與待辦事項決策

- **是否納入開發／工作流待辦**：**暫不建立工程任務**（維持 `status: archived`）。
  - **理由**（2026-12-01 依審查報告更正，未自行核對）：本貼文是作者因迷你電腦空間不足，把大型開源模型權重邊載邊傳到 Google Drive 的備份經驗，也順便為尚未到貨的 Mac Studio 512GB 做準備，對本機 Windows 11 日常開發工作流無直接缺口；保留「串流邊載邊傳與限速估算（須併計同帳號其他上傳／複製流量，個人 AI Pro 條款待確認）」與網友提到的「Colab 雲對雲備援 / 寬頻限流」及網友劉宇城提到的中國模型平台 ModelScope（網友說法，未查證）作為未來參考即可。

---

## 4. 本機篩選與下載進度紀錄（`2026-11-27` 下載、`2026-11-28` 補齊限制）

- **查證與篩選範圍**：針對本篇第一顆硬碟清單的 5 款模型家族，於 `2026-11-27` 透過 `huggingface_hub` 查詢代表性 Windows `GGUF / Strata` 倉庫（排除官方原版與 Mac MLX 版），並依本機規格（Windows 11 / RTX 3060 12GB VRAM / 32GB RAM）設定單模型（含所有分片與執行必需的外部資料）`<= 22 GB` 篩選門檻。
- **已下載並完成檔案完整性校驗（存放於 `D:\AgentData\uncensored-open-models\`）**：
  - `千問 3.8 Heretic 無審查` → 選用 [`0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`](https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF) 的 [`RVN-Q4_K_M-multilingual.gguf`](https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF/blob/main/RVN-Q4_K_M-multilingual.gguf)（單檔 `16,547,400,224` bytes / `16.55 GB`，SHA-256 `9ed40ccc8b8432f38b9a85d0ca67928167f5719e8c10bd299e56d34facaf6e61` 與遠端 ETag 一致，GGUF Header `b'GGUF'`）。
- **截至 `2026-11-27` 於所查有明確去拒答來源的代表性倉庫中未找到 `<= 22 GB` 獨立模型者（已略過；不推論全站絕對不存在更小版本，查詢時未釘選各倉庫 git commit SHA）**：
  - `Orca 千問 3.8 Flash Next 無審查`：所查倉庫包括 [`SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF`](https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF) 與 [`orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF`](https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF)，記錄的量化版本為 `TQ1_0-noPLE`（`29,686,877,568` bytes / `29.69 GB`）。
  - `DeepSeek V4.1 Flash 1017 無審查`：[`huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF`](https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF) 記錄的量化版本為 `IQ1_M`（4 分片總和 `120.72 GB`）。
  - `GLM-5.3 Flash 無審查`：所查倉庫包括 [`BoldingBuilds/GLM-5.3-Flash-Uncensored-GGUF`](https://huggingface.co/BoldingBuilds/GLM-5.3-Flash-Uncensored-GGUF) 與 [`huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF`](https://huggingface.co/huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF)，記錄的量化版本為 `IQ1S`（2 分片 `76.79 GB`）。
  - `MiniMax M3 無審查`：所查倉庫（含 [`orcarouter/MiniMax-M3.1-Flash-abliterated-GGUF`](https://huggingface.co/orcarouter/MiniMax-M3.1-Flash-abliterated-GGUF)、[`spiritfather/MiniMax-M3-uncensored-GGUF`](https://huggingface.co/spiritfather/MiniMax-M3-uncensored-GGUF)）中最小獨立量化為 `M3.1-Flash Mix-128G`（3 分片總和 `111,935,953,728` bytes / `111.94 GB`）；另 [`LucyAI886/MiniMax-M3.1-Flash-abliterated-IQ3_S-GGUF`](https://huggingface.co/LucyAI886/MiniMax-M3.1-Flash-abliterated-IQ3_S-GGUF)（`2.07 GB`）實測檔頭為 `0x00000000` 非有效 GGUF 已排除。
- **無審查屬性未確認（排除於無審查候選體積比較，皆超過 `22 GB`，已略過下載）**：發布者文件僅說明量化分片的載入相容性修補或官方模型的專家剪枝，未提供足以確認已移除拒答行為的證據。
  - [`hum-ma/Qwen3.8-Flash-Next-UD-IQ1_Strata-GGUF`](https://huggingface.co/hum-ma/Qwen3.8-Flash-Next-UD-IQ1_Strata-GGUF) 的 `UD-IQ1_S`（`37.52 GB`）是 Unsloth 量化分片的 Strata 載入修補版。
  - DeepSeek `REAP192-L3` 是專家剪枝版，三份 GGUF 合計 `91,862,148,960` bytes（`91.86 GB`），執行還需要 `202,758,040,592` bytes 的外部 Engram 資料檔。完整必要資料共 `294,620,189,552` bytes（約 `294.62 GB`），選用附件另計。[發布者模型卡](https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF#quickstart)
  - GLM `REAP50 Q2_K`（`61,401,015,296` bytes / `61.40 GB`）是專家剪枝版的量化檔。[GGUF 倉庫](https://huggingface.co/mradermacher/GLM-5.3-Flash-REAP50-FP8-v2-GGUF)、[上游模型卡](https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-REAP50-FP8-v2)
- **結案狀態**：詳見 `D:\AgentData\uncensored-open-models\MANIFEST.md`。符合 `<= 22 GB` 門檻之候選無審查權重**下載與檔頭／SHA-256 完整性檢查已完成**；**本機實際載入與推論生成尚未執行驗證**。
