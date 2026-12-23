---
id: "2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval"
title: "陳辰鈺《Google AI Pro 200 Colab 單元一鍵部署 ComfyUI ZIT V7》實碼稽核：SSD／Drive 分層、`uv` 防護與無驗證 Cloudflare 隧道風險"
source_url: "https://www.facebook.com/groups/gaitech/permalink/1860299398487600/"
source_platform: "Facebook (Generative AI 技術交流中心)"
author: "陳辰鈺"
github_repo: "https://github.com/ChadChenYu/ComfyUI-ZIT-V7-Colab"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-23"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_reviewed_at: "2026-12-23"
source_images: 3
source_replies: 22
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 22 則／平台顯示 24，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-06 已透過瀏覽器讀取完整貼文正文（原分享連結 https://www.facebook.com/share/p/1ExTMr1CLv/ ；538 互動、26 則留言、233 次分享）、視覺判讀全部 3/3 張附圖、B1 留言連結（GitHub 與 Colab），並透過所有留言／由新到舊雙視圖擷取 12/15 串頂層討論與 7 則回覆（共 19 則）；其餘 3 串中段留言與 Ian Wong 的 1 則回覆因未登入狀態觸發登入彈窗（LOGIN_REQUIRED）未展開。另已唯讀檢閱 ChadChenYu/ComfyUI-ZIT-V7-Colab 完整程式碼。"
status: archived
cluster: 3
cluster_role: "Colab生圖工作流"
short_title: "Colab Pro ComfyUI評估"
tags:
  - google-colab
  - comfyui
  - google-ai-pro
  - cloudflared
  - z-image-turbo
  - security-audit
  - workflow
---

# 陳辰鈺《Google AI Pro 200 Colab 單元一鍵部署 ComfyUI ZIT V7》實碼稽核：SSD／Drive 分層、`uv` 防護與無驗證 Cloudflare 隧道風險

