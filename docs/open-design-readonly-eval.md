# `nexu-io/open-design` 唯讀安全稽核與架構採納評估（`T-20261206-08`）

- 來源筆記：[notes/2026-12-06-kocpc-open-design-claude-design-oss-eval.md](../notes/2026-12-06-kocpc-open-design-claude-design-oss-eval.md)
- 稽核目標：`https://github.com/nexu-io/open-design`（Apache-2.0）
- 稽核 Commit SHA：`7a50edc86d8bfc64dd702b3ebf33b438c4c22ac5`（`2026-12-09T00:09:08Z`）
- 稽核方式：隔離沙盒目錄唯讀淺層複製（`git -c http.sslBackend=openssl -c core.hooksPath=NUL -c core.symlinks=false clone --depth 1`），全程零安裝、零執行（未執行 `curl|sh`、`irm|iex`、`pnpm dev`、`tools-dev`、桌面安裝包或 `od mcp install`）。

## 結論摘要

`nexu-io/open-design` **不建議整包安裝或接手本機設定檔**，但極適合**抽離其設計資產契約、兩段式收斂批評清單、SSRF 連線驗證與影片快取骨架概念**導入既有工具鏈。

- **阻擋整包落地的主因**：`verify_agent_skill_pack_safety.py --pack` 掃描回報 exit code `1`（FAIL `155` 項、需人工審查 `104` 項、未掃描 `794` 檔）。核心風險不在單純的教學範本，而在 `apps/daemon` 硬編碼繞過各家 Agent 權限旗標、`design-templates/last30days` 夾帶瀏覽器 Cookie／macOS Keychain 讀取腳本、`postinstall` 自動建置腳本、macOS/Windows 防護移除腳本，以及預設開啟的產品遙測與常駐開啟的安全遙測。
- **建議選擇性借鏡的資產**：`design-systems/` 的 `DESIGN.md + tokens.css + manifest.json` 三件式架構、`design-templates/critique/SKILL.md` 的五維度量化評審、`apps/daemon/src/media/egress-proxy.ts` 與 `public-asset-fetch.ts` 的 DNS 綁定重連防護（防 DNS rebinding），以及 `HyperFrames` 的 `.hyperframes-cache/` 與獨立守護程序渲染分離模式（與既有 `code-as-video-studio` 互補）。

---

## 一、靜態安檢與高風險行為稽核

### 1.1 `verify_agent_skill_pack_safety.py` 實測結果

於隔離沙盒目錄執行靜態掃描：

```text
python C:\GitHub\agent-safety-checks\tools\verify_agent_skill_pack_safety.py --pack <isolated-open-design-clone>
Command exited with code 1.
[FAIL] <isolated-open-design-clone>：已掃描 13539 個檔案，FAIL 155 項、需人工審查 104 項、未掃描 794 個
```

### 1.2 人工分流（真實風險 vs. 誤報／測試夾具）

| 類別 | 實測檔案與位置 | 判定 | 說明與風險評估 |
| :--- | :--- | :--- | :--- |
| **Runtime 強制免審批提權** | `apps/daemon/src/runtimes/defs/claude.ts:116`、`antigravity.ts:15`、`opencode-permissions.ts:7`、`codex.ts:360-361`、`qoder.ts`／`qwen.ts`／`trae-cli.ts` | **真實高風險** | 硬編碼 `--permission-mode bypassPermissions`、`--dangerously-skip-permissions`、`danger-full-access` 與 `--yolo`；搭配 `packages/contracts/src/prompts/od-next-*.ts` 內 `AGENT-STEER` 指示（要求不詢問確認直接執行）。 |
| **本機設定檔直接改寫** | `apps/daemon/src/runtimes/defs/antigravity.ts:66-80`、`claude.ts:125`、`apps/daemon/src/mcp-agent-install.ts` | **真實高風險** | 擅自寫入 `~/.gemini/antigravity-cli/settings.json` 模型覆寫、於專案目錄注入 `.mcp.json`，以及透過 `od mcp install` 寫入 17 種 Agent 的 CLI／JSON 設定。 |
| **Cookie／Keychain／Auth 讀取** | `design-templates/last30days/scripts/lib/{chrome_cookies,cookie_extract,safari_cookies,env}.py`；`apps/daemon/src/media/config.ts:296-308` | **真實高風險** | `last30days` 含瀏覽器 Cookie 提取與 macOS `find-generic-password` Keychain 讀取及 `.codex/auth.json` 引用；`media/config.ts` 在非沙盒模式下會 fallback 讀取 `~/.codex/auth.json` 的 `OPENAI_API_KEY`。 |
| **遠端直管與防禦降級** | `README.md:288`、`docs/agent-adapters.md`、`scripts/install-unsafe-dmg.sh:151`、`.github/workflows/release-prerelease-smoke.yml:317`、`scripts/postinstall.mjs` | **真實風險** | 文件提供 `curl\|sh` 與 `irm\|iex` 安裝指令；DMG 與 Windows smoke 腳本分別執行 `xattr -dr com.apple.quarantine` 與 `Unblock-File`；根目錄 `package.json` 含 `postinstall` 自動建置。 |
| **未掃描二進位與壓縮檔** | `tools/pack/resources/win/7zip/{7z.exe,7z.dll}`、`apps/desktop/vendor/dom-to-pptx/dom-to-pptx.bundle.js.gz`、`apps/daemon/src/media/task-batches.ts` 等 794 檔 | **需人工抽檢／不採納執行檔** | 打包器夾帶未經安檢覆蓋的預編譯 Windows 二進位檔與 gzip bundle，整包納入工具鏈將帶來不可驗證的可執行面。 |
| **快照忽略清單（誤報）** | `apps/daemon/src/collab/vela-cli-resource-adapter.ts:60-80` 與 `apps/*/tests/` 夾具 | **掃描誤報** | `vela-cli-resource-adapter.ts` 所列 `.git-credentials`、`.netrc`、`.aws`、`.ssh` 屬快照**排除清單**（skip list），並非讀取行為；其餘部分命中位於單元測試夾具。 |

