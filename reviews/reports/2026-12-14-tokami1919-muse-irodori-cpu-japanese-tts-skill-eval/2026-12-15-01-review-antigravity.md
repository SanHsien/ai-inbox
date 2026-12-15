# 獨立審查報告：2026-12-14-tokami1919-muse-irodori-cpu-japanese-tts-skill-eval

- reviewer: antigravity/gemini-4-carbon-high@e15f188d-a876-4897-b871-dcdcb7959713
- content_sha256: d3983124b7616b6799023961bcd512f31597724436b2b3d0669795933b116966
- role: review；lane: antigravity；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-15
- verdict: pass；corrections: 0；source_review: partial（作者聲明 partial）
- source_ref: agent-relay task 20261215T130436435Z-9d4922 / reply 20261215T133357885Z-77b499

---
結論：`pass`（0 項 Blocking）。依 `tools/review_ledger.py` 算法實算內容雜湊為 `d3983124b7616b6799023961bcd512f31597724436b2b3d0669795933b116966`，與派工指定值相符；審查期間未修改 repo 任何檔案。

1. **原始資料讀完度（範圍 `source`）：不在本次範圍**
   - 本次範圍不含 `source`，未重讀 Threads 貼文截圖與留言，`source_review` 保留作者聲明 `partial`。

2. **事實查核（範圍 `facts`）：通過**
   - **`shino369/kyoten-skills`**：核對 [`shino369/kyoten-skills`](https://github.com/shino369/kyoten-skills)，確為 `MIT` 授權之純 Markdown 技能指引集，`skills/creative/japanese-tts/` 針對無 GPU 環境與本地環境分別串接 `irodori-cpu` 與 `speech.cpp` 進行日語語音合成。
   - **`nyosegawa/irodori-cpu` 與 `Irodori-TTS v5`**：核對 [`nyosegawa/irodori-cpu`](https://github.com/nyosegawa/irodori-cpu) 官方 README 與 [`Aratako/Irodori-TTS`](https://huggingface.co/Aratako)，`irodori-cpu` 原始碼確為 `Apache-2.0` 授權、C++17／CMake 單一二進位檔（免 Python／CUDA），轉換後模型權重（`v5-Small` 40 步 Rectified Flow 與 `v5-Small-MF` 4 步 MeanFlow 蒸餾版，約 1.7 GB）為 `MIT` 授權；僅支援 x86-64 Linux（`glibc 2.34+`），不支援串流、不支援前文續寫、單次請求上限 60 秒，並與 `speech.cpp` 共用 worker JSON Lines 協定與 `.voice.gguf` 音色檔；`install.sh` 預設會寫入 shell 啟動檔，加 `--no-modify-path` 可略過；`v5-Small-MF` 不支援 `--voice-caption` 文字設計音色，且同時傳入 `.voice.gguf` 與 `--voice-caption` 會觸發 `invalid_argument` 錯誤。
   - **`nyosegawa/speech.cpp` 與交叉參照**：核對 [`nyosegawa/speech.cpp`](https://github.com/nyosegawa/speech.cpp)，確支援 macOS Metal、Windows／Linux Vulkan 與 CPU、OpenAI 相容伺服器、`Irodori-TTS`、`Drama-3-Japanese` 及 ASR；交叉參照之 `notes/2026-12-14-luckyday-films-muse-tts-1098-voices-taiwan-accent-eval.md` 與 `notes/2026-12-13-maintainer-muse-mail-scenarios-humanizer-eval.md` 均存在且內容吻合。
   - **Minor**：(1) 第 1.1 節將 `Drama-3-Japanese` 簡標為 `Fish Audio`，更精確而言 [`Aratako/Drama-3-Japanese`](https://huggingface.co/Aratako/Drama-3-Japanese) 是基於 Fish Audio Drama 3 架構之日語微調版（`9.5–21.1 GiB` 對應量化 GGUF 檔體積區間，實際推論 VRAM 略高）；(2) 第 1.2 節 Muse VM 限流環境之 `1.1–2.5 RTFx`（快約 `5.8×`）出自技能包基準說明，而 `irodori-cpu` 官方 README 於 4-vCPU AMD EPYC 記載為 `2.7x`（`--precision int8` 達 `7.7x`，約快 7 倍）。本篇已歸檔且無衍生任務，均屬 Minor 細節。

3. **證據分級（範圍 `evidence`）：通過**
   - **一手來源已確認**：`kyoten-skills`、`irodori-cpu`、`speech.cpp` 與 `Irodori-TTS` 之授權結構、Linux `glibc 2.34+` 平台限制、40 步 vs 4 步 MeanFlow 與 `--voice-caption`／`invalid_argument` 參數互斥限制、`install.sh --no-modify-path` 行為。
   - **二手來源（已明確歸屬）**：留言區有關 Muse 安全阻擋、非中英粵系統語音替代及長句穩定度回饋皆明確歸屬使用者實測。
   - **時間點快照／未獨立重跑**：固定 commit（`3697aef`、`659f24e`）之行號、當日星數與本機 `verify_agent_skill_pack_safety.py --pack` 掃描統計屬 2026-12-14 唯讀檢閱紀錄，已明列啟發式掃描與人工覆核邊界。

4. **已完成任務的產出檔（範圍 `task_impact`）：通過**
   - 本篇為 `archived` 已歸檔筆記，無開立任何待辦任務，亦無關聯產出檔受影響。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 0,
  "scope": [
    "facts",
    "evidence",
    "task_impact"
  ],
  "findings": [],
  "task_impact": []
}
```
