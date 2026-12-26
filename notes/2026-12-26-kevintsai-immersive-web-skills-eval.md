---
id: "2026-12-26-kevintsai-immersive-web-skills-eval"
title: "凱文大叔《immersive-web-skills》沉浸式網頁技能包評估：純文件安全掃描、捲動防禦閘門與視覺風格落差"
source_url: "https://www.facebook.com/permalink.php?story_fbid=pfbid02EgeeRQhd7jTna4dHy7jRsDqGJ5hcMtpxqmibu14xiss63zzzoEcVyRj7FDAEqjjAl&id=61564137718583"
source_urls:
  - "https://www.facebook.com/permalink.php?story_fbid=pfbid02EgeeRQhd7jTna4dHy7jRsDqGJ5hcMtpxqmibu14xiss63zzzoEcVyRj7FDAEqjjAl&id=61564137718583"
  - "https://www.facebook.com/story.php?story_fbid=122232028112471257&id=61564137718583"
  - "https://github.com/kevintsai1202/immersive-web-skills"
  - "https://github.com/greensock/gsap-skills"
  - "https://aicut.mov/"
  - "https://subtutor.aicut.mov/"
source_platform: "Facebook (凱文大叔教你寫程式) / GitHub"
author: "凱文大叔教你寫程式 (@kevintsai1202)"
analyzed_at: "2026-12-26"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-helium-xhigh@a46734fa-e0da-46a0-9cb3-30feaafd211b"
source_review: partial
source_reviewed_at: "2026-12-26"
source_images: 0
source_replies: 1
source_review_note: "2026-12-26 透過已登入瀏覽器完整讀取主貼文（122232028112471257，顯示日期 12月2日下午3:31，依倉庫建置日判定為 2026-12-02；5 讚／1 留言／1 分享）、1/1 則作者留言與 4 支內嵌影片之預覽縮圖（未逐幀播放影片全文，故標 partial）。另直連核對 aicut.mov 與 subtutor.aicut.mov（皆 HTTP 200）、查詢 greensock/gsap-skills GitHub API，並對 kevintsai1202/immersive-web-skills@d519fc2 執行淺層 clone、verify_agent_skill_pack_safety.py 靜態掃描、檢閱 README.zh-TW.md / SKILL.md / 4 份參考檔（scroll-data-charts.md 未讀）與 2 張倉庫截圖。"
status: archived
cluster: 2
cluster_role: "捲動敘事技能包"
short_title: "immersive-web-skills評估"
tags:
  - immersive-web
  - gsap
  - scrolltrigger
  - agent-skills
  - cloudflare-r2
  - web-audio
  - accessibility
  - facebook
---

# 凱文大叔《`immersive-web-skills`》沉浸式網頁技能包評估

