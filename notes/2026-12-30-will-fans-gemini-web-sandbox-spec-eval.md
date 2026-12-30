---
id: "2026-12-30-will-fans-gemini-web-sandbox-spec-eval"
title: "Will 保哥《Gemini 網頁版遠端電腦沙盒分析（gemini-sandbox-report）》評估：Debian 12 軟硬體規格、ASN 396178 代理出口與 VPN／VPS 替代邊界"
source_url: "https://www.facebook.com/will.fans/posts/pfbid021iXEDp3Gdhv1Y6idY58T6KiEAuqRSMoTUWdqyPMfRerhgMoqvZn6PdSt95fxYNX2l"
source_urls:
  - "https://www.facebook.com/will.fans/posts/pfbid021iXEDp3Gdhv1Y6idY58T6KiEAuqRSMoTUWdqyPMfRerhgMoqvZn6PdSt95fxYNX2l"
  - "https://www.facebook.com/share/1FGVKKLGAF/"
  - "https://gemini-sandbox-report.gh.miniasp.com/"
  - "https://github.com/doggy8088/gemini-sandbox-report"
source_platform: "Facebook (Will 保哥的技術交流中心) / GitHub Pages"
author: "Will 保哥 (黃保翕 / doggy8088)"
analyzed_at: "2026-12-30"
analyzed_by: "antigravity"
written_by: "antigravity/gemini-4-neon-high@3bb0b258-cef9-4de9-8438-84e78c62acab"
status: archived
cluster: 3
cluster_role: "Gemini雲端沙盒規格"
short_title: "保哥Gemini網頁沙盒規格實測"
source_review: partial
source_reviewed_at: "2026-12-30"
source_images: 1
source_replies: 17
source_review_note: "2026-12-30 已完整讀取 Facebook 主貼文（posts/1615080700646013，分享短網址 1FGVKKLGAF，736 心情／40 留言／126 分享）、連結預覽圖 og-image.png、靜態報告全頁（gemini-sandbox-report.gh.miniasp.com）與對應 GitHub 公開倉庫（doggy8088/gemini-sandbox-report）；留言區讀取前 13 則熱門留言與 4 則作者回覆（未展開全部 40 則），故標記 partial。"
tags:
  - gemini-web
  - google-ai-pro
  - linux-sandbox
  - debian-12
  - proxy-egress
  - facebook
---

# Will 保哥《Gemini 網頁版遠端電腦沙盒分析（gemini-sandbox-report）》評估：Debian 12 軟硬體規格、ASN 396178 代理出口與 VPN／VPS 替代邊界

