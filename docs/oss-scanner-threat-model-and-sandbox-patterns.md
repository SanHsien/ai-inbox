# Anthropic OSS Scanner 威脅模型契約與離線沙盒範式

- **對應任務**：`T-20261206-06`（來源筆記：`notes/2026-12-06-anthropic-oss-scanner-newmobilelife-eval.md`）
- **參考上游**：[Anthropic Research](https://www.anthropic.com/research/launching-opt-in-vuln-finding-service-for-open-source)、[`red.anthropic.com/oss-scanner/`](https://red.anthropic.com/oss-scanner/)、[`anthropics/oss-scanner`](https://github.com/anthropics/oss-scanner)
- **產出日期**：`2026-12-09`
- **邊界聲明**：本文件僅沉澱防禦性架構規格與 `.oss-scanner/threat_model.md` 範本供自有開源或內部專案借鏡，**不報名外部掃描服務，亦不將本機私有專案提交至外部掃描器**。

---

## 1. Anthropic OSS Scanner 三大可遷移防禦機制

1. **建置聯網、掃描完全斷網（Build-Online, Scan-Offline）**
   - 專案自備 `Dockerfile` 於建置階段下載依賴、編譯並驗證現有測試通過；進入 AI 漏洞掃描代理階段前**徹底切斷容器網路出口**，避免掃描期間意外外洩原始碼或打到真實外部服務。
2. **雙重人工準入閘門與可逆退出**
   - **身分核驗**：核對維護者帳號與 `SECURITY.md` 安全信箱，防他人冒名接收未修補漏洞報告。
   - **範圍核驗**：每次 `Dockerfile` 變更皆重新人工審查，確保僅建置目標專案；支援 `disabled: true` 單檔暫停與刪除目錄退出。
   - **未分流報告不套用 90 天公開倒數**：未經人工驗證之 AI 報告可能含誤報或嚴重度偏高，僅在人工完成 CVD 驗證並正式通報後才起算揭露期限。
3. **依賴歸屬過濾與可重現門檻**
   - 自動排除第三方上游套件自身漏洞（僅回報位於目標專案自身程式碼之缺陷），並要求附帶自包含 PoC Reproducer 與根因定位，與本庫 `docs/claude-bughunter-security-audit.md` 自我否決清單互補。

---

## 2. 標準 `.oss-scanner/threat_model.md` 範本（適用自有專案與本地 AI 審計）

將以下白話契約置於專案根目錄 `.oss-scanner/threat_model.md`（或作為本地 AI 安全審計 Prompt 的前置上下文），可大幅降低 AI 掃描器「誤判設計邊界」與「嚴重度灌水」：

```markdown
# Threat Model & Security Audit Boundary

## 1. In-Scope Assets & Trust Boundaries
- **Protected Assets**：憑證檔、使用者資料、SQLite／設定檔寫入權限、子行程執行邊界。
- **Untrusted Inputs（對抗輸入面）**：外部網頁／API 回應、使用者上傳檔案、第三方 Skill／Plugin 內容、CLI 外部參數。

## 2. Out-of-Scope（明確排除，勿回報）
- 第三方上游依賴本身之 CVE（請另走 SCA 套件更新流程，不歸為本專案程式碼漏洞）。
- 需已取得本機管理員權限或已能任意寫入使用者家目錄者才能觸發之攻擊。
- 純屬文件格式／測試 fixture 內故意構造之假金鑰或範例片段。

## 3. Severity Calibration（嚴重度認定）
- **Critical / High**：未經授權遠端程式碼執行（RCE）、越出專案目錄任意讀寫、憑證外洩、繞過權限或沙盒閘門。
- **Medium**：特定前置條件下之本機拒絕服務、路徑正規化繞過、輸入校驗缺口。
- **Low / Info**：硬化建議、缺乏縱深防禦（不可標為 High）。

## 4. Required Report Fields（未齊全即視為無效草稿）
- 確切檔案路徑與行號（須為目標專案自身程式碼）。
- 可於離線環境重現的最小 PoC 輸入或測試案例。
- 根因說明與最小可審查修補建議（不夾帶無關重構）。
```

---

## 3. 本地 AI 安全審計邊界檢查清單

- [ ] 掃描執行環境已隔離網路（或以唯讀容器／無寫權限沙盒執行）。
- [ ] 已先提供上述 `threat_model.md`，明列 In-Scope 與 Out-of-Scope 邊界。
- [ ] 每筆 AI 回報均已核對「位於本專案自身程式碼」而非第三方依賴。
- [ ] 每筆 High/Critical 均附可重現 PoC，未驗證前不直接當作已確認漏洞發布或開公開 Issue。
