#!/usr/bin/env python3
"""
tools/build_index.py
從 notes/*.md（唯一資料來源）產生 README.md 內的任務總表、文章索引與知識圖譜。

    python tools/build_index.py          # 重寫 README.md 的自動產生區塊
    python tools/build_index.py --check  # 只檢查是否過期（CI 用），過期 exit 1

README 中只有 `<!-- BEGIN GENERATED: name -->` 與 `<!-- END GENERATED: name -->`
之間的內容由本腳本管理，其餘段落維持手寫。
"""

from __future__ import annotations

import datetime as dt
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# 本庫所有日期欄位（analyzed_at、reviewed_at、完成日期…）都是台灣日期。台灣沒有夏令時間，固定 UTC+8。
REPO_TZ = dt.timezone(dt.timedelta(hours=8), "Asia/Taipei")


def repo_today(now: dt.datetime | None = None) -> dt.date:
    """本庫的「今天」：一律用台灣日期，不跟執行環境時區走。

    CI 跑在 UTC，台灣 00:00–08:00 之間 UTC 還是前一天；用 date.today() 會把當天寫的筆記判成「晚於今天」。
    """
    now = now or dt.datetime.now(dt.timezone.utc)
    return now.astimezone(REPO_TZ).date()
NOTES_DIR = REPO_ROOT / "notes"
README_FILE = REPO_ROOT / "README.md"
ARCHIVE_INDEX_FILE = REPO_ROOT / "docs" / "ARCHIVE_INDEX.md"
CLUSTERS_FILE = REPO_ROOT / "docs" / "CLUSTERS.md"
CATALOG_FILE = REPO_ROOT / "docs" / "CATALOG.md"
RECENT_INDEX_LIMIT = 10  # README.md 只顯示最新 10 篇，全庫歷史索引與已完成任務表拆至 docs/ARCHIVE_INDEX.md

TASK_ID = r"T-\d{8}-\d{2}"
PRIORITIES = ("高", "中", "低")
PRIORITY_RANK = {"高": 0, "中": 1, "低": 2}
STATUSES = ("pending", "in-progress", "done", "archived")

# - [ ] **`T-20261017-01`**｜**[優先級：中]** 任務標題
TASK_LINE = re.compile(
    rf"^- \[(?P<box>[ xX])\] \*\*`(?P<id>{TASK_ID})`\*\*｜\*\*\[優先級：(?P<prio>[^\]]+)\]\*\* (?P<title>.+?)\s*$"
)
# 任務底下的縮排欄位：  - **目標範圍**：...
TASK_FIELD = re.compile(r"^\s{2,}- \*\*(?P<key>[^*]+)\*\*[：:]\s*(?P<value>.*?)\s*$")
FENCE_LINE = re.compile(r"^\s*(?P<fence>`{3,}|~{3,})")
# 巢狀清單的項目符號：`- `、`* `、`+ `、`1. `、`1) `
LIST_MARKER = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
GENERATED_BLOCK = re.compile(
    r"(<!-- BEGIN GENERATED: (?P<name>[\w-]+) -->\n)(?P<body>.*?)(<!-- END GENERATED: (?P=name) -->)",
    re.DOTALL,
)


# 筆記正文開頭的「當前狀態」標記；task_cli 依任務狀態改寫它，審查雜湊（review_ledger）只略過這幾個標準值
STATUS_BODY_LABELS = {
    "pending": "`🔴 未做 (Pending)`",
    "in-progress": "`🟡 進行中 (In Progress)`",
    "done": "`🟢 已完成 (Done)`",
    "archived": "`⚪ 已封存 (Archived)`",
}
STATUS_BODY_PREFIX = "- **當前狀態**："
STATUS_BODY_SCAN_LINES = 45  # 只看檔案開頭這幾行內的第一個當前狀態行
# frontmatter 的 status 行：value 是狀態值，rest 是值後面的東西（行尾註解等）
STATUS_META = re.compile(r"^status:[ \t]*(?P<value>[^\s#]+)?(?P<rest>.*)$")


def frontmatter_end(lines: list[str]) -> int:
    """frontmatter 結尾 `---` 的 0-based 行號；沒有 frontmatter 回傳 -1。"""
    if lines and lines[0].strip() == "---":
        return next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), -1)
    return -1


def find_status_meta_line(lines: list[str]) -> int | None:
    """frontmatter 裡第一個 `status:` 行（task_cli 會改它、審查雜湊只略過它的值）。"""
    for i in range(1, frontmatter_end(lines)):
        if STATUS_META.match(lines[i]):
            return i
    return None