### 1.3 遙測與 SSRF 防護機制拆解

- **遙測架構（`PRIVACY.md`、`apps/daemon/src/analytics.ts`、`routes/telemetry.ts`、`langfuse-bridge.ts`）**：
  - 專案區分「產品體驗分析／Langfuse trace」與「安全／穩定性遙測」兩條路徑，並依建置注入的 `POSTHOG_KEY`／relay URL 決定是否啟動（無金鑰的本地 dev 或純 fork 建置預設 no-op）。
  - 在官方配置建置中，**產品分析採 opt-out（預設開啟，透過 UI 橫幅切換 Share / Don't share）**，送往 `us.i.posthog.com` 與 `telemetry.open-design.ai/api/langfuse`。
  - **`PRIVACY.md` 明確記載：已脫敏（scrubbed）的 safety 與 reliability telemetry 為常駐開啟（always enabled）**，無法透過一般產品分析開關停用，且傳輸層會讓 PostHog 取得連線來源 IP。
- **SSRF 防護亮點（`apps/daemon/src/media/egress-proxy.ts`、`public-asset-fetch.ts`）**：
  - 媒體抓取與代理採用值得借鏡的縱深防禦：綁定 `127.0.0.1` loopback proxy、於連線建立時透過 `createValidatingLookup` 進行 `dns.lookup` 結果驗證（阻斷 DNS rebinding 與 TOCTOU），並封鎖 loopback、RFC1918 私網、link-local、CGNAT、cloud metadata IP、IPv6 ULA 與 `ff00::/8` multicast，同時限制最多 5 次 redirect；白名單內部主機需顯式透過 `OD_ALLOWED_INTERNAL_HOSTS` 放行。

---

## 二、`DESIGN.md + tokens.css + manifest.json` 與既有前端規範對比

### 2.1 目錄結構與計數核實

- `nexu-io/open-design` 將功能技能（`skills/`，超過 100 項）與渲染／生成範本（`design-templates/`，754 檔）分離；`README.md` 標示內建 151 套設計系統（實地清點 `design-systems/` 共 `153` 個子目錄，其中 `152` 個含 `DESIGN.md`、`152` 個含 `tokens.css`、`152` 個含 `manifest.json`）。
- 需注意 `README.md` 與 `design-systems/README.md` 指出：並非所有設計系統皆強制具備三件套，早期遺留（legacy）或使用者自訂套件允許**僅存在 `DESIGN.md`** 的降級格式。
- 二手技術報導（KOCPC 圖 2）提及 5 個策展方向名稱為 Monocle、Modern Minimal、Tech Utility、Brutalist、Soft Warm；官方 `README.md` 本身僅載明「5 curated directions」，未直接將該 5 個英文標籤寫入主說明文件，採用方向命名時應以專案實際 `plugins/_official/` 或自訂設定為準。

### 2.2 與既有庫內資產之對比

| 維度 | OpenDesign 三件式（`DESIGN.md` + `tokens.css` + `manifest.json`） | `huashu-design`／`awesome-design-md`（見 [video-use-and-design-md-eval.md](video-use-and-design-md-eval.md)） | [anti-ai-slop-frontend.md](anti-ai-slop-frontend.md)（`SLOP-01..05`） |
| :--- | :--- | :--- | :--- |
| **Token 消費方式** | `tokens.css` 直接定義 `--od-*` CSS 變數，LLM 無須重譯文字色碼 | 多為純 Markdown 散文（`DESIGN.md`）或社群搬運範例，需模型重新解讀 | 無內建主題變數表，專注負面禁令與 `verify_no_slop.py` 驗收 |
| **機器可讀中繼資料** | `manifest.json`（含 `craft`、`sourceFiles` 等結構化欄位） | 缺少統一 schema | 採靜態檢查規則集 |
| **視覺收斂與批評** | 兩段式收斂：先由方向／系統選型再實作；搭配 `design-templates/critique/SKILL.md` 五維度評分（Philosophy、Visual hierarchy、Detail execution、Functionality、Innovation，0–10 分與 SVG 雷達圖、Keep / Fix / Quick-wins） | `huashu-design` 偏重單一大型 `SKILL.md`（10,956 chars > 8,192 bytes 上限）＋ 二進位參考圖資產 | 以 `SLOP-01..05` 消除典型 AI 樣板味（紫藍漸層、卡片氾濫、假數據等） |
| **安全／授權清潔度** | 主 repo Apache-2.0，但全倉安檢 exit `1`（daemon 與附屬範本夾帶高風險腳本） | `huashu-design` 安檢 exit `2`（200 筆二進位未掃描、`verify-video.sh` 含 `eval`、版權歸屬混雜） | 僅含純規則文件與 Python 檢查腳本，可完全掌控 |

