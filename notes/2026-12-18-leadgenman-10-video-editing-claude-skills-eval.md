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
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4; claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
source_review: partial
revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
revised_at: "2026-12-31"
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

---

## 補充：20 個 AI 影片工具清單（2026-12-31 併入）

- **來源**：[Threads `@joyus22`](https://www.threads.com/@joyus22/post/DhksuOykSU4)（30 秒影片抽看 12 格；讀到作者續文 5 則與網友回覆 24 則）
- **為何併入**：同樣是免費影片工具清單，`HyperFrames` 與 `Rea Video` 也重複。

**清單不完整**：標題與影片都說有 20 個，影片還寫「20 個連結都在貼文裡」，但續文只有 **14 個連結**。其餘 6 個只出現在影片中：Three.js、Blender MCP、Papercraft、C++ 3D Styles、Manim、Animation Skills。

### 本篇原本沒有的工具

2026-12-31 以 GitHub API 查證；只核對公開資料，沒有安裝或試用。

| 工具 | 用途 | 星數 | 授權與注意事項 |
| --- | --- | --- | --- |
| [Popost](https://github.com/PopostAI/popost) | 把熱門影片或圖文改成可編輯專案 | 13,968 | Apache-2.0 加自訂條款；對外提供服務需要商業授權。仿作也要留意原作版權 |
| [Cinecode](https://github.com/sarpstar/cinecode) | 用程式製作短片 | 3,745 | MIT |
| [Explainer Video](https://github.com/doorlessai/explainer-video) | 用 Three.js 製作解說動畫 | 8,189 | MIT；主打仿知名頻道風格，不應直接照抄 |
| [Shorts Studio](https://github.com/fahniazz/shorts-studio-skills) | 3D 直式短片與逐字字幕 | 1,363 | MIT；使用 Remotion，另受其授權限制 |
| [Line Art](https://github.com/JDhruv14/line-art-animation) | 會動的線條插畫 | 1,854 | MIT |
| [Voicebox](https://github.com/jamiepine/voicebox) | 本機語音工作室，可複製聲音 | 64,196 | MIT；複製他人聲音前要取得同意 |
| [ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | 本機產生歌曲 | 8,923 | repo 為 Apache-2.0；模型權重與產出授權未另外查證 |
| [Scarlet](https://github.com/Forward-Future/scarlet) | 用文字指令剪輯，可比較修改前後 | 2,274 | MIT；官方支援 macOS、Windows、Ubuntu |
| [NeonClipping](https://github.com/iamajmeena/neonclipping) | 長片剪成有字幕的短片 | 3,936 | AGPL-3.0；提供 Windows 安裝檔，官方稱支援 52 種字幕語言 |

ComfyUI、Remotion 與 FFmpeg 是既有的常用工具，不重複介紹。Remotion 對員工超過 3 人的營利組織[需要公司授權](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)，不能只寫「免費」。

### 留言補充

- 收藏 20 個工具不難，難的是讓腳本、配音、剪輯與縮圖每週都能穩定完成。
- 有人用過 Remotion，仍覺得 AI 不太懂動態影片；沒有附案例。
- 建議先輸出 30 秒測試，檢查字幕偏移與聲音不同步。

**處置**：維持歸檔，不新增任務，也不整套安裝。日後真的需要剪口白影片時，優先評估 Scarlet；要把長片剪成短片時，再評估 NeonClipping 的繁中字幕品質與 AGPL 限制。
