---
id: "2026-12-05-nick-saraev-reanimate-motion-skill-eval"
title: "nick_saraev《Reanimate 動畫逐幀逆向重建 Skill》評估：Frame-Diff 自驗證迴圈、Vision Token 耗損與 Windows 相容性核對"
source_url: "https://www.threads.com/@nick_saraev/post/DgkovDdk0kb"
source_platform: "Threads / GitHub"
author: "Niaz Morshed (@NiazMorshed2007) / Nick Saraev"
analyzed_at: "2026-12-05"
analyzed_by: "Hermes"
written_by: "hermes/gemini-4-hydrogen@20261205-reanimate"
revised_at: "2026-12-09"
status: done
cluster: 2
cluster_role: "動效逐幀逆向Skill"
short_title: "Reanimate動效Skill評估"
source_review: full
source_reviewed_at: "2026-12-05"
source_images: 1
source_replies: 14
source_review_note: "2026-12-05 已完整讀取 Threads 貼文全文（@nick_saraev/post/DgkovDdk0kb，計 1,084 讚、16 留言、7.2 萬瀏覽）、作者置頂與全部 14 則可見回覆（含 stack_economics 對 60fps 長片燒 Vision token 之警告、will_lus 對緩動曲線之疑問及抄襲倫理討論），並直連 GitHub API 核對一手倉庫 NiazMorshed2007/reanimate（3,360 stars、323 forks、MIT 授權、Runs on Bun 1.1+，README 明確標示 Windows is untested）。"
tags:
  - animation
  - claude-code
  - skill
  - playwright
  - ffmpeg
  - remotion
  - visual-diff
---

# nick_saraev《Reanimate 動畫逐幀逆向重建 Skill》評估：Frame-Diff 自驗證迴圈、Vision Token 耗損與 Windows 相容性核對

- **來源連結**：
  - Threads 貼文：[nick_saraev Threads 貼文（@nick_saraev/post/DgkovDdk0kb）](https://www.threads.com/@nick_saraev/post/DgkovDdk0kb)（短網址 `https://www.threads.com/share/FYOD8zyj4`，`7.2 萬`瀏覽）
  - 一手開源倉庫：[`NiazMorshed2007/reanimate`](https://github.com/NiazMorshed2007/reanimate)（`3,360` stars、`323` forks、`MIT` 授權、Bun 1.1+、無須額外 API Key）
- **分析日期**：`2026-12-05`
- **當前狀態**：`🟢 已完成 (Done)`

---

## 0. 原始資料盤點（貼文、留言與 GitHub README 一手核對）

- **工具機制（GitHub README 一手核對）**：
  - 支援輸入：線上網站 URL、螢幕錄影、MP4、GIF 或 Lottie 檔。
  - 運作閉環：**Record（Playwright + static ffmpeg 逐幀錄製原動畫）→ 產出每個元素的動作規格 → 重建程式碼（`CSS / Framer Motion / GSAP / three.js`，沿用專案既有技術；上游 README／SKILL.md 未提 Remotion，整合至 Remotion 為本庫自行構想）→ 同法錄製複製品並跑數值／視覺逐幀比對（frame-by-frame diff）→ 通常經 `2–5` 輪修正（超過 5 輪仍未對齊的差異列於報告，非無限迭代）**。
  - 依賴環境：需 `Bun 1.1+`，首次執行會在 skill 目錄下載 static `ffmpeg`，並由 Playwright 於一般快取目錄下載 Chromium（合計約 `250 MB`）。
- **貼文未寫的實務限制（README 與留言區 14 則回覆）**：
  1. **Windows 未經驗證**：官方 README 明載 **`on macOS or Linux (Windows is untested)`**，且 `npx skills add` 路徑與 static ffmpeg 下載在 Windows 11 上可能踩相容性問題。
  2. **Vision / Context Token 極高消耗（`stack_economics` 提醒）**：對 `60fps` 或較長影片跑「逐幀比對 + 多輪自我修正迴圈」會迅速燒光上下文與額度；雖然 README 範例包含 `12 秒`、`25 秒` 案例（`SKILL.md` 僅建議可視需求縮小片段範圍），本庫依留言警告自訂保守試用上限為 **`2–3` 秒微互動或單一元件動效**。
  3. **緩動曲線與版權爭議（`will_lus` / `ric.r2` 等）**：靜態幀容易對齊，但複雜貝茲曲線／物理彈簧在幀間插值易失真；且不可直接整套抄襲他人商用網站動畫，應僅用於學習時間軸節奏或作為自製元件的起始參考。

---

## 1. 落差核對與適用性評估

- **對應現有系統 / 專案**：
  - 本機已有程式化剪片（`code-as-video-studio` / Remotion）與前端網頁設計流程，但**目前缺乏「錄製動畫 → 拆解時間軸 → 程式重建 → 雙向逐幀比對自我修正」的動效閉環驗證方法**。
  - **不直接全域安裝**：須先過 `SanHsien/agent-safety-checks` 靜態安全掃描，並確認 Windows 11 + Bun 執行路徑及下載行為（會自動抓 `ffmpeg` + Chromium）無安全與環境問題。

---

## 2. 拆解待辦事項（Action Items）

- [x] **`T-20261205-14`**｜**[優先級：低]** 對 `NiazMorshed2007/reanimate` 執行靜態安全掃描並評估 Windows 11 + Bun 1.1+ 相容性，整理「2–3 秒短動效 Frame-Diff 自驗證」與 Remotion／UI 整合規範至 `docs/reanimate-motion-skill-eval.md`
  - **目標範圍**：`C:\GitHub\ai-inbox\docs\reanimate-motion-skill-eval.md`（收錄於集群 2；**先經 `SanHsien/agent-safety-checks` 之 `verify_agent_skill_pack_safety.py --pack` 檢驗後才可評估，不直接執行 `npx skills add -g` 寫入全域 skills，亦嚴禁複製商用受版權保護之完整產品動畫**）
  - **具體做法**：
    1. 唯讀檢視並對 `NiazMorshed2007/reanimate` 之 `skills/` 目錄執行靜態安檢，確認下載 `ffmpeg`/Chromium 來源與無不明網路外傳。
    2. 檢查在 Windows 11 下以 `Bun` 執行之相容性障礙（是否依賴 POSIX shell / symlink / Unix 路徑）與本庫自訂 token 保守節流上限（限制 `2–3` 秒短片段，並標明與上游 12s/25s 範例之差異）。
    3. 評估能否把其「雙向錄影比對（before/after frame diff）」模式自行整合借鏡到本機 Remotion（上游本身不輸出 Remotion）／前端元件視覺回歸測試，寫入 `docs/reanimate-motion-skill-eval.md`。
  - **驗收標準（DoD）**：`docs/reanimate-motion-skill-eval.md` 建立完成，內含靜態掃描結果、Windows 11 相容性評估、token 節流上限（`2–3` 秒）與授權倫理邊界，且 `python tools/verify_inbox.py` 驗證通過。
  - **完成日期**：2026-12-11
  - **實作紀錄 / 證據**：docs/reanimate-motion-skill-eval.md；依任務信改為唯讀檢閱；未跑安檢／Bun／錄影；下載 host、digest、外傳與 Windows 路徑未查證；整批驗證見 docs/evidence/relay-20261211-readonly-tasks.md
