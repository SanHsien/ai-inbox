---
id: "2026-12-14-tokami1919-muse-irodori-cpu-japanese-tts-skill-eval"
title: "SHINO（@tokami1919）《Muse 免 GPU 日語可愛語音 Skill（kyoten-skills／irodori-cpu）》評估：CPU-only Irodori-TTS v5 實作與安檢邊界"
source_url: "https://www.threads.com/@tokami1919/post/Dg3FOVJExZB"
source_urls:
  - "https://www.threads.com/share/BAfROUfWAZ"
  - "https://www.threads.com/@tokami1919/post/Dg3FOVJExZB"
  - "https://www.threads.com/@tokami1919/post/Dg3FPJPE85Y"
  - "https://github.com/shino369/kyoten-skills/blob/main/skills/creative/japanese-tts/SKILL.md"
  - "https://github.com/nyosegawa/irodori-cpu"
source_platform: "Threads (@tokami1919)"
author: "SHINO (@tokami1919)"
analyzed_at: "2026-12-14"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 32
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 32 則／平台顯示 57，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-14 透過未登入瀏覽器完整讀取主貼文（Dg3FOVJExZB，2026-12-13 03:43 +08:00，約 5.2 萬瀏覽、557 讚、55 回覆、960 分享）、1 張 GitHub README 截圖、作者補充串文（Dg3FPJPE85Y）及頂部 10 筆公開留言；受 Threads 登入牆阻擋深層回覆。另已完成 shino369/kyoten-skills（3697aef）與 nyosegawa/irodori-cpu（659f24e）兩座 GitHub 倉庫唯讀 shallow clone 與安全掃描。"
status: archived
cluster: 1
cluster_role: "Muse日語可愛TTS"
short_title: "Muse日語TTS與irodori-cpu"
tags:
  - muse-bot
  - meta-muse
  - tts
  - japanese-tts
  - irodori-cpu
  - speech-cpp
  - agent-skill
  - threads
---

# SHINO（@tokami1919）《Muse 免 GPU 日語可愛語音 Skill（kyoten-skills／irodori-cpu）》評估：CPU-only Irodori-TTS v5 實作與安檢邊界

