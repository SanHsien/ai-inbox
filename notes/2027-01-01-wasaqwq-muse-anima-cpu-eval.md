---
id: "2027-01-01-wasaqwq-muse-anima-cpu-eval"
title: "anima-cpu（Muse VM 無 GPU 動漫生圖）：低記憶體補丁架構、授權差異與供應鏈風險評估"
source_url: "https://www.threads.com/@wasaqwq/post/Dhh9sz2GNeh"
source_platform: "Threads (@wasaqwq) / GitHub"
author: "@wasaqwq 轉介 / Hirota Kamimoto (sepiablue-ai)"
analyzed_at: "2027-01-01"
analyzed_by: "Antigravity"
written_by: "antigravity/gemini-helium-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 3
cluster_role: "CPU生圖與安裝風險"
short_title: "anima-cpu低記憶體生圖"
source_review: partial
source_review_note: "Threads 標示 70 則留言，未登入狀態可見 36 則（含作者 7 則回覆）；其餘留言未載入。主貼文、GitHub 預覽卡、作者安裝截圖、Bilibili 預覽卡皆已檢視，Bilibili 教學連結（https://b23.tv/WO3n8c8）未開啟。核心開源 repo sepiablue-ai/anima-cpu 的 README.md、install.sh、SKILL.md、convert_lora.py、LICENSE 與 GitHub Release API 雜湊皆已實讀核對。"
source_reviewed_at: "2027-01-01"
source_images: 1
source_replies: 36
tags:
  - muse
  - anima-cpu
  - stable-diffusion-cpp
  - cpu-inference
  - supply-chain-security
  - license-audit
  - threads
---

# anima-cpu（Muse VM 無 GPU 動漫生圖）：低記憶體補丁架構、授權差異與供應鏈風險評估

