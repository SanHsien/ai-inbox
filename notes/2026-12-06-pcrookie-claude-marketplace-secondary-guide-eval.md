---
id: "2026-12-06-pcrookie-claude-marketplace-secondary-guide-eval"
title: "軟體玩家《Claude Marketplace 開張：2,000+ 連接器與外掛解析》歸檔備查（已由 2026-11-26 一手評析與實測覆蓋）"
source_url: "https://pcrookie.com/claude-marketplace-connectors-plugins-guide-2026/"
primary_source_url: "https://claude.com/blog/claude-marketplace"
source_platform: "pcrookie.com 軟體玩家 (阿正老師)"
author: "阿正老師"
analyzed_at: "2026-12-06"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
revised_at: "2026-12-06"
source_review: full
source_reviewed_at: "2026-12-06"
source_images: 3
source_replies: 1
source_review_note: "2026-12-06 已完整讀取軟體玩家全文（2026-09-29，181 人次瀏覽）、視覺檢視全部 3/3 張配圖（封面示意圖、Claude Marketplace 首頁三區塊截圖、Productivity 分類列表截圖）與 1/1 則引用迴響（站內 2026-11-01 文章延伸閱讀反鏈，無讀者技術留言）。"
status: archived
cluster: 2
cluster_role: "市集二手導覽歸檔"
short_title: "Claude市集二手解析歸檔"
tags:
  - claude-marketplace
  - mcp
  - connectors
  - enterprise-procurement
  - archived-eval
---

# 軟體玩家《Claude Marketplace 開張：2,000+ 連接器與外掛解析》歸檔備查（已由 2026-11-26 一手評析與實測覆蓋）

- **來源連結**：[軟體玩家《Claude Marketplace 開張！2,000 多個連接器與外掛集中一站，還能用 Anthropic 額度採購夥伴軟體（2026 完整解析）》](https://pcrookie.com/claude-marketplace-connectors-plugins-guide-2026/)（`2026-09-29`，作者：`阿正老師`，`181` 瀏覽、`1` 則站內反鏈引用）
- **已覆蓋之一手筆記**：[`notes/2026-11-26-anthropic-claude-marketplace-mcp-review-eval.md`](./2026-11-26-anthropic-claude-marketplace-mcp-review-eval.md)（`pending`，任務 **`T-20261126-02`**）
- **分析日期**：`2026-12-06`
- **當前狀態**：`⚪ 歸檔備查 (Archived)`（本篇屬 Anthropic `2026-09-23` 官方部落格中文摘要，所有「待確認」項目均已在 `2026-11-26` 一手筆記實查完畢，不重複建立任務）

---

## 0. 原始資料盤點與既有筆記對照（去重確認）

- **本文內容盤點（`3/3` 張圖、`1/1` 則引用迴響）**：
  - 圖 1 為概念封面圖，圖 2 為 Claude Marketplace 首頁「Add connectors and plugins／Buy agents and products／Scale with service partners」三欄截圖，圖 3 為 Productivity 分類列表截圖（Google Drive、Google Calendar、Microsoft 365、Notion、Slack、Atlassian MCP、Linear、Adobe 等）；作者在開頭即明言「本文為官方資料整理，尚未實測」。
- **本文標記「待確認」項目 vs 本庫 `2026-11-26` 一手查證進度**：

| 軟體玩家文章（`2026-09-29`）未確認項目 | 本庫既有筆記 [`2026-11-26-anthropic-claude-marketplace-mcp-review-eval`](./2026-11-26-anthropic-claude-marketplace-mcp-review-eval.md) 已查核結論 |
| :--- | :--- |
| 「官方稱逾 2,000 項連接器與外掛，實際細項待看」 | 已於頁面實測確認公開可見數：Top connectors `1,227`＋Top plugins `545`（分 17 類）；Agents & Products `48` 項；Service Partners `362` 家（17/43/302 分級）。 |
| 「個人 Pro／Max 是否能用額度採購待確認」 | 已核對雙軌機制：`Buy with your commit`（`33` 項，有限預覽，限合資格組織）；`Link your billing`（`19` 項 Beta，明確排除 Pro/Max/Ultra/Team/Enterprise 訂閱與雲端代計費，僅限直接由 Anthropic 計費的 Platform 組織），且**明訂 Linked Billing 不適用客戶自有 ZDR／HIPAA／FERPA／CMEK**。 |
| 「廠商上架審核流程與標準待確認」 | 已補齊官方 `claude.com/docs/connectors/building/review-criteria` 兩階段（Community → Verified 人工實測）與五大硬基準（強制讀寫分離、`readOnlyHint`/`destructiveHint`、禁 Prompt Injection、禁窺探記憶／對話紀錄、禁用域規範）。 |

---

## 1. 評估結論

- 本篇僅作中文入門閱讀紀錄歸檔，相關安全稽核規則抽取維持由既有任務 **`T-20261126-02`**（目標 [`docs/claude-code-domain-skill-packs-and-mcp-audit.md`](../docs/claude-code-domain-skill-packs-and-mcp-audit.md)）推進。
