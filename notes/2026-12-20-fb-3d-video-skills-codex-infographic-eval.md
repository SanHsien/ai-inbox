---
id: "2026-12-20-fb-3d-video-skills-codex-infographic-eval"
title: "Facebook 教學圖卡《在 ChatGPT／Codex 使用 3D 影片製作核心 Skills》評估：Blender Python＋Remotion 工具鏈與授權核實"
source_url: "https://github.com/remotion-dev/skills"
source_urls:
  - "https://github.com/remotion-dev/skills"
source_platform: "Facebook (2 張教學資訊圖)"
author: "未具名（Facebook 圖片直鏈）"
analyzed_at: "2026-12-20"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
source_reviewed_at: "2026-12-20"
source_images: 2
source_replies: 0
source_review_note: "2026-12-20 依使用者提供之兩張 Facebook CDN 圖片連結直接判讀全文（原貼文 URL 與作者未提供）；另透過 gh api 核實圖中唯一 GitHub 連結 remotion-dev/skills 之星數與授權欄位。"
status: archived
cluster: 2
cluster_role: "3D影片Skill圖"
short_title: "3D影片製作Skills圖卡"
tags:
  - 3d-animation
  - blender
  - remotion
  - threejs
  - manim
  - codex
  - agent-skill
---

# Facebook 教學圖卡《在 ChatGPT／Codex 使用 3D 影片製作核心 Skills》評估：Blender Python＋Remotion 工具鏈與授權核實

- **來源形式**：使用者提供之 2 張 Facebook CDN 教學圖卡（原貼文連結與作者未提供；圖中提及唯一倉庫 [`remotion-dev/skills`](https://github.com/remotion-dev/skills)）
- **分析日期**：`2026-12-20`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（概念型入門懶人圖，已核實 `remotion-dev/skills` 存在性與授權提醒，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-19-prompt-case-astra-3d-otter-workflow-distillation-eval.md`](2026-12-19-prompt-case-astra-3d-otter-workflow-distillation-eval.md)（程式化 3D 動畫管線蒸餾 Skill 脈絡）
  - [`notes/2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md`](2026-12-18-leadgenman-10-video-editing-claude-skills-eval.md)（開源影片剪輯與 `HyperFrames`／`ffmpeg-skill` 等 MIT／Apache-2.0 替代方案對照）

---

## 0. 兩張教學圖卡內容摘要

### 0.1 工具矩陣與授權標示
| 工具 | 用途定位 | 圖卡授權標示 | 備註 |
| --- | --- | --- | --- |
| **Blender (Python)** | 3D 建模、骨架、角色動作與渲染 | `GPL`（開源） | 推薦與 Remotion 搭配產出有劇情教學影片 |
| **Three.js / R3F** | 程式化 WebGL 3D 場景與互動 | `MIT`（開源） | 適合瀏覽器端輕量互動 3D |
| **Remotion** | 程式化影片合成、字幕、轉場特效 | **有條件開源（部分商用需付費）** | 大團隊／企業商用須確認官方授權條款 |
| **Manim** | 數學、演算法、科學 3D 教學動畫 | `MIT`（開源） | 適合知識型／科普視覺化 |
| **FFmpeg** | 影片編碼、合成與轉檔（MP4/4K） | `LGPL/GPL`（開源） | 管線最終輸出必備 |
| **Unity / Unreal** | 進階 3D 模擬、遊戲與寫實動畫 | （圖 1 列出、圖 2 授權表未列） | 門檻高，偏重度專案 |

### 0.2 五步製作流程與 Windows 本機部署結構
1. **五步流程**：① 劇本與分鏡設計 → ② 角色與場景設計（AI 生圖／參考）→ ③ 3D 建模與動畫（Blender／Three.js）→ ④ 影片合成與後製（Remotion）→ ⑤ 匯出 MP4/4K（FFmpeg）。
2. **建議 Skill 目錄結構**：於 `.codex/skills/`（或 Windows 下的 `%USERPROFILE%\.agents\skills\`）拆分為 `blender-animation/`、`threejs-animation/`、`remotion/`、`manim-animation/`、`character-animation/`、`3d-video-production/`。
3. **圖示匯入方式**：方法 A 為 ChatGPT `Settings → Skills → + Add → Upload from your computer`；方法 B 為 Codex 執行 `$skill-installer https://github.com/remotion-dev/skills`。

---

## 1. 一手核實與安全提醒

1. **`remotion-dev/skills` 實查（`gh api`）**：倉庫真實存在（`9,846` stars、最近推送 `2026-12-14`），惟 `license` 欄位為 **`null`**（無標準 SPDX 授權標記），實際引用前須人工確認倉庫授權。
2. **採納前安全檢驗**：切勿直接透過 `$skill-installer` 盲裝外部 GitHub 倉庫；應先以 `-c core.hooksPath=NUL -c core.symlinks=false` shallow clone 並執行 `verify_agent_skill_pack_safety.py --pack <目錄>`，完成檢視後再決定是否納入本機 `%USERPROFILE%\.agents\skills\`。
3. **免授權替代參考**：若欲避開 Remotion 商用授權門檻，可優先評估 [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes)（`Apache-2.0`）或 [`kajisho5/ffmpeg-skill`](https://github.com/kajisho5/ffmpeg-skill)（`MIT`）。
