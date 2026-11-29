---
id: "2026-11-16-darkschen-open-weights-google-drive-backup"
title: "Facebook 貼文與留言評估：陳盟升（Darkschen）兩顆 5TB Google Drive 邊載邊傳備份開源大模型"
source_url: "https://www.facebook.com/darkschen/posts/pfbid02JfAn2DYfNJTYmkJytRMsREvyjAupczM3z5yox21U5NMXkYkzzdtDsuXUvBqgP5R2l"
source_platform: "Facebook"
author: "陳盟升 (@darkschen)"
analyzed_at: "2026-11-16"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@a0879aa5-b724-462f-85af-927f1df4b5f1"
revised_at: "2026-11-29"
source_review: full
source_images: 1
source_replies: 38
source_reviewed_at: "2026-11-16"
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

- **作者圖片**（1 張）：兩顆 5TB Google Drive 的備份清單與進度表。第一顆是無審查版（5 個項目，194GB～423GB），第二顆是官方原版（7 個項目，328GB～854GB，含 753B 與 MLX 格式）；各項標示已完成、傳輸中或排隊中。逐項清單見第 1 節。
- **作者留言補充**：作者在回覆裡說明動機是「輝達近期異動＋社群擔心開源與審查管制收緊」，並為待到貨的 Mac Studio 512GB 先囤權重；被問到取回成本時回應手邊沒有多餘 HDD、也不急著取回；另說只靠 Agent 處理基本傳輸，沒有導入企業儲存工具。
- **網友留言重點**（15 串共 38 則，含作者回覆）：
  - 反駁：`林恆宇`指出雲端冷備份日後抓回本地很耗時，不如實體 HDD；`Guo Ting`點出中華電信光世代的大流量限流門檻。
  - 替代方案：`山下 くるな`建議用 Google Colab 掛載 Google Drive 抓取（仍受帳號上傳配額〔作者採每日 750GB 假設，個人 AI Pro 條款待確認〕與 Colab 執行時長限制）；`KT Thomas Wong`提到用 `HammerSpace` 處理大型資料備份。
  - 補充：有網友提到模型網站已陸續下架部分版權 LoRA／Embedding，並補了中國鏡像來源 ModelScope。
- **對分析的影響**：只看主貼文會以為是一般開源小模型備份；看了截圖與留言才確定目標權重是 194GB～854GB、專為 Mac Studio 512GB 統一記憶體準備的冷備份，也看出「家用寬頻限流」與「雲端取回耗時」兩項實際限制。結論維持封存、不開任務。

---

## 1. 原始資料盤點（主文、作者截圖與 38 則留言）

- **主貼文核心**：作者準備兩顆透過 Google AI Pro 取得的 5TB Google Drive，讓 Agent 設定「邊下載邊上傳」（避免迷你電腦本機空間不足），並以作者採用的 **8 MB/s** 限速掛機全天傳輸，藉此試圖貼近而不觸發其假設的 Google Drive 單日 **750 GB** 上傳配額上限（個人 AI Pro 帳號實際適用條款待確認，且限速不能保證避開配額鎖定）。
- **作者上傳截圖（1 張，兩顆 5TB 備份清單與進度表）**：
  - **第一顆（無審查版清單）**：包含 `Orca 千問 3.8 Flash Next 無審查 BF16`（360GB，已完成）、`DeepSeek V4.1 Flash 1017 無審查 MLX`（423GB，已完成）、`GLM-5.3 Flash 無審查 MLX 8bit`（346GB，傳輸中 226GB）、`MiniMax M3 無審查 Q5`（317GB，排隊中）、`千問 3.8 Heretic 無審查 Q8`（194GB，排隊中）。
  - **第二顆（官方原版清單）**：包含 `千問 3.8 Flash Next 官方`（360GB，已完成）、`DeepSeek V4.1 Flash 1017 官方`（510GB，已完成）、`GLM-5.3 Flash 官方`（328GB，傳輸中 129GB）、`GLM-5.3 官方 (753B)`（756GB）、`MiniMax M3 官方`（854GB）、`Kimi K2.6 官方`（595GB）、`Kimi K2.6 MLX 3.6bit`（459GB）。