- **來源貼文**：[Will 保哥的技術交流中心 Facebook 貼文](https://www.facebook.com/will.fans/posts/pfbid021iXEDp3Gdhv1Y6idY58T6KiEAuqRSMoTUWdqyPMfRerhgMoqvZn6PdSt95fxYNX2l)（分享短網址 `https://www.facebook.com/share/1FGVKKLGAF/`；解析編號 `posts/1615080700646013`；`2026-11-28 15:07 +08:00` 發表；`736` 心情／`40` 留言／`126` 分享）
- **外部報告與原始倉庫**：[Gemini 沙盒總覽靜態報告](https://gemini-sandbox-report.gh.miniasp.com/) ｜ [`doggy8088/gemini-sandbox-report`](https://github.com/doggy8088/gemini-sandbox-report)（公開、無 JS 單頁 HTML，內含 `CNAME`、`index.html`、`og-image.png`；`2026-11-28` 建立與推送；`0` Stars／`0` Forks、`license: null` 未宣告授權，查核日 `2026-12-30`）
- **分析日期**：`2026-12-30`
- **當前狀態**：`⚪ 已封存 (Archived)`
- **相關交叉參照**：
  - [`notes/2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md`](2026-11-22-bnext-google-ai-pro-8-tools-antigravity-flow-eval.md)（Google AI Pro 訂閱工具總覽）
  - [`notes/2026-12-08-es2idea-google-ai-pro-colab-comfyui-eval.md`](2026-12-08-es2idea-google-ai-pro-colab-comfyui-eval.md)（Google AI Pro 每月 200 個 Colab CU 的 GPU 算力路線）
  - [`notes/2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md`](2026-12-14-michaelng-2001-gemini-web-custom-mcp-local-bridge-eval.md)（Gemini 網頁版外接自訂遠端 HTTPS MCP 架構）

---

## 0. 原始資料盤點

- **作者圖片**：`og-image.png`（貼文連結預覽卡，標示標題「Gemini 沙盒總覽：網路節點分析與 Debian 12 軟硬體規格」、對外代理節點 IP `136.121.27.196`、`Debian 12` / `Linux 6.12 · x86_64` 與 `159` 個預裝 Python 套件）。無獨立上傳圖片或影片。
- **作者留言補充**：
  - 回覆張振豪：以「一句話：能用美國 IP 上網」概括貼文重點。
  - 回覆 Champion Peng：操作方式為「說說話」（透過對話讓 Gemini 操作沙盒）。
  - 回覆 Eric Lee 與 Ivy Charlotte（附手機版 *Network access for remote computer* 開關截圖）：明確表示該開關目前需排隊、採分批開放，並非所有訂閱帳號立即可開啟。
- **網友留言重點**：
  - 魏銘延：指出規格與 ChatGPT / Codex CLI 提供的雲端電腦相近，差異在於磁碟空間（68 GB）相對較大且訂閱價格具性價比。
  - 李博倫：詢問能否安裝 Docker 並託管 MCP，以取代每月 6 美元的 DigitalOcean Droplet。
  - 沈睿均、Sakura Lin、林士哲：反映五折／黑五優惠受 Google 家庭群組機制與帳號資格限制，且部分用戶無法打開遠端電腦網路存取開關。
- **對分析的影響**：留言區揭露「分批開放／排隊」現況與「能否取代常駐 VPS／VPN」兩個核心誤解；靜態報告與貼文正文亦存在 `159` vs `161` 個 Python 套件差異及 `/24` 子網表漏點格式錯誤，均納入第 2 節 CQR 檢驗。

---

## 1. 核心內容摘要（5W1H 初篩）

- **Who（作者背景）**：Will 保哥（黃保翕／`doggy8088`），台灣技術社群講師與 MVP，對自己帳號下已開放「允許遠端電腦存取網路」的 Gemini 網頁版沙盒執行盤點，並發布單頁靜態報告（無 JavaScript）。
- **What（核心產出）**：彙整同一個 Gemini 任務沙盒的「對外網路身分」與「對內 Debian 12 軟硬體規格與預裝工具鏈」快照。
- **Why（為解決什麼問題）**：釐清 Google AI Pro 附帶的遠端電腦執行環境到底具備哪些運算資源、套件與對外網路屬性，而非僅停留在「對話介面」認知。
- **How（架構與規格總覽）**：

```text
+-------------------------------------------------------------------+
|               Gemini Web App — Task Mode 遠端電腦沙盒             |
+-------------------------------------------------------------------+
|  對內環境（KVM 全虛擬化 / 單 NUMA）                               |
|  - OS：Debian GNU/Linux 12 (bookworm), 1,314 apt 套件             |
|  - Kernel：6.12.105+ (x86_64) SMP                                 |
|  - CPU：Intel Xeon Platinum 8481C（2 物理核、無 HT、L3 105 MiB）  |
|  - RAM / Swap / GPU：7.8 GiB（6.9 GiB 可用）/ 無 Swap / 無 GPU    |
|  - 磁碟：68 GB（/ 49 GB 已用 7.1 GB；/dev/vdb 19 GB 已用 0.4 GB） |
|  - 權限：非 root 隔離、系統設定目錄唯讀、允許免密碼 sudo apt-get  |
+-------------------------------------------------------------------+
                                  │
                     Task settings 開啟網路存取
                       （預設離線；分批開放）
                                  ▼
+-------------------------------------------------------------------+
|  對外代理出口（Google Cloud Agent Proxy）                         |
|  - IPv4：136.121.27.196（offset 964/2,047 in 136.121.24.0/21）    |
|  - rDNS：google-proxy-136-121-27-196.google.com                   |
|  - ASN：396178（G-CLOUD-AGENT-TRAFFIC - Google LLC）              |
|  - 區域 / 時區：United States (US) / America/New_York             |
|  - 暴露面：Shodan 0 開放埠 / 0 已知漏洞                           |
+-------------------------------------------------------------------+
```

  - **對外網路節點分析（查詢日 `2026-11-28`）**：
    - `IPv4`：`136.121.27.196`，位於 `136.121.24.0/21`（共 `2,048` 個連續 IP，跨 `.24`–`.31` 八個 `/24` 區段；目標位於 `136.121.27.0/24`，offset `964 / 2,047`、`47.1%`）。
    - `rDNS`：`google-proxy-136-121-27-196.google.com`。
    - `ASN`：`AS396178`（`G-CLOUD-AGENT-TRAFFIC - Google LLC`；據 ARIN／IPinfo 公開資訊，該 ASN 於 2025 年 5 月註冊，供 Google Cloud 相關代理與客戶流量使用）。
    - 區域與時區：`United States (US)`／`America/New_York`。
    - 情資訊號與暴露面：`isDatacenter: true`、`Proxy: true`、`isVpnOrProxy: true`、`torExit: false`、`isPrivate: false`；Shodan InternetDB 回報 `available: true`、`ports: []`（0 開放埠）、`vulns: []`（0 已知漏洞）、`tags: []`。
    - 5 項外部查詢端點（`3 / 5` 有效）：`ripestat`（成功）、`shodan-internetdb`（成功）、`cloudflare-doh`（成功）、`rdap`（`HTTP 403` 受限，`rdapHandle` 與 `abuseContact` 為 null）、`abuseIpDb`（`status: unknown`）。報告未另列對外網域可達性矩陣。
  - **硬體、虛擬化與 CPU 指令集**：
    - `Intel Xeon Platinum 8481C`（Sapphire Rapids），1 Socket、2 物理核心、無 HT、`BogoMIPS 4400.00`；L1d `48 KiB` + L1i `32 KiB`、L2 `2 MiB / instance`、L3 共用 `105 MiB`。
    - 指令集支援 `AVX-512F/VL`、`AVX-512 VNNI`、`BF16/FP16`、`AVX2+FMA`、`AES-NI/VAES`、`SHA-NI`。
    - 記憶體 `7.8 GiB`（`6.9 GiB` 可用；圖表拆分為閒置 `6.7 GiB` [83.3%]、行程佔用 `0.83 GiB` / `847 MiB` [10.3%]、緩衝快取 `0.51 GiB` / `521 MiB` [6.3%]），無 Swap、無 GPU。
  - **預裝工具鏈與執行時期**：
    - 語言與編譯：`Python 3.11.2`（`pip 24.2`）、`Node.js v18.20.4`（`npm 9.2.0`）、`OpenJDK 17.0.21`、`GCC 12.2.0`、`G++ 12.2.0`、`GNU Make 4.3`。
    - CLI 與網路影音：`Git 2.39.5`、`cURL 7.88.1`（HTTP/2、Brotli、Zstd）、`Wget 1.21.3`、`FFmpeg 5.1.9`、`jq 1.6`、`OpenSSH`、`unzip`、`tar`。
    - 文件排版、OCR 與無頭瀏覽器：`LibreOffice 7.4.7.2`、`pdfTeX 3.141592653`（TeX Live 2022）、`Chromium 156` + `chromedriver`、`Poppler`（`pdftoppm` / `pdfinfo`）、`Tesseract OCR`、`Noto CJK`（繁中字型）。
  - **預裝 Python 套件（報告頁共 `159` 個）**：
    - 分類分布：系統／格式與基礎工具 `52`（32.7%）、Web 框架／網路與自動化 `39`（24.5%）、文件與 PDF 處理 `35`（22.0%）、資料科學與數值運算 `18`（11.3%）、視覺化／影像與影音 `15`（9.4%）。
    - 代表套件：資料科學與最佳化（`numpy 2.1.3`、`pandas 2.2.3`、`scipy 1.15.2`、`geopandas 1.0.1`、`shapely 2.1.2`、`pyarrow 26.0.0`、`fastparquet 2026.9.0`、`onnxruntime 1.31.1`、`ortools 9.14.6206`、`sympy 1.13.3`、`magika 0.6.3`）；視覺化／影音／OCR（`matplotlib 3.10.1`、`seaborn 0.13.2`、`opencv-python 4.11.0.86`、`pillow 11.1.0`、`moviepy 2.2.1`、`av 10.0.0`、`imageio 2.37.0`、`imageio-ffmpeg 0.6.0`、`pydub 0.25.1`、`pytesseract 0.3.13`、`pycairo 1.20.1`）；Office／PDF 轉檔（`python-docx 1.1.2`、`python-pptx 1.0.2`、`openpyxl 3.1.5`、`xlrd 2.0.1`、`xlsxwriter 3.2.9`、`reportlab 4.3.1`、`weasyprint 70.0`、`markitdown 0.1.7`、`pdfplumber 0.11.9`、`pdfminer.six 20251230`、`pdf2image 1.17.0`、`pypdf 6.21.4`、`PyPDF2 3.0.1`、`pypdfium2 5.14.0`、`fpdf 1.7.2`、`fpdf2 2.9.0`、`PyLaTeX 1.4.2`、`EbookLib 0.20`、`striprtf 0.0.28`、`markdownify 1.2.3`、`html2text 2025.4.15`）；Web／網路／自動化（`fastapi 0.92.0`、`starlette 0.26.1`、`uvicorn 0.17.6`、`pydantic 1.10.4`、`selenium 4.8.3`、`beautifulsoup4 4.15.0`、`lxml 5.3.1`、`httpx 0.23.3`、`requests 2.32.5`、`grpcio 1.76.0`、`aiortc 1.4.0`、`trio 0.22.0`、`trio-websocket 0.9.2`、`cryptography 38.0.4`、`pyOpenSSL 23.0.0`）。
  - **擴充與安全邊界**：非 root 隔離使用者且系統設定目錄唯讀，但允許免密碼 `sudo apt-get` 安裝系統套件，`pip install`／`npm install` 則安裝於使用者目錄。
- **When & Where（適用時機）**：適合需要免污染本機環境的一次性資料分析、Office／PDF／LaTeX（含繁中 Noto CJK）轉檔、輕量 OCR 與公開資料抓取任務；前提是帳號已通過分批開放並手動啟用 Task settings 的遠端電腦網路存取。
- **Key Metrics / Numbers（關鍵指標）**：`2` 核 Xeon 8481C、`7.8 GiB` RAM（可用 `6.9 GiB`、無 Swap、無 GPU）、`68 GB` 磁碟（`/` `49 GB`＋`/dev/vdb` `19 GB`）、`1,314` apt 套件、`159` Python 套件（報告頁口徑；FB 貼文寫 `161`）、`ASN 396178`、`136.121.24.0/21`（`2,048` IP）、Shodan `0` 開放埠／`0` 漏洞。

---

## 2. CQR 深入論證檢驗

- **Claim（核心主張）**：在 Gemini 網頁版「任務設定」開啟允許遠端電腦存取網路後，等同取得一台網路出口位於美國或新加坡、工具鏈齊備且可全天使用的 Linux 主機，甚至「連 Surfshark VPN 都不用訂」。
- **Evidence（實驗數據與資料核對）**：
  - 靜態報告提供了單一時間點（`2026-11-28`）對 `136.121.27.196` 的 RIPEstat／Shodan／Cloudflare DoH 查詢結果，以及 Debian 12 硬體與預裝套件清單。
  - **已核實的兩處資料落差**：
    1. Python 套件總數：Facebook 貼文正文寫 `161` 個，但靜態報告頁內文、預覽圖 `og-image.png` 與 `#packages` 表格全部為 **`159`** 個（表格已包含 `pip 24.2`、`setuptools 80.9.0`、`wheel 0.45.1`），兩者相差 2 個且報告未說明差異原因（推測為不同時間點快照或統計口徑差異）。
    2. 子網表格筆誤：報告的 `/24` 拆分表將 `136.121.24.0/24` 至 `136.121.31.0/24` 誤植為 `136.121.240/24` 至 `136.121.310/24`（漏打最後一個小數點），正確網段以正文 `136.121.24.0/21` 與 `136.121.27.0/24` 為準。
  - **證據缺口**：貼文提及出口位於「美國或新加坡」，但報告僅測得單一美國節點（`136.121.27.196`），未附新加坡節點實測；亦未附目標網站（串流、電商、反爬蟲站點）對該代理 IP 的可達性／封鎖率測試。
- **Reasoning（推論邏輯與四大邊界）**：
  1. **不可取代個人 VPN**：`ASN 396178` 代理出口僅作用於沙盒內部發出的指令與請求，無法為本機作業系統或日常瀏覽器提供 VPN 隧道；且 `rDNS` 明含 `google-proxy-*`、情資訊號標記 `isDatacenter: true` 與 `isVpnOrProxy: true`，對地理鎖區或反資料中心代理的網站辨識度極高。
  2. **不可取代常駐 VPS／託管 MCP（回應留言區 DigitalOcean 提問）**：Shodan 顯示 `0` 開放進站埠，屬任務導向出站沙盒而非可對外提供服務的 24×7 VPS；且依 Google 官方說明，關閉遠端電腦網路存取會中斷環境並永久清除該遠端電腦上的檔案、指令紀錄與自訂設定，亦無長期常駐 SLA 保證。
  3. **記憶體與算力天花板**：無 GPU、無 Swap、`6.9 GiB` 可用記憶體，不適合大型影片轉檔、模型推理或高記憶體負載任務；Google AI Pro 用戶的 GPU 算力需求仍應使用 Colab 每月 200 CU。
  4. **安全與隱私紅線**：開啟網路存取後，沙盒讀取外部不可信內容存在惡意程式碼與提示注入風險；且多筆任務共用底層工作區直至逾期或手動清除，嚴禁於其中存放個人憑證、API Key 或敏感私密資料。

---

## 3. 啟發與適用性評估

- **對應現有系統 / 專案**：
  - 補齊維護者 Google AI Pro 工具分工矩陣的「臨時雲端 CPU 沙盒」定位：
    - **本機持久化開發與多 Agent 編排**：Antigravity / Claude Code / Codex（本機 Windows 11 倉庫與 worktree）。
    - **雲端 GPU 算力（模型推理／生圖／影片）**：Google Colab（200 CU，見 [`2026-12-08-es2idea-google-ai-pro-colab-comfyui-eval.md`](2026-12-08-es2idea-google-ai-pro-colab-comfyui-eval.md)）。
    - **臨時免污染 CPU 沙盒**：Gemini 網頁版 Task mode 遠端電腦（內建 LibreOffice／TeX Live／Noto CJK／Tesseract／Chromium／`markitdown`／`weasyprint`／`ortools`），適合快速處理公開資料抓取與一次性文件轉檔。
- **落差與採納判斷**：
  - **值得採納的部分**：將本篇記錄為環境規格基準（未來若帳號取得遠端電腦網路存取開關，可直接依本規格評估是否丟進沙盒執行）。
  - **不適用 / 無需導入的部分**：`doggy8088/gemini-sandbox-report` 僅為作者個人掃描結果的靜態展示頁（無 JS、無可重複執行腳本、`license: null` 未宣告授權），不需 fork 或導入工具。

---

## 4. 拆解待辦事項與歸檔決議

- **狀態決議**：維持 `status: archived`，不建立衍生待辦。
- **理由**：本篇為環境規格基準與社群觀點查核（無可導入工具、無待實作程式缺口），且對應功能仍在 Google 分批開放佇列中；依 `AGENTS.md` 規範直接封存備查，不強湊任務。