def find_status_body_line(lines: list[str]) -> int | None:
    """task_cli 會改寫的正文「當前狀態」行：frontmatter 之後、前 45 行內、程式碼圍欄外的第一個。
    審查雜湊（review_ledger.analysis_text）與 task_cli 都用這個函式，兩邊才會認同同一行。"""
    fence: str | None = None
    for i in range(frontmatter_end(lines) + 1, min(len(lines), STATUS_BODY_SCAN_LINES)):
        fence, in_fence = fence_step(fence, lines[i])
        if not in_fence and lines[i].startswith(STATUS_BODY_PREFIX):
            return i
    return None


def fence_step(fence: str | None, line: str) -> tuple[str | None, bool]:
    """程式碼圍欄狀態機：回傳 (下一行開始時的圍欄狀態, 這一行是否屬於圍欄)。

    依 CommonMark：反引號圍欄的開頭行後面不可再出現反引號，否則是行內程式碼（例如 ```x``` 文字），
    不是圍欄；關閉行要用同一種符號、長度不短於開頭，且後面只能有空白。
    """
    m = FENCE_LINE.match(line)
    if fence is None:
        if m and not (m["fence"][0] == "`" and "`" in line[m.end():]):
            return m["fence"], True
        return None, False
    if m and m["fence"][0] == fence[0] and len(m["fence"]) >= len(fence) and not line[m.end():].strip():
        return None, True
    return fence, True


def iter_outside_fences(lines: list[str]):
    """逐行產生 (0-based index, line)，略過 ``` 或 ~~~ 程式碼圍欄區塊（含圍欄行本身）。"""
    fence: str | None = None
    for idx, line in enumerate(lines):
        fence, in_fence = fence_step(fence, line)
        if not in_fence:
            yield idx, line


def unclosed_fence_line(lines: list[str]) -> int | None:
    """到檔尾仍未關閉的圍欄，回傳其開頭行號（1-based）；後面的任務會被當成程式碼而消失。"""
    fence: str | None = None
    start = None
    for lineno, line in enumerate(lines, 1):
        before = fence
        fence, _ = fence_step(fence, line)
        if before is None and fence is not None:
            start = lineno
    return start if fence is not None else None


@dataclass
class Task:
    id: str
    done: bool
    priority: str
    title: str
    note: "Note"
    line: int
    fields: dict[str, str] = field(default_factory=dict)

    @property
    def in_progress(self) -> bool:
        return not self.done and not self.archived and "進行中" in self.fields.get("狀態", "")

    @property
    def archived(self) -> bool:
        # 只看狀態文字開頭：避免「🟡 進行中（等待關閉 PR）」這類理由內含關鍵字被誤判為不做
        s = self.fields.get("狀態", "").lstrip()
        return not self.done and s.startswith(("⚪", "不做", "archived", "關閉", "已關閉"))

    @property
    def archive_reason(self) -> str:
        """從 `- **狀態**：⚪ 不做（原因）` 抽出原因；無括號則回傳原始狀態文字。"""
        s = self.fields.get("狀態", "").strip()
        m = re.search(r"[（(](.+)[）)]$", s)
        if m:
            return m.group(1).strip()
        cleaned = re.sub(r"^[⚪\s]*不做[：:\s—-]*", "", s).strip()
        return cleaned or "-"

    @property
    def created(self) -> str:
        d = self.id[2:10]
        return f"{d[:4]}-{d[4:6]}-{d[6:]}"


@dataclass
class Note:
    path: Path
    meta: dict[str, str]
    tags: list[str]
    tasks: list[Task] = field(default_factory=list)

    @property
    def slug(self) -> str:
        return self.path.stem

    @property
    def link(self) -> str:
        return f"./notes/{self.path.name}"


def expected_note_status(note: Note) -> str:
    """依筆記底下任務狀態推算 frontmatter 應有的 status。

    - 無任務（評估後無須落地）：archived
    - 全部任務皆為 ⚪ 不做 (archived)：archived
    - 有效任務（排除 ⚪ 不做）全數完成 (done)：done
    - 有任一任務已做或進行中：in-progress
    - 其餘（有效任務皆未開始）：pending
    """
    if not note.tasks:
        return "archived"
    active = [t for t in note.tasks if not t.archived]
    if not active:
        return "archived"
    done_count = sum(t.done for t in active)
    if done_count == len(active):
        return "done"
    if done_count > 0 or any(t.in_progress for t in active):
        return "in-progress"
    return "pending"