- **來源連結**：[Facebook《Generative AI 技術交流中心》貼文](https://www.facebook.com/groups/gaitech/permalink/1860299398487600/)（原分享連結：`https://www.facebook.com/share/p/1ExTMr1CLv/`；作者：`陳辰鈺`；`538` 互動、`26` 則留言、`233` 次分享）
- **開源倉庫與 Notebook 實碼稽核（`2026-12-06`）**：
  - GitHub：[`ChadChenYu/ComfyUI-ZIT-V7-Colab`](https://github.com/ChadChenYu/ComfyUI-ZIT-V7-Colab)（MIT、`43` Stars、`10` Forks，最後更新 `2026-12-03`）
  - 含 `ComfyUI_ZIT_V7_Colab.ipynb`（`18` cells、程式格實計 `223` 行）、`SimpleMoodyRealMixWorkFlow.json`、`Moody Zimage Workflow - V4.json`
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 已封存 (Archived)`（衍生任務已併入 `T-20261205-07`）
- **相關交叉參照**：
  - [`notes/2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md`](./2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md)（`T-20261205-07`：官方 `google-colab-cli` GPU 申請與 ToS 合規邊界）
  - [`notes/2026-11-15-minimax-h3-lora-colab-skill-eval.md`](./2026-11-15-minimax-h3-lora-colab-skill-eval.md)（Colab CLI 驅動遠端 GPU 與 Drive 同步）
  - [`notes/2026-11-26-comfyui-seedance-ai-comic-drama-fact-check.md`](./2026-11-26-comfyui-seedance-ai-comic-drama-fact-check.md)（`Z-Image-Turbo` + `Qwen-3-4B` + `ae.safetensors` 工作流結構）
  - [`docs/google-ai-pro-ecosystem-and-credit-routing.md`](../docs/google-ai-pro-ecosystem-and-credit-routing.md)（Google AI Pro 方案 Colab 額度路由）

---

## 0. 原始資料盤點（貼文、3 張實測附圖、留言實況與 `.ipynb` 實碼）

- **貼文與 B1 連結**：
  - 主張善用 Google AI Pro 每月配發的 `200` 個 Colab 運算單元（免費版不適用），以 Colab L4 GPU 部署 `ComfyUI` + `Moody Real Mix ZIT V7` 出圖工作流；B1 留言附上公開 MIT 倉庫與 Colab 直開連結。
- **附圖逐張盤點（`3/3` 張，無影片）**：
  1. **圖 1**：L4 直出寫實人像成圖（窗邊雨景、亞裔女性持馬克杯），無額外文字資訊。
  2. **圖 2（`SimpleMoodyRealMi...` 批次 4 張工作流截圖）**：顯示核心節點為 `載入擴散模型: moodyRealMix_zitV7-FP8.safetensors`、`模型採樣 AuraFlow`（`移位: 3.00`、`sampling: flow`）、`CLIPLoader`（`qwen_3_4b-fp8.safetensors`、`type: lumina2`）、`EmptySD3LatentImage`（`1024×1024`、`批次大小: 4`）、`ae.safetensors`、`KSampler`（`seed: 42`、`steps: 8`、`cfg: 1.0`、`res_multistep`、`simple`）；右側作業佇列顯示單批 4 張耗時 `38.53s`、`9.66s`、`19.55s`、`31.09s`。
  3. **圖 3（Brave 瀏覽器實跑畫面）**：網址列直接暴露 Cloudflare Quick Tunnel 公網域名 `https://surgeon-miles-scanning-separately.trycloudflare.com/...`，`媒體資產` 顯示 `ComfyUI_temp_izfgf_00006_`（`31.34s PNG 1024×1024`），右側佇列單張耗時介於 `27.75s` 至 `69.27s`。
- **留言區實測回饋（擷取 `12/15` 串＋`7` 則回覆，其餘 `3` 串中段與 1 則回覆受未登入彈窗阻擋）**：
  - **GPU 排隊遠比貼文樂觀預期嚴峻**：多位留言者回報 **11 月後極難連上 L4/G4**（`Ken Wong`「永遠排不到GPU」、`Chi-i Tsai`「試了48小時只連得上T4」、`Charlie Li`「11月之後超級難搶」，作者亦回覆「美國歐洲都在工作的時候真的很難搶」、`董咖`「常排 20 分鐘被踢去 T4」、`巢暄` 表示因連不上而退訂）。
  - 其餘詢問包含能否串接 `libtv`（`Ian Wong`）、斷線問題（`林永翔`，作者回覆不要離開分頁還好，重點是搶不到好 GPU），以及非社群工作者的應用價值討論（`Edwin Kwok`、作者補充可用於簡報配圖、桌布與獨立遊戲素材）。
- **`.ipynb` 實碼逐格稽核（`18` cells、程式格合計 `223` 行）**：
  - 貼文稱「不到 200 行程式碼」，實際計入 Notebook 所有 code cells 為 **`223` 行**（差距小，屬口語估計誤差）。
  - 檔案與模型命名細節：`CELL 8` 釘選 `ComfyUI` tag `v0.46.4`；`CELL 10` 拉取 `ComfyUI-Manager`、`ComfyUI-KJNodes`、`ComfyUI_essentials`、`ComfyUI_UltimateSDUpscale`、`rgthree-comfy`；`CELL 14` 實際下載 `moodyRealMix_zitV7-019.safetensors`（Civitai `models/3005060`，註解標為 `11.46 GB`）與 `qwen_3_4b.safetensors`（存為 `qwen_3_4b-018.safetensors`），與圖 2 顯示的 `-FP8` 檔名存在版本命名差異。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：陳辰鈺（`ChadChenYu`，Facebook《Generative AI 技術交流中心》成員）。
- **What**：開源一套針對 Google AI Pro／Colab Pro 的單頁 `.ipynb` 腳本，在 Colab GPU 上一鍵部署 ComfyUI 並搭配 Z-Image-Turbo 衍生寫實模型（`Moody Real Mix ZIT V7`）透過 Cloudflare Tunnel 提供遠端 Web UI 繪圖。
- **Why**：避免 Google AI Pro 每月配發的 `200` 個 Colab 運算單元閒置過期，同時解決 Colab 免費儲存跨重啟遺失工作流、Google Drive I/O 過慢以及大圖透過隧道卡死等痛點。
- **How**：

```text
[Colab VM 本地高速 SSD (/content/)]             [Google Drive (/content/drive/MyDrive/)]
  ├── ComfyUI (v0.46.4) + 5 個外掛節點            ├── ComfyUI_Cloud/loras/ ◀──── ln -s
  ├── uv install (僅濾直接 torch，仍須鎖版防間接改版) ├── ComfyUI_Cloud/workflows/ ◀─ ln -s
  ├── 模型 (aria2c x16 + mask + >=1MB 檢查)       └── (可選) custom_nodes/
  └── ComfyUI :8188 ──cloudflared --protocol http2──▶ https://<random>.trycloudflare.com
```

- **When & Where**：擁有 Google AI Pro 200 Compute Units 且暫無本機高 VRAM 顯卡、偶爾需雲端批次生圖時使用（受限於 Google Colab 尖峰時段 L4 供應率）。
- **Key Metrics / Numbers（屬作者單機實測數字，非受控基準）**：L4（`53.0 GB RAM / 22.5 GB VRAM`）標稱 `2.33` 單元/時、4 張連算 `38.5s`（`~160` 張/單元）；`T4 + 大量 RAM`（`51.0 / 15.0 GB`）`1.87` 單元/時、單張 `27–28.5s`；標準 `T4`（`12.7 / 15.0 GB`）`1.24` 單元/時、常態 `35s`／冷啟動 `153s`。註：`~160` 張/單元係以穩定 `batch=4` 連跑理想計算，未扣模型下載、節點安裝與提示詞待機消耗的單元時間。

---

## 2. 落差核對與資安風險稽核

- **值得肯定與參考的工程作法**：
  1. **Colab 儲存分層設計（SSD 跑主程式／模型 ＋ `ln -s` 掛 Drive 冷資料）**：作者實測相較將整個 ComfyUI 裝進 Google Drive 載入明顯較快（未見受控基準，列為預期加速效果），亦確保中斷後 `loras` 與 `workflows`（含新版路徑 `user/default/workflows`）不遺失。
  2. **`uv` + 直接 PyTorch 濾除（`CELL 12`）**：透過 `grep -vE "^(torch|torchvision|torchaudio)([=<>!~]|$)"` 濾除直接需求並執行 `uv pip install`，可**降低直接重裝 PyTorch 的機率**並縮短啟動時間；但此法未鎖定預裝版本，且 ComfyUI 需求仍含 `torchsde` 等會間接要求 `torch` 的套件，故**不能保證預載 CUDA PyTorch 不因依賴衝突被更換**。正式規範須補上預載套件版本限制（constraints）、依賴衝突即停，以及安裝前後檢查 `torch.__version__` 與 CUDA 可用性。
  3. **`cloudflared --protocol http2` + Token 遮蔽（`CELL 14`, `CELL 16`）**：依作者經驗改用 `--protocol http2` 可緩解 Colab 容器內預設 QUIC UDP 受限造成的載圖問題（因果效果未經受控實測驗證）；`aria2c` 輸出以 `mask()` 替換 `$CIVITAI_TOKEN` 並配合 Colab Secrets (`userdata.get`) 避免金鑰寫死於輸出紀錄。
- **實碼稽核發現的重大資安與供應鏈盲點（不可直接照搬上線）**：
  1. **高風險：未經身分驗證的公網 Quick Tunnel 暴露已掛載的整個 Google Drive**：
     - `CELL 6` 先執行 `drive.mount('/content/drive')` 掛載整個個人 Google Drive（不限單一資料夾），`CELL 16` 再以 `cloudflared tunnel --url http://127.0.0.1:8188` 搭配 **`--enable-cors-header`**（放寬跨域來源）對公網開放 **毫無密碼、無 Access Token 的 ComfyUI + `ComfyUI-Manager`**。任何取得網址的人（作者自己於圖 3 截圖中亦直接露出完整 `*.trycloudflare.com` 子網域）理論上都能透過網頁或 Manager 操作該 VM 並間接接觸已掛載的 Drive 路徑。
     - **正確替代方案**：若僅供本人瀏覽器使用，Google 官方 `colabtools` 原始碼已明載 `google.colab.output.serve_kernel_port_as_window` 因瀏覽器安全更新失效棄用，應移除視窗 API 優先推薦，改列官方建議的 `google.colab.output.serve_kernel_port_as_iframe`（或 Colab `proxyPort`）及透過 `google-colab-cli` 走受 Google OAuth 驗證通道，避免開無驗證公網隧道並暴露全盤 `MyDrive`（註：ComfyUI 於 iframe 下的登入、WebSocket 與實際互動相容性本次未實測，須另行驗證）。
  2. **供應鏈與完整性缺口**：
     - `CELL 10` 五個第三方 `custom_nodes` 皆採 `git clone --depth 1` 未鎖定 commit hash 或 tag，每次啟動均以 `--system`（安裝至系統 Python 環境，非提升作業系統權限）執行最新遠端 `HEAD` 與未知 `requirements.txt`；`CELL 16` 亦直接下載 `cloudflared/releases/latest` 且無校驗。
     - `CELL 14` 模型下載僅檢驗檔案大小 `>= 1,000,000` bytes（僅能排除短 HTML 錯誤頁），未驗證 SHA-256 雜湊。
  3. **ToS 與實務可取得性邊界**：
     - 雖如文章所言「Google AI Pro 正餘額帳號可解除免費版部分限制、且不可把隧道網址分享給他人當生圖站」，但留言區多名實測顯示尖峰時段 L4 經常排隊數十分鐘仍降級為標準版 `T4`，排隊成本仍受限於 Google 區域算力池。

---

## 3. 拆解待辦事項（Action Items）

- [ ] **`T-20261206-01`**｜**[優先級：低]** 補充 Colab 遠端 Web UI 隧道安全與 SSD／Drive 分層規範至 `docs/google-colab-cli-gpu-workflow.md`（銜接 `T-20261205-07`）
  - **狀態**：⚪ 不做（已併入 `T-20261205-07` 統一撰寫 `docs/google-colab-cli-gpu-workflow.md`）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\google-colab-cli-gpu-workflow.md`（收錄於集群 3；與 `T-20261205-07` 同檔案分工，先確認或併同 `T-20261205-07` 完成；**禁止於規範中推薦在掛載完整 `MyDrive` 的 Colab VM 上使用無身分驗證之 `*.trycloudflare.com` + `--enable-cors-header` 公網暴露組合**）
  - **具體做法**：
    1. 在 `docs/google-colab-cli-gpu-workflow.md` 補入「遠端執行／推論環境建置規範」小節，整合本案之工程模式：`Colab SSD (/content/) + Drive ln -s 冷資料分層`、`uv pip install --system` 配合濾除直接 PyTorch 需求及**預載版本 constraints 釘選、衝突即停、安裝前後版本與 CUDA 檢查**、以及 `Colab Secrets + 輸出 Token mask` 機制。
    2. 針對「如何安全存取 Colab Web UI（如 ComfyUI）」建立風險防線對照表：禁止未加驗證的公開 `trycloudflare.com` 搭配全盤 `drive.mount` 與 `ComfyUI-Manager` 暴露；優先規範採用受 Google 帳號保護的 Colab `serve_kernel_port_as_iframe`（移除已棄用之 `serve_kernel_port_as_window`，註明 ComfyUI iframe 相容性待實測）或 `google-colab-cli` 受驗證通道，並要求固定 `custom_nodes` commit hash 與核對模型 SHA-256。
    3. 記錄 Google AI Pro `200` 運算單元在尖峰時段 L4/A100 遭降階為 `12.7 GB` 標準 T4 時的前置資源檢核點（啟動推論前先檢視 RAM 門檻再決定是否保留或釋放執行階段，避免空燒額度）。
  - **驗收標準（DoD）**：`docs/google-colab-cli-gpu-workflow.md` 包含完整 SSD／Drive 分層與 PyTorch `uv` 版本限制檢查條款、Web UI 無驗證公網隧道禁止邊界與替代受保護存取方式、以及開跑前 RAM 降階檢核條件，且 `python tools/verify_inbox.py` 驗證通過。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 22 則／平台顯示 24，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- 留言者：Colab 都連不上，已退訂
- 留言者：認為太多人分享 Colab 筆記本，導致現在超難搶到 GPU
- 作者：換模型只要改筆記本下載連結，或掛載 Google Drive 讀新模型
- 以上留言內容為個人說法，未另行查證。