- **網友回應與作者回覆摘要（15 串共 38 則）**：
  1. **動機補充（陳重光／劉宇城／Yen Yun-Chen／簡楷易／So Nadameru Agaru）**：作者於回覆中補充動機為「輝達近期異動＋社群擔心開源與審查管制收緊」，並為**待到貨的 Mac Studio 512GB** 提前囤積權重；網友另補充模型網站已陸續下架部分版權 LoRA/Embedding，以及中國鏡像來源 ModelScope（`https://www.modelscope.cn/models`）。
  2. **技術路徑反駁與替代方案（林恆宇／Guo Ting／山下 くるな／KT Thomas Wong）**：
     - **取回成本與家用頻寬瓶頸**：`林恆宇`指出雲端冷備份日後抓回本地極耗時，不如實體 HDD；`Guo Ting`點出中華電信光世代大流量限流門檻；作者回應目前手邊無多餘 HDD 且不急著取回。
     - **Colab 中繼提速**：`山下 くるな`建議用 Google Colab 掛載 Google Drive 抓取（比家用寬頻快；惟實務上仍受帳號上傳配額〔作者以 750GB 規劃，個人帳號條款待確認〕與 Colab runtime 時長限制，並非完全無上限）。
     - **AI 儲存架構補充**：`KT Thomas Wong` 提及使用 `HammerSpace` 處理大型資料與向量資料庫（Vector DB）備份，作者表示僅靠 Agent 幫處理基本傳輸，未導入企業儲存工具。
- **原始資料如何改變分析結論**：若只看主貼文會以為作者只是「一般開源小模型備份」；但核對截圖與留言後，才明確看見其目標權重高達 **194GB～854GB（含 753B 與 MLX 格式）**，是專為 **Mac Studio 512GB 統一記憶體** 預備的冷備份，同時暴露出「家用寬頻限流」與「雲端取回耗時」兩項實際限制。

---

## 2. 對現有系統的啟發與落差評估