- **來源串文**：[SHINO Threads 主文（`Dg3FOVJExZB`）](https://www.threads.com/@tokami1919/post/Dg3FOVJExZB)（短網址 `https://www.threads.com/share/BAfROUfWAZ`，`2026-12-13 03:43 +08:00` 發表；約 `5.2 萬` 瀏覽、`557` 讚、`55` 則留言、`64` 轉發、`960` 分享）＋[作者補充連結串（`Dg3FPJPE85Y`）](https://www.threads.com/@tokami1919/post/Dg3FPJPE85Y)
- **連動開源專案**：
  - [`shino369/kyoten-skills`](https://github.com/shino369/kyoten-skills)（`MIT`、`21` stars、`main@3697aef`，目標檔案 `skills/creative/japanese-tts/SKILL.md`）
  - [`nyosegawa/irodori-cpu`](https://github.com/nyosegawa/irodori-cpu)（`Apache-2.0`、`179` stars、`main@659f24e`，CPU-only Irodori-TTS v5 runtime）
- **分析日期**：`2026-12-14`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（純日語 TTS 方案，非中文／台灣華語通用語音替代；已記錄安檢結論與平台邊界，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md`](2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md)（Muse 內建 1,098 種語音僅 6 個中文及台灣口音外部 TTS 替代）
  - [`notes/2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md`](2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md)（[`templates/muse-humanizer-zh-tw-prompt.md`](../templates/muse-humanizer-zh-tw-prompt.md) 台灣華語旁白提示詞）

---

## 0. 原始貼文與留言區核心疑點

SHINO（`@tokami1919`）推薦將 [`shino369/kyoten-skills`](https://github.com/shino369/kyoten-skills) 中的 `skills/creative/japanese-tts/SKILL.md` 交給 Meta Muse，即可在無 GPU 的 Linux 環境透過 `irodori-cpu` 免費合成日語可愛語音。

留言區實作回饋集中於三類問題：
1. **Muse 安全檢查阻擋安裝**：部分使用者回報直接把網址丟給 Muse 會被安全機制拒絕，需人工確認 `SKILL.md` 內容後再手動上傳 `.md` 檔案或審查安裝指令。
2. **語系誤解（非中文／廣東話／英文系統音色）**：多位留言者詢問是否有中文、廣東話或英文可愛語音；實測者 `@tootoolala` 指出 AI 明確回應此 skill 專攻日文語音，不會替換系統原本的中文／英文說話聲音。
3. **短句穩定度 vs 長句飄走**：有實作經驗者反映 TTS 生成時短句較穩、長句語氣容易飄走，這也對應 `SKILL.md` 內針對長文逐句切分與 50 ms `-35 dB` 結尾截斷重試的 QA 機制。

---

## 1. 技術架構與實測規格盤點

### 1.1 `japanese-tts` Skill 結構（`shino369/kyoten-skills@3697aef`）
`skills/creative/japanese-tts/` 內為純 Markdown 知識庫（無可執行程式碼），包含 `SKILL.md`（247 行）與 6 份 `references/`：
- `references/irodori-cpu.md`：無 GPU Linux x86-64 / Muse VM 的 CPU 執行方案。
- `references/irodori.md`：Irodori-TTS v5 / v5-MF 英文 `[tags]`、7 個 scoped tags（如 `<whisper>`）與 v4.1 emoji 控制表。
- `references/drama3ja.md` 與 `drama3ja-tags.md`：高表現力但需 `9.5–21.1 GiB` GPU/統一記憶體的 `Drama-3-Japanese`（Fish Audio）。
- `references/asmr.md` 與 `benchmark.md`：低聲耳語 ASMR 製作流程、逐句切分、native rate 拼接與硬體速度基準。

### 1.2 `irodori-cpu` vs `speech.cpp` 平台與效能邊界
| 項目 | `nyosegawa/irodori-cpu` (`659f24e`) | `nyosegawa/speech.cpp` |
| --- | --- | --- |
| 定位與授權 | 單一 C++17 二進位檔（無 Python / CUDA），`Apache-2.0` | 原生跨平台推論＋OpenAI-style HTTP server |
| 支援模型 | `Irodori-TTS v5-Small`（40 steps）與 `v5-Small-MF`（4 steps，MIT，約 `1.65–1.66 GB` q8_0） | 另支援 `Irodori v4.1`、`Drama-3-Japanese`、`ASR` |
| 目標平台 | **僅 Linux x86-64（`glibc 2.34+`）**；CLI 依賴 `posix_spawnp`、`fcntl.h`，**不支援原生 Windows** | macOS Metal、Windows/Linux Vulkan 或 CPU |
| CPU 效能（Muse VM） | 4 vCPU（受限約 1.5 CPU）下 `v5-Small-MF` 搭配 `--precision int8 --threads 2` 可達約 `1.1–2.5 RTFx`（較 `speech.cpp` CPU 快約 `5.8×`） | 純 CPU 較慢；適合本機有 GPU 或 Apple Silicon 環境 |
| 串流與續寫 | 不支援 HTTP streaming 與 `original_text` 續寫（單次上限 60 s）；靠 `worker` JSON Lines 或 `read-aloud.py` 逐句拼接 | 支援 `speech serve`、`SSE` 串流與 `original_text` 續寫 |

> **關鍵操作限制**：`irodori-tts-v5-mf` 不支援 `--voice-caption`，必須先以 `irodori-tts-v5 --voice none --voice-caption "..."` 生成候選音色並凍結成 `.voice.gguf`，再交由 `v5-mf` 與 `irodori-cpu` 快速發聲；若同時啟用 `.voice.gguf` 與 `--voice-caption` 會回傳 `invalid_argument`。

---

## 2. 唯讀安全檢驗（`verify_agent_skill_pack_safety.py`）

2026-12-14 於隔離暫存區以 `-c core.hooksPath=NUL -c core.symlinks=false` shallow clone 後執行靜態掃描（結束碼皆為 `1`，屬啟發式提示，完成人工覆核）：

| 倉庫 | 掃描摘要 | 人工覆核判定 |
| --- | --- | --- |
| `shino369/kyoten-skills` (`3697aef`) | 85 檔：`FAIL 7`、`REVIEW 1`、`UNSCANNED 5` | 1. `japanese-tts/SKILL.md`（L61、L89）與 `references/irodori-cpu.md`（L34）採「下載至暫存檔 → `less` 檢視 → `sh "$f" --no-modify-path`」教學範例，非自動執行偷渡。<br>2. 同庫另一模組 `hooks/kyoten-voice/` 內含 `tag.js`（L101 讀取 macOS keychain `TYPESAFE_API_KEY`）與 5 個二進位 `.voice.gguf` 音色檔；若僅取用 `japanese-tts` 單一目錄不會觸及該 hook。 |
| `nyosegawa/irodori-cpu` (`659f24e`) | 157 檔：`FAIL 6`、`REVIEW 4`、`UNSCANNED 3` | 1. `README.md`（L44）與 `skills/irodori-cpu/SKILL.md`（L30）寫有 `curl -fsSL .../install.sh \| sh` 遠端直管指令（Muse 內建安全檢查可能因此擋下）；實務上應改先下載檢視再執行，或由原始碼 `cmake` 建置。<br>2. `install.sh` 實作 `v0.1.4+` 具備 `ssh-keygen -Y verify` 驗簽與 `SHA256SUMS` 校驗，但預設會改寫 shell profile（除非帶 `--no-modify-path`）。 |

---

## 3. 對現況的採用評估

1. **為何不採用／不開待辦**：
   - **語言不相容**：Irodori-TTS v5 專精日語語音合成，無法解決中文／台灣華語口播需求。
   - **平台限制**：`irodori-cpu` 僅限 Linux x86-64（專為 Muse 雲端容器等無 GPU Linux VM 設計），無法在原生 Windows 11 執行；若未來真的有本地日語可愛 TTS 需求，應直接評估 Windows Vulkan 版的 `nyosegawa/speech.cpp`，而非 `irodori-cpu`。
2. **可借鏡做法**：`SKILL.md` 針對語音合成品質的兩項工程防線值得參考——以 `50 ms` 尾端 RMS 能量（與峰值相差 `35 dB` 內）自動抓出 Irodori 句子半途截斷問題並換 seed 重試，以及固定 `.voice.gguf` 參考音色檔確保多句語調一致。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 32 則／平台顯示 57，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：不影響原結論。
- 沒有新的實質資訊。
