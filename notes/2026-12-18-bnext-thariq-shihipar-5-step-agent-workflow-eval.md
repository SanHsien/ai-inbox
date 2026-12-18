---
id: "2026-12-18-bnext-thariq-shihipar-5-step-agent-workflow-eval"
title: "數位時代／Thariq Shihipar《AI Agent 協作 5 步驟：降熵規格訪談、HTML 原型與分段驗收》評估：複雜新專案可控工作流"
source_url: "https://www.bnext.com.tw/article/93534/thariq-shihipar-ai-agent-5-step-workflow"
source_urls:
  - "https://www.bnext.com.tw/article/93534/thariq-shihipar-ai-agent-5-step-workflow?utm_source=bn_daily&utm_medium=email&utm_campaign=20261218&bx_heid=9525953108"
  - "https://www.bnext.com.tw/article/93534/thariq-shihipar-ai-agent-5-step-workflow"
  - "https://x.com/trq212/status/2132202069406994826"
  - "https://code.claude.com/docs/en/best-practices"
  - "https://claude.com/blog/using-claude-code-the-unreasonable-effectiveness-of-html"
source_platform: "數位時代 BusinessNext / X (@trq212)"
author: "Thariq Shihipar / 李先泰整理"
analyzed_at: "2026-12-18"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
source_review: full
source_reviewed_at: "2026-12-18"
source_images: 1
source_replies: 0
source_review_note: "2026-12-18 透過瀏覽器完整讀取數位時代報導全文（2026-12-17 發布），包含 5 步驟實戰 Prompt 範本及文內引用之 Thariq Shihipar（@trq212）X 串文與 Anthropic 官方文件連結。"
status: archived
cluster: 3
cluster_role: "AI協作5步驟"
short_title: "Thariq5步Agent協作法"
tags:
  - prompt-engineering
  - workflow
  - claude-code
  - spec-driven
  - html-prototyping
  - subagent-anti-pattern
  - bnext
---

# 數位時代／Thariq Shihipar《AI Agent 協作 5 步驟：降熵規格訪談、HTML 原型與分段驗收》評估：複雜新專案可控工作流

- **來源文章**：[數位時代報導（李先泰整理，2026-12-17）](https://www.bnext.com.tw/article/93534/thariq-shihipar-ai-agent-5-step-workflow)
- **一手原始脈絡**：Thariq Shihipar（前 Anthropic Claude Code 工程師、現 OpenAI）[X 主貼文 `@trq212`](https://x.com/trq212/status/2132202069406994826)、[Anthropic HTML 原型專文](https://claude.com/blog/using-claude-code-the-unreasonable-effectiveness-of-html)、[Claude Code Best Practices](https://code.claude.com/docs/en/best-practices)
- **分析日期**：`2026-12-18`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（純方法論與 Prompt 範本；與本機既有 `writing-plans`／`/grill-me`／`plan-web` 規格驅動實踐一致，不另開重複待辦）
- **相關交叉參照**：
  - [`notes/2026-12-15-maplestar0729-haruka-ai-skills-20-workflow-eval.md`](2026-12-15-maplestar0729-haruka-ai-skills-20-workflow-eval.md)（`T-20261215-01`：同類規格驅動＋Scope Audit 技能工作流對照）

---

## 0. 核心論點：為何不應「一句 Prompt 寫完專案」（降熵原則）

Thariq Shihipar 以資訊理論的「熵（Entropy）」解釋規格精確度的重要性：當指令過於簡略（如「做會議室預約網頁」），同一句話存在多種合理做法（先選時段或先選會議室、是否允許行政代訂），AI 只能自行腦補並固化成產品行為，往往等到使用者試用時才發現不符日常習慣而大幅返工。

---

## 1. 複雜新專案 5 步驟協作工作流

| 步驟 | 核心動作 | 關鍵工程控制點 |
| --- | --- | --- |
| **1. AI 訪談寫規格** | 讓 AI 讀草稿（或直接訪談），優先針對「未想清楚且影響做法」的盲點每次問 1–3 題（宜用選擇題），寫入 `SPEC.md`。 | 強制對齊使用對象、例外規則與取捨（對應本機 `/grill-me` 與 `AskUserQuestion`）。 |
| **2. 可點擊 HTML 原型** | 依 `SPEC.md` 先用假資料做出可操作 `mockup.html`，走完主要操作流程。 | **要求 AI 列出「哪些地方是規格沒寫、由你自行決定的」**，在寫真碼前低成本暴露隱含假設。 |
| **3. 帶清單分段實作** | 將 `SPEC.md`＋`mockup.html` 交給 Agent 先排實作順序與每項完成條件，確認後每次只做一項並停下驗證。 | 避免單次生成過大 diff；每步皆有單獨可測的驗收點。 |
| **4. 邊驗收邊回寫規格** | 對照原型逐項檢查畫面與邏輯；一旦試用後改了業務規則（如預約上限從 2 小時改 1 小時），**立即更新 `SPEC.md` 並指出修改段落**。 | 防止後續功能沿用過時規則，維持規格與實作單一真相（SSOT）。 |
| **5. 偏離過多就重來** | 若成品偏離預期過大，將本輪已確認決定、漏網例外與行不通做法沉澱為 `SPEC-v2.md`，開全新工作階段重做。 | 斷開已污染的長對話上下文，以乾淨規格重啟（對照 `agent-handoff` 換代原則）。 |

---

## 2. 對多代理（Subagent／Swarm）與適用邊界的實務提醒

1. **慎用 Subagent／Swarm**：Shihipar 明確指出，單一任務的拆解在原對話完成即可，濫用 Subagent 或 Swarm 屬於「反模式（Anti-pattern）」；僅當多項工作本身高度獨立（例如分別實作不同使用者角色）時，才適合先規劃方向再開獨立工作階段各自開發。
2. **規格檔的生命週期**：規格檔容易過時，通常不必長期留進專案程式碼庫污染版控，主要價值在於開發當下釐清複雜邏輯；若是明確小改動（如改按鈕顏色），直接指令修改即可，無須走完整 5 步。
3. **本機流程可借鏡處**：Step 2「要求 AI 做完原型後**主動列舉『規格未寫明而由模型自行決定的項目』**」是極佳的防隱含假設技巧，未來於介面設計或原型階段可直接套用。
