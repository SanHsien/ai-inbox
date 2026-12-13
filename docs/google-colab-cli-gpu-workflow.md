# Google Colab CLI GPU 工作流與遠端推論安全規範

> **狀態**：**未實測，僅唯讀檢閱**（本文件於原生 Windows 11 環境彙整，基於安全與平台限制規範，**未在本機或 WSL2 安裝與執行 `google-colab-cli`**；所有指令、選項與限制均核對官方 [`googlecolab/google-colab-cli`](https://github.com/googlecolab/google-colab-cli) `README.md`、`pyproject.toml` 與 [Google Colab FAQ](https://research.google.com/colaboratory/faq.html) 一手文件，不含任何捏造之執行期輸出。另 `T-20261205-07` 原 DoD 要求之 WSL2／Linux／macOS GPU 實機執行輸出，因環境限制目前尚有驗收缺口，仍待後續於對應環境補測驗證）。  
> **定位**：收錄於知識圖譜集群 3，整合 `notes/2026-12-05-k13080215-antigravity-colab-gpu-provisioning-eval.md`（`T-20261205-07`）與 `notes/2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md`（原 `T-20261206-01` 合併範圍）。

---

## 1. 平台支援與核心定位

1. **原生 Windows 目前不支援**：官方 [`googlecolab/google-colab-cli`](https://github.com/googlecolab/google-colab-cli) `README.md` 明確標註：**目前僅支援 Linux 與 macOS，不支援原生 Windows**。
   - **WSL2 備註（合理推論，未實測）**：WSL2 屬 Linux 執行環境，理論上可比照 Linux 路徑使用；惟官方 README 並未明文列舉 WSL2，實務上在 WSL2 執行時需留意 OAuth2 本機回呼埠轉發與瀏覽器開啟問題（本項未實測）。
2. **為何改用 `colab` CLI 取代 AI 瀏覽器點擊**：
   - 讓 Antigravity 等 LLM 代理開啟瀏覽器反覆截圖、點擊「重新連線」搶開 Colab，會將珍貴的 LLM 額度耗費在無意義輪詢上，並增加觸發自動化風控的風險。
   - 改由本地確定性腳本呼叫 `google-colab-cli`（**0 LLM token 消耗**）於有界次數內申請執行期，取得資源後再通知維護者或交由遠端腳本執行。

---

## 2. 官方 `google-colab-cli` 安裝與指令語法（唯讀核對自官方 README / `pyproject.toml`）

- **套件資訊**：PyPI 名稱 `google-colab-cli`、CLI 指令 `colab`、授權 `Apache-2.0`、Python 需求 `>= 3.12`。
- **官方安裝方式（Linux / macOS，本機未執行）**：
  ```bash
  # 官方推薦使用 uv
  uv tool install google-colab-cli

  # 或使用 pip
  pip install google-colab-cli
  ```
- **OAuth 與本機狀態路徑**：
  - OAuth 授權預設 Scope 包含 `openid`、`userinfo.email` 與 `colaboratory`。
  - 預設 OAuth 設定檔：`~/.colab-cli-oauth-config.json`（可用 `-c / --client-oauth-config` 指定）。
  - 預設 Session 與全域設定：`~/.config/colab-cli/sessions.json`、`~/.config/colab-cli/settings.json`（可用 `--config` 隔離）。
- **GPU 子命令與支援加速器**（官方 README 明列支援 GPU：`T4`、`L4`、`G4`、`H100`、`A100`；TPU：`v5e1`、`v6e1`）：
  - **建立互動式 Session**：
    ```bash
    colab new -s gpu-work --gpu T4
    # Pro/Pro+ 針對 CPU / T4 / A100 等支援多規格的機型可加 --high-mem（L4/G4/H100 等單一規格會忽略）
    ```
  - **一次性執行後自動釋放（Ephemeral Runner）**：
    ```bash
    colab run --gpu T4 verify_cuda.py
    # 保留 VM 供後續檢視可加 --keep
    ```
  - **在已啟動 Session 執行腳本或取回輸出**：
    ```bash
    colab exec -s gpu-work -f verify_cuda.py
    colab download -s gpu-work remote_output.json ./local_output.json
    colab log -s gpu-work -o execution_log.md
    colab stop -s gpu-work
    ```
  - **SSH 連線（受 ToS 額度限制，見第 4 節）**：
    ```bash
    colab ssh -s gpu-work --gpu L4 -- ls /content
    ```

> **驗證備忘**：`verify_cuda.py` 建議僅做輕量檢查（印出 `torch.cuda.is_available()`、`torch.cuda.get_device_name(0)` 與 `psutil`／`/proc/meminfo` 可用 RAM，供第 5 節 RAM 降階檢核使用）。因本文件為**未實測，僅唯讀檢閱**，此處不偽造實際 `colab exec` 執行輸出。

---

## 3. 零 Token 有界重試與通知包裝設計

若需在 Linux / macOS（或待驗證的 WSL2）排隊申請 Colab GPU，應採用**純本地、零 LLM token 消耗、有上限且遇阻即停**的包裝邏輯：

```text
[本地 Python 包裝腳本（0 LLM token）]
   │  max_attempts = 5（可設上限，禁止無窮 while True）
   │  base_delay = 180s，指數退避（180s -> 360s -> 720s ... 含 jitter）
   ▼
呼叫 `colab new -s <name> --gpu <type>`
   ├─ exit 0 ──▶ 先檢查 VM 實得 GPU 與 RAM（見第 5 節）──▶ 發送桌面 / Telegram 通知維護者接手
   ├─ 輸出含 CAPTCHA / 帳號限制 / 額度耗盡關鍵字 ──▶ 立即停止（exit 2）並通知人工處理（嚴禁自動繞過）
   └─ 暫無資源 ──▶ 若未達 max_attempts 則 sleep(backoff) 後重試；達上限則乾淨結束（exit 1）
```

**設計原則**：
- **嚴禁無上限暴力輪詢**：單次排程上限建議不超過 5–8 次、基礎間隔至少數分鐘，避免觸發資源濫用偵測。
- **不碰反爬／CAPTCHA**：偵測到人機驗證、OAuth 失效或帳號限制時立即中止，交由維護者人工處理。
- **`agy`（Colab 內建）vs 本機 `colab exec` 分工**：
  - **本機 `colab exec` / `colab run`**：適合由維護者本機工作流驅動已知腳本、批次推論、上傳資料與取回產物（完全確定性、不耗用遠端 Agent 額度）。
  - **Colab 內建 `agy` CLI**：依 2026-12-02 社群二手報導，Colab 執行期內建 `agy` CLI（官方原文與方案分級尚未核實，屬單次執行期暫存環境），僅適合人在 Notebook 環境內臨時輔助除錯，**不應取代本地版本控制的自動化腳本**。

---

## 4. Google Colab ToS 與帳號權益合規邊界表

以下依據 [Google Colab 官方 FAQ](https://research.google.com/colaboratory/faq.html) 一手條文與社群二手觀察（明確標示來源等級）整理：

| 項目 | 免費版（無正額度 Compute Units） | 付費方案 / 正額度 Compute Units（Pro / Pro+ / Pay-as-you-go） | 資料來源等級 |
| --- | --- | --- | --- |
| **多帳號繞過資源／存取限制** | **嚴禁** | **嚴禁** | 一手（Colab FAQ 明文） |
| **加密貨幣挖礦、DoS、密碼破解、深偽（Deepfakes）、容器化規避審查** | **嚴禁** | **嚴禁** | 一手（Colab FAQ 明文） |
| **檔案託管、媒體串流、網頁託管服務、Torrent/P2P、連遠端 Proxy** | **嚴禁** | **嚴禁** | 一手（Colab FAQ 明文） |
| **SSH 遠端操作（含 `colab ssh`）與遠端桌面** | **嚴禁**（可能無預警終止執行期） | 具正額度時解除該限制（仍受一般濫用條款約束） | 一手（Colab FAQ 明文） |
| **繞過 Notebook UI 改用外部 Web UI 互動** | **嚴禁**（可能無預警終止執行期） | 具正額度時解除該限制（仍不可對外開放為公開網頁服務） | 一手（Colab FAQ 明文） |
| **Google AI Pro 配發 ~200 Compute Units／月** | 不適用 | 方案權益具[Google 官方方案頁](https://one.google.com/about/google-ai-plans/)記載每月 `200` Colab 運算單元；L4/A100 尖峰時段仍可能排隊或降階為 `T4`（社群實測觀察） | 一手方案頁＋二手社群實測 |
| **隨機彈出 CAPTCHA 與 T4 單元消耗（~1.15 units/hr）** | 社群回報重複連線易觸發 | 社群估算參考值；實際以 Colab 儀表板扣除為準 | **二手（社群實測觀察）** |

---

## 5. 遠端執行／推論環境建置與安全規範（承接原 `T-20261206-01`）

參照 `notes/2026-12-06-chadchenyu-colab-pro-comfyui-zit-v7-eval.md` 實碼稽核結果，任何在 Colab GPU 執行 ComfyUI 或大型模型推論的工作流必須遵守以下規範：

### 5.1 儲存分層與 PyTorch `uv` 版本限制防護
- **SSD 跑主程式＋Drive `ln -s` 存冷資料**：
  - 主程式（如 `ComfyUI`）、模型權重與暫存檔一律放在 Colab 本機高速 SSD（`/content/`），避免 Google Drive I/O 拖慢載入。
  - 需跨執行期保留的資產（如 `loras/`、`workflows/`、`user/default/workflows`）存放於 `/content/drive/MyDrive/<專用工作子目錄>/` 並以符號連結 `ln -s` 掛回 `/content/`。
- **`uv` 套件安裝過濾與預載 PyTorch 版本鎖定**：
  - 僅以 `grep -vE "^(torch|torchvision|torchaudio)([=<>!~]|$)"` 濾除直接需求只會降低直接重裝機率；由於 `ComfyUI` 需求仍含 `torchsde` 等會間接依賴 `torch` 的套件，一般 `uv pip install` 仍可能因依賴解析而更換版本。
  - 正式做法必須同時**鎖定預裝版本限制（`-c` constraints）**、設定依賴衝突即停，並在安裝前後核對 `torch.__version__` 與 `torch.cuda.is_available()`：
    ```bash
    python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
    python -m pip freeze | grep -iE "^(torch|torchvision|torchaudio)==" > /tmp/torch-constraints.txt
    grep -vE "^(torch|torchvision|torchaudio)([=<>!~]|$)" requirements.txt > /tmp/req_filtered.txt
    uv pip install --system -c /tmp/torch-constraints.txt -r /tmp/req_filtered.txt
    python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
    ```

### 5.2 憑證遮蔽、供應鏈釘選與 RAM 降階檢核
1. **Secrets 與輸出遮蔽**：模型下載 Token（如 Civitai / Hugging Face Token）一律透過 Colab Secrets（`google.colab.userdata.get`）或環境變數注入；呼叫 `aria2c` 等下載工具時須實作輸出 `mask()` 過濾，禁止 Token 印入 cell 輸出或 CLI log。
2. **釘選 `custom_nodes` Commit Hash**：禁止無版本鎖定的 `git clone --depth 1` 直接執行遠端最新 `HEAD` 與未審查 `requirements.txt`；必須鎖定已知通過審查的完整 Commit SHA。
3. **模型完整性 SHA-256 校驗**：禁止只檢查檔案大小（如 `>= 1,000,000` bytes）；下載權重後須比對預期 SHA-256 雜湊值。
4. **開跑前 RAM 降階檢核點（省單元關鍵）**：
   - 尖峰時段申請 `L4`（`~53.0 GB RAM / 22.5 GB VRAM`）或 `A100` 時，Colab 可能回退配發標準 `T4`（僅 `12.7 GB RAM / 15.0 GB VRAM`）。
   - 若工作流需載入超過 11–12 GB 級距模型，開跑下載前**必須先檢查實際取得的 `GPU 型號` 與 `總系統 RAM`**：若 RAM 低於門檻（如 `< 20 GB`）且任務無法降階運行，應立即停止並釋放執行階段（`colab stop`），避免下載完模型才 OOM 崩潰並空燒 Compute Units。

### 5.3 Web UI 遠端存取紅線（禁止無驗證公網隧道）

| 存取方式 | 安全性評估 | 規範判定 |
| --- | --- | --- |
| `*.trycloudflare.com` Quick Tunnel + `--enable-cors-header` + 全盤 `drive.mount('/content/drive')` + `ComfyUI-Manager` | **極高風險**：無密碼、無 Access Token，任何取得隨機域名者（或因瀏覽器截圖外洩 URL）皆可操作 Web UI / Manager 並間接觸及整個個人 Google Drive。 | **嚴格禁止** |
| Colab 內建 `serve_kernel_port_as_iframe`／`proxyPort`（已移除棄用之 `serve_kernel_port_as_window`） | **受 Google 帳號 OAuth 保護**：僅限登入同一 Google 帳號的瀏覽器會話存取，不對公網裸露無驗證介面（註：`googlecolab/colabtools` 官方原始碼已將 `serve_kernel_port_as_window` 標示失效棄用並改薦 `iframe`；ComfyUI 於 `iframe` 下之登入、WebSocket 與實際操作相容性本次未實測，須另行驗證）。 | **建議優先評估**（付費正額度合規情境） |
| 透過本機 `colab exec` / `colab download` 無頭批次執行，不開 Web UI | **最小攻擊面**：完全無須對外開埠或掛載全盤 Drive。 | **最推薦路線**（純自動化推論） |
