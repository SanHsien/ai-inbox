---
id: "2026-12-08-ithome-app-store-compliance-skill-hook-eval"
title: "iThome 評估：《mjmirza/app-store-compliance》用 JSON 規則庫＋Skill＋PreToolUse Hook 把關 App 上架合規"
source_url: "https://www.ithome.com.tw/news/181136"
source_urls:
  - "https://www.ithome.com.tw/news/181136"
  - "https://github.com/mjmirza/app-store-compliance"
  - "https://mjmirza.github.io/app-store-compliance"
source_platform: "iThome / GitHub"
author: "王若樸（iThome）／ mjmirza（GitHub）"
analyzed_at: "2026-12-08"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-hydrogen@a283695b-a98b-40a8-9e32-99ca67a2fde4"
revised_at: "2026-12-13"
source_review: full
source_reviewed_at: "2026-12-08"
source_images: 3
source_replies: 0
source_review_note: "2026-12-08 透過瀏覽器完整讀取 iThome 全文（3,816 字元、無登入牆，含 3 張主圖／架構圖），並透過 gh api 唯讀查證 mjmirza/app-store-compliance（v2.5.7、HEAD ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade、11,523 stars、OpenRoots Agent License 2.3）目錄結構與腳本清單。因本機目前無 iOS/Android 商店上架專案且該專案採非標準 ORA 2.3 授權，直接歸檔留存架構範式，暫不全域導入。"
status: archived
cluster: 3
cluster_role: "發布合規Hook範式"
short_title: "App上架合規Skill與Hook"
tags:
  - app-store-compliance
  - agent-skills
  - pre-tool-use-hook
  - deterministic-guard
  - claude-code
  - codex
  - ithome
---

# iThome 評估：《mjmirza/app-store-compliance》用 JSON 規則庫＋Skill＋PreToolUse Hook 把關 App 上架合規

