# 獨立審查報告：2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval

- reviewer: codex/gpt-6.2-sol@01a241b1-b7b4-7442-896f-04f1028e5fce
- content_sha256: 876c05976e6dde2550c3af0b65153f98978a5113593b0d04096818c865a8eaa5
- role: review；lane: codex；scope: facts, evidence
- reviewed_at: 2026-12-04
- verdict: changes_requested；corrections: 6；source_review: full（作者聲明 full）
- source_ref: codex thread 01a241b1-b7b4-7442-896f-04f1028e5fce

---
# ai-inbox 獨立審查報告

**結論 `changes_requested`，共 6 處更正。** 已完成 `facts`、`evidence`。筆記內容雜湊與指定值相符，審查前後一致。報告供修訂後再審。

- 筆記：[`2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md`](C:/temp/ai-inbox-review-20261204/notes/2026-12-04-appinn-windows-ssh-post-quantum-cryptography-eval.md)
- 角色：`review`
- 內容雜湊：`876c05976e6dde2550c3af0b65153f98978a5113593b0d04096818c865a8eaa5`

## 1. 原始資料讀完度

已讀原站正文，核對作者青小蛙與發布日期 `2026-12-04`。頁面未顯示精確發布秒數。原站留言計數為 0，關聯論壇串只顯示同步主貼，實讀 0 則回覆，未見作者追加說明或網友留言。論壇 JSON 無法讀取，`posts_count` 無法獨立確認。原站與論壇的五張圖都無法開啟，實際判讀 0 張。`source` 本次未完成，沿用作者的 `full`，圖片待補讀。 [原文](https://www.appinn.com/windows-ssh-post-quantum-cryptography/) · [論壇討論串](https://meta.appinn.net/t/topic/97697)

## 2. 事實查核

兩個 Win32-OpenSSH 版本的發行日期與 Preview 定位相符。`10.0.0.0p2-Preview` 的公告確認加入兩種混合式後量子金鑰交換（KEX）。OpenSSH 9.9 加入 `mlkem768x25519-sha256`，10.0 將它設為首選，10.1 起用戶端會對未採用後量子 KEX 的連線發出警告。Git for Windows 發行紀錄支持 `10.6p1` 與 OpenSSL `3.5.9` 的搭配。 [Win32-OpenSSH 10.0 Preview](https://github.com/PowerShell/Win32-OpenSSH/releases/tag/10.0.0.0p2-Preview) · [Win32-OpenSSH 10.4 Preview](https://github.com/PowerShell/Win32-OpenSSH/releases/tag/10.4.0.0p1-Preview) · [OpenSSH 9.9](https://www.openssh.org/txt/release-9.9) · [OpenSSH 10.0](https://www.openssh.org/txt/release-10.0) · [OpenSSH 後量子說明](https://www.openssh.org/pq.html) · [Git for Windows 發行紀錄](https://github.com/git-for-windows/build-extra/blob/main/ReleaseNotes.md)

1. **§0，SNTRUP 名稱的版本。** 9.0 預設使用 `sntrup761x25519-sha512@openssh.com`。9.9 才新增無後綴的名稱。兩端必須有共同啟用的演算法名稱，這項差異會影響相容性判斷。 [9.0 預設清單](https://github.com/openssh/openssh-portable/blob/V_9_0_P1/myproposal.h#L24-L36) · [9.9 發行說明](https://www.openssh.org/txt/release-9.9)
2. **§0，簽章能力。** 更換客戶端、協商後量子 KEX，確實不會自動更換既有 RSA、ECDSA 或 Ed25519 金鑰。版本能力應另外交代，上游 10.4 已加入預設停用的實驗性混合簽章，10.6 已啟用 `ssh-mldsa44-ed25519`。目前連線實際使用哪種簽章仍需驗證。 [OpenSSH 10.4](https://www.openssh.org/txt/release-10.4) · [OpenSSH 10.6](https://www.openssh.org/txt/release-10.6)
3. **§1，Git 內附 SSH 的四項計數。** 上游 10.6p1 原始碼支持列出的四個名稱，其中兩個 SNTRUP 名稱指向同一演算法。建議寫成「四個名稱、三種混合式 KEX」，並區分 `ssh -Q kex` 的支援清單與預設啟用清單。`mlkem768nistp256-sha256` 可出現在前者，未列入上游預設清單。 [演算法表](https://github.com/openssh/openssh-portable/blob/V_10_6_P1/kex-names.c#L65-L80) · [10.6p1 預設清單](https://github.com/openssh/openssh-portable/blob/V_10_6_P1/myproposal.h#L24-L38)

## 3. 證據分級

- **一手來源已確認**：發行狀態、上游演算法與預設清單、Git 的 SSH 覆寫順序，以及 Microsoft 指南的安裝位置與升級前備份步驟。
- **二手來源**：青小蛙的 Windows `9.5p2`、Git 內附 `10.5p1` 與升級結果屬原文作者自述。筆記記載的維護者主機版本、路徑和本機命令結果屬筆記作者回報，本次未在該主機重跑。原文的 AI 破解威脅缺技術證據，筆記已標明。 [原文](https://www.appinn.com/windows-ssh-post-quantum-cryptography/)
- **推算／未查證**：指定版本的 WinGet 套件資訊、本機 Git 子程序的完整路徑、實際協商結果，以及安裝 Preview 後的本機狀態，仍需各自的直接證據。 [WinGet 官方套件目錄](https://github.com/microsoft/winget-pkgs/tree/master/manifests/m/Microsoft/OpenSSH/Preview)

4. **§0，MSI 安裝後的 PATH 與並存。** Microsoft Learn 描述 MSI 路徑與 PATH 更新，專案 Wiki 另列手動加入 PATH 的步驟。兩份文件不足以證明這次 `ADDLOCAL=Client` 安裝一定會調整 PATH、內建版本一定保留，或新版本一定先被找到。保留「可能並存」，將實際命中的路徑與版本列為安裝後驗證。 [Microsoft 升級指南](https://learn.microsoft.com/en-us/troubleshoot/windows-server/system-management-components/upgrade-in-box-openssh-to-latest-openssh-release#option-1-use-an-msi-installer-to-upgrade-openssh-to-the-latest-github-release) · [Win32-OpenSSH MSI 指南](https://github.com/PowerShell/Win32-OpenSSH/wiki/Install-Win32-OpenSSH-Using-MSI)
5. **§1，Git 實際呼叫的 `ssh.exe`。** `core.sshCommand` 與 `GIT_SSH` 為空，仍漏查優先權最高的 `GIT_SSH_COMMAND`。Git for Windows 安裝時也可選外部 OpenSSH。把表格、流程圖及衍生建議改為條件式，待核對 Git 子程序的完整路徑再定案。 [Git SSH 選擇原始碼](https://github.com/git/git/blob/v2.56.0/connect.c#L1096-L1105) · [Git 後備選擇](https://github.com/git/git/blob/v2.56.0/connect.c#L1309-L1324) · [Git for Windows 安裝選項](https://gitforwindows.org/silent-or-unattended-installation.html)
6. **§1，`ssh -G` 的證據界線。** `ssh -G github.com` 顯示套用設定後的 `kexalgorithms` 順序。表格與流程圖應寫「對該主機的設定首選」，實際協商結果則需同一個客戶端的連線紀錄 `kex: algorithm:`。 [OpenSSH `ssh` 手冊](https://man.openbsd.org/ssh#G)

## 4. 已完成任務產出

`task_impact` 不在本次範圍。筆記列出的 `T-20261204-01` 尚未完成。

```json
{
  "verdict": "changes_requested",
  "source_review": "full",
  "source_images": 0,
  "source_replies": -1,
  "corrections": 6,
  "scope": ["facts", "evidence"],
  "findings": [
    {
      "kind": "fact",
      "claim": "§0：上游 OpenSSH 9.0 已預設提供無後綴的 sntrup761x25519-sha512",
      "problem": "9.0 預設用 @openssh.com 名稱，9.9 才新增無後綴名稱。",
      "evidence": "https://www.openssh.org/txt/release-9.9",
      "fix": "列出兩個完整名稱與版本，說明雙方須有共同啟用的名稱。"
    },
    {
      "kind": "fact",
      "claim": "§0：使用者與主機認證簽章仍屬傳統演算法",
      "problem": "既有傳統金鑰不會自動遷移，但用這句描述版本能力會漏掉上游 10.4 的實驗支援與 10.6 已啟用的混合簽章。",
      "evidence": "https://www.openssh.org/txt/release-10.6",
      "fix": "分別交代既有金鑰、版本支援及連線所用簽章。"
    },
    {
      "kind": "fact",
      "claim": "§1：Git 內附 SSH 支援四項混合式後量子 KEX",
      "problem": "四個名稱對應三種演算法。兩個 SNTRUP 名稱指向同一實作。",
      "evidence": "https://github.com/openssh/openssh-portable/blob/V_10_6_P1/kex-names.c#L65-L80",
      "fix": "改成三種演算法、四個名稱，分別列出支援與預設啟用清單。"
    },
    {
      "kind": "evidence",
      "claim": "§0：MSI 修改系統 PATH，舊版預設仍會並存",
      "problem": "通用 MSI 說明沒有證實指定 Client 安裝在該主機的 PATH 排序與內建程式保留狀態。",
      "evidence": "https://github.com/PowerShell/Win32-OpenSSH/wiki/Install-Win32-OpenSSH-Using-MSI",
      "fix": "改為可能並存，安裝後核對命令來源與版本。"
    },
    {
      "kind": "evidence",
      "claim": "§1：Git SSH 遠端預設走 Git 內附 10.6p1",
      "problem": "未交代 GIT_SSH_COMMAND 與安裝選項，也未提供 Git 實際啟動的 SSH 完整路徑。",
      "evidence": "https://github.com/git/git/blob/v2.56.0/connect.c#L1096-L1105",
      "fix": "先寫成條件式，補上覆寫檢查與實際子程序路徑。"
    },
    {
      "kind": "evidence",
      "claim": "§1：用 ssh -G 的首選推論連線已採用指定 KEX",
      "problem": "ssh -G 只輸出套用設定後的偏好清單，未和伺服器協商。",
      "evidence": "https://man.openbsd.org/ssh#G",
      "fix": "將表格和流程圖標為設定首選，實際連線另引用 kex: algorithm: 紀錄。"
    }
  ],
  "task_impact": []
}
```
