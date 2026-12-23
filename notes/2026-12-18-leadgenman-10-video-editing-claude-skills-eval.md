---
id: "2026-12-18-leadgenman-10-video-editing-claude-skills-eval"
title: "Manthan Patel（@leadgenman）《10 個免費影片剪輯 Claude Code Skills 清單》核實：星數／授權／活躍度實查與選型對照"
source_url: "https://www.threads.com/@leadgenman/post/DhAc1p8CHel"
source_urls:
  - "https://www.threads.com/share/ITpEbxBFg"
  - "https://www.threads.com/@leadgenman/post/DhAc1p8CHel"
  - "https://www.threads.com/@leadgenman/post/DhBAR1JiPLG"
  - "https://www.threads.com/@leadgenman/post/DhBAZujCANs"
  - "https://github.com/heygen-com/hyperframes"
  - "https://github.com/OpenMontageInc/OpenMontage"
  - "https://github.com/browser-use/video-use"
  - "https://github.com/lemomo-ai/lemo-opuscar"
  - "https://github.com/Vincentwei1021/video-shotcraft"
  - "https://github.com/latent-spaces/brag"
  - "https://github.com/zhouxiaoka/autoclip"
  - "https://github.com/nexu-io/openmotion"
  - "https://github.com/JuneYaooo/rea-video"
  - "https://github.com/kajisho5/ffmpeg-skill"
source_platform: "Threads (@leadgenman)"
author: "Manthan Patel | Lead Gen Man (@leadgenman)"
analyzed_at: "2026-12-18"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-23"
source_reviewed_at: "2026-12-23"
source_images: 1
source_replies: 50
source_review_note: "2026-12-23 以登入狀態補讀留言，累計讀到 50 則／平台顯示 115，其餘頁面未顯示或計數含未載入的子回覆。先前紀錄：2026-12-18 透過未登入瀏覽器完整讀取主貼文（DhAc1p8CHel，2026-12-16 19:02 +08:00，46 萬瀏覽、4,206 讚、91 留言、548 轉發、1,504 分享）、附圖表格、作者補充 10 座 GitHub 倉庫之兩則串文（DhBAR1JiPLG、DhBAZujCANs）及頂部公開回覆；並透過 gh api 逐一核實全部 10 座倉庫之星數、授權與最後推送日期（本輪僅核對 metadata，若未來實際採納任一款須另行 shallow clone 與執行 verify_agent_skill_pack_safety.py）。"
status: archived
cluster: 2
cluster_role: "10大AI剪輯清單"
short_title: "10大AI剪輯Skill實查"
tags:
  - video-editing
  - claude-code
  - agent-skill
  - ffmpeg
  - autoclip
  - rea-video
  - hyperframes
  - threads
---

# Manthan Patel（@leadgenman）《10 個免費影片剪輯 Claude Code Skills 清單》核實：星數／授權／活躍度實查與選型對照

