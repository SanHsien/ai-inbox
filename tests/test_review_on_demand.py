"""開工前要求、審修交易與舊紀錄相容。"""
import argparse
import contextlib
import datetime as dt
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from test_review_pipeline import PipelineBase, report
from test_review_ledger import AUTHOR, FINDING, REVIEWER, WEAK
import build_index as bi
import review_ledger as rl
import review_pipeline as rp
import task_cli as tc


class OnDemandTest(PipelineBase):
    def setUp(self):
        super().setUp()
        self.note = self.write_note()
        self.state_dir = self.root / "state"
        self.order = rp.WorkOrder(self.slug, "codex", "review", list(rl.REQUIRED_SCOPES), self.sha(), "test")

    def accept(self, findings=(), revised=True, verify=None, reviewer=REVIEWER, edit=None):
        text = self.note_path().read_text(encoding="utf-8").replace("本文主張 X", "本文主張 Y（一手來源：https://example.com）")
        if edit:
            text = edit(text)
        with patch.object(rp, "bi_main"), patch.object(rp, "verify_errors", return_value=verify or set()), \
                patch.object(bi, "repo_today", return_value=dt.date(2026, 11, 23)):
            return rp.accept_review(self.order, report(findings=findings, verdict="changes_requested" if findings else "pass",
                                                      scope=rl.REQUIRED_SCOPES), reviewer,
                                    text.encode() if revised else None, self.root, rp.Snapshot(self.root))

    def ingest_cli(self, revised_path, session="60104a30-0ffe-4da1-8878-9a1360d7af5b", commit=False):
        finding = {"kind": "fact", "claim": "X", "problem": "錯", "evidence": "https://example.com", "fix": "Y", "fixed": True}
        out = Path(self.outside.name)
        (out / "report.md").write_text(report(findings=[finding], verdict="pass", scope=rl.REQUIRED_SCOPES), encoding="utf-8")
        args = argparse.Namespace(slug=self.slug, report=str(out / "report.md"), revised=str(revised_path), lane="codex",
                                  reviewer="claude/claude-opus-5-6@60104a30-0ffe-4da1-8878-9a1360d7af5b", role="review",
                                  scope=",".join(rl.REQUIRED_SCOPES), sha=self.sha(), source_ref=None, commit=commit)
        with patch.object(bi, "REPO_ROOT", self.root), patch.object(rp, "bi_main"), \
                patch.object(rp, "verify_errors", return_value=set()), patch.object(rp, "retire_review_request"), \
                patch.object(bi, "repo_today", return_value=dt.date(2026, 11, 23)), \
                patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": session}):
            return rp.cmd_ingest(args)

    def test_claude_ingest_accepts_revised_note_from_outside_repo(self):
        self.outside = tempfile.TemporaryDirectory()
        self.addCleanup(self.outside.cleanup)
        original = self.note_path().read_text(encoding="utf-8")
        revised = Path(self.outside.name) / "note.md"
        revised.write_text(original.replace("本文主張 X", "本文主張 Y"), encoding="utf-8")
        with self.assertRaisesRegex(rp.PipelineError, "CLAUDE_CODE_SESSION_ID"):
            self.ingest_cli(revised, session="11111111-1111-4111-8111-111111111111")
        with self.assertRaisesRegex(rp.PipelineError, "不支援 --commit"):
            self.ingest_cli(revised, commit=True)
        inside = self.root / "draft.md"
        inside.write_text(original, encoding="utf-8")
        with self.assertRaisesRegex(rp.PipelineError, "repo 外"):
            self.ingest_cli(inside)
        self.assertEqual(original, self.note_path().read_text(encoding="utf-8"))
        self.assertEqual(0, self.ingest_cli(revised))
        text = self.note_path().read_text(encoding="utf-8")
        self.assertIn("本文主張 Y", text)
        self.assertIn('revised_by: "claude/claude-opus-5-6@60104a30-0ffe-4da1-8878-9a1360d7af5b"', text)
        entry = json.loads((self.root / "reviews" / f"{self.slug}.json").read_text(encoding="utf-8"))["reviews"][-1]
        self.assertEqual(("pass", rl.content_hash(text)), (entry["verdict"], entry["revision"]["after_sha256"]))
        self.assertIn("claude session", (self.root / entry["report"]).read_text(encoding="utf-8"))

    def test_claim_records_request_and_prints_review_command(self):
        original = self.note_path().read_bytes()
        with patch.object(bi, "load_notes", return_value=[self.note]), \
                patch.object(rl, "pending_slugs", return_value={self.slug}), \
                patch.dict(os.environ, {"AI_INBOX_REVIEW_STATE": str(self.state_dir)}):
            with self.assertRaisesRegex(ValueError, f"review {self.slug} --commit"):
                tc.cmd_claim(argparse.Namespace(task_id="T-20261122-01"))
        self.assertEqual({self.slug}, rl.requested_reviews(self.state_dir))
        self.assertEqual(original, self.note_path().read_bytes())

    def test_queue_defaults_to_requests_and_all_lists_every_pending_note(self):
        state = self.state(self.note)
        with patch.object(rp, "STATE_DIR", self.state_dir), \
                patch.object(rl, "evaluate_all", return_value=({self.slug: state}, [])):
            self.assertEqual([], rp.queue([self.note]))
            self.assertEqual([self.slug], [o.slug for o in rp.queue([self.note], all_pending=True)])
            rl.request_review(self.slug, self.state_dir)
            self.assertEqual([self.slug], [o.slug for o in rp.queue([self.note])])

    def test_run_forwards_all_flag_and_never_requests_legacy(self):
        for all_pending in (False, True):
            with self.subTest(all_pending=all_pending), patch.object(rp, "queue", return_value=[]) as queue, \
                    contextlib.redirect_stdout(io.StringIO()):
                rp.cmd_run(argparse.Namespace(lane="codex", commit=False, dry_run=True,
                                             slug=None, all=all_pending, max=2))
            queue.assert_called_once_with(lane="codex", all_pending=all_pending)

    def test_review_commit_from_main_routes_through_cron(self):
        args = argparse.Namespace(slug=self.slug, commit=True, model="m", timeout=5)
        with patch.object(bi, "REPO_ROOT", self.root), patch.object(rp, "STATE_DIR", self.state_dir), \
                patch.object(rp, "is_dedicated_worktree", return_value=False), \
                patch.object(rp, "cmd_cron", return_value=0) as cron:
            self.assertEqual(0, rp.cmd_review(args))
        self.assertEqual(self.slug, cron.call_args.args[0].slug)

    def test_fixed_findings_pass_and_bind_post_revision_hash(self):
        before = self.sha()
        entry = self.accept([{**FINDING, "fixed": True}])
        self.assertEqual("pass", entry["verdict"])
        self.assertNotEqual(before, entry["content_sha256"])
        self.assertEqual(self.sha(), entry["content_sha256"])
        self.assertEqual(before, entry["revision"]["before_sha256"])
        self.assertIn("本文主張", entry["revision"]["diff"])
        self.assertIn(entry["revision"]["diff"], (self.root / entry["report"]).read_text(encoding="utf-8"))
        note = bi.parse_note(self.note_path())
        self.assertEqual(AUTHOR, note.meta["written_by"])
        self.assertEqual(REVIEWER, note.meta["revised_by"])
        self.assertTrue(self.state(today=dt.date(2026, 11, 23)).reviewed)
        self.note_path().write_text(self.note_path().read_text(encoding="utf-8") + "\n下一次修改\n", encoding="utf-8")
        self.assertFalse(self.state().reviewed)

    def test_reviewer_added_to_written_by_is_reverted_not_rejected(self):
        """2026-12-18：Codex 修稿時把自己加進 written_by，還原該行、修稿照收，審查者只記在 revised_by。"""
        import re
        add_self = lambda t: re.sub(r"(?m)^(written_by:.*?)\"?$", lambda m: m.group(0).rstrip('"') + f'; {REVIEWER}"', t, count=1)
        entry = self.accept([{**FINDING, "fixed": True}], edit=add_self)
        self.assertEqual("pass", entry["verdict"])
        note = bi.parse_note(self.note_path())
        self.assertEqual(AUTHOR, note.meta["written_by"])
        self.assertEqual(REVIEWER, note.meta["revised_by"])
        self.assertIn("本文主張 Y", self.note_path().read_text(encoding="utf-8"))

    def test_reviewer_written_by_on_note_without_authors_is_removed(self):
        """制度前的舊筆記沒有 written_by：審查者加上的那行拿掉，修稿照收（2026-12-19 有 4 篇因此被擋）。"""
        import re
        self.note_path().write_text(re.sub(r"(?m)^written_by:.*\n", "", self.note_path().read_text(encoding="utf-8"), count=1),
                                    encoding="utf-8")
        self.order = rp.WorkOrder(self.order.slug, self.order.lane, self.order.role, self.order.scopes,
                                  rl.content_hash(self.note_path().read_text(encoding="utf-8")), self.order.reason)
        add = lambda t: t.replace("\n---", f'\nwritten_by: "{REVIEWER}"\n---', 1)
        try:
            self.accept([{**FINDING, "fixed": True}], edit=add)
        except rp.PipelineError as e:
            self.assertNotIn("written_by", str(e))  # 其他驗證（例如缺作者）可以擋，但不能是 written_by 規則
        text = self.note_path().read_text(encoding="utf-8")
        self.assertNotIn(f'written_by: "{REVIEWER}"', text)

    def test_reviewer_cannot_delete_written_by(self):
        import re
        drop = lambda t: re.sub(r"(?m)^written_by:.*\n", "", t, count=1)
        original = self.note_path().read_bytes()
        with self.assertRaisesRegex(rp.PipelineError, "written_by"):
            self.accept([{**FINDING, "fixed": True}], edit=drop)
        self.assertEqual(original, self.note_path().read_bytes())

    def test_unfixed_findings_remain_changes_requested(self):
        entry = self.accept([{**FINDING, "fixed": False}])
        self.assertEqual("changes_requested", entry["verdict"])
        self.assertFalse(self.state().reviewed)
        result = rp.parse_result(report(findings=[{**FINDING, "fixed": False}]), list(rl.SCOPES))
        self.assertEqual("changes_requested", result["verdict"])

    def test_author_cannot_use_revision_to_approve_own_note(self):
        original = self.note_path().read_bytes()
        with self.assertRaisesRegex(rp.PipelineError, "不能審自己"):
            self.accept([{**FINDING, "fixed": True}], reviewer=AUTHOR)
        self.assertEqual(original, self.note_path().read_bytes())

    def test_missing_diff_or_mismatched_revision_identity_is_rejected(self):
        entry = self.accept([{**FINDING, "fixed": True}])
        path = self.root / "reviews" / f"{self.slug}.json"
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        data["reviews"][0]["revision"]["revised_by"] = AUTHOR
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertTrue(self.state().errors)
        path.write_text(original, encoding="utf-8")
        report_path = self.root / entry["report"]
        report_path.write_text(report_path.read_text(encoding="utf-8").replace(entry["revision"]["diff"], ""), encoding="utf-8")
        self.assertTrue(any("diff" in e for e in self.state().errors))

    def test_verify_failure_restores_note_and_does_not_record_review(self):
        original = self.note_path().read_bytes()
        with self.assertRaisesRegex(rp.PipelineError, "verify_inbox"):
            self.accept([{**FINDING, "fixed": True}], verify={"invalid note"})
        self.assertEqual(original, self.note_path().read_bytes())
        self.assertFalse((self.root / "reviews" / f"{self.slug}.json").exists())
        self.assertFalse((self.root / "reviews" / "reports" / self.slug).exists())

    def test_old_record_without_revision_fields_still_valid(self):
        entry = self.accept(revised=False)
        self.assertNotIn("revision", entry)
        self.assertTrue(self.state().reviewed)

    def test_weak_reviewer_still_needs_audit_after_fixing(self):
        self.accept([{**FINDING, "fixed": True}], reviewer=WEAK)
        self.assertTrue(any("強模型覆核" in n for n in self.state().needs))

    def test_forged_fixed_pass_without_revision_fails_validation(self):
        with self.assertRaises(rp.PipelineError):
            self.accept([{**FINDING, "fixed": True}], revised=False)

    def test_run_and_cron_reject_legacy_flag(self):
        for command in ("run", "cron"):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                rp.main([command, "--lane", "codex", "--legacy", "2"])

    def test_waiting_note_has_no_overdue_warning(self):
        state = self.state(today=dt.date(2026, 12, 17))
        self.assertFalse(state.overdue)
        self.assertFalse(state.warnings)

    def test_codex_workspace_write_only_returns_target_note(self):
        for extra_file in (False, True):
            def fake_run(argv, input, stdout, **kw):
                from pathlib import Path
                workspace = Path(argv[argv.index("-C") + 1])
                self.assertTrue(workspace.is_relative_to(self.root))
                self.assertEqual("workspace-write", argv[argv.index("-s") + 1])
                path = workspace / "notes" / f"{self.slug}.md"
                path.write_text(path.read_text(encoding="utf-8") + "\n更正\n", encoding="utf-8")
                if extra_file:
                    (workspace / "other.md").write_text("越界", encoding="utf-8")
                events = [dict(type="thread.started", thread_id="thread"),
                          dict(type="item.completed", item=dict(type="agent_message", text=report(scope=rl.REQUIRED_SCOPES)))]
                stdout.write("\n".join(json.dumps(e) for e in events).encode())
                return subprocess.CompletedProcess(argv, 0)

            original = self.note_path().read_bytes()
            with self.subTest(extra_file=extra_file), patch.object(rp, "STATE_DIR", self.state_dir), \
                    patch.object(rp, "codex_ready", return_value=(True, "codex")), \
                    patch.object(rp.subprocess, "run", side_effect=fake_run):
                if extra_file:
                    with self.assertRaisesRegex(rp.PipelineError, "指定筆記以外"):
                        rp.run_codex(self.order, self.note, self.root, "m", 1)
                else:
                    result = rp.run_codex(self.order, self.note, self.root, "m", 1)
                    self.assertIn("更正".encode(), result[2])
            self.assertEqual(original, self.note_path().read_bytes())
            self.assertEqual([], list((self.root / ".scratch" / "review-workspaces").glob("*")))  # 副本審完就刪
