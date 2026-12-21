---
id: "2026-12-21-mannyyhl-muse-glottis-safety-design-eval"
title: "Manny YH Li《Glottis 安全設計》評估：唯讀 Subagent 隔離流程與「純文字規範無法強制執法」盲點"
source_url: "https://www.facebook.com/mannyyhl/posts/pfbid026s6a9rAntByfxEPNQ7DnCfGrnuoEWzJd873rtu3wxAjnJuCXgWhDsir7W9gMgNBdl"
source_urls:
  - "https://www.facebook.com/mannyyhl/posts/pfbid026s6a9rAntByfxEPNQ7DnCfGrnuoEWzJd873rtu3wxAjnJuCXgWhDsir7W9gMgNBdl"
source_platform: "Facebook"
author: "Manny YH Li (@mannyyhl)"
analyzed_at: "2026-12-21"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-21"
source_images: 1
source_replies: 2
source_review_note: "2026-12-21 透過瀏覽器完整讀取 Manny YH Li 公開貼文（2026-12-10 23:52，422 讚／37 分享）、附圖《Manny 的 Glottis 安全設計》（Muse 產生之流程圖）與「所有留言」2 則；無外部連結或 GitHub 倉庫。"
status: archived
cluster: 1
cluster_role: "唯讀隔離安全設計"
short_title: "Glottis唯讀隔離安全流程"
tags:
  - muse-bot
  - meta-muse
  - security-design
  - prompt-injection
  - governance
---

# Manny YH Li《Glottis 安全設計》評估：唯讀 Subagent 隔離流程與「純文字規範無法強制執法」盲點

- **來源貼文**：[Facebook Manny YH Li（`pfbid026s6a9r...`）](https://www.facebook.com/mannyyhl/posts/pfbid026s6a9rAntByfxEPNQ7DnCfGrnuoEWzJd873rtu3wxAjnJuCXgWhDsir7W9gMgNBdl)（`2026-12-10 23:52`，422 讚／2 留言／37 分享）
- **分析日期**：`2026-12-21`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（觀念流程圖與既有安全原則一致，無開源倉庫或新工具，不另開待辦）
- **相關交叉參照**：
  - [`notes/2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md`](2026-12-17-mingkult-muse-ask-before-act-safety-rules-eval.md)（蔡明貴 14 條 Muse 安全提示詞與「Prompt ≠ 技術防火牆」評論）

---

## 0. 附圖《Manny 的 Glottis 安全設計》六步流程

標題：**「讀得到，用不壞 — 每一道關卡都要經過你」**（圖卡標記 `來自Muse應用程式`）

1. **外部內容入口**：信件／網頁／搜尋結果。
2. **唯讀 subagent 只讀取**：僅能搜尋、讀取、列出，禁止寫入。
3. **檢查三件事**：是否有指示要求 Agent 動作（Prompt Injection）？連結網域是否正確？附件是否來路不明？
4. **分流**：有問題 → 停下來先問使用者；沒問題 → 繼續安全地讀。
5. **批准後寫入**：經使用者核准後，主 agent `Glottis` 才執行寫入。
6. **高風險二次確認**：金錢／對外寄信／刪除取消，永遠逐次確認。

底部三原則：**範圍最小化**（只讀必要帳號）、**每月盤點**（每月 1 號檢查）、**低摩擦**（安全不添麻煩）；作者於內文另自補缺漏：**「密碼跟驗證碼絕對不進對話」**。

---

## 1. 核心盲點（作者自省與留言共鳴）

- **純文字規則無法保證遵守**：作者自問「我怎麼知道這套規則 Agents 一定照做？」，留言 **`彭崑展`**（獲作者按讚）直指實務痛點——*「Agent 常常被我抓到沒有照 governance，然後被抓到也只是坦誠他沒照規則走，說對不起這樣。」*
- **對現有架構的印證**：與本機既有硬閘門一致——**唯讀與寫入權限必須靠技術沙盒、hook 與 OAuth 權限範圍強制隔離**，而非僅靠對話提示詞自律。
