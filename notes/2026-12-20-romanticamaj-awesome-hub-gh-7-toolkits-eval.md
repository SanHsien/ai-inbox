---
id: "2026-12-20-romanticamaj-awesome-hub-gh-7-toolkits-eval"
title: "Gary Hsieh（@romanticamaj）《awesome-hub-gh 雙語機器可讀 AI 工具索引家族（7 子表／378 工具）》評估：Schema v3 JSON 查詢與安全檢驗邊界"
source_url: "https://github.com/romanticamaj/awesome-hub-gh"
source_urls:
  - "https://github.com/romanticamaj/awesome-hub-gh"
  - "https://github.com/romanticamaj/awesome-ui-motion-skills"
  - "https://github.com/romanticamaj/awesome-video-toolkit"
  - "https://github.com/romanticamaj/awesome-music-gen-toolkit"
  - "https://github.com/romanticamaj/awesome-voice-toolkit"
  - "https://github.com/romanticamaj/awesome-image-gen-toolkit"
  - "https://github.com/romanticamaj/awesome-agent-toolkit"
  - "https://github.com/romanticamaj/awesome-audio-dev-toolkit"
source_platform: "GitHub (romanticamaj)"
author: "Gary Hsieh (@romanticamaj)"
analyzed_at: "2026-12-20"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-20"
source_images: 0
source_replies: 0
source_review_note: "2026-12-20 依使用者提供之 8 座 GitHub 倉庫清單完成全部 gh api metadata 核實，並對總索引 romanticamaj/awesome-hub-gh（main@73da2c6）完成唯讀 shallow clone、目錄／README／JSON API 結構檢閱與安全掃描（EXIT=0）。"
status: archived
cluster: 3
cluster_role: "Awesome7工具庫"
short_title: "AwesomeHub7領域工具索引"
tags:
  - awesome-list
  - json-schema
  - open-source
  - agent-skills
  - video-editing
  - voice-ai
  - image-gen
  - music-gen
---

# Gary Hsieh（@romanticamaj）《awesome-hub-gh 雙語機器可讀 AI 工具索引家族（7 子表／378 工具）》評估：Schema v3 JSON 查詢與安全檢驗邊界

- **總索引入口**：[`romanticamaj/awesome-hub-gh`](https://github.com/romanticamaj/awesome-hub-gh)（`CC0-1.0`、`main@73da2c6`）
- **分析日期**：`2026-12-20`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（高品質長期參考目錄，無須另建改造任務；未來按任務選型時直接查閱其 `api/tools.json`／`api/by-task.json`）

---

## 0. 八座倉庫一手核實總表（`2026-12-20` `gh api` 實查）

全數倉庫皆真實存在、統一採 **`CC0-1.0`** 公眾領域授權，並於 `2026-12-17` 同步推送更新（註：README 標示內含 `378` 個去重後工具）：

| 倉庫 | 星數 | Forks | 授權 | 子表工具數（README） | 涵蓋任務範圍 |
| --- | --: | --: | --- | --: | --- |
| [`awesome-hub-gh`](https://github.com/romanticamaj/awesome-hub-gh) | `22` | `3` | `CC0-1.0` | 總索引（378） | 跨領域入口、`api/tools.json`、`api/by-task.json`、`schema/v3/tools.schema.json` |
| [`awesome-ui-motion-skills`](https://github.com/romanticamaj/awesome-ui-motion-skills) | `18` | `3` | `CC0-1.0` | `64` | 網站動效、Lottie、Shader、3D Web、Design System、反 AI 罐頭設計 |
| [`awesome-video-toolkit`](https://github.com/romanticamaj/awesome-video-toolkit) | `16` | `2` | `CC0-1.0` | `114` | 剪輯、上字幕、Motion Graphics、AI 生成影片、超分、批量產片 |
| [`awesome-music-gen-toolkit`](https://github.com/romanticamaj/awesome-music-gen-toolkit) | `8` | `2` | `CC0-1.0` | `29` | 文生音樂、歌聲合成、分軌、轉譜、MIDI、混音母帶 |
| [`awesome-voice-toolkit`](https://github.com/romanticamaj/awesome-voice-toolkit) | `6` | `2` | `CC0-1.0` | `57` | TTS、聲音克隆、語音轉換、ASR、降噪、即時語音 Agent |
| [`awesome-image-gen-toolkit`](https://github.com/romanticamaj/awesome-image-gen-toolkit) | `8` | `2` | `CC0-1.0` | `27` | 擴散生圖、ControlNet、ComfyUI workflow、LoRA 訓練與修圖 |
| [`awesome-agent-toolkit`](https://github.com/romanticamaj/awesome-agent-toolkit) | `8` | `3` | `CC0-1.0` | `116` | Coding Agent、Harness、多代理編排、Memory、Sandbox、Eval、協定 |
| [`awesome-audio-dev-toolkit`](https://github.com/romanticamaj/awesome-audio-dev-toolkit) | `8` | `3` | `CC0-1.0` | `16` | DAW、DSP 效果器、合成器、JUCE／Web Audio plugin 框架 |

---

## 1. 工程亮點與機器可讀設計

1. **按任務索引（Task-Indexed）＋中英雙語（EN / 繁中）**：同時提供 `README.md`、`README.zh-TW.md` 與統一的 JSON Schema v3（`schema/v3/tools.schema.json`）。
2. **每週 API 刷新＋人工審核＋生命週期管理**：星數、最後推送、授權與封存狀態取自 GitHub API 並標註 `candidate → listed → watch → deprecated → removed` 狀態，降低連結腐化。
3. **免爬蟲直接查詢（`api/tools.json`、`api/by-task.json`）**：

```bash
# 例：查詢具 skills 或 MCP 支援的 agent-ready 工具
curl -sL https://raw.githubusercontent.com/romanticamaj/awesome-hub-gh/main/api/tools.json \
  | jq -r '.tools[] | select(.agent.skills or .agent.mcp) | .name'
```

---

## 2. 唯讀安全掃描與採納守則

- **`awesome-hub-gh`（`73da2c6`）安全掃描**：執行 `verify_agent_skill_pack_safety.py --pack` 共掃描 `26` 個檔案，**`FAIL 0`、`REVIEW 1`（`.git/hooks/pre-receive.sample`）、未掃描 `0` 個（`EXIT=0`，`[PASS]`）**，內容為純索引資料與 Schema，非常乾淨。
- **使用邊界**：索引本身僅協助快速選型與過濾授權；**任何由該清單挑出、準備實際安裝或執行的第三方工具／Skill，仍須各自單獨進行 shallow clone、確認其自身授權（`CC0-1.0` 僅涵蓋清單資料本身），並通過 `verify_agent_skill_pack_safety.py --pack` 安檢**。