- **來源報導**：[iThome《AI寫得出App，卻不一定能順利上架！星數破萬的GitHub專案用Skill和Hook把關發布合規》](https://www.ithome.com.tw/news/181136)（`2026-12-08` 發表，記者王若樸）
- **上游專案**：[`mjmirza/app-store-compliance`](https://github.com/mjmirza/app-store-compliance)（版本 `2.5.7`、HEAD `ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade`、`11,523 stars`、授權 `OpenRoots Agent License 2.3`）
- **分析日期**：`2026-12-08`
- **當前狀態**：`⚫ 已歸檔 (Archived)`（目前無行動 App 商店上架需求，留存「結構化規則＋確定性腳本＋Hook 阻擋」工程範式）
- **相關交叉參照**：
  - [`docs/ratchet-rule-linter-and-hook-eval.md`](../docs/ratchet-rule-linter-and-hook-eval.md)（確定性規則檢查與 Hook 強制把關設計）
  - [`docs/claude-security-guidance-windows-setup.md`](../docs/claude-security-guidance-windows-setup.md)（Claude Code `PreToolUse` Hook 本機防護配置）

---

## 0. 原始資料盤點（新聞重點、圖表與 GitHub 一手查證）

- **背景數據**：專案引用 Apple 年審 `777 萬` 件 App 送審中 `193 萬` 件遭拒（約 `1/4` 退件率），Google 于 `2025` 年阻擋超過 `175 萬` 件違規申請；`2026 Q1` 雙平台新 App 發布量年增約 `6 成`（iOS 約 `8 成`）。
- **四層式工程架構（非新模型，而是合規檢查工具組）**：
  1. **結構化 JSON 規則庫（`data/`）**：包含 `rejection-patterns.json`（`128` 條退件模式、對應規範、偵測線索與修復建議）、`detection-recipes.json`（對應偵測指令）、`regulatory-deadlines.json`（`117` 項歐盟 AI 法、GDPR、COPPA 等法規期限）。
  2. **確定性本機掃描與監測腳本（`scripts/`）**：
     - `validate.py`、`release-audit.py`、`validate-privacy-manifest.py`、`metadata-audit.py`、`deadline-checker.py`（Guard 執行時自動檢查未來 `90 天`內法規期限）。
     - 政策追蹤腳本：`monitor.py`（`25` 個 Apple 規範領域 RSS）、`monitor-android.py`、`monitor-ai-policy.py`、`monitor-privacy.py`、`monitor-regulatory.py`、`monitor-security.py`，部分支援 JSON 輸出接入 CI/CD。
  3. **Agent Skill（`skills/app-store-audit`、`skills/app-store-compliance`）**：提供 `SKILL.md` 教導 AI 如何解讀掃描結果並依程式上下文給出修正方案，避免每次讓 LLM 重讀冗長政策文件。
  4. **PreToolUse Hook（Guard 防護閘門，區分 Claude Code 與 Codex 安裝差異）**：依據指定版本 [`README.md#install-as-an-agent-plugin`](https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/README.md#install-as-an-agent-plugin)，Claude Code 外掛與 `install.sh` 可連同 Guard Hook 攔截 `fastlane`、`eas submit`、`gradle bundleRelease` 等發布指令（風險過高輸出 `BLOCKED`，通過則 `CLEAR`）；**但 Codex plugin（`.codex-plugin`）僅提供上述兩個 Skill，不含 Guard Hook（單裝 plugin 不具備自動發布阻擋功能）**，要在 Codex 啟用 Guard Hook 依上游設計須執行 `bash scripts/install.sh --tool codex` 並於 `/hooks` 核准新 Hook（依本庫零信任規範，採納前仍須先靜態檢閱腳本，不直接執行安裝器）。
- **新聞 3 張主圖盤點**：
  - 首圖為 GitHub README 截圖（標明 `It does not guarantee approval.`、`Apple App Store`、`Google Play`、`Claude Code ready`、`openroots ORA 2.3`、`CI passing`）。
  - 圖表一呈現「商店審核規範 → 退件模式與修正指引 → JSON 結構化規則 → 本機掃描腳本 → 合規檢查結果」線性轉換管線。
  - 圖表二呈現 `Agent Skill` 輔助 `Coding Agent`，於執行發布指令時觸發 `Hook → Guard`（`BLOCKED` / `CLEAR`）分流，並強調仍須人工確認測試帳號、後端運作與後臺隱私申報一致性。
- **一手 GitHub 授權查證**：`LICENSE` 為 **OpenRoots Agent License 2.3（`LicenseRef-OpenRoots-ORA-2.3`）**，屬帶有商業營收門檻的非標準 OSI 授權（個人、非營利、學校、政府與年可歸屬營收不超過 `USD 20,000,000` 免費；超過門檻須就超額可歸屬營收按 `0.5%` 支付授權費，年上限 `USD 250,000`，且用於 AI 模型訓練另需授權）。

---

## 1. 對現有系統的啟發與歸檔決議

1. **設計範式印證（Prompt vs. 確定性工程分層）**：
   - 把**明確可檢查的規則**下放到 JSON 規則庫＋Python/Shell 掃描器，把**上下文理解與修復建議**留給 Skill，再用 `PreToolUse` Hook 在高風險發布動作前強制執行 Guard，比單純在 Prompt 反覆提醒 AI 可靠得多；此思路與本庫既有的確定性 Linter / `PreToolUse` Hook 架構完全一致。
2. **不立即導入原因**：
   - 本機目前工作流聚焦於 CLI、Web 與 Agent 基礎設施，尚無 iOS App Store 或 Google Play 行動 App 上架需求；全域安裝會額外佔用 Skill 載入預算，且需留意其 `ORA 2.3` 授權條款。
3. **未來觸發條件**：
   - 若日後啟動 iOS / Android 行動 App 上架專案，可於該專案目錄下先執行 `python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <目錄>` 完成靜態安檢與腳本檢閱，再行局部導入。