- **來源貼文**：[Threads `@wasaqwq`](https://www.threads.com/@wasaqwq/post/Dhh9sz2GNeh)（原始分享短鏈：`https://www.threads.com/share/G8I-60yGb`）
- **核心開源 Repo**：[sepiablue-ai/anima-cpu](https://github.com/sepiablue-ai/anima-cpu)（`v1.5`，MIT，建立 `2026-12-13`，最近推送 `2026-12-31`，2027-01-01 查為 `301` stars / `27` forks / `4` open issues）
- **開發者**：`Hirota Kamimoto`（[`sepiablue-ai`](https://github.com/sepiablue-ai)，Japan，個人部落格 `https://note.com/sepiablue`）
- **分析日期**：`2027-01-01`
- **當前狀態**：`🗄️ 已歸檔（純技術架構與風險評估，不安裝至本機、不開新 repo、不新增待辦）`
- **相關筆記**：[Muse 日語 TTS 與 irodori-cpu](2026-12-14-tokami1919-muse-irodori-cpu-japanese-tts-skill-eval.md)、[Muse 接管 Colab 與 MiniMax H3](2026-12-14-ian09270927-muse-colab-minimax-h3-video-eval.md)

## 結論

**專案本體工程品質高，但不裝進 Windows 本機，也不採信貼文「無審查穩定可用」說法。**

[sepiablue-ai/anima-cpu](https://github.com/sepiablue-ai/anima-cpu) 是針對 CPU-only、可用記憶體約 1.1 GB 的 Linux x86_64 VM（如 Muse VM）做的 `stable-diffusion.cpp` 補丁與冪等安裝打包；授權為混合（腳本 MIT，但核心權重非商用），且 `SKILL.md` 每次生圖前自動 `git pull --ff-only && bash install.sh` 存在上游腳本信任風險。對有獨顯的 Windows 11 本機，直接用 ComfyUI 即可；本篇僅保留其低記憶體推論與冪等安裝做法作為參考。

---

## 0. 原始資料盤點

- **主貼文**（`2026-12-29`，`10 萬次瀏覽`／`679` 讚／`70` 則留言／`1,805` 分享）：僅 4 行文字，貼出 `https://github.com/sepiablue-ai/anima-cpu`，宣稱 Muse 裝上後支援 LoRA 與「無審查動漫圖」。無上傳圖片，附 1 張 GitHub OG 預覽卡。
- **作者圖片（1 張）**：作者回覆 `DhidAoiku8d` 附 Muse 手機介面截圖，顯示直接貼 URL 請 Muse 安裝後，Muse 檢查 `install.sh`（僅寫入 `~/anima/`、下載 5 個來源並驗 SHA-256、免 `sudo`），最終回報安裝於 `~/anima/` 共 `2.0GB`。
- **作者留言補充（可見 7 則）**：
  - `DhjPIdIkh3L`：坦言「出圖不好看」，建議讓 Muse 學 Anima Turbo 提示詞與繪師標籤，附 Bilibili 教學連結 `https://b23.tv/WO3n8c8`（未開啟）與預覽卡。
  - `DhjPXZ-kjbr` / `DhkpTBCGGId`：提醒須指定用 `anima-cpu` 跑、底線是成年人；也承認當天很多人突然被 Muse 卡住。
  - `DhjPcyzErq0` / `DhjRwa3Ei9S`：說明 Muse 電腦無顯卡所以用 CPU 跑；自己在本機仍是用 ComfyUI + 顯卡，這個「純當給繆斯的玩具而已」。
- **網友留言重點（可見 36 / 70 則）**：
  - 畫質：`@z.ting04` 回報「試過可以跑，但跑出來的圖一言難盡」。
  - 審查限制：`@bruceleeisnothere`、`@heikancheng`、`@s55d55a55` 回報被 Muse 擋下或測完一張後遭限制。
  - 資安提問與 `@meta.ai` 查證：`@meta.ai` 對日本開發者、MIT、約 2GB 下載與 SHA-256 的說法與 GitHub 相符；但對 `@wesker14` 與 `@darmojo_lintang` **誤稱這是 Claude Code 外掛**，甚至捏造原 PO 寫的是 `"Claude"` 而非 `Muse`（確認為幻覺，不採信）。
- **對分析的影響**：撇除貼文「繞過審查」行銷角度，改以 GitHub 原始碼實讀評估其實作價值、授權邊界與供應鏈風險。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who**：`Hirota Kamimoto`（`sepiablue-ai`，日本 OSS 開發者，另專注低 VRAM ComfyUI / MiniMax H3 加速工具）。
- **What**：`anima-cpu` `v1.5` — Agent skill（`SKILL.md`）+ 冪等安裝腳本（`install.sh`）+ 11 個 `stable-diffusion.cpp` / GGML C++ 補丁 + 純 stdlib LoRA 鍵名轉換器（`tools/convert_lora.py`）+ 內建 WebUI（`webui/`）。
- **Why**：在無 GPU、可用記憶體僅約 `1.1 GB` 的 Linux x86_64 共享 CPU VM（如 Muse VM）上，執行 Anima Turbo 動漫圖生成、LoRA 套用與免 LoRA 參考圖鎖角色（SnapRef v3）。
- **How（架構與元件）**：

```text
Agent (Muse VM, Linux x86_64, ~1.1GB 可用 RAM, 無 GPU)
  |
  +-- skills/anima-cpu/SKILL.md  (每次執行 git pull --ff-only && bash install.sh)
  |
  +-- bin-lowmem/sd-cli  (release anima-lowmem-8, 39.2 MB, 11 個 C++/GGML patches)
  |     * digest 與 GitHub API 核對一致: 71f2bc76...558151
  |     * 依 MemAvailable 串流權重；分帶解碼 VAE（免 --vae-tiling）
  |     * AVX-512 VNNI / AVX-VNNI 融合計算（README 宣稱位元級一致）
  |
  +-- 模型組（基礎 4 檔共約 2.04 GB，免 sudo 裝於 ~/anima/）
  |     * anima-q4.gguf    (1,384,407,168 B) — vanes430/Anima-Turbo-V1.1-GGUF（第三方量化）
  |     * qwen3-q4.gguf    (  383,270,080 B) — mradermacher/Qwen3-0.6B-Base-GGUF
  |     * vae.safetensors  (  253,806,246 B) — Comfy-Org/Qwen-Image
  |     * taew.safetensors (   22,642,902 B) — madebyollin/taehv
  |     * [選配 --snapref] snapref_v3.safetensors (763,737,160 B) — 0ppxnhximxr/snapref-v3
  |     * [--fast 2x 放大] steppe-wan21.safetensors (39,064,216 B) — TensorForger/Steppe-Wan2.1
  |
  +-- tools/convert_lora.py  (純 Python stdlib，sd-scripts/ComfyUI 轉 sd.cpp 鍵名)
  +-- webui/                 (v1.4+ 瀏覽器介面，含 webui/tests/test_webui.py)
```

- **When & Where**：僅支援 **Linux x86_64**（`install.sh` 硬擋非 Linux / 非 x86_64），Windows 11 原生不能執行，需 WSL2。
- **Key Metrics / Numbers（來源：官方 `README.md` 實測值）**：
  - Muse VM（AMD EPYC 9D25 / `zen4`，`-t 2`，4 steps）：`512×512` 約 `1分16秒`（低記憶體時 `1分32秒`）。
  - `832×1216` 兩階段 vs `--fast`（Steppe 20M 1-step 放大 + 小臉偵測重繪，2026-12-31 各測 1 次）：t2i `127.6s → 77.7s`（-39%）；LoRA `126.6s → 79.6s`（-37%）；SnapRef `154.7s → 95.8s`（-38%）；全身含 1 次臉部重繪 `114.5s → 92.1s`（-20%）。
  - VAE 分帶解碼峰值記憶體：`512×512` `624 → 205 MiB`、`832×1216` `2316 → 477 MiB`。
  - CPU 指令集無損加速：Muse（AVX-512 VNNI）`832×1216` 縮短 23–27%；Core i3-12100F（AVX-VNNI）`90.3s → 59.0s`。
  - `tools/convert_lora.py` 轉換 132 MB LoRA 峰值記憶體：`142 → 17 MB`。

---

## 2. 授權與資安查證

| 項目 | 查證結果（一手來源） |
|---|---|
| `sepiablue-ai/anima-cpu` 腳本與文件 | **MIT License** |
| `sd-cli`（`anima-lowmem-8`）二進位雜湊 | `install.sh` 的 `SD_SHA` 與 GitHub Release API `digest` 完全一致：`71f2bc7687f1d96bf66d7c7ea7bb9e8587046d54e66259464f146c726f558151`（`39,209,179` bytes，含 MIT fork 與 Apache-2.0 SnapRef 移植宣告） |
| `anima-q4.gguf` 與 `snapref_v3.safetensors` | **CircleStone Labs Non-Commercial License**（模型與 LoRA 衍生品限非商用；README 註明生成圖可商用，實際須以官方模型卡與授權原文為準）；且 `anima-q4.gguf` 為第三方量化版 |
| `steppe-wan21.safetensors` 與臉部偵測模型 | MIT License |
| `install.sh` 下載安全性 | `.part` 斷點續傳、校驗檔案大小與 `sha256sum` 後才 `mv` 覆蓋、免 `sudo`、`ldd` 缺庫檢查（如 `libgomp1`）、支援離線 `assets/` |
| **供應鏈風險** | `skills/anima-cpu/SKILL.md` 要求每次生圖前自動執行 `git pull -q --ff-only && bash install.sh`；即便下載物有 SHA-256，**`install.sh` 本身會自動隨上游 `main` 更新並執行**。自管環境若要試用，應鎖定 commit/tag 並先人工審讀腳本 |
| 平台審查與帳號風險 | Threads 多名網友回報仍會被 Muse 擋下或限制帳號，不得將本工具視為繞過平台政策的穩定手段 |

---

## 3. 啟發與適用性評估

- **值得借鑑的工程模式**：
  - `install.sh` 的冪等安裝設計（`.part` 暫存、size + SHA-256 原子替換、離線 `assets/` 支援、`ldd` 預檢、`.sd-tag` 版號標記）。
  - `tools/convert_lora.py` 的低記憶體純 stdlib `safetensors` 鍵名轉換與 `--auto` 指紋快取設計。
  - `patches/` 針對受限記憶體環境做的 VAE 分帶解碼、權重磁碟串流與 AVX-VNNI / AVX-512 VNNI 融合計算。
- **不採納的部分**：
  - 不安裝到 Windows 11 本機（僅支援 Linux x86_64，本機有獨顯時直接用 ComfyUI 更合適）。
  - 不照抄 `SKILL.md` 每次自動 `git pull && bash install.sh` 的遠端更新執行模式。
  - 不以本專案作為繞過平台審查的用途。

---

## 4. 待辦事項

無（純技術架構與風險評估筆記，依規範設為 `status: archived`）。