- **硬體定位差異**：本機環境為 Windows 11 開發機（無 512GB 統一記憶體工作站），主要仰賴雲端多模型協作（Claude / Codex / Gemini）與輕量本地工具模型，沒有囤積數 TB 級別 753B/BF16 原版權重的實務需求。
- **可借鏡的操作技巧**：
  - **邊載邊傳（Streaming）＋限速估算與配額邊界（2026-11-28 依審查更正）**：作者做法是以 `8 MB/s` 限速串流傳輸（理論上連續跑滿 24 小時約 `691.2 GB` 十進位流量，低於 `750 GB` 數字）；惟依 [Google Workspace 官方儲存與上傳限制說明](https://knowledge.workspace.google.com/admin/drive/storage-and-upload-limits-for-google-workspace)，每日 `750 GB` 上限**合併計算同一使用者的所有上傳與雲端複製流量**，且該官方文件適用對象為 Google Workspace（Google AI Pro 個人帳號是否適用完全相同條款尚待確認），因此單靠 `8 MB/s` 限速**不能保證必能避開配額鎖定**。若改用 Colab 掛載寫入，同樣計入該帳號當日上傳／複製總量。
  - **備份前先分清「冷備份」與「熱推論」**：如網友實務提醒，Google Drive 適合防下架冷備份；若經常需要載入本地推論，仍應以本地 NVMe/HDD 為優先。

---

## 3. 評估結論與待辦事項決策

- **是否納入開發／工作流待辦**：**暫不建立工程任務**（維持 `status: archived`）。
  - **理由**：本貼文屬特定大記憶體工作站（Mac Studio 512GB）的開源大模型權重冷備份經驗分享，對本機 Windows 11 日常開發工作流無直接缺口；保留「串流邊載邊傳與限速估算（須併計同帳號其他上傳／複製流量，個人 AI Pro 條款待確認）」與網友提醒的「Colab 雲對雲備援 / 寬頻限流 / ModelScope 鏡像」作為未來參考即可。

---

## 4. 本機篩選與下載進度紀錄（`2026-11-27` 下載、`2026-11-28` 補齊限制）

- **查證與篩選範圍**：針對本篇第一顆硬碟的 5 款無審查模型家族，於 `2026-11-27` 透過 `huggingface_hub` 查詢代表性 Windows `GGUF / Strata` 無審查倉庫（排除官方原版與 Mac MLX 版），並依本機規格（Windows 11 / RTX 3060 12GB VRAM / 32GB RAM）設定單模型（含分片總和）`<= 22 GB` 篩選門檻。
- **已下載並完成檔案完整性校驗（存放於 `D:\AgentData\uncensored-open-models\`）**：
  - `千問 3.8 Heretic 無審查` → 選用 [`0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`](https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF) 的 [`RVN-Q4_K_M-multilingual.gguf`](https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF/blob/main/RVN-Q4_K_M-multilingual.gguf)（單檔 `16,547,400,224` bytes / `16.55 GB`，SHA-256 `9ed40ccc8b8432f38b9a85d0ca67928167f5719e8c10bd299e56d34facaf6e61` 與遠端 ETag 一致，GGUF Header `b'GGUF'`）。
- **截至 `2026-11-27` 於所查代表性倉庫中未找到 `<= 22 GB` 獨立模型者（已略過；不推論全站絕對不存在更小版本，查詢時未釘選各倉庫 git commit SHA）**：
  - `Orca 千問 3.8 Flash Next 無審查`：所查倉庫（含 [`SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF`](https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF)、[`hum-ma/Qwen3.8-Flash-Next-UD-IQ1_Strata-GGUF`](https://huggingface.co/hum-ma/Qwen3.8-Flash-Next-UD-IQ1_Strata-GGUF)、[`orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF`](https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF)）中最小獨立量化為 `TQ1_0-noPLE`（`29,686,877,568` bytes / `29.69 GB`）與 `UD-IQ1_S`（`37.52 GB`）。
  - `DeepSeek V4.1 Flash 1017 無審查`：所查倉庫（含 [`patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF`](https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF)、[`huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF`](https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF)）中最小獨立量化為 `REAP192-L3`（3 分片總和 `91,862,148,960` bytes / `91.86 GB`）與 `IQ1_M`（4 分片總和 `120.72 GB`）。
  - `GLM-5.3 Flash 無審查`：所查倉庫（含 [`mradermacher/GLM-5.3-Flash-REAP50-FP8-v2-GGUF`](https://huggingface.co/mradermacher/GLM-5.3-Flash-REAP50-FP8-v2-GGUF)、[`BoldingBuilds/GLM-5.3-Flash-Uncensored-GGUF`](https://huggingface.co/BoldingBuilds/GLM-5.3-Flash-Uncensored-GGUF)、[`huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF`](https://huggingface.co/huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF)）中最小獨立量化為 `REAP50 Q2_K`（`61,401,015,296` bytes / `61.40 GB`）與 `IQ1S`（2 分片 `76.79 GB`）。
  - `MiniMax M3 無審查`：所查倉庫（含 [`orcarouter/MiniMax-M3.1-Flash-abliterated-GGUF`](https://huggingface.co/orcarouter/MiniMax-M3.1-Flash-abliterated-GGUF)、[`spiritfather/MiniMax-M3-uncensored-GGUF`](https://huggingface.co/spiritfather/MiniMax-M3-uncensored-GGUF)）中最小獨立量化為 `M3.1-Flash Mix-128G`（3 分片總和 `111,935,953,728` bytes / `111.94 GB`）；另 [`LucyAI886/MiniMax-M3.1-Flash-abliterated-IQ3_S-GGUF`](https://huggingface.co/LucyAI886/MiniMax-M3.1-Flash-abliterated-IQ3_S-GGUF)（`2.07 GB`）實測檔頭為 `0x00000000` 非有效 GGUF 已排除。
- **結案狀態**：詳見 `D:\AgentData\uncensored-open-models\MANIFEST.md`。符合 `<= 22 GB` 門檻之候選無審查權重**下載與檔頭／SHA-256 完整性檢查已完成**；**本機實際載入與推論生成尚未執行驗證**。