def ensure_utf8_stdout() -> None:
    """Windows cp950 終端 print emoji 會 UnicodeEncodeError；stdout 被取代（如測試擷取）時略過。"""
    reconfigure = getattr(sys.stdout, "reconfigure", None)
    if reconfigure:
        reconfigure(encoding="utf-8")


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[str]] | None:
    """解析筆記用到的 YAML 子集：`key: value` 與 `tags:` 清單。不合法回傳 None。"""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    meta: dict[str, str] = {}
    tags: list[str] = []
    current = None
    for raw in lines[1:end]:
        item = re.match(r"^\s+-\s+(.*)$", raw)
        if item and current == "tags":
            tags.append(item.group(1).strip().strip("\"'"))
            continue
        kv = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if not kv:
            continue
        current, value = kv.group(1), kv.group(2)
        if not value.startswith(("\"", "'")):
            value = value.split(" #", 1)[0]
        meta[current] = value.strip().strip("\"'")
    return meta, tags


def parse_note(path: Path) -> Note:
    text = path.read_text(encoding="utf-8")
    meta, tags = parse_frontmatter(text) or ({}, [])
    note = Note(path=path, meta=meta, tags=tags)
    task: Task | None = None
    key = ""
    open_key = ""  # 值留空、改寫成巢狀清單的欄位；只有它底下更深縮排的行才算它的內容
    fence: str | None = None
    for lineno, line in enumerate(text.split("\n"), 1):
        opened_here = fence is None
        fence, in_fence = fence_step(fence, line)
        if in_fence:
            if opened_here and not line.startswith(" "):
                task = None  # 頂層圍欄結束目前任務的欄位區
            continue
        m = TASK_LINE.match(line)
        if m:
            task = Task(
                id=m["id"],
                done=m["box"] in "xX",
                priority=m["prio"],
                title=m["title"],
                note=note,
                line=lineno,
            )
            note.tasks.append(task)
            key = open_key = ""  # 上一個任務的欄位狀態不能帶到這一個任務
            continue
        if task is None:
            continue
        f = TASK_FIELD.match(line)
        if f:
            key = f["key"].strip()
            task.fields[key] = f["value"]
            open_key = key if not f["value"] else ""
        elif line.strip() and not line.startswith(" "):
            task = None
        elif open_key and line.startswith("    ") and line.strip():
            # 欄位值寫在下一行起（更深縮排的清單）：每一項都併進欄位值，
            # 只拿第一項會讓 DoD 後面的產出檔檢查被漏掉。只剝項目符號，不剝文字開頭的數字。
            item = LIST_MARKER.sub("", line.strip(), count=1)
            task.fields[open_key] = f"{task.fields[open_key]} {item}".strip()
    return note


def filled(value: str) -> bool:
    """欄位有實際內容（不是空白，也不是範本的 `*（...）*` 佔位文字）。"""
    value = value.strip()
    return bool(value) and not value.startswith("*（")


# DoD 裡用反引號標出的本 repo 產出路徑，例如 `docs/x.md`；其他 repo 或全域路徑無法在此驗證，不檢查
DOD_ARTIFACT = re.compile(r"`((?:docs|templates|assets|tools|tests|notes)/[^`\s*<>]+\.\w+)`")


def missing_dod_artifacts(task: Task) -> list[str]:
    """DoD 要求產出、但本 repo 找不到的檔案。DoD 沒達成就不能算已做，這是最容易機械檢查的一種。"""
    dod = task.fields.get("驗收標準（DoD）", "")
    return [p for p in dict.fromkeys(DOD_ARTIFACT.findall(dod)) if not (REPO_ROOT / p).exists()]


def load_notes() -> list[Note]:
    notes = [parse_note(p) for p in NOTES_DIR.glob("*.md")]
    return sorted(notes, key=lambda n: (n.meta.get("analyzed_at", ""), n.slug))


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip() or "-"


