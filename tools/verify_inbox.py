#!/usr/bin/env python3
"""
tools/verify_inbox.py
驗證 ai-inbox 的契約完整性（CI 與本地共用）：
1. notes/ 檔名、YAML frontmatter 必要欄位與狀態值合法，id 與檔名一致；每篇都歸入知識圖譜集群。
2. 任務 ID 在全庫只定義一次、格式符合範本；被引用的 ID 都有定義。
3. 筆記 status 與底下任務完成度一致。
4. README.md 自動產生區塊與 notes/ 同步（等同 build_index.py --check）。
5. README / notes / templates 內的相對連結都指向存在的檔案，大小寫也要一致。
6. 沒有機密字串或無法公開解析的內部 Session 連結。
7. 會提交的檔案不得出現私人稱謂（公開 repo 用面向公眾的措辭）。
8. 會提交的檔案不得出現帶真實帳號的本機家目錄路徑（C:\\Users\\<帳號>、/Users/<帳號>、/home/<帳號>），
   改寫成 %USERPROFILE% 或 ~。私有 repo 寫真名並標「（私有）」，不再用別名。
9. 獨立審查紀錄（tools/review_ledger.py、docs/review-pipeline-plan.md）：新筆記與改過內容的舊筆記要有
   written_by，審查者不是作者，紀錄對得上現行內容雜湊，該覆核的有強模型 audit；待審超過寬限天數就失敗。
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index as bi  # noqa: E402

FILENAME = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
REQUIRED_KEYS = ("id", "title", "source_url", "analyzed_at", "status")
SECRET_PATTERNS = {
    "GitHub token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}",
    "AWS access key": r"\bAKIA[0-9A-Z]{16}\b",
    "Anthropic / OpenAI key": r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}",
    "Google API key": r"\bAIza[0-9A-Za-z_-]{35}\b",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    "內部 Session 連結": r"conversation://",
}
LINK = re.compile(r"\]\((?!https?://|mailto:|#|<)([^)\s]+)\)")
# 頂層核取方塊：`- `、`* `、`+ `、`1. `、`1) ` 都會被 Markdown 畫成待辦，總表只認 `- [ ] ` 開頭的任務行。
# 最多 3 格縮排仍是頂層清單（CommonMark）；2026-11-21 稽核補強，原本只抓 `- [ ] `，換成 `* [ ] ` 就漏掉。
CHECKBOX_PREFIX = r"^ {0,3}(?:[-*+]|\d{1,9}[.)])[ \t]+\[[ xX]\](?:[ \t]|$)"


def rel(path: Path) -> str:
    try:
        return path.relative_to(bi.REPO_ROOT).as_posix()
    except ValueError:
        return path.name


SOURCE_REVIEW_VALUES = ("full", "partial", "unavailable")


def check_source_review(name: str, meta: dict) -> list[str]:
    """原始資料（文字、作者圖片、留言）是否全部看過：見 AGENTS.md 第 3 節。"""
    review = str(meta.get("source_review", "")).strip()
    if review not in SOURCE_REVIEW_VALUES:
        return [f"{name}: frontmatter 'source_review' 需為 {'/'.join(SOURCE_REVIEW_VALUES)}（貼文文字、作者圖片、留言都要看過）"]
    errors = []
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(meta.get("source_reviewed_at", "")).strip()):
        errors.append(f"{name}: 'source_reviewed_at' 需為 YYYY-MM-DD（原始資料重審日期）")
    if review in ("partial", "unavailable") and not str(meta.get("source_review_note", "")).strip():
        errors.append(f"{name}: source_review 為 {review} 時要填 'source_review_note' 說明哪些沒看到、為什麼")
    if review == "unavailable":
        return errors
    for key in ("source_images", "source_replies"):
        if not re.fullmatch(r"\d+", str(meta.get(key, "")).strip()):
            errors.append(f"{name}: source_review 為 {review} 時 '{key}' 需為非負整數（實際看過的數量，可為 0）")
    return errors


def check_notes(notes: list[bi.Note]) -> list[str]:
    errors = []
    for n in notes:
        name = n.path.name
        if not FILENAME.match(name):
            errors.append(f"{name}: 檔名需為 YYYY-MM-DD-<slug>.md（slug 用小寫英數與連字號）")
        open_at = bi.unclosed_fence_line(n.path.read_text(encoding="utf-8").split("\n"))
        if open_at is not None:
            errors.append(f"{name}:{open_at}: 程式碼圍欄到檔尾都沒有關閉，之後的任務會被當成程式碼而讀不到")
        if not n.meta:
            errors.append(f"{name}: 缺少或無法解析 YAML frontmatter")
            continue
        for key in REQUIRED_KEYS:
            if not n.meta.get(key):
                errors.append(f"{name}: frontmatter 缺少必要欄位 '{key}'")
        if n.meta.get("id") and n.meta["id"] != n.slug:
            errors.append(f"{name}: frontmatter id '{n.meta['id']}' 與檔名不一致")
        if n.meta.get("analyzed_at") and not name.startswith(n.meta["analyzed_at"]):
            errors.append(f"{name}: analyzed_at '{n.meta['analyzed_at']}' 與檔名日期不一致")

        if n.meta.get("cluster") not in bi.CLUSTERS:
            errors.append(f"{name}: frontmatter 'cluster' 需為 {'/'.join(bi.CLUSTERS)} 之一（知識圖譜集群）")
        for key in ("cluster_role", "short_title"):
            if not n.meta.get(key):
                errors.append(f"{name}: frontmatter 缺少知識圖譜欄位 '{key}'")
        role = n.meta.get("cluster_role", "")
        if role and len(role) > bi.MAX_CLUSTER_ROLE_LEN:
            errors.append(f"{name}: frontmatter 'cluster_role' 長度 {len(role)} 超過上限 {bi.MAX_CLUSTER_ROLE_LEN} 字元")

        errors.extend(check_source_review(name, n.meta))

        status = n.meta.get("status", "")
        if status and status not in bi.STATUSES:
            errors.append(f"{name}: status '{status}' 不合法，需為 {'|'.join(bi.STATUSES)}")
        elif status:
            expected = bi.expected_note_status(n)
            if status != expected:
                done = sum(t.done for t in n.tasks)
                arch = sum(t.archived for t in n.tasks)
                errors.append(
                    f"{name}: status 應為 '{expected}'（任務已做 {done}、不做 {arch}、總計 {len(n.tasks)}），目前為 '{status}'"
                )

        for t in n.tasks:
            if t.priority not in bi.PRIORITIES:
                errors.append(f"{name}:{t.line}: {t.id} 優先級 '{t.priority}' 不合法，需為 高/中/低")
            if not t.fields.get("目標範圍"):
                errors.append(f"{name}:{t.line}: {t.id} 缺少「目標範圍」欄位")
            if t.done and not bi.filled(t.fields.get("實作紀錄 / 證據", "")):
                errors.append(f"{name}:{t.line}: {t.id} 已勾選完成但沒有「實作紀錄 / 證據」")
            if t.done and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", t.fields.get("完成日期", "").strip()):
                errors.append(f"{name}:{t.line}: {t.id} 已勾選完成但「完成日期」不是 YYYY-MM-DD")
    return errors


def check_dod_artifacts(notes: list[bi.Note]) -> list[str]:
    """已做任務的 DoD 要求產出的本 repo 檔案必須存在。"""
    return [
        f"{rel(n.path)}: {t.id} 標為已做，但 DoD 要求的檔案不存在：{p}"
        for n in notes for t in n.tasks if t.done
        for p in bi.missing_dod_artifacts(t)
    ]


def check_task_ids(notes: list[bi.Note], texts: dict[Path, str]) -> list[str]:
    errors = []
    defined: dict[str, bi.Task] = {}
    for t in (t for n in notes for t in n.tasks):
        if t.id in defined:
            prev = defined[t.id]
            errors.append(f"任務 ID 重複定義：{t.id}（{prev.note.path.name}:{prev.line} 與 {t.note.path.name}:{t.line}）")
        defined.setdefault(t.id, t)

    # 抓出看起來像任務定義、但不符合範本格式（因此不會進總表）的行（略過程式碼圍欄）
    loose = re.compile(rf"{CHECKBOX_PREFIX}.*{bi.TASK_ID}")
    for n in notes:
        for idx, line in bi.iter_outside_fences(texts[n.path].split("\n")):
            lineno = idx + 1
            if loose.match(line) and not bi.TASK_LINE.match(line):
                errors.append(f"{n.path.name}:{lineno}: 任務行格式不符範本，總表讀不到：{line[:60]}…")

    for path, text in texts.items():
        # 圍欄內是範例文字（例如範本示範的任務行），其中的編號不算引用
        visible = "\n".join(line for _, line in bi.iter_outside_fences(text.split("\n")))
        for ref in sorted(set(re.findall(bi.TASK_ID, visible)) - set(defined)):
            errors.append(f"{rel(path)}: 引用了未定義的任務 {ref}")
    return errors


def check_idless_checkboxes(notes: list[bi.Note], texts: dict[Path, str]) -> list[str]:
    """圍欄外、行首的核取方塊若不含任務 ID，總表讀不到，一律報錯（templates/ 不在 notes 內，不掃）。"""
    idless = re.compile(CHECKBOX_PREFIX)
    errors = []
    for n in notes:
        for idx, line in bi.iter_outside_fences(texts[n.path].split("\n")):
            if idless.match(line) and not re.search(bi.TASK_ID, line):
                errors.append(f"{n.path.name}:{idx + 1}: 待辦行缺任務 ID，總表讀不到：{line[:60]}…")
    return errors


def wrong_case(base: Path, target: str, listing: dict[Path, set[str]]) -> str | None:
    """連結的大小寫與實際檔名不同時回傳實際寫法。Windows 不分大小寫會放行，GitHub 上卻是死連結。"""
    here = base
    for part in Path(target).parts:
        if part == "..":
            here = here.parent
            continue
        if here not in listing:
            listing[here] = {p.name for p in here.iterdir()} if here.is_dir() else set()
        if part not in listing[here]:
            return next((n for n in sorted(listing[here]) if n.lower() == part.lower()), None)
        here = here / part
    return None


def check_links(texts: dict[Path, str]) -> list[str]:
    errors = []
    listing: dict[Path, set[str]] = {}
    for path, text in texts.items():
        for _, line in bi.iter_outside_fences(text.split("\n")):
            stripped = re.sub(r"`[^`\n]+`", "", line)
            for target in LINK.findall(stripped):
                target = unquote(target.split("#", 1)[0].split("?", 1)[0])
                if target and not (path.parent / target).exists():
                    errors.append(f"{rel(path)}: 連結目標不存在 {target}")
                elif target and (actual := wrong_case(path.parent, target, listing)):
                    errors.append(f"{rel(path)}: 連結大小寫與實際檔名不同 {target}（實際是 {actual}）")
    return errors


def check_catalog_coverage(readme_text: str, catalog_text: str | None = None) -> list[str]:
    errors = []
    if "<!-- BEGIN GENERATED: catalog -->" not in readme_text:
        errors.append("README.md: 缺少 <!-- BEGIN GENERATED: catalog --> 標記")
        return errors
    if "docs/CATALOG.md" not in readme_text:
        errors.append("README.md: 缺少指向 docs/CATALOG.md 的連結")
    if catalog_text is None:
        if not bi.CATALOG_FILE.exists():
            return [*errors, "docs/CATALOG.md 不存在，請執行：python tools/build_index.py"]
        catalog_text = bi.CATALOG_FILE.read_text(encoding="utf-8")
    docs_dir = bi.REPO_ROOT / "docs"
    for p in sorted((bi.REPO_ROOT / "tools").glob("*.py")):
        if not p.name.startswith("_") and f"../tools/{p.name}" not in catalog_text:
            errors.append(f"docs/CATALOG.md: 產出物導覽漏列 tools/{p.name}")
    for p in sorted(docs_dir.rglob("*.md")):
        rel_doc = p.relative_to(bi.REPO_ROOT).as_posix()
        rel_from_docs = p.relative_to(docs_dir).as_posix()
        if f"./{rel_from_docs}" not in catalog_text:
            errors.append(f"docs/CATALOG.md: 產出物導覽漏列 {rel_doc}")
    for p in sorted([*(bi.REPO_ROOT / "templates").glob("*.md"), *(bi.REPO_ROOT / "templates").glob("*/SKILL.md")]):
        rel_tpl = p.relative_to(bi.REPO_ROOT).as_posix()
        if f"../{rel_tpl}" not in catalog_text:
            errors.append(f"docs/CATALOG.md: 產出物導覽漏列 {rel_tpl}")
    return errors


SESSION_LINK_LABEL = "內部 Session 連結"


def check_secrets(texts: dict[Path, str], skip_labels: tuple[str, ...] = ()) -> list[str]:
    errors = []
    for path, text in texts.items():
        for label, pattern in SECRET_PATTERNS.items():
            if label in skip_labels:
                continue
            if re.search(pattern, text):
                errors.append(f"[!] {rel(path)}: 偵測到疑似{label}")
    return errors


SCANNED_SUFFIXES = {".md", ".json", ".py", ".yml", ".yaml", ".txt", ".html", ".js", ".ts", ".tsx", ".sh", ".ps1", ".toml"}

# 家目錄路徑裡的帳號名稱：C:\Users\x、C:/Users/x、/c/Users/x、/Users/x、/home/x（含 JSON 的 \\ 跳脫）
HOME_PATH = re.compile(r"(?i)(?:\b[a-z]:|/[a-z]|(?<![\w.]))(?:\\{1,2}|/)(?:users|home)(?:\\{1,2}|/)([^\\/\s'\"`<>|*?:、，。（）)]+)")
# 範例用的佔位帳號與系統帳號，不是真實帳號
PLACEHOLDER_ACCOUNTS = {"username", "user", "<username>", "admin", "test", "me", "x", "you", "public",
                        "default", "all users", "%username%", "$env:username", "$user", "...", "…"}


def check_home_paths(scan: dict[Path, str]) -> list[str]:
    errors = []
    for path, text in scan.items():
        names = sorted({m.group(1) for m in HOME_PATH.finditer(text)
                        if m.group(1).lower() not in PLACEHOLDER_ACCOUNTS and not m.group(1).startswith(("<", "$", "%"))})
        for name in names:
            errors.append(f"[!] {rel(path)}: 出現帶真實帳號 '{name}' 的家目錄路徑，請改寫為 %USERPROFILE% 或 ~")
    return errors

# 公開 repo 不使用私人稱謂；詞彙以跳脫碼寫，避免本檔自己被掃到
SELF_REFERENCES = ("\u4e3b\u4eba", "\u5c0f\u514b", "\u5c0f\u746a")


def check_self_references(scan: dict[Path, str]) -> list[str]:
    errors = []
    for path, text in scan.items():
        for word in SELF_REFERENCES:
            if word in text:
                errors.append(f"{rel(path)}: 出現私人稱謂「{word}」，請改用面向公眾的措辭（如「維護者」）")
    return errors


def tracked_texts() -> dict[Path, str]:
    """會被提交的文字檔：已追蹤＋未追蹤但沒被 .gitignore 排除（新筆記在 git add 前就要掃到）。

    不用 rglob：會掃到 .pytest_cache、node_modules、.relay-worktrees 等不會提交的檔案。
    沒有 git（例如解壓縮的原始碼）時退回 rglob。
    """
    try:
        listed = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            cwd=bi.REPO_ROOT, capture_output=True, check=True,
        ).stdout.decode("utf-8").split("\0")
        candidates = [bi.REPO_ROOT / name for name in listed if name]
    except (OSError, subprocess.CalledProcessError):
        candidates = [p for p in bi.REPO_ROOT.rglob("*") if ".git" not in p.parts]
    out = {}
    for p in candidates:
        if p.is_file() and p.suffix in SCANNED_SUFFIXES:
            out[p] = p.read_text(encoding="utf-8", errors="ignore")
    return out


def check_readme(notes: list[bi.Note]) -> list[str]:
    current = bi.README_FILE.read_text(encoding="utf-8")
    try:
        expected = bi.build_readme(current, notes)
    except SystemExit as e:
        return [str(e)]
    if current != expected:
        return ["README.md 自動產生區塊已過期，請執行：python tools/build_index.py"]
    return []


def check_archive_index(notes: list[bi.Note]) -> list[str]:
    if not bi.ARCHIVE_INDEX_FILE.exists():
        return ["docs/ARCHIVE_INDEX.md 不存在，請執行：python tools/build_index.py"]
    current = bi.ARCHIVE_INDEX_FILE.read_text(encoding="utf-8")
    expected = bi.render_archive_index(notes)
    if current != expected:
        return ["docs/ARCHIVE_INDEX.md 自動產生區塊已過期，請執行：python tools/build_index.py"]
    return []


def check_clusters_doc(notes: list[bi.Note]) -> list[str]:
    if not bi.CLUSTERS_FILE.exists():
        return ["docs/CLUSTERS.md 不存在，請執行：python tools/build_index.py"]
    current = bi.CLUSTERS_FILE.read_text(encoding="utf-8")
    expected = bi.render_clusters_doc(notes)
    if current != expected:
        return ["docs/CLUSTERS.md 自動產生區塊已過期，請執行：python tools/build_index.py"]
    return []


def check_catalog_doc(notes: list[bi.Note]) -> list[str]:
    if not bi.CATALOG_FILE.exists():
        return ["docs/CATALOG.md 不存在，請執行：python tools/build_index.py"]
    current = bi.CATALOG_FILE.read_text(encoding="utf-8")
    expected = bi.render_catalog_doc(notes)
    if current != expected:
        return ["docs/CATALOG.md 自動產生區塊已過期，請執行：python tools/build_index.py"]
    return []


CONTROL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")


def check_encoding(scan: dict[Path, str]) -> list[str]:
    """tracked_texts 讀檔時略過解不開的位元組；被略過的內容等於沒做機密掃描，不能算通過。"""
    errors = []
    for path in scan:
        try:
            path.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{rel(path)}: 不是 UTF-8（第 {exc.start} 個位元組解不開），機密掃描看不到完整內容")
    return errors


def check_control_chars(scan: dict[Path, str]) -> list[str]:
    errors = []
    for path, text in scan.items():
        for lineno, line in enumerate(text.splitlines(), 1):
            m = CONTROL_CHAR_RE.search(line)
            if m:
                code = ord(m.group(0))
                errors.append(
                    f"[!] {rel(path)}:{lineno}: 偵測到異常 ASCII 控制字元 (0x{code:02x})，請檢查是否有未跳脫的反斜線序列"
                )
    return errors


def check_reviews(notes: list[bi.Note]) -> tuple[list[str], list[str]]:
    """獨立審查紀錄（tools/review_ledger.py）：回傳 (錯誤, 警告)。待審在寬限內只警告。"""
    import review_ledger as rl

    states, errors = rl.evaluate_all(notes)
    warnings = []
    for st in states.values():
        errors.extend(st.errors)
        warnings.extend(st.warnings)
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    bi.ensure_utf8_stdout()
    import argparse

    argparse.ArgumentParser(
        description="ai-inbox 契約驗證（CI 同款）：筆記格式、任務狀態、DoD 產出檔、連結、機密、私人稱謂、家目錄路徑、README 是否過期"
    ).parse_args(argv)
    print("[*] 正在執行 ai-inbox 契約完整性驗證...")
    notes = bi.load_notes()
    tasks = [t for n in notes for t in n.tasks]
    print(f"[*] {len(notes)} 篇筆記、{len(tasks)} 項任務")

    md_files = [
        bi.README_FILE,
        *(
            bi.REPO_ROOT / name
            for name in ("AGENTS.md", "ROADMAP.md", "REVIEW.md", "CONTRIBUTING.md", "SECURITY.md")
            if (bi.REPO_ROOT / name).exists()
        ),
        *(n.path for n in notes),
        *sorted((bi.REPO_ROOT / "docs").rglob("*.md")),
        *sorted((bi.REPO_ROOT / "templates").rglob("*.md")),
    ]
    texts = {p: p.read_text(encoding="utf-8") for p in md_files}
    note_texts = {n.path: texts[n.path] for n in notes}
    readme_texts = {bi.README_FILE: texts[bi.README_FILE]}

    session_texts = {
        p: texts[p]
        for p in [bi.README_FILE, *(n.path for n in notes), *sorted((bi.REPO_ROOT / "templates").rglob("*.md"))]
    }

    scan = tracked_texts()
    review_errors, review_warnings = check_reviews(notes)
    errors = [
        *review_errors,
        *check_notes(notes),
        *check_dod_artifacts(notes),
        *check_task_ids(notes, {**readme_texts, **note_texts}),
        *check_idless_checkboxes(notes, note_texts),
        *check_readme(notes),
        *check_archive_index(notes),
        *check_clusters_doc(notes),
        *check_catalog_doc(notes),
        *check_catalog_coverage(texts[bi.README_FILE], texts.get(bi.CATALOG_FILE)),
        *check_links(texts),
        *check_secrets(session_texts),  # 文件（含 Session 連結檢查）
        *check_secrets(scan, skip_labels=(SESSION_LINK_LABEL,)),  # 全部會提交的文字檔（docs/、assets/、tools/ 等）
        *check_encoding(scan),
        *check_control_chars(scan),
        *check_self_references(scan),
        # tests/ 用假帳號當測試資料，不納入
        *check_home_paths({p: s for p, s in scan.items() if p.relative_to(bi.REPO_ROOT).parts[0] != "tests"}),
    ]

    missing_dod = sorted(t.id for t in tasks if not t.done and not t.archived and not bi.filled(t.fields.get("驗收標準（DoD）", "")))
    if missing_dod:
        print(f"[WARN] {len(missing_dod)} 項未完成任務尚無可驗收的 DoD：{', '.join(missing_dod)}")

    for w in review_warnings:
        print(f"[WARN] {w}")

    errors = list(dict.fromkeys(errors))  # 同一檔案可能被 texts 與 scan 各掃一次，去重
    if errors:
        print("\n[FAIL] 驗證失敗，發現以下問題：")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("[PASS] 契約驗證通過！")
    return 0


if __name__ == "__main__":
    sys.exit(main())
