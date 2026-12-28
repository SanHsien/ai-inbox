"""tools/ 的單元測試：python -m unittest discover -s tests"""

import contextlib
import io
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_index as bi  # noqa: E402
import task_cli as tc  # noqa: E402
import verify_inbox as vi  # noqa: E402

NOTE = """---
id: {slug}
title: "測試筆記"
source_url: "N/A"
analyzed_at: 2026-10-20
status: {status} # pending | in-progress | done | archived
cluster: 1
cluster_role: "訊息傳輸"
short_title: "測試短標題"
source_review: full
source_reviewed_at: 2026-11-16
source_images: 2
source_replies: 0
tags:
  - a
  - b
---

# 測試

- [{box}] **`T-20261020-01`**｜**[優先級：高]** 第一項任務
  - **目標範圍**：`some/repo`
  - **驗收標準（DoD）**：跑 X 通過
{extra}
- [ ] **`T-20261020-02`**｜**[優先級：低]** 第二項任務
  - **目標範圍**：`other`
  - **狀態**：🟡 進行中

## 4. 關聯
- 引用 `T-20261020-01`
"""


def make_note(tmp: Path, slug="2026-10-20-sample", status="in-progress", box="x",
              extra="  - **完成日期**：2026-10-21\n  - **實作紀錄 / 證據**：commit abc123") -> bi.Note:
    path = tmp / f"{slug}.md"
    path.write_text(NOTE.format(slug=slug, status=status, box=box, extra=extra), encoding="utf-8")
    return bi.parse_note(path)


class ParseTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_parses_frontmatter_and_tasks(self):
        n = make_note(self.tmp)
        self.assertEqual(n.meta["status"], "in-progress")  # 行內註解被去掉
        self.assertEqual(n.tags, ["a", "b"])
        self.assertEqual([t.id for t in n.tasks], ["T-20261020-01", "T-20261020-02"])
        t1, t2 = n.tasks
        self.assertTrue(t1.done)
        self.assertEqual(t1.fields["目標範圍"], "`some/repo`")
        self.assertEqual(t1.fields["實作紀錄 / 證據"], "commit abc123")
        self.assertTrue(t2.in_progress)
        self.assertEqual(t2.created, "2026-10-20")

    def test_valid_note_has_no_errors(self):
        self.assertEqual(vi.check_notes([make_note(self.tmp)]), [])

    def test_source_review_rules(self):
        ok = {"source_review": "full", "source_reviewed_at": "2026-11-16", "source_images": "3", "source_replies": "0"}
        self.assertTrue(vi.check_source_review("n.md", {**ok, "source_reviewed_at": ""}))  # 缺重審日期
        self.assertEqual(vi.check_source_review("n.md", ok), [])
        self.assertTrue(vi.check_source_review("n.md", {}))  # 沒填
        self.assertTrue(vi.check_source_review("n.md", {"source_review": "text-only"}))  # 只看文字不算
        self.assertTrue(vi.check_source_review("n.md", {"source_review": "full", "source_images": "3"}))  # 缺留言數
        self.assertTrue(vi.check_source_review("n.md", {**ok, "source_replies": "-1"}))
        self.assertTrue(vi.check_source_review("n.md", {"source_review": "unavailable"}))  # 缺原因
        self.assertTrue(vi.check_source_review("n.md", {**ok, "source_review": "partial"}))  # partial 缺說明
        self.assertEqual(vi.check_source_review("n.md", {**ok, "source_review": "partial", "source_review_note": "留言要登入，讀到 8／共 13 則"}), [])
        self.assertEqual(vi.check_source_review("n.md", {"source_review": "unavailable", "source_reviewed_at": "2026-11-16", "source_review_note": "貼文已刪除"}), [])

    def test_status_mismatch_detected(self):
        errs = vi.check_notes([make_note(self.tmp, status="pending")])
        self.assertTrue(any("status 應為 'in-progress'" in e for e in errs), errs)

    def test_done_without_evidence_detected(self):
        errs = vi.check_notes([make_note(self.tmp, extra="")])
        self.assertTrue(any("沒有「實作紀錄 / 證據」" in e for e in errs), errs)

    def test_placeholder_evidence_rejected(self):
        errs = vi.check_notes([make_note(self.tmp, extra="  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*")])
        self.assertTrue(any("沒有「實作紀錄 / 證據」" in e for e in errs), errs)

    def test_multiline_field_value(self):
        n = make_note(self.tmp, extra="  - **完成日期**：2026-10-21\n  - **實作紀錄 / 證據**：\n    - commit def456")
        self.assertEqual(n.tasks[0].fields["實作紀錄 / 證據"], "commit def456")
        self.assertEqual(vi.check_notes([n]), [])

    def test_id_filename_mismatch_detected(self):
        n = make_note(self.tmp)
        n.meta["id"] = "something-else"
        self.assertTrue(any("與檔名不一致" in e for e in vi.check_notes([n])))

    def test_duplicate_and_undefined_ids_detected(self):
        a = make_note(self.tmp, slug="2026-10-20-a")
        b = make_note(self.tmp, slug="2026-10-20-b")
        texts = {a.path: a.path.read_text(encoding="utf-8") + "\n見 T-20991231-99",
                 b.path: b.path.read_text(encoding="utf-8")}
        errs = vi.check_task_ids([a, b], texts)
        self.assertTrue(any("重複定義" in e for e in errs), errs)
        self.assertTrue(any("T-20991231-99" in e for e in errs), errs)

    def test_loose_task_line_detected(self):
        n = make_note(self.tmp)
        text = n.path.read_text(encoding="utf-8") + "\n- [ ] **T-20261020-03**: 簡寫格式\n"
        errs = vi.check_task_ids([n], {n.path: text})
        self.assertTrue(any("格式不符範本" in e for e in errs), errs)

    def test_idless_checkbox_detected(self):
        n = make_note(self.tmp)
        text = n.path.read_text(encoding="utf-8") + "\n- [ ] 沒有任務 ID 的待辦\n- [x] 已勾但沒有 ID\n"
        errs = vi.check_idless_checkboxes([n], {n.path: text})
        self.assertEqual(2, len(errs), errs)
        self.assertTrue(all("待辦行缺任務 ID" in e and f"{n.path.name}:" in e for e in errs), errs)

    def test_idless_checkbox_other_list_markers_detected(self):
        # 2026-11-21 稽核：`* [ ]`、`+ [ ]`、`1. [ ]`、縮排 1-3 格同樣會畫成待辦，總表讀不到
        n = make_note(self.tmp)
        extra = "\n* [ ] 星號\n+ [x] 加號\n1. [ ] 編號\n2) [ ] 括號編號\n   - [ ] 縮排三格\n"
        text = n.path.read_text(encoding="utf-8") + extra
        errs = vi.check_idless_checkboxes([n], {n.path: text})
        self.assertEqual(5, len(errs), errs)
        # 四格縮排是巢狀／程式碼，不算頂層待辦
        self.assertEqual([], vi.check_idless_checkboxes([n], {n.path: n.path.read_text(encoding="utf-8") + "\n    - [ ] 四格\n"}))

    def test_loose_task_line_other_markers_detected(self):
        n = make_note(self.tmp)
        text = n.path.read_text(encoding="utf-8") + "\n* [ ] **`T-20261020-03`**｜**[優先級：中]** 星號開頭\n"
        errs = vi.check_task_ids([n], {n.path: text})
        self.assertTrue(any("格式不符範本" in e for e in errs), errs)

    def test_valid_task_lines_not_reported_as_idless(self):
        n = make_note(self.tmp)
        text = n.path.read_text(encoding="utf-8")
        self.assertEqual([], vi.check_idless_checkboxes([n], {n.path: text}))

    def test_idless_checkbox_inside_fence_ignored(self):
        n = make_note(self.tmp)
        text = n.path.read_text(encoding="utf-8") + "\n```markdown\n- [ ] 圍欄內的範例待辦\n```\n"
        self.assertEqual([], vi.check_idless_checkboxes([n], {n.path: text}))

    def test_main_exits_1_when_note_has_idless_checkbox(self):
        """整合層級：跑真正的 verify_inbox.py，待辦行缺 ID 要讓結束碼變 1（對照組乾淨時為 0）。"""
        import shutil
        import subprocess

        root = self.tmp / "repo"
        for name in ("tools", "tests", "notes", "docs", "templates", "assets", "reviews"):
            shutil.copytree(bi.REPO_ROOT / name, root / name, ignore=shutil.ignore_patterns("__pycache__"))
        # 只複製有進版控的根目錄檔案：工作區裡被 .git/info/exclude 排除的本機檔（例如交接用 HANDOFF.md）不屬於 repo，
        # 複製進來會讓 verify_inbox 掃到 repo 外的內容而誤判失敗。
        tracked = subprocess.run(
            ["git", "-C", str(bi.REPO_ROOT), "ls-files", "--", "."],
            capture_output=True, text=True, encoding="utf-8",
        )
        tracked_top = {line for line in tracked.stdout.splitlines() if "/" not in line} if tracked.returncode == 0 else None
        for item in bi.REPO_ROOT.iterdir():
            # 在 git worktree 裡 `.git` 是指向原 repo 的檔案；複製它會讓複本的審查「只追加」檢查對照到原 repo 的 HEAD
            if not item.is_file() or item.name == ".git":
                continue
            if tracked_top is not None and item.name not in tracked_top:
                continue
            shutil.copy2(item, root / item.name)

        def run():
            return subprocess.run(
                [sys.executable, "-B", str(root / "tools" / "verify_inbox.py")],
                capture_output=True, text=True, encoding="utf-8", cwd=root,
            )

        # 保留複本中的筆記與審查紀錄，讓對照組的交叉連結和任務依賴完整。
        subprocess.run([sys.executable, "-B", str(root / "tools" / "build_index.py")], cwd=root, check=True, capture_output=True)

        control = run()
        self.assertEqual(0, control.returncode, control.stdout + control.stderr)
        note = sorted((root / "notes").glob("2*.md"))[0]
        with note.open("a", encoding="utf-8") as fh:
            fh.write("\n- [ ] 沒有任務 ID 的待辦\n")
        result = run()
        self.assertEqual(1, result.returncode, result.stdout + result.stderr)
        self.assertIn("待辦行缺任務 ID", result.stdout)

    def test_secret_and_session_link_detected(self):
        p = self.tmp / "x.md"
        texts = {p: "key ghp_" + "a" * 30 + "\n[s](conversation://abc)"}
        errs = vi.check_secrets(texts)
        self.assertEqual(len(errs), 2, errs)

    def test_home_path_with_real_account_detected(self):
        bad = {
            r"C:\Users\alice\.claude\settings.json": "alice",
            "file:///C:/Users/bob/AppData/x.js": "bob",
            r"'C:\\Users\\carol\\AppData'": "carol",  # JSON／錯誤訊息裡的跳脫寫法
            "/c/Users/dave/.ssh": "dave",
            "/Users/erin/Library": "erin",
            "/home/frank/build": "frank",
        }
        for text, name in bad.items():
            errs = vi.check_home_paths({self.tmp / "a.md": f"路徑 `{text}`"})
            self.assertEqual(len(errs), 1, (text, errs))
            self.assertIn(f"'{name}'", errs[0])

    def test_home_path_placeholders_and_repo_names_allowed(self):
        ok = (r"C:\Users\<Username>\.claude、C:\Users\username\.ssh\id_rsa、C:/Users/test/lib.js、"
              r"%USERPROFILE%\.claude、~/.claude、/home/x/build、C:\GitHub\ai-inbox、"
              "`SanHsien/agent-assets`（私有）")
        self.assertEqual(vi.check_home_paths({self.tmp / "a.md": ok}), [])

    def test_render_moves_done_task_to_done_table(self):
        note = make_note(self.tmp)
        out = bi.render_tasks([note])
        pending, done = out.split("### 🟢 已做")
        self.assertIn("T-20261020-02", pending)
        self.assertIn("🟡 進行中", pending)
        self.assertNotIn("T-20261020-01", pending)
        self.assertIn("docs/ARCHIVE_INDEX.md", done)
        archive = bi.render_archive_index([note])
        self.assertIn("T-20261020-01", archive)
        self.assertIn("commit abc123", archive)

    def test_render_archived_task_as_not_doing(self):
        archived_note = """---
id: 2026-10-20-archived
title: "封存測試"
source_url: "N/A"
analyzed_at: 2026-10-20
status: archived
tags:
  - test
---

# 封存測試

- [ ] **`T-20261020-03`**｜**[優先級：低]** 已過時任務
  - **目標範圍**：`none`
  - **狀態**：⚪ 不做（已過時退役）
  - **驗收標準（DoD）**：測試
"""
        p = self.tmp / "2026-10-20-archived.md"
        p.write_text(archived_note, encoding="utf-8")
        note = bi.parse_note(p)
        self.assertTrue(note.tasks[0].archived)
        self.assertEqual(note.tasks[0].archive_reason, "已過時退役")
        out = bi.render_tasks([note])
        active_part, rest = out.split("### 🟢 已做")
        self.assertNotIn("T-20261020-03", active_part)  # 不污染待辦佇列
        self.assertIn("⚪ 不做 1", out)
        self.assertIn("docs/ARCHIVE_INDEX.md", rest)
        archive = bi.render_archive_index([note])
        self.assertIn("## 3. 不做 / 已關閉任務明細（Archived", archive)
        self.assertIn("| `T-20261020-03` | ⚪ 不做 | 低 | 已過時任務 | 已過時退役 |", archive)

    def test_expected_note_status_handles_done_plus_archived(self):
        n = make_note(self.tmp)
        n.tasks[1].fields["狀態"] = "⚪ 不做（已取代）"
        self.assertEqual(bi.expected_note_status(n), "done")
        n.tasks[0].done = False
        n.tasks[0].fields["狀態"] = "⚪ 不做（全部關閉）"
        self.assertEqual(bi.expected_note_status(n), "archived")

    def test_zero_task_note_must_be_archived(self):
        n = make_note(self.tmp, status="done")
        n.tasks.clear()
        self.assertEqual(bi.expected_note_status(n), "archived")
        errs = vi.check_notes([n])
        self.assertTrue(any("status 應為 'archived'" in e for e in errs), errs)
        n.meta["status"] = "archived"
        self.assertEqual(vi.check_notes([n]), [])

    def test_task_cli_claim_complete_and_close(self):
        n = make_note(self.tmp, status="pending", box=" ", extra="  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*")
        # 先把 T-02 的進行中拿掉，測試從純 pending 開始
        text = n.path.read_text(encoding="utf-8").replace("  - **狀態**：🟡 進行中\n", "")
        n.path.write_text(text, encoding="utf-8")

        st = tc.apply_claim(n.path, "T-20261020-01")
        self.assertEqual(st, "in-progress")
        self.assertTrue(bi.parse_note(n.path).tasks[0].in_progress)

        st = tc.apply_complete(n.path, "T-20261020-01", "commit 999999", "2026-10-24")
        self.assertEqual(st, "in-progress")  # T-02 仍未完成

        st = tc.apply_close(n.path, "T-20261020-02", "與現有工具重複")
        self.assertEqual(st, "done")  # 1 done + 1 archived => 筆記 done
        parsed = bi.parse_note(n.path)
        self.assertEqual(vi.check_notes([parsed]), [])

    def test_build_readme_replaces_only_generated_blocks(self):
        readme = ("手寫\n<!-- BEGIN GENERATED: tasks -->\nold\n<!-- END GENERATED: tasks -->\n"
                  "中間\n<!-- BEGIN GENERATED: index -->\n<!-- END GENERATED: index -->\n"
                  "<!-- BEGIN GENERATED: clusters -->\n<!-- END GENERATED: clusters -->\n尾")
        out = bi.build_readme(readme, [make_note(self.tmp)])
        self.assertTrue(out.startswith("手寫\n") and out.endswith("尾"))
        self.assertIn("中間", out)
        self.assertNotIn("old", out)
        self.assertEqual(out, bi.build_readme(out, [make_note(self.tmp)]))  # 冪等

    def test_missing_cluster_fields_detected(self):
        n = make_note(self.tmp)
        n.meta["cluster"] = "9"
        del n.meta["short_title"]
        errs = vi.check_notes([n])
        self.assertTrue(any("'cluster'" in e for e in errs), errs)
        self.assertTrue(any("'short_title'" in e for e in errs), errs)

    def test_render_clusters_groups_notes_by_role(self):
        a = make_note(self.tmp, slug="2026-10-20-a")
        b = make_note(self.tmp, slug="2026-10-20-b")
        b.meta["short_title"] = "第二篇"
        summary = bi.render_clusters([a, b])
        self.assertIn("docs/CLUSTERS.md", summary)
        self.assertIn("| 集群 1 |", summary)
        self.assertIn("| 2 |", summary)
        out = bi.render_clusters_doc([a, b])
        self.assertIn("**集群 1：", out)
        self.assertIn("- 訊息傳輸：[測試短標題](../notes/2026-10-20-a.md)、[第二篇](../notes/2026-10-20-b.md)", out)
        self.assertIn("**集群 4：", out)
        self.assertIn("*（尚無筆記）*", out)

    def test_self_reference_detected(self):
        word = vi.SELF_REFERENCES[0]
        errs = vi.check_self_references({self.tmp / "a.md": f"經{word}決定", self.tmp / "b.md": "經維護者決定"})
        self.assertEqual(len(errs), 1, errs)
        self.assertIn("a.md", errs[0])

    def test_archived_matches_status_prefix_only(self):
        n = make_note(self.tmp)
        t = n.tasks[1]
        t.fields["狀態"] = "🟡 進行中（等待關閉 PR）"
        self.assertFalse(t.archived)
        self.assertTrue(t.in_progress)
        t.fields["狀態"] = "⚪ 不做（進行中的重複項）"
        self.assertTrue(t.archived)
        self.assertFalse(t.in_progress)  # 已封存就不是進行中

    def test_complete_on_done_task_is_rejected_and_file_untouched(self):
        n = make_note(self.tmp)
        before = n.path.read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            tc.apply_complete(n.path, "T-20261020-01", "new evidence", "2026-11-01")
        self.assertEqual(before, n.path.read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            tc.apply_claim(n.path, "T-20261020-01")
        with self.assertRaises(ValueError):
            tc.apply_close(n.path, "T-20261020-01", "x")

    def test_cli_main_reports_unknown_id_without_traceback_and_survives_captured_stdout(self):
        out, err = io.StringIO(), io.StringIO()  # StringIO 沒有 reconfigure
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = tc.main(["show", "T-99999999-99"])
        self.assertEqual(rc, 1)
        self.assertIn("T-99999999-99", err.getvalue())

    def test_secret_scan_skip_labels_and_non_md_files(self):
        texts = {self.tmp / "page.html": "AKIA" + "A" * 16 + " conversation://abc"}
        errs = vi.check_secrets(texts, skip_labels=(vi.SESSION_LINK_LABEL,))
        self.assertEqual(len(errs), 1, errs)
        self.assertIn("AWS", errs[0])
        self.assertIn(".html", vi.SCANNED_SUFFIXES)

    def test_links_percent_encoding_and_query(self):
        (self.tmp / "a b.md").write_text("x", encoding="utf-8")
        ok = {self.tmp / "r.md": "[a](a%20b.md) [b](a%20b.md?x=1#h) `[inline](no-such.md)`\n```\n[fenced](no-such.md)\n```"}
        self.assertEqual(vi.check_links(ok), [])
        bad = {self.tmp / "r.md": "[a](missing.md)"}
        self.assertEqual(len(vi.check_links(bad)), 1)

    def test_links_with_wrong_letter_case_are_reported(self):
        # Windows 開得到、GitHub 上是死連結；Linux 上則直接判為不存在
        page = bi.REPO_ROOT / "docs" / "x.md"
        self.assertEqual(vi.check_links({page: "[a](../tools/build_index.py) [b](../docs/../README.md)"}), [])
        for target in ("../tools/Build_Index.py", "../Tools/build_index.py", "../readme.md"):
            with self.subTest(target=target):
                self.assertEqual(len(vi.check_links({page: f"[a]({target})"})), 1)

    def test_files_that_are_not_utf8_fail_the_scan(self):
        with tempfile.TemporaryDirectory(dir=bi.REPO_ROOT) as tmp:
            good, bad = Path(tmp) / "good.md", Path(tmp) / "bad.md"
            good.write_text("中文", encoding="utf-8")
            bad.write_bytes("中文".encode("cp950"))
            self.assertEqual(vi.check_encoding({good: ""}), [])
            errors = vi.check_encoding({bad: ""})
            self.assertEqual(len(errors), 1)
            self.assertIn("不是 UTF-8", errors[0])

    def test_cluster_role_max_length_and_catalog_coverage(self):
        n = make_note(self.tmp)
        n.meta["cluster_role"] = "這是一個超過十二個字元的過長角色名稱"
        errs = vi.check_notes([n])
        self.assertTrue(any("cluster_role" in e and "超過上限" in e for e in errs), errs)
        summary = "<!-- BEGIN GENERATED: catalog -->\n" + bi.render_catalog()
        cat_doc = bi.render_catalog_doc()
        self.assertIn("docs/CATALOG.md", summary)
        self.assertIn("../tools/build_index.py", cat_doc)
        self.assertEqual(vi.check_catalog_coverage(summary, cat_doc), [])
        self.assertTrue(len(vi.check_catalog_coverage(summary, "")) > 0)

    def test_catalog_orders_mixed_case_document_names_consistently(self):
        cat = bi.render_catalog_doc()
        self.assertLess(
            cat.index("(./academic-bilingual-paper-reader-guide.md)"),
            cat.index("(./ARCHIVE_INDEX.md)"),
        )

    def test_stale_readme_detected(self):
        n = make_note(self.tmp)
        readme = self.tmp / "README.md"
        body = "".join(f"<!-- BEGIN GENERATED: {k} -->\n<!-- END GENERATED: {k} -->\n"
                       for k in ("tasks", "index", "clusters"))
        readme.write_text(bi.build_readme(body, [n]), encoding="utf-8")
        old = bi.README_FILE
        bi.README_FILE = readme
        try:
            self.assertEqual(vi.check_readme([n]), [])
            readme.write_text(readme.read_text(encoding="utf-8").replace("共 2 項", "共 9 項"), encoding="utf-8")
            self.assertEqual(len(vi.check_readme([n])), 1)
        finally:
            bi.README_FILE = old

    def test_stale_archive_index_detected(self):
        n = make_note(self.tmp)
        archive = self.tmp / "ARCHIVE_INDEX.md"
        old = bi.ARCHIVE_INDEX_FILE
        bi.ARCHIVE_INDEX_FILE = archive
        try:
            missing_errs = vi.check_archive_index([n])
            self.assertEqual(len(missing_errs), 1)
            self.assertIn("docs/ARCHIVE_INDEX.md", missing_errs[0])

            archive.write_text(bi.render_archive_index([n]), encoding="utf-8")
            self.assertEqual(vi.check_archive_index([n]), [])

            archive.write_text(archive.read_text(encoding="utf-8").replace("共 1 篇", "共 99 篇"), encoding="utf-8")
            stale_errs = vi.check_archive_index([n])
            self.assertEqual(len(stale_errs), 1)
            self.assertIn("docs/ARCHIVE_INDEX.md", stale_errs[0])
        finally:
            bi.ARCHIVE_INDEX_FILE = old

    def test_stale_clusters_and_catalog_docs_detected(self):
        n = make_note(self.tmp)
        clusters_p = self.tmp / "CLUSTERS.md"
        catalog_p = self.tmp / "CATALOG.md"
        old_cl, old_ca = bi.CLUSTERS_FILE, bi.CATALOG_FILE
        bi.CLUSTERS_FILE, bi.CATALOG_FILE = clusters_p, catalog_p
        try:
            self.assertEqual(len(vi.check_clusters_doc([n])), 1)
            self.assertEqual(len(vi.check_catalog_doc([n])), 1)
            clusters_p.write_text(bi.render_clusters_doc([n]), encoding="utf-8")
            catalog_p.write_text(bi.render_catalog_doc([n]), encoding="utf-8")
            self.assertEqual(vi.check_clusters_doc([n]), [])
            self.assertEqual(vi.check_catalog_doc([n]), [])
            clusters_p.write_text(clusters_p.read_text(encoding="utf-8") + "\ndrift\n", encoding="utf-8")
            catalog_p.write_text(catalog_p.read_text(encoding="utf-8") + "\ndrift\n", encoding="utf-8")
            self.assertIn("docs/CLUSTERS.md", vi.check_clusters_doc([n])[0])
            self.assertIn("docs/CATALOG.md", vi.check_catalog_doc([n])[0])
        finally:
            bi.CLUSTERS_FILE, bi.CATALOG_FILE = old_cl, old_ca

    def test_recent_index_limit_is_compact(self):
        self.assertEqual(bi.RECENT_INDEX_LIMIT, 10)

    def test_control_chars_detected_and_whitespace_allowed(self):
        ok = {self.tmp / "ok.md": "正常繁體中文\t含 Tab 與 Emoji 🟢\r\n第二行\n"}
        self.assertEqual(vi.check_control_chars(ok), [])

        bad = {
            self.tmp / "bel.md": "第一行正常\n第二行（\x07rchived）未跳脫\n",
            self.tmp / "bs.md": "退格\x08字元\n",
            self.tmp / "nul.md": "空位元組\x00測試\n",
            self.tmp / "esc.md": "ANSI \x1b[31m紅字\n",
        }
        errs = vi.check_control_chars(bad)
        self.assertEqual(len(errs), 4, errs)
        joined = "\n".join(errs)
        for expected in ("bel.md:2", "0x07", "bs.md:1", "0x08", "nul.md:1", "0x00", "esc.md:1", "0x1b"):
            self.assertIn(expected, joined)

    def test_build_readme_requires_markers(self):
        with self.assertRaises(SystemExit):
            bi.build_readme("沒有標記", [])

    def test_fenced_code_block_task_lines_ignored(self):
        n = make_note(self.tmp)
        fenced_example = (
            "\n```markdown\n"
            "- [ ] **`T-20261020-99`**｜**[優先級：高]** 圍欄內的範例任務\n"
            "  - **目標範圍**：`example`\n"
            "- [ ] **T-20261020-98**: 圍欄內的不符範本簡寫行\n"
            "```\n"
            "~~~\n"
            "- [ ] **`T-20261020-97`**｜**[優先級：低]** 波浪號圍欄內的範例任務\n"
            "~~~\n"
        )
        full_text = n.path.read_text(encoding="utf-8") + fenced_example
        n.path.write_text(full_text, encoding="utf-8")
        reparsed = bi.parse_note(n.path)
        self.assertEqual([t.id for t in reparsed.tasks], ["T-20261020-01", "T-20261020-02"])
        with self.assertRaises(KeyError):
            tc._locate_task_span(full_text.split("\n"), "T-20261020-99")
        # 圍欄內的簡寫範例行不應觸發「任務行格式不符範本」
        errs = vi.check_task_ids([reparsed], {n.path: full_text})  # 傳原文：要測的是 check_task_ids 自己略過圍欄
        self.assertEqual(errs, [])

    def test_inline_triple_backticks_do_not_open_a_fence(self):
        # 同一行裡的 ```x``` 是行內程式碼；若被當成圍欄開頭，後面的任務會整段消失
        n = make_note(self.tmp)
        text = n.path.read_text(encoding="utf-8")
        text = text.replace("- [ ] **`T-20261020-02`**", "```inline``` 開頭的行內程式碼說明\n- [ ] **`T-20261020-02`**", 1)
        n.path.write_text(text, encoding="utf-8")
        self.assertEqual([t.id for t in bi.parse_note(n.path).tasks], ["T-20261020-01", "T-20261020-02"])

    def test_longer_fence_wraps_shorter_one(self):
        lines = ["````markdown", "```", "- [ ] **`T-20261020-99`**｜**[優先級：高]** 範例", "```", "````", "外面"]
        self.assertEqual([line for _, line in bi.iter_outside_fences(lines)], ["外面"])

    def test_unclosed_fence_is_reported(self):
        self.assertEqual(bi.unclosed_fence_line(["a", "```python", "x = 1"]), 2)
        self.assertIsNone(bi.unclosed_fence_line(["```", "x", "```"]))
        self.assertIsNone(bi.unclosed_fence_line(["用 ```x``` 行內"]))
        n = make_note(self.tmp)
        n.path.write_text(n.path.read_text(encoding="utf-8") + "\n```\n沒關的圍欄\n", encoding="utf-8")
        errs = vi.check_notes([bi.parse_note(n.path)])
        self.assertTrue(any("沒有關閉" in e for e in errs), errs)

    def test_task_cli_preserves_crlf_and_lf_line_endings(self):
        n = make_note(self.tmp, status="pending", box=" ", extra="  - **實作紀錄 / 證據**：*（待完成後由執行 Agent 填寫）*")
        lf_text = n.path.read_text(encoding="utf-8").replace("  - **狀態**：🟡 進行中\n", "")
        crlf_bytes = lf_text.replace("\n", "\r\n").encode("utf-8")
        n.path.write_bytes(crlf_bytes)

        tc.apply_claim(n.path, "T-20261020-01")
        self.assertIn(b"\r\n", n.path.read_bytes())
        self.assertNotIn(b"\n", n.path.read_bytes().replace(b"\r\n", b""))

        tc.apply_complete(n.path, "T-20261020-01", "commit crlf123", "2026-10-25")
        self.assertIn(b"\r\n", n.path.read_bytes())
        self.assertNotIn(b"\n", n.path.read_bytes().replace(b"\r\n", b""))

        tc.apply_close(n.path, "T-20261020-02", "測試關閉保留 CRLF")
        self.assertIn(b"\r\n", n.path.read_bytes())
        self.assertNotIn(b"\n", n.path.read_bytes().replace(b"\r\n", b""))


class LineEndingMajorityTest(unittest.TestCase):
    def test_mostly_lf_file_with_a_few_crlf_lines_stays_lf(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "n.md"
            p.write_bytes(b"a\r\nb\nc\nd\ne\n")
            _, nl = tc._read_note(p)
            self.assertEqual(nl, "\n")
            p.write_bytes(b"a\r\nb\r\nc\r\nd\n")
            _, nl = tc._read_note(p)
            self.assertEqual(nl, "\r\n")


class DodArtifactTest(unittest.TestCase):
    """DoD 要求產出的本 repo 檔案不存在時，不能算已做。"""

    def _note(self, tmp: Path, dod: str, box: str = "x") -> bi.Note:
        note = make_note(tmp, box=box)
        note.tasks[0].fields["驗收標準（DoD）"] = dod
        return note

    def test_missing_artifact_is_reported_and_existing_one_is_not(self):
        with tempfile.TemporaryDirectory() as d:
            note = self._note(Path(d), "產出 `docs/free-public-apis.md` 與 `docs/no-such-file-xyz.md`；"
                                       "另一個 repo 的 `agent_relay/gates.py` 不檢查")
            self.assertEqual(bi.missing_dod_artifacts(note.tasks[0]), ["docs/no-such-file-xyz.md"])
            errors = vi.check_dod_artifacts([note])
            self.assertEqual(len(errors), 1)
            self.assertIn("docs/no-such-file-xyz.md", errors[0])

    def test_unfinished_task_is_not_checked(self):
        with tempfile.TemporaryDirectory() as d:
            note = self._note(Path(d), "產出 `docs/no-such-file-xyz.md`", box=" ")
            self.assertEqual(vi.check_dod_artifacts([note]), [])

    def test_complete_refuses_when_dod_artifact_missing(self):
        with tempfile.TemporaryDirectory() as d:
            note = self._note(Path(d), "產出 `docs/no-such-file-xyz.md`", box=" ")
            before = note.path.read_text(encoding="utf-8")
            args = tc.argparse.Namespace(task_id="T-20261020-01", evidence="做完了", date=None)
            # bi.main 也要替換：檢查失效時結案會重產 README，不可寫到真正的 README
            with unittest.mock.patch.object(tc.bi, "load_notes", return_value=[note]), \
                    unittest.mock.patch.object(tc.bi, "main"):
                with self.assertRaises(ValueError) as ctx:
                    tc.cmd_complete(args)
            self.assertIn("docs/no-such-file-xyz.md", str(ctx.exception))
            self.assertEqual(note.path.read_text(encoding="utf-8"), before)


class NestedListFieldTest(unittest.TestCase):
    """欄位值寫成巢狀清單（`- **DoD**：` 下一層一行一項）是支援的寫法：每一項都要讀進來。"""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _note(self, body: str) -> bi.Note:
        path = self.tmp / "2026-10-20-nested.md"
        path.write_text(NOTE.format(slug="2026-10-20-nested", status="pending", box=" ", extra="")
                        .split("- [ ] **`T-20261020-01`**")[0]
                        + "- [ ] **`T-20261020-01`**｜**[優先級：高]** 巢狀清單\n" + body, encoding="utf-8")
        return bi.parse_note(path)

    def test_every_item_of_a_nested_list_is_read(self):
        n = self._note(
            "  - **目標範圍**：`x`\n"
            "  - **驗收標準（DoD）**：\n"
            "    - 產出 `docs/no-such-a-xyz.md`\n"
            "    - 產出 `docs/no-such-b-xyz.md`\n"
        )
        dod = n.tasks[0].fields["驗收標準（DoD）"]
        self.assertIn("no-such-a-xyz", dod)
        self.assertIn("no-such-b-xyz", dod)
        # 後面的項目也是 DoD：缺檔不能因為不在第一項就被漏掉，否則可以帶著缺的產出結案
        self.assertEqual(bi.missing_dod_artifacts(n.tasks[0]),
                         ["docs/no-such-a-xyz.md", "docs/no-such-b-xyz.md"])

    def test_list_marker_is_stripped_but_leading_digits_of_the_text_are_kept(self):
        n = self._note(
            "  - **目標範圍**：\n"
            "    - 3 個檔案\n"
            "    2. 2026-10-26 前完成\n"
        )
        self.assertEqual(n.tasks[0].fields["目標範圍"], "3 個檔案 2026-10-26 前完成")

    def test_stray_indented_line_does_not_leak_into_the_next_tasks_fields(self):
        # 上一個任務最後讀到的欄位名不能帶到下一個任務：任務行底下直接出現的縮排文字不屬於任何欄位
        n = self._note(
            "  - **目標範圍**：`x`\n"
            "  - **驗收標準（DoD）**：跑測試\n"
            "- [ ] **`T-20261020-09`**｜**[優先級：低]** 第二個\n"
            "    補充說明，不是任何欄位\n"
            "  - **目標範圍**：`y`\n"
        )
        self.assertEqual(n.tasks[1].fields, {"目標範圍": "`y`"})

    def test_indented_text_under_a_filled_field_is_not_merged(self):
        n = self._note(
            "  - **目標範圍**：`x`\n"
            "    - 補充說明\n"
            "  - **驗收標準（DoD）**：跑測試\n"
        )
        self.assertEqual(n.tasks[0].fields["目標範圍"], "`x`")


class MultilineCliInputTest(unittest.TestCase):
    """--evidence／--reason 常是多行驗證輸出：必須整段留下，不能只留第一行、其餘掉到任務區塊外面。"""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_multiline_evidence_is_kept_whole_and_stays_inside_the_task(self):
        n = make_note(self.tmp, status="pending", box=" ", extra="")
        evidence = "commit abc1234\n本機測試 236 passed\n- [ ] 這行不是任務"
        tc.apply_complete(n.path, "T-20261020-01", evidence, "2026-10-26")
        parsed = bi.parse_note(n.path)
        saved = parsed.tasks[0].fields["實作紀錄 / 證據"]
        for part in ("commit abc1234", "本機測試 236 passed", "這行不是任務"):
            self.assertIn(part, saved)
        self.assertEqual(len(parsed.tasks), 2)  # 證據裡的「- [ ]」沒有變成第三個任務
        self.assertEqual(vi.check_notes([parsed]), [])

    def test_multiline_close_reason_is_kept_whole(self):
        n = make_note(self.tmp)
        tc.apply_close(n.path, "T-20261020-02", "與現有工具重複\n見 notes 的比較表")
        parsed = bi.parse_note(n.path)
        self.assertTrue(parsed.tasks[1].archived)
        self.assertIn("見 notes 的比較表", parsed.tasks[1].archive_reason)


class CompleteDateTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_complete_rejects_impossible_calendar_dates_and_leaves_the_file_alone(self):
        # 格式對但日期不存在（月份 13、2 月 30 日）也會通過 \d{4}-\d{2}-\d{2}，卻不是真的日期
        n = make_note(self.tmp, status="pending", box=" ", extra="")
        before = n.path.read_text(encoding="utf-8")
        for bad in ("2026-13-45", "2026-02-30", "0000-00-00"):
            with self.subTest(date=bad):
                with self.assertRaises(ValueError):
                    tc.apply_complete(n.path, "T-20261020-01", "commit abc1234", bad)
                self.assertEqual(n.path.read_text(encoding="utf-8"), before)
        tc.apply_complete(n.path, "T-20261020-01", "commit abc1234", "2028-02-29")  # 閏日是真的日期


if __name__ == "__main__":
    unittest.main()