def render_tasks(notes: list[Note]) -> str:
    tasks = sorted((t for n in notes for t in n.tasks), key=lambda t: t.id)
    active_tasks = sorted(
        (t for t in tasks if not t.done and not t.archived),
        key=lambda t: (0 if t.in_progress else 1, PRIORITY_RANK.get(t.priority, 9), t.id),
    )
    done_tasks = [t for t in tasks if t.done]
    archived_tasks = [t for t in tasks if t.archived]

    pending_count = sum(not t.in_progress for t in active_tasks)
    in_progress_count = sum(t.in_progress for t in active_tasks)
    archived_count = len(archived_tasks)
    done_count = len(done_tasks)

    summary_parts = [
        f"🔴 未做 {pending_count}",
        f"🟡 進行中 {in_progress_count}",
        f"🟢 已做 {done_count}",
    ]
    if archived_count > 0:
        summary_parts.append(f"⚪ 不做 {archived_count}")

    out = [
        f"> 共 {len(tasks)} 項任務：" + "／".join(summary_parts),
        "> 💡 **快速派工／認領**：執行 `python tools/task_cli.py next` 查看推薦待辦、`claim <ID>` 認領、`complete <ID> --evidence \"...\"` 結案。",
        "",
        "### 🔴 待辦與進行中（Active Queue — 依進行中與優先級排序）",
        "",
        "| 任務 ID | 狀態 | 優先級 | 待辦事項摘要 | 目標專案 / 範圍 | 來源分析文章 | 建立日期 |",
        "| :--- | :---: | :---: | :--- | :--- | :--- | :---: |",
    ]
    for t in active_tasks:
        status = "🟡 進行中" if t.in_progress else "🔴 未做"
        out.append(
            f"| `{t.id}` | {status} | {t.priority} | {_cell(t.title)} | {_cell(t.fields.get('目標範圍', ''))} "
            f"| [{t.note.slug}]({t.note.link}) | {t.created} |"
        )
    if not active_tasks:
        out.append("| *（目前沒有未完成任務）* | - | - | - | - | - | - |")

    out += [
        "",
        f"### 🟢 已做（{done_count} 項）與 ⚪ 不做（{archived_count} 項）歷史紀錄",
        "",
        f"> 為避免 `README.md` 過度膨脹（耗費 Agent 讀取 token），已完成與已關閉任務明細已拆分至 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)。",
    ]

    return "\n".join(out) + "\n"


STATUS_LABEL = {"pending": "🔴", "in-progress": "🟡", "done": "🟢", "archived": "⚪"}


def render_index(notes: list[Note]) -> str:
    recent = list(reversed(notes))[:RECENT_INDEX_LIMIT]
    out = [
        f"> 顯示最近 {len(recent)} 篇（全庫共 {len(notes)} 篇，完整歷史索引見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。",
        "",
        "| 日期 | 狀態 | 文章標題 / 主題 | 核心標籤 | 衍生任務（已做/有效） |",
        "| :---: | :---: | :--- | :--- | :---: |",
    ]
    import review_ledger  # 延後匯入：review_ledger 也匯入本模組

    pending = review_ledger.pending_slugs(notes)
    for n in recent:
        tags = ", ".join(f"`{t}`" for t in n.tags[:3])
        mark = "⏳ 待獨立審查｜" if n.slug in pending else ""
        done = sum(t.done for t in n.tasks)
        archived = sum(t.archived for t in n.tasks)
        active_total = len(n.tasks) - archived
        progress = f"{done} / {active_total}" + (f"（+{archived} 不做）" if archived else "")
        out.append(
            f"| {n.meta.get('analyzed_at', '-')} | {STATUS_LABEL.get(n.meta.get('status', ''), '?')} "
            f"| {mark}[{_cell(n.meta.get('title', n.slug))}]({n.link}) | {tags or '-'} | {progress} |"
        )
    return "\n".join(out) + "\n"