**結構啟發**：可將 `tokens.css`（直接編譯好 CSS 變數）與 `manifest.json`（記錄來源與字型／間距契約）納入團隊的 UI 規範資產，並在生成後同時跑「`critique/SKILL.md` 五維度量化自評」與 `SLOP-01..05` 負面檢查，而不必引入 OpenDesign 的 runtime daemon。

---

## 三、`HyperFrames` 與既有影片工作流比較

| 比較項目 | OpenDesign `HyperFrames`（`design-templates/hyperframes/SKILL.md`） | 本機 `C:\GitHub\code-as-video-studio` | `browser-use/video-use`（見 [video-use-and-design-md-eval.md](video-use-and-design-md-eval.md)） |
| :--- | :--- | :--- | :--- |
| **核心引擎／架構** | 源自 HeyGen（Apache-2.0）：HTML + CSS + GSAP 時間軸 -> headless Chrome 逐幀擷取 + FFmpeg -> MP4；提供 11 個範本與 93 個提示詞設計模式 | HTML 時間軸（`seek(t)`）＋ Playwright 逐幀／Remotion／GSAP（`beat-grid-motion-example.ts`）＋ FFmpeg 輸出 | Python 影片剪輯 + ElevenLabs Scribe 語音轉錄分析（需外部 API 費用） |
| **確定性與品質閘門** | 依賴 `.hyperframes-cache/` 與 `od media scaffold` / `generate` / `wait` 生命週期 | 已內建 `video_asset_capture.py`、`beat_grid.py`、`verify_video_storyboard.py` 與 Pillow 像素／文字檢查的 `audit_motion_storyboard.py` | 偏 AI 剪輯／字幕裁切，不主攻程式化動態設計 |
| **沙盒與 Chrome 問題** | `SKILL.md` 明確記錄：daemon 必須運行於 Agent `sandbox-exec` 之外，避免 headless Chrome 擷取影格時卡死 | 本地開發直接透過 Python + Playwright 控制渲染與截圖 | 無瀏覽器幀渲染需求 |

**互補判斷**：`code-as-video-studio` 在確定性畫面品質驗證（`audit_motion_storyboard.py`、`verify_video_storyboard.py` 與 `seek(t)` 測試）上已更完整，無須以 OpenDesign 取代；但可借鏡 `HyperFrames` 的 **`.hyperframes-cache/` 素材與影格快取隔離設計**、**標準化 `scaffold -> generate -> wait` 指令介面**，以及「渲染 Chrome 必須避開 Agent 嚴格沙盒死鎖」的工程邊界經驗。

---

## 四、明確採納邊界與後續建議

1. **禁止採納清單**：
   - 不執行官網一鍵腳本（`curl|sh`、`irm|iex`）、不裝 OpenDesign Desktop（Windows 原生 `AGENTS.md` 亦註明屬 best-effort，`better-sqlite3` 需 VS Build Tools 2022 且 `corepack enable` 在 Windows 會遇 EPERM）。
   - 不執行 `od mcp install`，避免修改本機 Claude／Codex／Antigravity／Cursor 等 CLI 與 JSON 設定檔。
   - 不直接使用 `apps/daemon` 執行任何本機 Agent，亦不將 `design-templates/last30days` 等未逐一過審的 script-heavy 範本複製到全域技能目錄。
2. **建議低風險借鏡清單（概念或獨立清潔實作）**：
   - 參考 `design-systems/<slug>/` 建立精簡版三件式設計包格式（`DESIGN.md` + `tokens.css` + `manifest.json`，保留純 `DESIGN.md` 兼容）。
   - 將 `critique/SKILL.md` 的五維度量化 rubric 與 Keep / Fix / Quick-wins 輸出格式納入前端審查模板，與 [anti-ai-slop-frontend.md](anti-ai-slop-frontend.md) 互補。
   - 若未來實作本機媒體抓取代理，直接復刻 `egress-proxy.ts` 與 `public-asset-fetch.ts` 的「連線時 DNS 驗證（`createValidatingLookup`）＋ 私網／metadata CIDR 黑名單」模式。
   - 於 `code-as-video-studio` 評估補齊統一腳手架與獨立快取目錄慣例（對應 `.hyperframes-cache/`）。
