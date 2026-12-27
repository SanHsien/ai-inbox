# 獨立審查報告：2026-11-20-citrolabs-ego-lite-browser-handoff-eval

- reviewer: codex/gpt-6.2-sol@01a2b806-06ae-75c3-bcf2-aa373ba02b67
- content_sha256: ddc28da3aceca7c3bba43b1d669601dd637ec88b68132865470573f08da21e91
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 2；source_review: full（作者聲明 full）
- source_ref: codex thread 01a2b806-06ae-75c3-bcf2-aa373ba02b67

---
## 本次修改範圍

```diff
--- notes/2026-11-20-citrolabs-ego-lite-browser-handoff-eval.md
+++ notes/2026-11-20-citrolabs-ego-lite-browser-handoff-eval.md
@@ -8,7 +8,7 @@
 analyzed_at: "2026-11-20"
 analyzed_by: "antigravity"
 written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
-revised_at: "2026-12-24"
+revised_at: "2026-12-27"
 source_review: full
 source_images: 2
 source_replies: 5
@@ -24,6 +24,7 @@
   - gemini-cli
   - antigravity
   - facebook
+revised_by: "codex/gpt-6.2-sol@01a2b806-06ae-75c3-bcf2-aa373ba02b67"
 ---
 
 # Facebook 實測評估：Ego Lite（citrolabs/ego-lite）人機協作瀏覽器與 handOff 機制及安全邊界
@@ -98,7 +99,7 @@
 - **倉庫複核（`gh api`，`2026-12-24`）**：[`citrolabs/ego-lite`](https://github.com/citrolabs/ego-lite)（**`29,638` stars、`1,679` forks、`MIT`、HEAD `98d33c9`、`pushed_at: 2026-12-24`**）
 - **新版安全重掃（`verify_agent_skill_pack_safety.py --pack`）**：**`EXIT=1`（`FAIL 3`、`REVIEW 12`、`UNSCANNED 10`，掃 245 檔）**
   - `FAIL [DEFENSE-OFF]`：`skills/ego-browser/scripts/install.sh:187` 與 `plugins/ego/skills/ego-browser/scripts/install.sh:187` 移除 macOS 隔離屬性 `xattr -dr com.apple.quarantine`。
-  - `FAIL [REMOTE-EXEC]`：`.github/workflows/purge-camo-cache.yml:17`（CI 清除 camo 快取管線）。
+  - `FAIL [REMOTE-EXEC]` 為掃描器命中，人工判讀為誤報。CI 管線僅以篩選出的 camo 網址清除圖片快取。[`98d33c9` 工作流程第 13–20 行](https://github.com/citrolabs/ego-lite/blob/98d33c9de9d3a3d5dcfe1fe9cea64c8cf0feb29f/.github/workflows/purge-camo-cache.yml#L13-L20)
   - `REVIEW [AGENT-STEER]`：`skills/ego-browser/SKILL.md:3` 與 `plugins/ego/skills/ego-browser/SKILL.md:3` 要求 Agent **`prefer ego-browser over built-in browsers`** 與 **`read this skill by default`**（導向取代內建瀏覽器）。
   - `REVIEW [DEFENSE-OFF]`：`install-windows.md:76` 指示使用者略過 Windows SmartScreen 警告（`"more info"` → `"run anyway"`）。
-- **結論不變**：雖新增了「多 Space 語意 Snapshot＋JS 批次執行」之實測敘述，但**閉源瀏覽器本體、`TaskSpace` 共用 Cookie、誘導匯入主瀏覽器密碼／Cookie、以及 Skill 誘導覆蓋內建瀏覽器與略過系統防護**等紅線並未解除，維持**不安裝、不匯入主瀏覽器資料**。
+- **維持不安裝、不匯入主瀏覽器資料。** 多 Space 語意 Snapshot 與 JS 批次執行屬貼文轉述，細節未獨立驗證。`f499162` 靜態評估記載瀏覽器本體閉源、`TaskSpace` 共用設定檔 Cookie，以及首次啟動時可選擇匯入瀏覽器資料。實際匯入範圍與已儲存密碼的處理未查證。`98d33c9` 摘錄顯示技能指引要求優先使用 Ego Lite，macOS 安裝腳本移除隔離屬性，Windows 文件在備援安裝情境建議略過 SmartScreen。[歷史靜態評估 F1–F3](../docs/ego-lite-security-eval.md#4-人工檢閱的發現)、[技能指引](https://github.com/citrolabs/ego-lite/blob/98d33c9de9d3a3d5dcfe1fe9cea64c8cf0feb29f/skills/ego-browser/SKILL.md#L3)、[macOS 安裝腳本](https://github.com/citrolabs/ego-lite/blob/98d33c9de9d3a3d5dcfe1fe9cea64c8cf0feb29f/skills/ego-browser/scripts/install.sh#L182-L190)、[Windows 安裝說明](https://github.com/citrolabs/ego-lite/blob/98d33c9de9d3a3d5dcfe1fe9cea64c8cf0feb29f/skills/ego-browser/references/install-windows.md#L74-L78)
```

