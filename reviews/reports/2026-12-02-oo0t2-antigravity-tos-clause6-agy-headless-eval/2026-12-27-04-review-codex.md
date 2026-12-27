# 獨立審查報告：2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval

- reviewer: codex/gpt-6.2-sol@01a2b806-05ae-70e2-8de4-b7748eacd209
- content_sha256: 22f34463817918d2f0f2ce724b0e20511047da1c7f87a34fd21a444730d2f551
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 1；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2b806-05ae-70e2-8de4-b7748eacd209

---
## 本次修改範圍

```diff
--- notes/2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md
+++ notes/2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md
@@ -7,9 +7,9 @@
 analyzed_at: "2026-12-02"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
-revised_at: "2026-12-23"
+revised_at: "2026-12-27"
 source_review: full
-revised_by: "claude/opus-5.6@60104a30-0ffe-4da1-8878-9a1360d7af5b"
+revised_by: "codex/gpt-6.2-sol@01a2b806-05ae-70e2-8de4-b7748eacd209"
 source_reviewed_at: "2026-12-23"
 source_images: 3
 source_replies: 20
@@ -76,7 +76,7 @@
 - **證據分級與規範對齊（「官方條款紅線」vs「本機派工偏好」）**：
   - **一手來源已確認（`2026-12-04` 核對 [官方條款第 6 條](https://antigravity.google/terms) 與 [官方 FAQ](https://antigravity.google/docs/faq#can-i-use-antigravity-cli-headless-mode-from-another-harness-or-share-accounts)）**：現行官方條款確實禁止憑證抽離、修改／繞過 runtime、raw model proxy 及帳號共用／轉售，同時明確允許未修改 runtime 下的 `agy -p` 無頭模式、ACP、跨 harness 工具／子代理呼叫與支援擴充；違規亦僅暫停 Antigravity 存取（提供申訴管道，不影響其他 Google 帳戶服務）。
   - **仍待核實之轉述項目**：官方條款頁未標更新日期，故 `2026-12-01` 修訂時間點與 Varun Mohan X 貼文全文仍暫列為社群截圖轉述（待於 `T-20261202-02` 開啟 X 原公告查證）。
-  - **本機派工文件調整方向**：本倉庫 [`docs/multi-agent-parallel-dispatch-spec.md`](../docs/multi-agent-parallel-dispatch-spec.md) 目前寫著「不使用 `agy -p`，也不經本機轉送代理去消耗訂閱額度」。經核對現行條款後，「禁止經 OAuth 抽離／raw model proxy」確屬不可觸碰的官方紅線，而「`agy -p` 無頭呼叫與跨 harness 子代理呼叫」在未修改 runtime 下屬現行條款允許介面——「只開 Desktop 左側欄可見對話」應明確改標為**維護者操作可見性偏好（維護者政策不會自動因條款放行而解除，須另經決策調整）**，避免與官方條款禁令混淆。
+  - **本機派工文件調整方向**：依 [`docs/multi-agent-parallel-dispatch-spec.md`](../docs/multi-agent-parallel-dispatch-spec.md) 第 2、2.1、4 節，維護者於 2026-12-21 放寬派工政策，允許以未修改的官方 `agy -p` 作為工具或子代理。Desktop 可見對話仍優先，維護者仍禁止經本機轉送代理或轉送 OAuth token 消耗訂閱額度。官方支援介面及憑證抽離、raw model proxy 等禁令見上列 Antigravity 條款第 6 條與 FAQ。
 
 ---
 
```

**通過。** 僅核對所附文字。沿用作者聲明 `full`、3 張圖，12/02 未登入讀到 17/21 則，12/23 登入讀到 20/20 則。

**事實**　條款第 6 條寫無頭模式，FAQ 明列 `agy -p`。依派工規範第 2.1 節更正維護者 12/21 放寬範圍，轉送仍受限。

**證據**　X 公告回 HTTP 402，12/01 修訂日仍為截圖轉述。補讀留言已標為未另查證的個人說法。

**任務影響**　`T-20261202-02` 承接 `T-20261206-09`。交付見第 2.1、9 節，已釐清 pnpm 歸屬與前端截圖要求。驗證通過依實作紀錄，agy／pnpm 未實測。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": -1,
  "source_replies": -1,
  "scope": ["facts", "evidence", "task_impact"],
  "corrections": 1,
  "findings": [
    {
      "kind": "fact",
      "claim": "現行派工規範禁止使用 agy -p，須經維護者另行調整。",
      "problem": "沿用放寬前的政策，會漏掉已核准的工具及子代理用途。",
      "evidence": "docs/multi-agent-parallel-dispatch-spec.md 第 2、2.1、4 節記載維護者於 2026-12-21 放寬，允許未修改的官方 agy -p 作為工具或子代理。",
      "fix": "以開頭的唯一原文替換更新政策敘述，載明放寬日期、Desktop 可見對話優先及轉送限制。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261202-02",
      "file": "notes/2026-12-02-oo0t2-antigravity-tos-clause6-agy-headless-eval.md",
      "issue": "步驟 1 所列 X 公告 2127598572006744189 因 HTTP 402 仍未查證。官方條款查證有交付文件第 2.1 節支撐，verify_inbox 通過僅見實作紀錄。"
    },
    {
      "task": "T-20261202-02",
      "file": "docs/multi-agent-parallel-dispatch-spec.md",
      "issue": "第 2 節以「只透過」描述 Desktop 派工，同段隨即列出 12/21 的例外，容易誤讀為全面限制。第 2.1、4 節已明列例外。"
    },
    {
      "task": "T-20261202-02",
      "file": "docs/agent-dispatch.md",
      "issue": "六項無頭防護未就地標示實測範圍。派工規範第 2.1 節將證據限於來源作者的 Windows 11、agy 1.5.22 實測，並標明本庫未重測。"
    }
  ]
}
```
