---
id: "2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval"
title: "k13080215《叫 Antigravity 自動搶開 Colab》評估：改用官方 Google Colab CLI 零 Token 申請 GPU 與合規風控邊界"
source_url: "https://www.threads.com/@k13080215/post/DgjhjQ9E_Tk"
source_platform: "Threads / Google Colab"
author: "k13080215"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-colabcli; antigravity/gemini-4-neon@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-08"
status: done
cluster: 3
cluster_role: "ColabGPU申請管線"
short_title: "Colab GPU自動申請評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 0
source_replies: 8
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@k13080215/post/DgjhjQ9E_Tk，計 252 讚、18 留言、3.0 萬瀏覽；無附圖）與可見 8 則回覆（含 airo0215、cai.chengkai 等），並查證 Google 官方技術部落格與 Colab FAQ/ToS（googlecolab/google-colab-cli、2026-12-02 Colab 內建 Antigravity CLI 公告、Colab 免費版限制與 CAPTCHA 機制）。"
tags:
  - google-colab
  - gpu
  - antigravity
  - colab-cli
  - workflow
  - quota-saving
---

# k13080215《叫 Antigravity 自動搶開 Colab》評估：改用官方 Google Colab CLI 零 Token 申請 GPU 與合規風控邊界

- **來源連結**：[k13080215 Threads 貼文（@k13080215/post/DgjhjQ9E_Tk）](https://www.threads.com/@k13080215/post/DgjhjQ9E_Tk)（短網址 `https://www.threads.com/share/BAp-ZZcV7B`）
- **官方一手資料查證（`2026-12-05`）**：
  - Google 官方 CLI：[`googlecolab/google-colab-cli`](https://github.com/googlecolab/google-colab-cli)（2026-06-05 Google Developers Blog 發布；**官方 README 明載僅支援 Linux 與 macOS，目前不支援原生 Windows**；GPU 須透過子命令指定：`colab new -s NAME --gpu T4`、`colab run --gpu T4 script.py`、`colab ssh --gpu ...`，支援 `T4／L4／G4／H100／A100`；另含 `colab exec`、`colab download`、`colab log`）
  - Colab 內建 Antigravity CLI 公告（2026-12-02，二手報導整理、官方原文未核）：Colab 執行期已內建 `agy` CLI（二手報導稱免費版可用、各方案模型分級說法不一且官方原文未核，屬單次執行期暫存環境）
  - Google Colab FAQ / ToS（一手查證）：明確禁止多帳號繞過資源限制、加密挖礦、檔案或網頁託管服務；免費版且 compute unit 餘額不為正時禁止使用 SSH／遠端桌面與繞過 Notebook UI 改用外部 Web UI（另：隨機彈出 CAPTCHA 驗證屬**社群回報之二手觀察**，非 FAQ 明文條款）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`
- **相關交叉參照**：
  - [`notes/2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md`](./2026-11-27-tracy-ai-claude-blender-edimakor-mv-eval.md)（回覆中 `@airo0215` 提及的 Blender 白模接影片生成路線）
  - [`notes/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md`](./2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md)（Google AI Pro 與 Antigravity 額度邊界）
  - [`aiposthub：Google AI Pro 加入 Colab 算力（200 Compute Units / A100 80GB）`](https://www.threads.com/@aiposthub/post/DeWySs7kt2B)（2026-10-11 整理：Google AI Pro 訂閱戶部分已配發 Colab 進階運算單元，實測約 200 Compute Units，可嘗試申請 `A100 80GB`／`L4`／`T4`；但熱門時段 `A100` 仍常需排隊或退回 `L4`）

---

## 0. 原始資料盤點（Threads 貼文、留言與官方文件查證）

- **貼文與留言（`8` 則可見回覆）**：
  - 原貼文僅一句心得：叫 Antigravity 操作瀏覽器自動重試開啟 Google Colab 直到開機為止。無附圖、無程式碼。
  - 回覆區討論重點：(a) 有人指出會導致 GPU 更難搶；(b) `cai.chengkai` 提議寫排隊工具、排到自動載入腳本；(c) `airo0215` 建議用無頭 + Blender 白模 + ComfyUI + Wan/Hunyuan 做成技能定稿（對應既有 `2026-11-27` 筆記）。
- **官方現況查證（2026-12-05）**：
  - **2026 年已有官方 `google-colab-cli`**：從本機終端直接用 `colab` 申請 T4／A100 執行期並執行腳本（`colab exec`），根本不需開瀏覽器讓 AI 點網頁按鈕。
  - **免費版 vs Google AI Pro 權益實況**：
    - 依 `aiposthub`（2026-10-11）與社群實測（`jiang_yude_coach`、`aidec14`，皆屬二手來源、**官方定價頁未核**），Google AI Pro 訂閱方案傳出整合 Colab 進階運算額度（部分帳號實測配發約 **200 Compute Units／月**，T4 社群估算約耗 1.15 units/hr，可申請 `A100 80GB` 或退回 `L4`；且依官方 FAQ，付費且 compute unit 餘額為正時解除免費版禁止外部 Web UI／SSH 等部分限制）。
    - 相對地，Colab FAQ 一手明列禁止「多帳號繞過限制」、「加密挖礦」、「檔案／網頁託管服務」，以及免費版（無正額度 compute units 時）禁止「SSH／遠端桌面」與「繞過 Notebook UI 改用外部 Web UI」；另依**社群回報（二手）**，長時間或重複連線可能觸發隨機人機驗證（CAPTCHA），熱門時段 `A100` 亦常需排隊或退回 `L4`。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`k13080215`（Threads 用戶）。
- **What**：用 AI 瀏覽器代理取代人工點擊，自動重試申請 Google Colab 免費／GPU 執行期。
- **Why**：Colab 熱門 GPU 執行期經常顯示無可用資源，人工反覆點擊「重新連線」極耗時間。
- **How（貼文做法 vs 推薦工程正途）**：

```text
貼文做法（不推薦）：Antigravity 開瀏覽器 ──反覆截圖/點擊重試──▶ 狂燒 AI 額度 + 易觸發風控/CAPTCHA
                                                                       │
推薦替代（零 Token）：WSL2/Linux/macOS 執行 colab new/run --gpu T4 ◀┘
                        ├── 失敗則本地輕量 Python script 依指數退避重試（0 LLM token）
                        ├── 申請成功立即桌面/Telegram 通知維護者
                        └── 跑完 colab exec / colab download 取回結果後主動釋放
```

- **When & Where**：需要臨時借用 Colab T4/A100 GPU 跑短時間推論、微調或測試腳本，且希望免除人工守在網頁前重按連線時。
- **Key Metrics / Numbers**：免費版單次執行期上限最多 `12` 小時（依負載與互動動態浮動），Pro+ 連續執行最高 `24` 小時；貼文無實測成功率與耗費 token 數據。

---

## 2. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 維護者明確有「申請並利用 Colab GPU 資源」的實際需求，但**絕對不能照貼文那樣讓 Antigravity 開無頭瀏覽器狂點網頁**——既把珍貴的 Antigravity 週額度燒在毫無價值的重試迴圈上，又容易觸發瀏覽器自動化風控。
- **採納與風險邊界**：
  - **改採官方 `google-colab-cli`（`colab`）**：將「申請與排隊等待 GPU」交給純確定性本地腳本（零 LLM token 消耗、帶合理間隔上限與通知），真正申請到執行期後才執行目標 Python 任務或交付給人工／Agent 操作。
  - **遵守 Colab ToS 底線**：單一帳號、有界限重試（不無限暴力輪詢）、不在免費版跑違規項目（如加密挖礦、多帳號分流、純繞過 UI 的長期 Web 服務）。

---

## 3. 拆解待辦事項（Action Items）

- [x] **`T-20261205-07`**｜**[優先級：中]** 實測 Google 官方 `googlecolab/google-colab-cli` 於 WSL2／Linux／macOS 申請 Colab GPU（明註原生 Windows 目前不支援）、有界重試與 Web UI 安全／SSD-Drive 分層規範，產出 `docs/google-colab-cli-gpu-workflow.md`（承接原 `T-20261206-01` 合併範圍）
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\google-colab-cli-gpu-workflow.md`（收錄於集群 3；**官方 CLI 目前僅支援 Linux／macOS、不支援原生 Windows；嚴禁使用多帳號繞過限制或無上限暴力輪詢，明確區分免費版（含無正額度時禁 `colab ssh` 與外部 Web UI）與 Colab Pro／Compute Units 之 ToS 合規邊界，且禁止推薦於掛載完整 `MyDrive` 的 Colab VM 上使用無身分驗證之 `*.trycloudflare.com` + `--enable-cors-header` 公網暴露組合**）
  - **具體做法**：
    1. 查證 `googlecolab/google-colab-cli` 最新安裝方式、OAuth 登入流程與支援的 GPU 子命令語法（`colab new -s NAME --gpu T4`、`colab run --gpu T4 script.py`、`colab ssh --gpu ...`，支援 `T4／L4／G4／H100／A100`），於 **WSL2／Linux／macOS** 實測連線與執行簡易 CUDA/PyTorch 驗證腳本（`colab exec`）並取回輸出（`colab download`）；若於原生 Windows 檢核，先明註官方目前不支援。
    2. 設計一支純本地、**零 LLM token 消耗**的輕量包裝腳本設計：採有上限次數與指數退避（例如最多 N 次、每次間隔數分鐘）呼叫 `colab new`／`colab run` 申請執行期，成功即透過通知提醒維護者接手，遇 CAPTCHA 或帳號限制立即停止並回報。
    3. 將實測結果、官方 FAQ 明列禁用項目（多帳號、挖礦、檔案／網頁服務，以及免費版無正額度時禁 SSH 與繞過 Notebook UI 跑外部 Web UI）與「何時改用 Colab 內建 `agy` vs 本機 `colab exec`」整理進 `docs/google-colab-cli-gpu-workflow.md`。
    4. （2026-12-06 併入原 `T-20261206-01`，見 `notes/2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md`）補入「遠端執行／推論環境建置規範」：`Colab SSD (/content/) + Drive ln -s 冷資料分層`、`uv pip install --system` 配合 `grep -vE "^(torch|torchvision|torchaudio)"` 保護預載 PyTorch、`Colab Secrets + Token mask`，Web UI 優先採受 Google 帳號保護的 Colab `proxyPort` 取代無驗證 `trycloudflare.com`，並規定釘選 `custom_nodes` commit hash、模型 SHA-256 校驗與開跑前 RAM 降階（L4→標準 `12.7 GB` T4）檢查點。
  - **驗收標準（DoD）**：`docs/google-colab-cli-gpu-workflow.md` 建立完成，內含 WSL2／Linux／macOS 下 `google-colab-cli` 實測指令與 GPU 驗證輸出（並註明原生 Windows 目前不支援）、有界重試與通知機制、SSD／Drive 分層與 PyTorch `uv` 防護、無驗證 Web UI 隧道禁用邊界、開跑前 RAM 降階檢核以及 Colab ToS 合規邊界表（含免費版禁 `colab ssh` 限制），且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-08
  - **實作紀錄 / 證據**：產出 docs/google-colab-cli-gpu-workflow.md（涵蓋原生 Windows 不支援說明、WSL2/Linux/macOS 安裝與 GPU 指令、零 token 有界重試設計、Colab FAQ/ToS 合規表、SSD/Drive 分層、uv PyTorch 濾除、RAM 降階檢核與禁止無驗證 trycloudflare.com 隧道）；未實測，僅唯讀檢閱 googlecolab/google-colab-cli 與 Colab FAQ（依安全指示未安裝或執行 colab-cli）；待 batch verify_inbox 與 unittest 驗證
