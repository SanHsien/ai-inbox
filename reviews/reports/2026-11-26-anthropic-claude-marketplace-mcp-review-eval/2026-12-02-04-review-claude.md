# 獨立審查報告：2026-11-26-anthropic-claude-marketplace-mcp-review-eval

- reviewer: claude/opus-5.5@9830e162-627d-4192-a853-df13b4db71d2
- content_sha256: b7a9015e452c34a0689eacc4c8315c82b202bcc272b51175a21c12f15763c370
- role: review；lane: chrome；scope: source
- reviewed_at: 2026-12-02
- verdict: changes_requested；corrections: 1；source_review: full（作者聲明 full）

---
# 獨立審查（Chrome 道，source）：2026-11-26-anthropic-claude-marketplace-mcp-review-eval

- 審查者：claude/opus-5.5（Claude in Chrome，維護者 Chrome 已登入 X）
- 審查日：2026-12-02
- 範圍：`source`

## 1. 原始資料讀完度（source）

重新打開的來源：

1. 官方文章 https://claude.com/blog/claude-marketplace：重導向至 `/resources/articles/claude-marketplace`，頁面日期 September 23, 2026，與筆記一致。正文內沒有作者上傳的大圖或影片。
2. X 官方貼文 https://x.com/claudeai/status/2102840851538080172：貼文 1 張配圖（Claude Marketplace 搜尋框與三類 logo 示意圖），已看。頁面現值 921.5K 瀏覽、5.6K 讚、271 則回覆（筆記寫 272，屬時間差，不列更正）。
3. 回覆：登入狀態下，「Relevant」排序捲到底（含自動點開「Show more replies／probable spam」）收得 241 則；再切「Recent」排序捲到底，合併去重後共 **251 則**。貼文計數 271 則，差 20 則登入後也不顯示（已刪除或平台隱藏）。作者 @claudeai 續樓 1 則（市集連結與上架連結），已讀。
4. 回覆內容：多為反應、迷因圖（「I wake up / new AI advancement」）、提問（第三方能否直接上架、是否要 enterprise 帳號、能否接多個 Gmail 帳號、SMB 夥伴、是否要付費用 skill）與品牌帳號（Notion、Slack）致意。沒有看到新的實測、官方補充或反駁筆記主張的內容。

判定：依 SOP 第 3 節，兩種排序都到底、子回覆都展開，讀到 251／271，差額為平台不顯示 → `full`，`source_replies` = 251。

與作者聲明的差異：作者標 `full`，但 `source_review_note` 自述只讀了「未登入可見之 2 則回覆」，`source_replies: 2`，頁標 272 則。只讀 2／272 則、且未登入，依 SOP 應為 `partial`，不符合 `full` 的條件。這次已由我補讀完，建議把讀完度紀錄更新為實際讀到的則數與差額寫法。

## 2. 事實查核（facts）

不在本次範圍。

## 3. 證據分級（evidence）

不在本次範圍。

## 4. 已完成任務的產出檔（task_impact）

不在本次範圍（`T-20261126-02` 仍為待辦，無產出檔）。

## 結論

`changes_requested`，1 處更正（讀完度紀錄）。

```json
{"verdict": "changes_requested", "source_review": "full", "source_images": 1, "source_replies": 251, "corrections": 1, "scope": ["source"],
 "findings": [{"kind": "source", "claim": "frontmatter source_review: full、source_replies: 2，source_review_note「未登入可見之 2 則回覆，頁標 272 則」", "problem": "只讀 2／272 則且未登入，依 SOP 第 3 節不能標 full；登入後兩種排序實際可讀 251 則", "evidence": "https://x.com/claudeai/status/2102840851538080172（Relevant 與 ?sort_replies=recency 兩種排序捲到底，合併去重 251 則；貼文計數 271）", "fix": "source_replies 改 251，source_review_note 改寫為「貼文計數 271 則，平台顯示 251 則（Relevant＋Recent 兩種排序合併）已全部讀完，差 20 則登入後也不顯示」；回覆無新實測或反駁內容"}],
 "task_impact": []}
```