- **來源貼文**：[Facebook `凱文大叔教你寫程式`（`122232028112471257`）](https://www.facebook.com/permalink.php?story_fbid=pfbid02EgeeRQhd7jTna4dHy7jRsDqGJ5hcMtpxqmibu14xiss63zzzoEcVyRj7FDAEqjjAl&id=61564137718583)（`2026-12-02`，`5` 讚／`1` 留言／`1` 分享；含 `4` 支展示影片）
- **開源倉庫**：[`kevintsai1202/immersive-web-skills`](https://github.com/kevintsai1202/immersive-web-skills)（`MIT`、`0`★／`0` forks、`27` 個檔案、HEAD `d519fc274eeeea184e237dad7f85b6978e82f84e`、建倉／最後推送 `2026-12-02`）
- **前置依賴**：[`greensock/gsap-skills`](https://github.com/greensock/gsap-skills)（`MIT`、`20,501`★、`pushed_at: 2026-07-29`）
- **分析日期**：`2026-12-26`
- **當前狀態**：`⚪ 已封存 (Archived)`（乾淨的純 Markdown `MIT` 架構參考包，暫不全域安裝避免與其他前端 Skill 衝突，留存工程防禦閘門備查）
- **相關交叉參照**：
  - [`notes/2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval.md`](2026-12-26-aicut-mov-advisor-source-audit-and-cleanroom-eval.md)（同作者 `aicut.mov/advisor/` 原始碼分析與 `NO_LICENSE` 區隔——**注意：`immersive-web-skills` 有 `MIT` 授權，與 `aicut.mov` 網站本體／`ai-video-advisor` 不同**）
  - [`notes/2026-12-26-google-gemini-demolab-4-skills-eval.md`](2026-12-26-google-gemini-demolab-4-skills-eval.md)（反紫藍漸層規範、Playwright 多視窗 QA 與避免混裝前端 Skill）
  - [`notes/2026-10-31-dvk-lab-70-webgl-shader-hero-sections.md`](2026-10-31-dvk-lab-70-webgl-shader-hero-sections.md)（WebGL／Hero 區塊設計參考）

---

## 0. 貼文與倉庫核對（含宣傳落差）

- **示範站可達性**：`https://aicut.mov/`（HTTP `200`，`87,504` B）與 `https://subtutor.aicut.mov/`（HTTP `200`，`32,344` B）皆正常回應。
- **貼文宣稱與實際內容三處落差**：
  1. **「安裝指令全放在留言區第一則」未完全對應**：實際留言僅含兩組示範網址與 GitHub 連結，未貼出 `npx skills add` 指令（指令位於 GitHub README）。
  2. **批判「漸變紫公版網頁」但自家實機截圖仍偏紫藍漸層**：倉庫內 `aicut-hero.png` 與 `aicut-anatomy-3d.png` 明顯採用深靛藍／紫漸層背景、紫藍漸層主按鈕（`前往募資頁 →`、`查看 Hahow 募資方案 →`）及浮動 eyebrow 徽章，視覺風格與其貼文吐槽對象仍有重疊（對照 `gemini-frontend-design` 明禁紫藍漸層）。
  3. **商業誇飾**：貼文稱「一句話就能做到以前花好幾十萬才能完成的網頁效果」與截圖文案「AI 驗收過濾 9 成錯誤」均為【單一來源自述】，無獨立基準。

---

## 1. 安全掃描與內容結構拆解（HEAD `d519fc2`）

- **靜態安全掃描（`verify_agent_skill_pack_safety.py --pack`）**：`EXIT=2`（`INCOMPLETE`：**`FAIL 0`**、`REVIEW 1`、`UNSCANNED 9`）。唯一 `REVIEW` 為 `.git/hooks/pre-receive.sample`；9 項未掃描皆為 `assets/` 下之 `.gif`／`.png` 演示圖；**全倉庫無任何 `.js`／`.py`／`.sh` 可執行腳本**（掃描完成後已刪除暫存 clone）。
- **核心設計（5 份參考文件，純文字規範）**：
  - `cinema-intro-handoff.md`：首次造訪防閃現 `intro-pending`＋`localStorage` 記憶＋`prefers-reduced-motion`／深連結錨點直接略過；Canvas 2D（鎖 `min(2, devicePixelRatio)`）＋Web Audio 合成音效（仍受瀏覽器自動播放限制，須預設靜音待互動）；`Esc`／滾輪／觸控可立即略過；FLIP 交棒前對齊 `#heroTitle` 寬度避免重疊。
  - `scroll-pin-3d-theater.md`：**`PIN_MIN_H = 880px`** 視窗高度安全閘門（避免 `1366×768` 或 125% 縮放筆電裁切）；多 `pin: true` 區塊採遞減 `refreshPriority`＋`ScrollTrigger.sort(); ScrollTrigger.refresh();`；`preserve-3d` 透明分層＋全寬 `object-fit: contain` 16:9 劇院。
  - `audio-mixer-and-media.md`：預設靜音與單一講話權（人聲壓低 BGM 至 `20%`）、`IntersectionObserver`（`threshold: 0.3`）控制 `<video>` 進出視窗播停、Cloudflare R2＋HTTP `206 Partial Content` 分段串流＋`immutable` 快取、以及音檔 `4s` 重試與 CDN `8s` `readyState < 2` 自動退回 `WeakMap` 原始路徑的 Stall Watchdog。
  - `qa-and-layout-guards.md`：GSAP `xPercent: -50, yPercent: -50` 防覆蓋 CSS `translate`、`minmax(0, 1fr)` 鎖 `0px` 位移、相對路徑相容性、5 項 Playwright 驗收清單（`1440×900`／`1280×800`／`1366×768`／`390×844`／`reduced-motion`）。
  - `scroll-data-charts.md`：本次未開啟細讀。

---

## 2. 啟發與採納判斷

- **值得借鑑的工程模式（`MIT` 可自由取用並註明出處）**：
  1. **`PIN_MIN_H`（`880px`）高度閘門與多 Pin 排序**：補齊只看 `min-width` 的筆電裁切盲區。
  2. **媒體韌性（`IntersectionObserver`＋`206` Range＋Stall Watchdog）**：防止多影片互拖效能與邊緣 CDN 黑屏卡死。
  3. **漸進增強與 `0px` 互動位移鎖定**：與本機前端驗收標準高度吻合。
- **不建議直接做的事**：
  - 不全域安裝 `immersive-web-skills` 與既有前端／設計技能混裝，避免描述與風格規範衝突。
  - 若實際專案要套用其設計原則，建議剝離 `aicut.mov` 的紫藍漸層配色，僅取用捲動工程與媒體韌性閘門；且導入 `GSAP` 前應另行核對現行官方授權條款。

---

## 3. 歸檔決議

- **維持 `archived`**：確認為安全乾淨的純 Markdown `MIT` 技能包，工程防禦清單具實用參考價值，惟目前無立即開發捲動敘事官網之需求，按需單專案取用即可，不另開待辦。