def render_archive_index(notes: list[Note]) -> str:
    """全庫歷史索引與已完成／已關閉任務總表（存於 docs/ARCHIVE_INDEX.md，由 build_index.py 自動產生）。"""
    tasks = sorted((t for n in notes for t in n.tasks), key=lambda t: t.id)
    done_tasks = [t for t in tasks if t.done]
    archived_tasks = [t for t in tasks if t.archived]

    out = [
        "# AI Inbox 全庫歷史索引與已結案任務（自動產生）",
        "",
        f"> 本檔由 `python tools/build_index.py` 從 `notes/*.md` 自動產生，禁止手改。`README.md` 只保留 Active Queue 與最近 {RECENT_INDEX_LIMIT} 篇以節省 Agent 讀取 token。",
        "",
        f"## 1. 全庫分析筆記索引（共 {len(notes)} 篇，最新在前）",
        "",
        "| 日期 | 狀態 | 文章標題 / 主題 | 核心標籤 | 衍生任務（已做/有效） |",
        "| :---: | :---: | :--- | :--- | :---: |",
    ]
    for n in reversed(notes):
        tags = ", ".join(f"`{t}`" for t in n.tags[:3])
        done = sum(t.done for t in n.tasks)
        archived = sum(t.archived for t in n.tasks)
        active_total = len(n.tasks) - archived
        progress = f"{done} / {active_total}" + (f"（+{archived} 不做）" if archived else "")
        out.append(
            f"| {n.meta.get('analyzed_at', '-')} | {STATUS_LABEL.get(n.meta.get('status', ''), '?')} "
            f"| [{_cell(n.meta.get('title', n.slug))}](../notes/{n.path.name}) | {tags or '-'} | {progress} |"
        )

    out += [
        "",
        f"## 2. 已做任務明細（Done，共 {len(done_tasks)} 項）",
        "",
        "| 任務 ID | 完成日期 | 待辦事項摘要 | 驗收證據（PR / Commit / 路徑） | 來源分析文章 |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for t in done_tasks:
        out.append(
            f"| `{t.id}` | {_cell(t.fields.get('完成日期', ''))} | {_cell(t.title)} "
            f"| {_cell(t.fields.get('實作紀錄 / 證據', ''))} | [{t.note.slug}](../notes/{t.note.path.name}) |"
        )
    if not done_tasks:
        out.append("| *（尚無已完成任務）* | - | - | - | - |")

    out += [
        "",
        f"## 3. 不做 / 已關閉任務明細（Archived，共 {len(archived_tasks)} 項）",
        "",
        "| 任務 ID | 狀態 | 優先級 | 待辦事項摘要 | 關閉理由 | 來源分析文章 |",
        "| :--- | :---: | :---: | :--- | :--- | :--- |",
    ]
    for t in archived_tasks:
        out.append(
            f"| `{t.id}` | ⚪ 不做 | {t.priority} | {_cell(t.title)} | {_cell(t.archive_reason)} "
            f"| [{t.note.slug}](../notes/{t.note.path.name}) |"
        )
    if not archived_tasks:
        out.append("| *（尚無已關閉任務）* | - | - | - | - | - |")

    return "\n".join(out) + "\n"


# 知識圖譜的集群。筆記以 frontmatter `cluster`（鍵）、`cluster_role`（在集群裡的角色）、
# `short_title`（圖譜顯示的短標題）歸入集群，圖譜由本腳本產生，不需手動加連結。
CLUSTERS = {
    "1": "多 Agent 共同大腦、通訊與協同調度",
    "2": "Code-as-Video、視覺動效與 Generative UI",
    "3": "Agent 原生工具鏈、環境感知與擴充生態",
    "4": "文獻研究、論文閱讀與全端工程實踐",
}

CLUSTER_ROLES: dict[str, tuple[str, ...]] = {
    "1": (
        "記憶繼承與共用大腦",
        "模型路由與配額分流",
        "跨 CLI 與階層派工",
        "A2A 通訊與協同工作區",
        "桌面操控與代理身分",
        "工程紀律與設計審查",
    ),
    "2": (
        "審美防線與字型排版",
        "視覺工件與互動 UI",
        "WebGL與3D重建",
        "開源剪輯與動效提示庫",
    ),
    "3": (
        "跨網情報與知識檢索",
        "外掛生態與設定治理",
        "逆向工程與軟體封裝",
        "螢幕感知與瀏覽器代理",
        "語音轉錄與生成式媒體",
        "端點資安與雲端基建",
        "高槓桿思維與工作流",
    ),
    "4": (
        "學術論文閱讀與視覺分割",
        "全端部署與自動化落地",
        "開源教材與商業案例查核",
    ),
}
MAX_CLUSTER_ROLE_LEN = 12


PHASE_ROADMAP_DOC = """---

## 🛠️ 多 Agent 派工與驗收閉環流水線（Phase 1–4，已完成）

目標：各 Agent 能自動互傳訊息，由指揮者開新 Session 派工、驗收。從全庫任務挑出 9 項分三階段落地；每項的可復用 Repo 與驗收標準見 [AI 共同大腦全景規劃](../notes/2026-10-19-ai-shared-brain-multi-agent-architecture.md) 第 1.3 節。

實作集中在 **[SanHsien/agent-relay](https://github.com/SanHsien/agent-relay)**：協定規格（[SPEC.md](https://github.com/SanHsien/agent-relay/blob/main/SPEC.md)）、參考 CLI，以及全部 21 個相關 repo 的總目錄（各 repo README 也連回 agent-relay）。

```text
Phase 1 訊息通道   T-20261019-01  A2A 寄信協議與 CLI Mailbox
                   T-20261019-02  dropoff/pickup 跨機器門鈴
        │ 通道就緒
        ▼
Phase 2 派工契約   T-20261018-15  終端開新 Session（Windows 原生控制平面）
                   T-20261017-31  跨 CLI 子代理派工契約
                   T-20261019-08  交接單跨 Session 上下文同步
                   T-20261019-07  集中庫打卡與簽出鎖
                   T-20261018-16  額度感知分派與斷線續跑
        │ 施工完成回報
        ▼
Phase 3 驗收閉環   T-20261018-18  強制 TDD 與執行期驗證
                   T-20261017-32  雙軌回流升級除錯
        │ 前三階段已完成（2026-10-20）
        ▼
Phase 4 檢討補強   T-20261021-03  Hermes 接成派工 runtime
與補齊閉環         T-20261021-07  寄件者 SSH 簽章驗證＋senders 預設拒絕
                   T-20261021-08  指定施工起點＋結構化回信
                   T-20261021-05  結果分支回傳與指揮者驗收合併
                   T-20261021-04  Codex runtime 實際派工
                   T-20261021-09  並發／花費上限與防重跑
                   T-20261021-10  relay status 總覽與心跳
                   T-20261021-11  relay gc 清理
        │ Phase 4 已完成（2026-10-21）；真兩台實測與 MiniMax 實測經維護者決定不執行
```

Phase 4 的前三階段檢討、缺口盤點與 DoD（每項都附反例）見 [Phase 4 計畫](../notes/2026-10-21-agent-relay-pipeline-phase4.md)。
"""


def render_clusters(notes: list[Note]) -> str:
    """README.md 精簡集群計數摘要；完整圖譜見 docs/CLUSTERS.md。"""
    out = [
        f"> 完整四大主題知識圖譜（共 {len(notes)} 篇）與多 Agent 派工閉環 Phase 1–4 路線已拆分至 [`docs/CLUSTERS.md`](./docs/CLUSTERS.md)。",
        "",
        "| 集群 | 主題 | 篇數 |",
        "| :---: | :--- | :---: |",
    ]
    for key, name in CLUSTERS.items():
        count = sum(1 for n in notes if n.meta.get("cluster") == key)
        out.append(f"| 集群 {key} | {name} | {count} |")
    return "\n".join(out) + "\n"


def render_clusters_doc(notes: list[Note]) -> str:
    """完整四大主題集群知識圖譜（存於 docs/CLUSTERS.md，由 build_index.py 自動產生）。"""
    out = [
        "# AI Inbox 核心知識圖譜與四大主題集群（自動產生）",
        "",
        "> 本檔由 `python tools/build_index.py` 從 `notes/*.md` 自動產生，禁止手改。`README.md` 只保留各集群篇數摘要以節省 Agent 讀取 token。",
        "",
        f"全庫筆記（共 {len(notes)} 篇）圍繞「AI 程式開發工業化與多代理協同」形成四個互相引用的集群：",
        "",
    ]
    for key, name in CLUSTERS.items():
        out.append(f"**集群 {key}：{name}**")
        roles: dict[str, list[Note]] = {}
        for r in CLUSTER_ROLES.get(key, ()):
            roles[r] = []
        for n in notes:
            if n.meta.get("cluster") == key:
                roles.setdefault(n.meta.get("cluster_role") or "其他", []).append(n)
        roles = {r: members for r, members in roles.items() if members}
        for role, members in roles.items():
            links = "、".join(
                f"[{_cell(n.meta.get('short_title') or n.meta.get('title', n.slug))}](../notes/{n.path.name})"
                for n in members
            )
            out.append(f"- {role}：{links}")
        if not roles:
            out.append("- *（尚無筆記）*")
        out.append("")
    out.append(PHASE_ROADMAP_DOC.rstrip("\n"))
    return "\n".join(out) + "\n"


def _extract_py_summary(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    m = re.search(r'"""(.*?)"""', text, re.S)
    if not m:
        return path.stem
    lines = [ln.strip() for ln in m.group(1).strip().splitlines() if ln.strip()]
    if not lines:
        return path.stem
    first = lines[0]
    if first.endswith(".py") and len(lines) > 1:
        first = lines[1]
    first = re.sub(rf"\s*[\(（]{re.escape(path.name)}[\)）]", "", first)
    return first.rstrip("：:。")


def _extract_md_title(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    for _, line in iter_outside_fences(text.split("\n")):
        s = line.strip()
        if s.startswith("# "):
            title = s[2:].strip()
            if title.startswith("<") and title.endswith(">"):
                return f"{path.stem} 範本"
            return re.sub(r"\s*[\(（]T-\d{8}-\d+[\)）]$", "", title)
    meta = parse_frontmatter(text)
    return meta.get("title") or meta.get("name") or path.stem


def _catalog_path_order(path: Path) -> tuple[str, str]:
    name = path.as_posix()
    return name.casefold(), name


GENERATED_DOC_TITLES = {
    "ARCHIVE_INDEX.md": "AI Inbox 全庫歷史索引與已結案任務（自動產生）",
    "CLUSTERS.md": "AI Inbox 核心知識圖譜與四大主題集群（自動產生）",
    "CATALOG.md": "AI Inbox 全庫工具與產出物導覽（自動產生）",
}


def _collect_catalog_items() -> tuple[list[Path], list[Path], list[Path], list[tuple[str, str]]]:
    tools_dir = REPO_ROOT / "tools"
    docs_dir = REPO_ROOT / "docs"
    templates_dir = REPO_ROOT / "templates"
    assets_dir = REPO_ROOT / "assets"

    core_order = ["task_cli.py", "build_index.py", "verify_inbox.py"]
    tool_files = sorted(
        (p for p in tools_dir.glob("*.py") if not p.name.startswith("_")),
        key=lambda p: (core_order.index(p.name) if p.name in core_order else 99, p.name),
    )

    doc_set = set(docs_dir.rglob("*.md"))
    for gen_file in (ARCHIVE_INDEX_FILE, CLUSTERS_FILE, CATALOG_FILE):
        if gen_file.parent == docs_dir:
            doc_set.add(gen_file)
    doc_files = sorted(doc_set, key=_catalog_path_order)

    tpl_files = sorted(
        [*templates_dir.glob("*.md"), *templates_dir.glob("*/SKILL.md")], key=_catalog_path_order
    )
    asset_entries: list[tuple[str, str]] = []
    if assets_dir.exists():
        for d in sorted((p for p in assets_dir.iterdir() if p.is_dir()), key=_catalog_path_order):
            htmls = sorted(d.glob("*.html"), key=_catalog_path_order)
            if (d / "index.html").exists():
                target = d / "index.html"
            elif htmls:
                target = htmls[0]
            elif (d / ".claude-plugin" / "plugin.json").exists():
                target = d / ".claude-plugin" / "plugin.json"
            else:
                files = sorted(d.rglob("*"), key=_catalog_path_order)
                target = next((f for f in files if f.is_file()), d)
            rel_asset = target.relative_to(REPO_ROOT).as_posix()
            asset_entries.append((d.name, rel_asset))
    return tool_files, doc_files, tpl_files, asset_entries


def render_catalog(notes: list[Note] | None = None) -> str:
    """README.md 精簡產出物數量摘要；完整清冊見 docs/CATALOG.md。"""
    tool_files, doc_files, tpl_files, asset_entries = _collect_catalog_items()
    out = [
        f"> 完整工具、技術規範、範本與互動資產清冊已拆分至 [`docs/CATALOG.md`](./docs/CATALOG.md)（歷史筆記與已結案任務見 [`docs/ARCHIVE_INDEX.md`](./docs/ARCHIVE_INDEX.md)）。",
        "",
        "| 類別 | 目錄 | 數量 | 說明 |",
        "| :--- | :--- | :---: | :--- |",
        f"| CLI 工具與驗證器 | `tools/` | {len(tool_files)} 支 | 任務 CLI、索引建置、契約驗證與各項審計腳本 |",
        f"| 技術規範與實測報告 | `docs/` | {len(doc_files)} 份 | 含自動產生索引與各項架構規格／證據報告 |",
        f"| Prompt 與 Skill 範本 | `templates/` | {len(tpl_files)} 份 | 可重用分析模板、Skill 與工作流範本 |",
        f"| 互動展示與擴充資產 | `assets/` | {len(asset_entries)} 組 | 互動網頁展示、編輯器與外掛資產 |",
    ]
    return "\n".join(out) + "\n"


def render_catalog_doc(notes: list[Note] | None = None) -> str:
    """全庫工具、文件、範本與資產完整導覽（存於 docs/CATALOG.md，由 build_index.py 自動產生）。"""
    tests_dir = REPO_ROOT / "tests"
    docs_dir = REPO_ROOT / "docs"
    tool_files, doc_files, tpl_files, asset_entries = _collect_catalog_items()

    out = [
        "# AI Inbox 全庫工具與產出物導覽（自動產生）",
        "",
        "> 本檔由 `python tools/build_index.py` 自動產生，禁止手改。`README.md` 只保留數量摘要與已獨立倉庫表以節省 Agent 讀取 token。",
        "",
        f"## 1. CLI 工具與驗證器（`tools/`，共 {len(tool_files)} 支）",
        "",
        "| 腳本 | 用途 | 對應測試 |",
        "| :--- | :--- | :--- |",
    ]
    for p in tool_files:
        rel_tool = f"../tools/{p.name}"
        summary = _cell(_extract_py_summary(p))
        test_file = tests_dir / f"test_{p.stem}.py"
        if not test_file.exists():
            test_file = tests_dir / "test_inbox.py"
        rel_test = f"../tests/{test_file.name}"
        out.append(f"| [`tools/{p.name}`]({rel_tool}) | {summary} | [`tests/{test_file.name}`]({rel_test}) |")

    out += [
        "",
        f"## 2. 技術規範與實測報告（`docs/`，共 {len(doc_files)} 份）",
        "",
        "| 文件路徑 | 主題 |",
        "| :--- | :--- |",
    ]
    for p in doc_files:
        rel_doc = p.relative_to(REPO_ROOT).as_posix()
        rel_from_docs = p.relative_to(docs_dir).as_posix()
        if p.exists():
            title = _cell(_extract_md_title(p))
        else:
            title = _cell(GENERATED_DOC_TITLES.get(p.name, p.stem))
        out.append(f"| [`{rel_doc}`](./{rel_from_docs}) | {title} |")

    out += [
        "",
        f"## 3. 可重用 Prompt 與 Skill 範本（`templates/`，共 {len(tpl_files)} 份）及互動展示（`assets/`，共 {len(asset_entries)} 組）",
        "",
        "- **範本（`templates/`）**：" + " ｜ ".join(
            f"[{_cell(_extract_md_title(p))}](../{p.relative_to(REPO_ROOT).as_posix()})" for p in tpl_files
        ),
        "- **互動展示與擴充資產（`assets/`）**：" + " ｜ ".join(
            f"[`{name}`](../{rel_path})" for name, rel_path in asset_entries
        ),
    ]
    return "\n".join(out) + "\n"


RENDERERS = {
    "tasks": render_tasks,
    "index": render_index,
    "clusters": render_clusters,
    "catalog": render_catalog,
}
REQUIRED_RENDERERS = {"tasks", "index", "clusters"}


def build_readme(readme: str, notes: list[Note]) -> str:
    found = set()

    def replace(m: re.Match) -> str:
        name = m["name"]
        if name not in RENDERERS:
            return m.group(0)
        found.add(name)
        return m.group(1) + RENDERERS[name](notes) + m.group(4)

    result = GENERATED_BLOCK.sub(replace, readme)
    missing = REQUIRED_RENDERERS - found
    if missing:
        raise SystemExit(f"[FAIL] README.md 缺少自動產生區塊標記：{sorted(missing)}")
    return result


def main(argv: list[str]) -> int:
    ensure_utf8_stdout()
    import argparse

    parser = argparse.ArgumentParser(description="從 notes/ 重產 README.md 與 docs/{ARCHIVE_INDEX,CLUSTERS,CATALOG}.md")
    parser.add_argument("--check", action="store_true", help="只檢查 README 與自動產生索引是否過期，不寫檔（過期時 exit 1）")
    args = parser.parse_args(argv)  # 先解析：--help 只印說明，不可重寫 README
    notes = load_notes()
    generated_docs = (
        (ARCHIVE_INDEX_FILE, render_archive_index(notes)),
        (CLUSTERS_FILE, render_clusters_doc(notes)),
        (CATALOG_FILE, render_catalog_doc(notes)),
    )
    stale_docs = []
    changed = False
    for path, expected_doc in generated_docs:
        current_doc = path.read_text(encoding="utf-8") if path.exists() else ""
        if current_doc != expected_doc:
            stale_docs.append(path.relative_to(REPO_ROOT).as_posix())
            if not args.check:
                path.write_text(expected_doc, encoding="utf-8", newline="\n")
                changed = True
    current = README_FILE.read_text(encoding="utf-8")
    expected = build_readme(current, notes)
    if args.check:
        if current != expected or stale_docs:
            print("[FAIL] README.md 或 docs/{ARCHIVE_INDEX,CLUSTERS,CATALOG}.md 自動產生區塊已過期，請執行：python tools/build_index.py")
            return 1
        print("[PASS] README.md 與 docs/{ARCHIVE_INDEX,CLUSTERS,CATALOG}.md 皆與 notes/ 同步。")
        return 0
    if current != expected:
        README_FILE.write_text(expected, encoding="utf-8", newline="\n")
        changed = True
    if changed:
        print("[*] README.md 與 docs/{ARCHIVE_INDEX,CLUSTERS,CATALOG}.md 已更新。")
    else:
        print("[*] README.md 與 docs/{ARCHIVE_INDEX,CLUSTERS,CATALOG}.md 已是最新。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
