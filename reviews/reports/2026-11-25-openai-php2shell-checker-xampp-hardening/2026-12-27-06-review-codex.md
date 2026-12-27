# 獨立審查報告：2026-11-25-openai-php2shell-checker-xampp-hardening

- reviewer: codex/gpt-6.2-sol@01a2b806-055b-7b32-b1ec-350413f8ba01
- content_sha256: 618c202d5e7a547559b0ee1ef624b79e50ba78e65518114954f23175b4e29242
- role: review；lane: codex；scope: facts, evidence, task_impact
- reviewed_at: 2026-12-27
- verdict: pass；corrections: 1；source_review: partial（作者聲明 partial）
- source_ref: codex thread 01a2b806-055b-7b32-b1ec-350413f8ba01

---
## 本次修改範圍

```diff
--- notes/2026-11-25-openai-php2shell-checker-xampp-hardening.md
+++ notes/2026-11-25-openai-php2shell-checker-xampp-hardening.md
@@ -9,7 +9,7 @@
 written_by: "antigravity/gemini-4-hydrogen@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-carbon@ac6a8875-15e0-4f9f-ad0a-058d7b01bba9; antigravity/gemini-4-hydrogen@bf2136b4-170a-45d0-ae7b-bfc15ce8cad8"
 revised_at: "2026-12-27"
 source_review: partial
-revised_by: "codex/gpt-6@01a24595-db69-7382-b4ee-ea8e4308054a"
+revised_by: "codex/gpt-6.2-sol@01a2b806-055b-7b32-b1ec-350413f8ba01"
 source_images: 0
 source_replies: 0
 source_reviewed_at: "2026-12-23"
@@ -106,4 +106,4 @@
 - mrmad.com.tw：Cloudflare 已觀察到相關攻擊流量並部署 WAF 規則（不能取代主機修補）；官方原定 10/22 公開，因細節外流提前到 10/21
 - mrmad.com.tw：主機模式讀到的可能是 CLI 版本，未必是網站實際執行版本，需確認 Apache／PHP-FPM 綁定版本
 - socradar.io 原頁：免註冊、輸入網域即比對版本；預設不嘗試利用，另有勾選才會啟用的「live session check」（每主機多送一個聲稱無害的請求）
-- socradar.io：引 Sansec 稱凡跑 PHP 5.4 以上的網站伺服器皆受影響；8.1 以下無官方修補
+- SOCRadar 轉述 Sansec，將 PHP 5.4 起列為受影響範圍，並稱其中 PHP 5.4–8.1 無官方修補。判讀時須核對網站實際執行版本與各分支修補狀態。PHP 官方變更紀錄於 2026-10-22 列出 8.2.35、8.3.36、8.4.27、8.5.12 已納入兩項修補。[SOCRadar 檢查頁](https://socradar.io/free-tools/php2shell-checker)、[PHP 官方變更紀錄](https://www.php.net/ChangeLog-8.php)
```

**筆記複審通過，附一處可套用更正。** 原始社群來源沿用作者 `partial`（0 圖、0 留言）。本次依差異與摘錄複審，未開網頁、重跑工具或重算雜湊。

**事實**　PHP ChangeLog 的 10/22 條目支持四個修補門檻。SOCRadar 轉述的「5.4 以上皆受影響」須按分支修補狀態限縮。

**證據**　瘋先生所載 10/21 提前揭露與 SOCRadar 選用檢查均為轉述。`verify_inbox` exit 0 為作者紀錄。

**任務影響**　`T-20261125-06` 前審三處均有對應修改，仍有 CLI 回驗及臨時診斷頁缺口。`T-20261125-07` 已補第 7、8 節，服務版本與握手結果的判讀仍有缺口。

```json
{
  "verdict": "pass",
  "source_review": "partial",
  "source_images": -1,
  "source_replies": -1,
  "scope": ["facts", "evidence", "task_impact"],
  "corrections": 1,
  "findings": [
    {
      "kind": "fact",
      "claim": "補讀紀錄轉述凡跑 PHP 5.4 以上的網站伺服器皆受影響。",
      "problem": "這項概括把已納入修補的版本也算成受影響。",
      "evidence": "提供的 PHP 官方 ChangeLog 摘錄在 2026-10-22 的 8.2.35、8.3.36、8.4.27、8.5.12 條目均列出 GHSA-w8hw-w9fx-j79w 與 GHSA-6wmf-4rv5-p3rp 的修補。https://www.php.net/ChangeLog-8.php",
      "fix": "以唯一原文替換，保留 SOCRadar 對 Sansec 的轉述，並列明分支修補門檻及一手出處。",
      "fixed": true
    }
  ],
  "task_impact": [
    {
      "task": "T-20261125-06",
      "file": "docs/xampp-php2shell-hardening-checklist.md",
      "issue": "第 2.3 節已改用網站端驗證有效設定，但第 3 節升級後回查第 1.1 節，第 5 節仍以 CLI 的 php.exe -v 判定版本達標。升級驗收須核對網站工作程序實際執行的 PHP 版本。"
    },
    {
      "task": "T-20261125-06",
      "file": "docs/xampp-php2shell-hardening-checklist.md",
      "issue": "第 2.3 節以 REMOTE_ADDR 限制診斷頁。同機反向代理或通道可能讓外部請求在 Apache 端呈現為 loopback。須在對外入口封鎖該頁，確認外部不可達後再驗證，完成即移除。"
    },
    {
      "task": "T-20261125-07",
      "file": "docs/production-smoke-security-checklist.md",
      "issue": "第 7 節應在主機模式條目明示須核對網站實際執行版本。隱藏標頭後，只有工具讀到的回應標頭均無可解析的 PHP 版本時，結果才是 UNKNOWN。"
    },
    {
      "task": "T-20261125-07",
      "file": "docs/production-smoke-security-checklist.md",
      "issue": "第 8 節寫成對端缺少混合式金鑰交換支援時連線仍會成功。協商也可能因無共同演算法或政策限制而失敗，應依實際握手結果記錄。"
    }
  ]
}
```