**事實**　複審通過，兩處更正可套用。前審兩項措辭註記沿用。`98d33c9` 摘錄支持倉庫 MIT 授權、技能導向與安裝防護發現。星標、fork 數、推送日及重掃計數僅見於 12/24 紀錄。

**證據**　快取流程第 13–20 行支持將 `REMOTE-EXEC` 判為誤報。歷史評估 F3 記載可選擇匯入，密碼處理未查證。兩篇 Facebook 貼文均在複審範圍外，`full` 沿用作者聲明。

**任務影響**　`T-20261120-01` 對應 `docs/ego-lite-security-eval.md`。第 10 節也漏標誤報。評估仍支持不安裝、不匯入，實機行為未驗證。

```json
{
  "verdict": "pass",
  "source_review": "full",
  "source_images": -1,
  "source_replies": -1,
  "scope": ["facts", "evidence", "task_impact"],
  "corrections": 2,
  "findings": [
    {
      "kind": "evidence",
      "claim": "第 4 節重掃列有 FAIL [REMOTE-EXEC]。",
      "problem": "列出掃描器分類時缺少人工誤報判讀，容易將機器命中讀成已證實的遠端執行。",
      "evidence": "98d33c9 的 .github/workflows/purge-camo-cache.yml 第 13–20 行顯示，管線只把篩選後的網址用於清除快取。歷史評估第 3 節也將同一管線判為誤報。",
      "fix": "保留掃描器標籤及原計數，補上人工誤報判讀與固定版本出處。",
      "fixed": true
    },
    {
      "kind": "evidence",
      "claim": "第 4 節將誘導匯入主瀏覽器密碼及 Cookie 列為新版仍存在的風險。",
      "problem": "將可選擇匯入瀏覽器資料的提示延伸成對已儲存密碼的具體主張，超出靜態證據。",
      "evidence": "docs/ego-lite-security-eval.md 於 f499162 的 F1–F3 及第 6–7 節記載共用設定檔 Cookie、可選擇匯入，以及閉源匯入細節未查證。98d33c9 摘錄未補足密碼處理證據。",
      "fix": "將歷史靜態發現與新版防護證據分開交代，標示匯入範圍、密碼處理及貼文技術細節的驗證限制。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261120-01",
      "file": "docs/ego-lite-security-eval.md",
      "issue": "第 10 節將快取工作流程列為掃描器命中並指回第 3 節，但未明列新版摘錄支持同一誤報判讀。重掃計數轉述自筆記，原始輸出未附。原產出仍支撐不安裝、不匯入的結論，Windows 實機 handOff 與閉源匯入行為仍未查證。"
    }
  ]
}
```