- **來源串文**：[Manthan Patel Threads 主文（`DhAc1p8CHel`）](https://www.threads.com/@leadgenman/post/DhAc1p8CHel)（短網址 `https://www.threads.com/share/ITpEbxBFg`，`2026-12-16 19:02 +08:00` 發表；`46 萬` 瀏覽、`4,206` 讚、`91` 則留言、`548` 轉發、`1,504` 分享）＋[連結 1–5（`DhBAR1JiPLG`）](https://www.threads.com/@leadgenman/post/DhBAR1JiPLG)＋[連結 6–10（`DhBAZujCANs`）](https://www.threads.com/@leadgenman/post/DhBAZujCANs)
- **分析日期**：`2026-12-18`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（清單匯總型貼文；10 座倉庫真實性已透過 `gh api` 逐一核實，部分重點工具已於既有筆記深入評估，不重複開單）
- **相關交叉參照**：
  - [`notes/2026-12-05-robonuggets-rea-video-shot-forensics-eval.md`](2026-12-05-robonuggets-rea-video-shot-forensics-eval.md)（`JuneYaooo/rea-video` 逐鏡頭拆解與 Python 依賴實查）
  - [`notes/2026-12-05-laeshaai-8-repos-long-video-to-shorts-eval.md`](2026-12-05-laeshaai-8-repos-long-video-to-shorts-eval.md)（`zhouxiaoka/autoclip` 與長片轉短影音工具群評估）
  - [`notes/2026-11-29-agent-video-edit-and-design-md-eval.md`](2026-11-29-agent-video-edit-and-design-md-eval.md)（代理影片剪輯與 `DESIGN.md`/`VIDEO.md` 脈絡）

---

## 0. 10 座 GitHub 倉庫真實 Metadata 核查（`2026-12-18` `gh api` 實查）

貼文宣稱之星數與實際 `gh api` 查詢結果完全吻合（無幽靈倉庫或組織總星數灌水），惟授權條款與最近活躍度差異顯著：

| # | 名稱與倉庫 | 實測星數 | 授權（SPDX） | 最後推送（UTC） | 定位與重點備註 |
| --- | --- | --- | --- | --- | --- |
| 1 | [`heygen-com/hyperframes`](https://github.com/heygen-com/hyperframes) | `109,867` | `Apache-2.0` | `2026-12-18` | HeyGen 開源：寫 HTML 渲染 MP4，編修素材或重製影片（支援 Claude Code / Codex / Studio app）。 |
| 2 | [`OpenMontageInc/OpenMontage`](https://github.com/OpenMontageInc/OpenMontage) | `89,419` | **`AGPL-3.0`** | `2026-12-17` | Prompt 生成完整影片（腳本／動畫／配音／剪輯）；**注意 `AGPL-3.0` 傳染性授權限制**。 |
| 3 | [`browser-use/video-use`](https://github.com/browser-use/video-use) | `32,502` | `MIT` | `2026-10-08` | 去除口語贅字與剪輯；近兩個月未更新。 |
| 4 | [`lemomo-ai/lemo-opuscar`](https://github.com/lemomo-ai/lemo-opuscar) | `30,740` | **`NOASSERTION`** | `2026-11-26` | 99 種純程式碼寫片風格 Prompt 工具箱；**未掛標準 SPDX 授權檔，商用前須人工確認授權**。 |
| 5 | [`Vincentwei1021/video-shotcraft`](https://github.com/Vincentwei1021/video-shotcraft) | `27,776` | `Apache-2.0` | `2026-12-17` | 基於 Remotion 的產品宣傳片 skill（124 鏡頭卡、150 動態預覽、節拍對齊、支援匯出剪映 JianYing）。 |
| 6 | [`latent-spaces/brag`](https://github.com/latent-spaces/brag) | `24,451` | `MIT` | `2026-12-16` | 一鍵把剛開發完的專案轉成產品發布短片（launch video）。 |
| 7 | [`zhouxiaoka/autoclip`](https://github.com/zhouxiaoka/autoclip) | `24,473` | `MIT` | `2026-12-18` | 本地優先 AI 切片與 MCP server（對標 OpusClip，輸出適配 Reels/Shorts/TikTok）。 |
| 8 | [`nexu-io/openmotion`](https://github.com/nexu-io/openmotion) | `20,248` | `Apache-2.0` | `2026-12-18` | 將參考影片轉成可編輯動態圖形（含 300+ `Motion.md` 指南，支援 22 種代理）。 |
| 9 | [`JuneYaooo/rea-video`](https://github.com/JuneYaooo/rea-video) | `20,039` | `Apache-2.0` | `2026-12-17` | 逐鏡頭逆向拆解影片（實拍／AI／程式）並輸出 `VIDEO.md` 格式（已有專文實測）。 |
| 10 | [`kajisho5/ffmpeg-skill`](https://github.com/kajisho5/ffmpeg-skill) | `17,597` | `MIT` | `2026-12-18` | 41 項本地 FFmpeg 工具＋機器可讀契約＋MCP server（剪輯、字幕、重構圖、響度、平台匯出；免雲端免 API key）。 |

---

## 1. 選型與導入紀律（對照留言區共識）

1. **避免「收藏 10 個、實裝 0 個」清單陷阱**：高讚留言（`@trulyammar`、`@ataimedia`）與本庫選型原則一致——先選 1 款最貼近日常痛點的（例如純本地工程控制優先考慮 `kajisho5/ffmpeg-skill` 或 `heygen-com/hyperframes`），用一支 `30` 秒真實素材對比人工剪輯實測，再決定是否整合。
2. **部分專案為獨立工具而非純 Skill**：如 `@meta.ai` 回覆提醒，清單內含完整桌面／CLI／MCP 專案，並非全都只是單純 `SKILL.md`；**任何一款在實際安裝或執行前，仍須單獨完成 shallow clone 與 `verify_agent_skill_pack_safety.py --pack` 安檢**。

## 補讀紀錄（2026-12-23）

- 範圍：以登入狀態補讀留言，累計讀到 50 則／平台顯示 115，其餘頁面未顯示或計數含未載入的子回覆。
- 影響：補強原結論，未推翻。
- @eggqing0717 踩坑：用 ffmpeg + libass 燒直式字幕時，預設底部置中位置會壓到臉，需自行設定對齊與邊距；並要代理完成前先 ffprobe 檢查輸出
- @amorover1119 指出高星 Skill 仍會因底層工具改 CLI 而失效，應看提交活躍度與失敗模式
- 以上留言內容為個人說法，未另行查證。
