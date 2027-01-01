"""tools/review_pipeline.py：分道、審查指示來自 SOP、報告格式與入帳的防呆、提交流程只動專用工作樹。"""

import contextlib
import datetime as dt
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index as bi  # noqa: E402
import review_ledger as rl  # noqa: E402
import review_pipeline as rp  # noqa: E402
import task_cli as tc  # noqa: E402
from test_review_ledger import (  # noqa: E402
    AUDITOR, AUTHOR, FINDING, NOTE, OTHER_CODEX, REVIEWER, WEAK, Base, run_git, sess)

SOP_PATH = Path(__file__).resolve().parent.parent / "docs" / "source-review-sop.md"
INGEST_DAY = dt.date(2026, 11, 23)


def report(verdict="pass", findings=(), scope=rl.SCOPES, source_review="full", corrections=None, extra=""):
    data = {"verdict": verdict, "source_review": source_review, "source_images": 1, "source_replies": 3,
            "corrections": len(findings) if corrections is None else corrections, "scope": list(scope),
            "findings": list(findings), "task_impact": []}
    return f"# 報告\n\n逐項結果……{extra}\n\n```json\n{json.dumps(data, ensure_ascii=False)}\n```\n"


class PipelineBase(Base):
    def setUp(self):
        super().setUp()
        (self.root / "docs").mkdir()
        (self.root / "docs" / "source-review-sop.md").write_text(SOP_PATH.read_text(encoding="utf-8"), encoding="utf-8")

    def ingest(self, text, reviewer=REVIEWER, role="review", scope=rl.SCOPES, sha=None, **kw):
        return rp.ingest(self.slug, text, reviewer, "codex", role, list(scope), sha or self.sha(),
                         root=self.root, today=INGEST_DAY, **kw)


class LaneTest(PipelineBase):
    def orders(self, note, legacy=None):
        st = rl.evaluate(note, legacy or {}, dt.date(2026, 11, 23), self.root)
        return rp.orders_for(note, st)

    def test_social_note_converges_to_single_codex_lane(self):
        note = self.write_note()
        note.meta["source_url"] = "https://www.threads.com/@someone/post/abc"
        lanes = {(o.lane, tuple(o.scopes)) for o in self.orders(note)}
        self.assertEqual({("codex", rl.REQUIRED_SCOPES)}, lanes)

    def test_non_social_note_goes_to_codex(self):
        note = self.write_note()
        orders = self.orders(note)
        self.assertEqual([("codex", list(rl.REQUIRED_SCOPES))], [(o.lane, o.scopes) for o in orders])

    def test_changes_requested_goes_to_codex_review_and_fix(self):
        """2026-12-18 審＋修合一：退修筆記交給 codex 審查者直接修正並複審，不再等 fix 道。"""
        self.write_note()
        self.add_review(verdict="changes_requested", corrections=1)
        orders = self.orders(bi.parse_note(self.note_path()))
        self.assertEqual([("codex", list(rl.REQUIRED_SCOPES))], [(o.lane, o.scopes) for o in orders])
        self.assertIn("審＋修", orders[0].reason)

    def test_conflicting_verdicts_on_same_content_go_to_audit(self):
        """2026-12-19：同一版內容先 changes_requested 後 pass，review pass 推翻不了，要派 audit 才能審完。"""
        self.write_note()
        self.add_review(verdict="changes_requested", corrections=1)
        self.add_review(scope=list(rl.REQUIRED_SCOPES))
        orders = self.orders(bi.parse_note(self.note_path()))
        self.assertEqual([("codex", "audit")], [(o.lane, o.role) for o in orders])
        self.assertEqual("review", self.orders_after_first_only())

    def test_conflicting_verdicts_on_unchanged_legacy_note_go_to_audit(self):
        """免審舊筆記（內容等於基準）走另一條判斷，也要能看出衝突並派 audit（pstack 2026-12-19）。"""
        self.write_note(written_by="")
        legacy = {self.slug: rl.content_hash(self.note_path().read_text(encoding="utf-8"))}
        self.add_review(verdict="changes_requested", corrections=1)
        self.add_review(scope=list(rl.REQUIRED_SCOPES))
        note = bi.parse_note(self.note_path())
        st = rl.evaluate(note, legacy, bi.repo_today(), root=self.root)
        self.assertTrue(st.flagged, st.needs)
        self.assertEqual(["audit"], [o.role for o in rp.orders_for(note, st)])

    def test_repeated_changes_requested_on_same_content_stops_auto_dispatch(self):
        """停損：同一版連續退修 RETRY_FIX_LIMIT 次就轉 fix 道，不再自動派 codex（desktop-sense 2026-12-19 白審 9 次）。"""
        self.write_note()
        for _ in range(rp.RETRY_FIX_LIMIT - 1):
            self.add_review(verdict="changes_requested", corrections=1)
        self.assertEqual(["codex"], [o.lane for o in self.orders(bi.parse_note(self.note_path()))])
        self.add_review(verdict="changes_requested", corrections=1)
        orders = self.orders(bi.parse_note(self.note_path()))
        self.assertEqual(["fix"], [o.lane for o in orders])
        self.assertIn("暫停自動", orders[0].reason)

    def test_redo_limit_can_be_raised_by_env(self):
        """查不到來源的原因排除後，可用環境變數暫時放寬停損；cron 另起程序也吃得到。"""
        tools = Path(rp.__file__).resolve().parent
        out = subprocess.run([sys.executable, "-B", "-c", "import review_pipeline as rp; print(rp.RETRY_FIX_LIMIT)"],
                             cwd=tools, capture_output=True, text=True,
                             env={**os.environ, "AI_INBOX_REVIEW_REDO_LIMIT": "99"})
        self.assertEqual("99", out.stdout.strip(), out.stderr[-500:])

    def orders_after_first_only(self):
        self.setUp()
        self.write_note()
        self.add_review(verdict="changes_requested", corrections=1)
        return self.orders(bi.parse_note(self.note_path()))[0].role

    def test_required_scopes_covered_produces_no_more_orders(self):
        self.write_note()
        self.add_review(scope=["facts", "evidence", "task_impact"])
        orders = self.orders(bi.parse_note(self.note_path()))
        self.assertEqual([], orders)

    def test_weak_review_produces_audit_order(self):
        self.write_note()
        self.add_review(reviewer=WEAK)
        orders = self.orders(bi.parse_note(self.note_path()))
        self.assertEqual([("codex", "audit")], [(o.lane, o.role) for o in orders])
        self.assertEqual(list(rl.REQUIRED_SCOPES), orders[0].scopes)

    def test_flagged_legacy_note_goes_to_codex_review_and_fix(self):
        """F7：免審舊筆記補審被要求修改，紀錄有錯就進 fix 道，否則交 codex 審＋修。"""
        note = self.write_note(written_by="")
        legacy = {self.slug: self.sha()}
        self.add_review(verdict="changes_requested", corrections=1)
        self.assertEqual(["codex"], [o.lane for o in self.orders(note, legacy)])

    def test_task_closed_early_does_not_hide_the_review_order(self):
        """待審期間被結案的任務是另外的錯誤，不能讓這篇從 codex 道變成 fix 道而審不下去。"""
        note = self.write_note()
        tc.apply_complete(self.note_path(), "T-20261122-01", "commit abc", "2026-11-22")
        note = bi.parse_note(self.note_path())
        self.assertEqual(["codex"], [o.lane for o in self.orders(note)])

    def test_work_order_has_no_author_claim(self):
        self.assertFalse(hasattr(rp.WorkOrder(slug="s", lane="codex", role="review", scopes=[], sha="x", reason=""), "author_claim"))


class PromptTest(PipelineBase):
    def test_prompt_embeds_sop_sections_verbatim(self):
        note = self.write_note()
        order = rp.orders_for(note, rl.evaluate(note, {}, dt.date(2026, 11, 23), self.root))[0]
        prompt = rp.build_prompt(note, order, self.root)
        self.assertIn(rp.sop_section("REVIEW-CHECKLIST", self.root), prompt)
        self.assertNotIn(rp.sop_section("FULL-CRITERIA", self.root), prompt)  # 非 source 範圍不塞 4KB 捲留言細則
        self.assertIn(order.sha, prompt)
        self.assertIn("source_review = `full`", prompt)  # 作者聲明從筆記讀
        self.assertNotIn(rp.sop_section("BROWSER-PRACTICE", self.root), prompt)  # codex 道不需要瀏覽器實務
        order.lane = "chrome"
        order.scopes = ["source"]
        chrome_prompt = rp.build_prompt(note, order, self.root)
        self.assertIn(rp.sop_section("FULL-CRITERIA", self.root), chrome_prompt)
        self.assertIn(rp.sop_section("BROWSER-PRACTICE", self.root), chrome_prompt)

    def test_sop_edit_flows_into_prompt(self):
        sop = self.root / "docs" / "source-review-sop.md"
        sop.write_text(sop.read_text(encoding="utf-8").replace("#### 審查清單", "#### 審查清單（新增一條：XYZZY）"), encoding="utf-8")
        self.assertIn("XYZZY", rp.sop_section("REVIEW-CHECKLIST", self.root))

    def test_missing_sop_markers_fail_loudly(self):
        (self.root / "docs" / "source-review-sop.md").write_text("# 空的 SOP\n", encoding="utf-8")
        with self.assertRaises(rp.PipelineError):
            rp.sop_section("REVIEW-CHECKLIST", self.root)

    def test_repo_sop_has_all_sections(self):
        for name in ("REVIEW-CHECKLIST", "FULL-CRITERIA", "BROWSER-PRACTICE"):
            self.assertTrue(rp.sop_section(name))


class IngestTest(PipelineBase):
    def test_valid_report_is_recorded_and_passes_verifier(self):
        self.write_note()
        entry = self.ingest(report())
        self.assertEqual("pass", entry["verdict"])
        body = (self.root / entry["report"]).read_text(encoding="utf-8")
        self.assertIn(entry["content_sha256"], body)
        st = rl.evaluate(bi.parse_note(self.note_path()), {}, dt.date(2026, 11, 23), self.root)
        self.assertTrue(st.reviewed, (st.needs, st.errors))

    def test_ingested_changes_requested_report_also_passes_ledger_consistency(self):
        """ingest 寫出的 header 與結果區塊，驗證器要認得（含 changes_requested 與子集範圍）。"""
        self.write_note()
        self.ingest(report(verdict="changes_requested", findings=[FINDING], scope=["facts", "evidence"]),
                    scope=["facts", "evidence", "task_impact"])
        st = rl.evaluate(bi.parse_note(self.note_path()), {}, dt.date(2026, 11, 23), self.root)
        self.assertEqual([], st.errors)

    def test_stale_note_rejected(self):
        self.write_note()
        sha = self.sha()
        path = self.note_path()
        path.write_text(path.read_text(encoding="utf-8").replace("本文主張", "審查期間被改"), encoding="utf-8")
        with self.assertRaises(rp.PipelineError) as ctx:
            self.ingest(report(), sha=sha)
        self.assertIn("被改過", str(ctx.exception))

    def test_self_review_rejected(self):
        self.write_note()
        with self.assertRaises(rp.PipelineError):
            self.ingest(report(), reviewer=AUTHOR)

    def test_abbreviated_or_prefix_identity_rejected(self):
        self.write_note()
        with self.assertRaises(rp.PipelineError) as ctx:
            self.ingest(report(), reviewer=f"claude/opus-5.5@{sess(40)[:8]}")
        self.assertIn("reviewer 格式不合法", str(ctx.exception))
        self.write_note(written_by=f"antigravity/gemini-3@{sess(41)[:20]}")
        with self.assertRaises(rp.PipelineError) as ctx:
            self.ingest(report(), reviewer=f"claude/opus-5.5@{sess(41)}")
        self.assertIn("written_by", str(ctx.exception))

    def test_reviewer_runtime_must_be_claude_or_codex(self):
        """N1：ingest() 函式本身也拒絕 claude／codex 以外的 runtime（不只是 CLI）。"""
        self.write_note()
        for reviewer in ("human/maintainer@2026-11-22", "hermes/opus-5@whatever-1234", "antigravity/opus-5@whatever-1234"):
            for role in ("review", "audit"):
                with self.assertRaises(rp.PipelineError, msg=reviewer) as ctx:
                    self.ingest(report(), reviewer=reviewer, role=role)
                expected = "完整的 conversation UUID" if reviewer.startswith("antigravity/") else "runtime 只接受"
                self.assertIn(expected, str(ctx.exception))
        self.assertFalse((self.root / "reviews" / f"{self.slug}.json").exists())

    def test_reviewer_is_normalized_before_it_is_recorded(self):
        """R8：尾端空白的 reviewer 入帳後，紀錄與報告 header 是同一個正規化字串，驗證器通過（不是紀錄帶空白、header 被 strip）。"""
        self.write_note()
        entry = self.ingest(report(), reviewer=f"  {REVIEWER} \n")
        self.assertEqual(REVIEWER, entry["reviewer"])
        st = rl.evaluate(bi.parse_note(self.note_path()), {}, dt.date(2026, 11, 23), self.root)
        self.assertEqual([], st.errors)

    def test_uppercase_reviewer_is_rejected(self):
        """R7：UUID、model、runtime 必須小寫（大寫會讓抽查結果可以靠改大小寫躲）。"""
        self.write_note()
        uuid = sess(0xabcdef)  # 含十六進位字母，大寫才會和小寫不同
        for reviewer in (f"codex/gpt-6.1-sol@{uuid}".upper(), f"codex/GPT-6.1-sol@{uuid}", f"Codex/gpt-6.1-sol@{uuid}",
                         f"codex/gpt-6.1-sol@{uuid.upper()}"):
            with self.assertRaises(rp.PipelineError, msg=reviewer) as ctx:
                self.ingest(report(), reviewer=reviewer)
            self.assertIn("格式不合法", str(ctx.exception))
        self.assertFalse((self.root / "reviews" / f"{self.slug}.json").exists())

    def test_entry_records_hash_version(self):
        self.write_note()
        self.assertEqual(rl.HASH_VERSION, self.ingest(report())["hash_version"])

    def test_weak_audit_rejected(self):
        self.write_note()
        with self.assertRaises(rp.PipelineError):
            self.ingest(report(), reviewer=WEAK, role="audit")

    def test_audit_missing_scope_rejected(self):
        """audit 缺少核心範圍（REQUIRED_SCOPES）要被擋。"""
        self.write_note()
        with self.assertRaises(rp.PipelineError) as ctx:
            self.ingest(report(scope=["facts", "evidence"]), reviewer=AUDITOR, role="audit")
        self.assertIn("核心範圍", str(ctx.exception))
        self.assertFalse((self.root / "reviews" / f"{self.slug}.json").exists())
        self.assertEqual("pass", self.ingest(report(scope=list(rl.REQUIRED_SCOPES)), reviewer=AUDITOR, role="audit")["verdict"])

    def test_author_claim_comes_from_the_note(self):
        """F5：author_claim 不由呼叫端給，一律是筆記現在的 source_review。"""
        self.write_note()
        self.assertEqual("full", self.ingest(report())["author_claim"])
        path = self.note_path()
        path.write_text(path.read_text(encoding="utf-8").replace("source_review: full", "source_review: partial"), encoding="utf-8")
        entry = self.ingest(report(source_review="partial"), reviewer=OTHER_CODEX)
        self.assertEqual("partial", entry["author_claim"])
        with self.assertRaises(TypeError):
            rp.ingest(self.slug, report(), REVIEWER, "codex", "review", list(rl.SCOPES), self.sha(), "full", root=self.root)

    def test_malformed_reports_rejected(self):
        bad = [
            "# 沒有 json",
            report().replace('"verdict": "pass"', '"verdict": "maybe"'),
            report(findings=[FINDING]),  # 有 findings 卻 pass
            report(verdict="changes_requested", findings=[FINDING], corrections=3),
            report(verdict="changes_requested", findings=[{**FINDING, "evidence": ""}]),  # 更正沒附出處
            report(scope=["facts", "vibes"]),  # 範圍不在派工內
            report(scope=[]),
            report(verdict="changes_requested", scope=["facts"], findings=[{**FINDING, "kind": "source"}]),  # 沒審 source 卻怪筆記
            "```json\n{\"verdict\": \"pass\"}\n```",
        ]
        for text in bad:
            self.setUp()
            self.write_note()
            with self.assertRaises(rp.PipelineError, msg=text[:80]):
                self.ingest(text)
            self.assertFalse((self.root / "reviews" / f"{self.slug}.json").exists())

    def test_reviewer_may_drop_scope_it_could_not_do(self):
        self.write_note()
        entry = self.ingest(report(scope=["facts", "evidence"], source_review="partial"))
        self.assertEqual(["facts", "evidence"], entry["scope"])
        self.assertEqual("full", entry["source_review"])  # 沒審 source 就不判定讀完度
        st = rl.evaluate(bi.parse_note(self.note_path()), {}, dt.date(2026, 11, 23), self.root)
        self.assertFalse(st.reviewed)
        self.assertTrue(any("task_impact" in n for n in st.needs), st.needs)

    def test_report_taken_from_events_not_last_message(self):
        body = report()
        events = "\n".join(json.dumps(e, ensure_ascii=False) for e in [
            {"type": "thread.started", "thread_id": "t-1"},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "開始審查"}},
            {"type": "item.completed", "item": {"type": "agent_message", "text": body}},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "已補核對，結論不變。"}},
        ]) + "\nnot json\n"
        self.assertEqual(body, rp.report_from_events(events))
        self.assertEqual("", rp.report_from_events("{}\n"))

    def test_last_json_block_wins(self):
        self.write_note()
        text = "```json\n{\"verdict\": \"pass\"}\n```\n" + report(verdict="changes_requested", findings=[FINDING])
        self.assertEqual("changes_requested", self.ingest(text)["verdict"])

    def test_parser_is_shared_with_the_verifier(self):
        text = report(verdict="changes_requested", findings=[FINDING])
        self.assertEqual(rl.last_json_block(text)["verdict"], rp.parse_result(text, list(rl.SCOPES))["verdict"])
        self.assertIs(rp.JSON_BLOCK, rl.JSON_BLOCK)

    def test_home_paths_are_masked_in_report(self):
        self.write_note()
        entry = self.ingest(report(extra=r" 讀了 C:\Users\realname\x.md 與 /home/realname/y"))
        body = (self.root / entry["report"]).read_text(encoding="utf-8")
        self.assertNotIn("realname", body)
        self.assertIn("%USERPROFILE%", body)

    def test_scope_without_source_keeps_author_claim(self):
        self.write_note()
        entry = self.ingest(report(scope=["facts", "evidence", "task_impact"], source_review="partial"),
                            scope=["facts", "evidence", "task_impact"])
        self.assertEqual("full", entry["source_review"])


class LenientResultTest(PipelineBase):
    """2026-12-12：8 份 Codex 報告因格式小差錯作廢（缺 json 區塊、值不合法、範圍空）。
    容錯只放寬「找結果」與「值的寫法」，入帳後報告改寫成標準區塊，驗證器照樣讀得到同一份。"""

    NO_SOURCE = ["facts", "evidence", "task_impact"]

    def data(self, **kw):
        d = {"verdict": "pass", "source_review": "full", "source_images": 0, "source_replies": -1,
             "corrections": 0, "scope": self.NO_SOURCE, "findings": [], "task_impact": []}
        d.update(kw)
        return d

    def assert_ingested(self, text, scope=None, **expect):
        self.setUp()
        self.write_note()
        entry = self.ingest(text, scope=scope or self.NO_SOURCE)
        for k, v in expect.items():
            self.assertEqual(v, entry[k], text[-200:])
        body = (self.root / entry["report"]).read_text(encoding="utf-8")
        res = rl.last_json_block(body)  # 驗證器用的嚴格解析
        self.assertEqual(entry["verdict"], res["verdict"])
        self.assertEqual(entry["scope"], res["scope"])
        self.assertEqual(1, body.count('"verdict"'), body)  # 原本的區塊被換掉，不是另外加一份
        st = rl.evaluate(bi.parse_note(self.note_path()), {}, INGEST_DAY, self.root)
        self.assertFalse([e for e in st.errors if entry["report"] in e], st.errors)
        return entry, body

    def test_result_block_variants_are_found(self):
        j = json.dumps(self.data(), ensure_ascii=False)
        pretty = json.dumps(self.data(), ensure_ascii=False, indent=2)
        variants = [
            f"# 報告\n\n正文\n\n```JSON\n{j}\n```\n",  # 大寫標籤
            f"# 報告\n\n正文\n\n``` json\n{pretty}\n```\n",  # 標籤前有空白
            f"# 報告\n\n正文\n\n```\n{pretty}\n```\n",  # 沒有標籤
            f"# 報告\n\n正文\n\n```text\n{j}\n```\n",  # 學指示用了 text
            f"# 報告\n\n正文\n\n```json\n{j}```\n",  # 結尾圍欄沒換行
            f"# 報告\r\n\r\n正文\r\n\r\n```json\r\n{j}\r\n```\r\n",  # CRLF
            f"# 報告\n\n正文\n\n結果：\n{pretty}\n\n以上。\n",  # 沒包圍欄
        ]
        for text in variants:
            self.assert_ingested(text, verdict="pass", scope=self.NO_SOURCE)

    def test_value_spellings_are_normalized(self):
        d = self.data(verdict="Changes-Requested", findings=[FINDING], corrections="1", scope="facts, evidence")
        entry, _ = self.assert_ingested(report_of(d), verdict="changes_requested", scope=["facts", "evidence"],
                                        corrections=1)
        self.assertEqual("changes_requested", entry["verdict"])
        self.assert_ingested(report_of(self.data(verdict=" PASS ")), verdict="pass")

    def test_source_review_ignored_when_source_not_in_scope(self):
        for junk in ("照抄作者聲明", "n/a", "full|partial|unavailable", None):
            entry, _ = self.assert_ingested(report_of(self.data(source_review=junk)), source_review="full")

    def test_source_review_still_checked_when_source_in_scope(self):
        self.write_note()
        with self.assertRaises(rp.PipelineError):
            self.ingest(report_of(self.data(source_review="照抄作者聲明", scope=list(rl.SCOPES))))

    def test_no_real_result_is_still_rejected(self):
        bad = [
            "# 報告\n\n網頁搜尋被限額，無法完成審查。\n",
            report_of(self.data(scope=[])),
            report_of(self.data(verdict="pass 或 changes_requested")),
            report_of(self.data(verdict="通過")),
            report_of(self.data(corrections="一")),
            report_of({k: v for k, v in self.data().items() if k != "findings"}),
            "```text\n{\"verdict\": \"pass 或 changes_requested\", \"source_images\": 看過的作者圖片數}\n```",
            "筆記引用的設定：{\"verdict\": \"pass\"}",  # 只有 verdict 的物件不是結果
        ]
        for text in bad:
            self.setUp()
            self.write_note()
            with self.assertRaises(rp.PipelineError, msg=text[:80]):
                self.ingest(text, scope=self.NO_SOURCE)
            self.assertFalse((self.root / "reviews" / f"{self.slug}.json").exists())

    def test_strict_report_is_stored_unchanged(self):
        self.write_note()
        text = report()
        entry = self.ingest(text)
        body = (self.root / entry["report"]).read_text(encoding="utf-8")
        self.assertTrue(body.endswith(text.strip() + "\n"))

    def test_events_pick_message_with_loose_result(self):
        body = "# 報告\n\n```\n" + json.dumps(self.data()) + "\n```\n"
        events = "\n".join(json.dumps(e, ensure_ascii=False) for e in [
            {"type": "item.completed", "item": {"type": "agent_message", "text": body}},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "收尾一句"}},
        ])
        self.assertEqual(body, rp.report_from_events(events))

    def test_format_failure_with_limit_in_events_stops_the_batch(self):
        self.write_note()
        order = rp.WorkOrder(slug=self.slug, lane="codex", role="review", scopes=self.NO_SOURCE, sha="x", reason="")
        events = "\n".join(json.dumps(e) for e in [
            {"type": "thread.started", "thread_id": "t-1"},
            {"type": "item.completed", "item": {"type": "web_search", "error": "You've hit your usage limit"}},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "無法完成審查"}},
        ]) + "\n" + "{}\n" * 80  # 額度訊息不在最後 60 行也要抓到
        self.run_fake_codex(order, events, expect=rp.CodexLimitHit)
        ok = events.replace("You've hit your usage limit", "page not found")
        self.assertEqual("無法完成審查", self.run_fake_codex(order, ok)[0])  # 沒有額度訊息：照舊交給入帳判作廢

    def run_fake_codex(self, order, events, expect=None):
        state = self.root / "state"

        def fake_run(argv, input=None, stdout=None, **kw):
            stdout.write(events.encode("utf-8"))
            Path(argv[argv.index("-o") + 1]).write_text("無法完成審查", encoding="utf-8")  # -o 存最後一則訊息
            return subprocess.CompletedProcess(argv, 0)
        with unittest.mock.patch.object(rp, "STATE_DIR", state), \
                unittest.mock.patch.object(rp, "codex_ready", return_value=(True, "codex")), \
                unittest.mock.patch.object(rp, "build_prompt", return_value="p"), \
                unittest.mock.patch.object(rp, "notify_codex_limit", return_value=False), \
                unittest.mock.patch.object(rp.subprocess, "run", side_effect=fake_run):
            if expect:
                with self.assertRaises(expect):
                    rp.run_codex(order, None, self.root, "m", 1)
                return None
            return rp.run_codex(order, None, self.root, "m", 1)


def report_of(data: dict) -> str:
    return f"# 報告\n\n逐項結果……\n\n```json\n{json.dumps(data, ensure_ascii=False)}\n```\n"


class CliIdentityTest(PipelineBase):
    """F2/F3：ingest（CLI）不接受 codex 身分；claude 的 session 必須等於 CLAUDE_CODE_SESSION_ID。"""

    def run_cli(self, reviewer, env=None, extra=()):
        rpt = self.root / "report.md"
        rpt.write_text(report(), encoding="utf-8")
        argv = ["ingest", self.slug, "--report", str(rpt), "--reviewer", reviewer, "--lane", "chrome", "--role", "review",
                "--scope", ",".join(rl.SCOPES), "--sha", self.sha(), *extra]
        environ = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID"}
        environ.update(env or {})
        err = io.StringIO()
        with unittest.mock.patch.object(bi, "REPO_ROOT", self.root), unittest.mock.patch.object(rp, "bi_main"), \
                unittest.mock.patch.dict(os.environ, environ, clear=True), \
                contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            code = rp.main(argv)
        return code, err.getvalue()

    def ledger_exists(self):
        return (self.root / "reviews" / f"{self.slug}.json").exists()

    def test_non_claude_identities_are_rejected(self):
        """N1：human、hermes、antigravity、legacy 一律拒絕（只剩 claude 且 session 等於環境變數）。"""
        self.write_note()
        for reviewer in ("human/maintainer@2026-11-22", "hermes/opus-5@whatever-1234", "antigravity/opus-5@whatever-1234",
                         rl.LEGACY_AUTHOR):
            code, err = self.run_cli(reviewer, env={"CLAUDE_CODE_SESSION_ID": sess(3)})
            self.assertEqual(2, code, reviewer)
            self.assertIn("只接受 claude", err)
            self.assertFalse(self.ledger_exists())

    def test_codex_identity_is_rejected(self):
        self.write_note()
        code, err = self.run_cli(REVIEWER, env={"CLAUDE_CODE_SESSION_ID": sess(2)})
        self.assertEqual(2, code)
        self.assertIn("codex", err)
        self.assertFalse(self.ledger_exists())

    def test_claude_without_session_env_is_rejected(self):
        self.write_note()
        code, err = self.run_cli(AUDITOR)
        self.assertEqual(2, code)
        self.assertIn("CLAUDE_CODE_SESSION_ID", err)
        self.assertFalse(self.ledger_exists())

    def test_claude_with_someone_elses_session_is_rejected(self):
        self.write_note()
        code, err = self.run_cli(AUDITOR, env={"CLAUDE_CODE_SESSION_ID": sess(99)})
        self.assertEqual(2, code)
        self.assertIn("必須等於", err)
        self.assertFalse(self.ledger_exists())

    def test_claude_with_matching_session_is_accepted(self):
        self.write_note()
        code, err = self.run_cli(AUDITOR, env={"CLAUDE_CODE_SESSION_ID": sess(3).upper()})
        self.assertEqual(0, code, err)
        self.assertTrue(self.ledger_exists())

    def test_author_claim_flag_is_gone(self):
        self.write_note()
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit):
            self.run_cli(AUDITOR, env={"CLAUDE_CODE_SESSION_ID": sess(3)}, extra=("--author-claim", "full"))

    def test_commit_outside_dedicated_worktree_is_rejected_before_any_write(self):
        self.write_note()
        with tempfile.TemporaryDirectory() as state, unittest.mock.patch.object(rp, "STATE_DIR", Path(state)):
            code, err = self.run_cli(AUDITOR, env={"CLAUDE_CODE_SESSION_ID": sess(3)}, extra=("--commit",))
        self.assertEqual(2, code)
        self.assertIn("專用工作樹", err)
        self.assertFalse(self.ledger_exists())


class GitFlowBase(unittest.TestCase):
    """專用工作樹＋bare remote 的暫存 repo；不碰真實 repo，也不呼叫真的 verify／build_index（用 mock 控制）。"""

    SLUG = "2026-11-22-test-note"

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.t = Path(self._tmp.name)
        self.state = self.t / "state"
        self.state.mkdir()
        self.wt = self.state / "repo"
        patches = [
            unittest.mock.patch.object(rp, "STATE_DIR", self.state),
            unittest.mock.patch.dict(os.environ, {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
                                                  "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}),
            unittest.mock.patch.object(rp.time, "sleep"),
        ]
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self._tmp.cleanup)
        self.origin = self.t / "origin.git"
        run_git(self.t, "init", "-q", "--bare", "--initial-branch=main", str(self.origin))
        self.src = self.t / "src"
        run_git(self.t, "init", "-q", "--initial-branch=main", str(self.src))
        run_git(self.src, "remote", "add", "origin", str(self.origin))
        (self.src / "notes").mkdir()
        (self.src / "reviews" / "reports" / "old").mkdir(parents=True)
        (self.src / "README.md").write_text("readme\n", encoding="utf-8", newline="\n")
        (self.src / "reviews" / "old.json").write_text('{"note": "old", "reviews": []}\n', encoding="utf-8", newline="\n")
        (self.src / "reviews" / "reports" / "old" / "a.md").write_text("old report\n", encoding="utf-8", newline="\n")
        (self.src / "notes" / f"{self.SLUG}.md").write_text(
            NOTE.format(slug=self.SLUG, written_by=AUTHOR, extra_meta="", claim="X"), encoding="utf-8", newline="\n")
        run_git(self.src, "add", "-A")
        run_git(self.src, "commit", "-q", "-m", "seed")
        run_git(self.src, "push", "-q", "origin", "main")
        run_git(self.src, "worktree", "add", "-q", "--detach", str(self.wt), "origin/main")
        self.seed = run_git(self.wt, "rev-parse", "HEAD").strip()

    def origin_log(self) -> list[str]:
        return run_git(self.origin, "log", "--format=%H", "main").split()

    def do_ingest(self, reviewer=REVIEWER, snap=None):
        snap = snap or rp.Snapshot(self.wt)
        snap.track("README.md")
        entry = rp.ingest(self.SLUG, report(), reviewer, "codex", "review", list(rl.SCOPES),
                          rl.content_hash((self.wt / "notes" / f"{self.SLUG}.md").read_text(encoding="utf-8")),
                          root=self.wt, today=INGEST_DAY, snapshot=snap)
        return entry, rp.entry_files(self.SLUG, entry), snap

    def rebuild_readme(self, root):
        with (root / "README.md").open("a", encoding="utf-8", newline="\n") as fh:
            fh.write("rebuilt\n")

    def commit(self, files, snap, base=frozenset(), after=frozenset(), msg="chore(review): test"):
        with unittest.mock.patch.object(rp, "bi_main", side_effect=self.rebuild_readme), \
                unittest.mock.patch.object(rp, "verify_errors", return_value=set(after)):
            return rp.commit_and_push(self.wt, msg, files, set(base), snap)

    def status(self) -> str:
        return run_git(self.wt, "status", "--porcelain").strip()


class CommitFlowTest(GitFlowBase):
    def test_pushes_exactly_one_commit_with_only_the_ingested_files(self):
        entry, files, snap = self.do_ingest()
        (self.wt / "reviews" / "stray.json").write_text("{}", encoding="utf-8")  # 不屬於這次入帳的檔案
        (self.wt / "reviews" / "old.json").write_text('{"note": "old", "reviews": [1]}\n', encoding="utf-8")
        self.commit(files, snap)
        log = self.origin_log()
        self.assertEqual(2, len(log))
        self.assertEqual(self.seed, log[1])
        changed = set(run_git(self.origin, "show", "--name-only", "--format=", "main").split())
        self.assertEqual({f"reviews/{self.SLUG}.json", entry["report"], "README.md"}, changed)
        status = self.status()
        self.assertIn("?? reviews/stray.json", status)  # 別人的檔案原封不動
        self.assertIn("M reviews/old.json", status)

    def test_new_verify_errors_restore_files_and_commit_nothing(self):
        _, files, snap = self.do_ingest()
        self.commit(files, snap)  # 第一筆正常提交
        before = run_git(self.wt, "rev-parse", "HEAD").strip()
        ledger_before = (self.wt / "reviews" / f"{self.SLUG}.json").read_bytes()
        readme_before = (self.wt / "README.md").read_bytes()
        entry2, files2, snap2 = self.do_ingest(reviewer=OTHER_CODEX)
        with self.assertRaises(rp.PipelineError) as ctx:
            self.commit(files2, snap2, after={"新出現的錯誤"})
        self.assertIn("新的驗證錯誤", str(ctx.exception))
        self.assertFalse((self.wt / entry2["report"]).exists())  # 新報告刪掉
        self.assertEqual(ledger_before, (self.wt / "reviews" / f"{self.SLUG}.json").read_bytes())  # 紀錄還原
        self.assertEqual(readme_before, (self.wt / "README.md").read_bytes())  # README 還原
        self.assertEqual(before, run_git(self.wt, "rev-parse", "HEAD").strip())
        self.assertEqual(2, len(self.origin_log()))
        self.assertEqual("", self.status())

    def test_first_ingest_failure_removes_new_folders(self):
        _, files, snap = self.do_ingest()
        with self.assertRaises(rp.PipelineError):
            self.commit(files, snap, after={"x"})
        self.assertFalse((self.wt / "reviews" / f"{self.SLUG}.json").exists())
        self.assertFalse((self.wt / "reviews" / "reports" / self.SLUG).exists())
        self.assertEqual("", self.status())

    def test_errors_that_already_existed_do_not_block(self):
        _, files, snap = self.do_ingest()
        self.commit(files, snap, base={"舊錯誤"}, after={"舊錯誤"})
        self.assertEqual(2, len(self.origin_log()))

    def test_push_race_rebases_and_still_pushes_a_single_commit(self):
        other = self.t / "other"
        run_git(self.t, "clone", "-q", str(self.origin), str(other))
        (other / "other.txt").write_text("x\n", encoding="utf-8")
        run_git(other, "add", "-A")
        run_git(other, "commit", "-q", "-m", "someone else")
        run_git(other, "push", "-q", "origin", "main")
        _, files, snap = self.do_ingest()
        self.commit(files, snap)
        log = self.origin_log()
        self.assertEqual(3, len(log))  # seed、別人的、我們的（一個）
        self.assertEqual(1, int(run_git(self.origin, "rev-list", "--count", f"{log[1]}..{log[0]}").strip()))
        self.assertEqual("", self.status())

    def test_push_failure_resets_to_before_ingest(self):
        run_git(self.wt, "remote", "set-url", "origin", str(self.t / "does-not-exist.git"))
        _, files, snap = self.do_ingest()
        with self.assertRaises(rp.PipelineError) as ctx:
            self.commit(files, snap)
        self.assertIn("已還原", str(ctx.exception))
        self.assertEqual(self.seed, run_git(self.wt, "rev-parse", "HEAD").strip())
        self.assertEqual("", self.status())
        self.assertFalse((self.wt / "reviews" / f"{self.SLUG}.json").exists())


class DedicatedWorktreeTest(GitFlowBase):
    def test_accepts_clean_detached_dedicated_worktree(self):
        rp.require_dedicated_worktree(self.wt)

    def test_rejects_any_other_directory(self):
        with self.assertRaises(rp.PipelineError) as ctx:
            rp.require_dedicated_worktree(self.src)
        self.assertIn("cron", str(ctx.exception))

    def test_rejects_when_head_is_on_a_branch(self):
        run_git(self.wt, "checkout", "-q", "-b", "somebody-elses-branch")
        with self.assertRaises(rp.PipelineError) as ctx:
            rp.require_dedicated_worktree(self.wt)
        self.assertIn("detached", str(ctx.exception))

    def test_rejects_modified_tracked_file_but_commit_stage_tolerates_it(self):
        (self.wt / "README.md").write_text("改過\n", encoding="utf-8")
        with self.assertRaises(rp.PipelineError) as ctx:
            rp.require_dedicated_worktree(self.wt)
        self.assertIn("未提交改動", str(ctx.exception))
        rp.require_dedicated_worktree(self.wt, clean=False)

    def test_untracked_files_do_not_block_commit(self):
        """N6：照文件把報告放進工作樹時（未追蹤檔），--commit 仍可進行；已追蹤檔有改動才擋。"""
        (self.wt / "draft-report.md").write_text("草稿\n", encoding="utf-8")
        rp.require_dedicated_worktree(self.wt)
        _, files, snap = self.do_ingest()
        self.commit(files, snap)
        self.assertEqual(2, len(self.origin_log()))
        self.assertTrue((self.wt / "draft-report.md").exists())  # 草稿原封不動、沒被提交
        self.assertNotIn("draft-report.md", run_git(self.origin, "show", "--name-only", "--format=", "main"))

    def test_drafts_dir_is_outside_every_dedicated_worktree(self):
        d = rp.drafts_dir()
        self.assertEqual(self.state / "drafts", d)
        for lane in rp.LANES_WITH_WORKTREE:
            self.assertNotIn(rp.dedicated_worktree(lane).resolve(), d.resolve().parents)

    def test_run_checks_before_doing_anything(self):
        args = unittest.mock.Mock(lane="codex", commit=True, dry_run=False)
        with unittest.mock.patch.object(bi, "REPO_ROOT", self.src), \
                unittest.mock.patch.object(rp, "queue") as queue:
            with self.assertRaises(rp.PipelineError):
                rp.cmd_run(args)
        queue.assert_not_called()

    def test_cron_reset_cleans_leftovers_of_the_dedicated_worktree(self):
        self.assertFalse(rp.reset_dedicated_worktree(self.src, self.wt))
        (self.wt / "README.md").write_text("殘留\n", encoding="utf-8")
        (self.wt / "reviews" / "leftover.json").write_text("{}", encoding="utf-8")
        self.assertTrue(rp.reset_dedicated_worktree(self.src, self.wt))
        self.assertEqual("", self.status())
        self.assertEqual("readme", (self.wt / "README.md").read_text(encoding="utf-8").strip())
        self.assertFalse((self.wt / "reviews" / "leftover.json").exists())

    def test_cron_reset_refuses_other_directories(self):
        (self.src / "scratch.txt").write_text("人的工作目錄", encoding="utf-8")
        with self.assertRaises(rp.PipelineError) as ctx:
            rp.reset_dedicated_worktree(self.src, self.src)
        self.assertIn("不是專用工作樹", str(ctx.exception))
        self.assertTrue((self.src / "scratch.txt").exists())

    def test_cron_reset_refuses_a_path_that_is_not_a_registered_worktree(self):
        other_state = self.t / "state2"
        fake = other_state / "repo"
        fake.mkdir(parents=True)
        run_git(fake, "init", "-q")
        (fake / "mine.txt").write_text("x", encoding="utf-8")
        with unittest.mock.patch.object(rp, "STATE_DIR", other_state):
            with self.assertRaises(rp.PipelineError) as ctx:
                rp.reset_dedicated_worktree(self.src, fake)
        self.assertIn("worktree list", str(ctx.exception))
        self.assertTrue((fake / "mine.txt").exists())


class LinkedWorktreeOnlyTest(GitFlowBase):
    """R9：reset／clean 與自動提交只對 linked worktree；主 checkout 或一般 clone 放在專用路徑也一律拒絕。"""

    def plain_clone_at_state_repo(self) -> Path:
        other_state = self.t / "state2"
        other_state.mkdir()
        clone = other_state / "repo"
        run_git(self.t, "clone", "-q", str(self.origin), str(clone))
        (clone / "mine.txt").write_text("人的檔案", encoding="utf-8")
        (clone / "README.md").write_text("人的修改\n", encoding="utf-8")
        return clone

    def test_reset_refuses_a_plain_clone_at_the_dedicated_path(self):
        clone = self.plain_clone_at_state_repo()
        with unittest.mock.patch.object(rp, "STATE_DIR", clone.parent):
            self.assertFalse(rp.is_linked_worktree(clone))
            with self.assertRaises(rp.PipelineError) as ctx:
                rp.reset_dedicated_worktree(clone, clone)
        self.assertIn("linked worktree", str(ctx.exception))
        self.assertTrue((clone / "mine.txt").exists())
        self.assertEqual("人的修改", (clone / "README.md").read_text(encoding="utf-8").strip())

    def test_require_refuses_a_plain_clone_at_the_dedicated_path(self):
        clone = self.plain_clone_at_state_repo()
        run_git(clone, "checkout", "-q", "--detach")
        with unittest.mock.patch.object(rp, "STATE_DIR", clone.parent):
            with self.assertRaises(rp.PipelineError) as ctx:
                rp.require_dedicated_worktree(clone, clean=False)
        self.assertIn("linked worktree", str(ctx.exception))

    def test_cron_refuses_a_clean_plain_clone_before_any_git_operation(self):
        """S6：乾淨的一般 clone 放在專用路徑，cron 的 fetch／checkout --detach 也會動它的 HEAD；不論乾不乾淨都先檢查。"""
        clone = self.t / "state3" / "repo"
        clone.parent.mkdir()
        run_git(self.t, "clone", "-q", str(self.origin), str(clone))
        head = run_git(clone, "rev-parse", "HEAD").strip()
        branch = run_git(clone, "rev-parse", "--abbrev-ref", "HEAD").strip()
        tracking = run_git(clone, "rev-parse", "origin/main").strip()
        other = self.t / "other"  # origin 往前走，fetch 會讓 origin/main 追蹤分支移動
        run_git(self.t, "clone", "-q", str(self.origin), str(other))
        (other / "x.txt").write_text("x\n", encoding="utf-8")
        run_git(other, "add", "-A")
        run_git(other, "commit", "-q", "-m", "origin moves on")
        run_git(other, "push", "-q", "origin", "main")
        args = unittest.mock.Mock(lane="codex", max=2, legacy=0)
        with unittest.mock.patch.object(rp, "STATE_DIR", clone.parent), unittest.mock.patch.object(bi, "REPO_ROOT", self.src):
            with self.assertRaises(rp.PipelineError) as ctx:
                rp.cmd_cron(args)
        self.assertTrue("worktree list" in str(ctx.exception) or "linked worktree" in str(ctx.exception), str(ctx.exception))
        self.assertEqual(head, run_git(clone, "rev-parse", "HEAD").strip())
        self.assertEqual(branch, run_git(clone, "rev-parse", "--abbrev-ref", "HEAD").strip())
        self.assertEqual(tracking, run_git(clone, "rev-parse", "origin/main").strip())  # 沒有 fetch
        self.assertEqual("", run_git(clone, "status", "--porcelain").strip())

    def test_safety_check_applies_even_when_the_tree_is_clean(self):
        clone = self.t / "state4" / "repo"
        clone.parent.mkdir()
        run_git(self.t, "clone", "-q", str(self.origin), str(clone))
        with unittest.mock.patch.object(rp, "STATE_DIR", clone.parent):
            with self.assertRaises(rp.PipelineError):
                rp.reset_dedicated_worktree(clone, clone)  # 乾淨也先檢查，不是「乾淨就直接 return False」
        with unittest.mock.patch.object(rp, "STATE_DIR", self.state):
            self.assertFalse(rp.reset_dedicated_worktree(self.src, self.wt))  # 真的 linked worktree 且乾淨：正常

    def test_real_linked_worktree_is_accepted(self):
        self.assertTrue(rp.is_linked_worktree(self.wt))
        self.assertFalse(rp.is_linked_worktree(self.src))


class ParallelLanesTest(GitFlowBase):
    """R3：同一篇社群筆記同時派 chrome 與 codex 兩道，後推的不可因 rebase 衝突丟掉審查結果。"""

    CHROME = f"claude/opus-5.5@{sess(60)}"

    def setUp(self):
        super().setUp()
        self.chrome_wt = self.state / "repo-chrome"
        run_git(self.src, "worktree", "add", "-q", "--detach", str(self.chrome_wt), "origin/main")
        self.sha = rl.content_hash((self.wt / "notes" / f"{self.SLUG}.md").read_text(encoding="utf-8"))

    def commit_in(self, root, files, snap, redo=None):
        def rebuild(r):
            with (r / "README.md").open("a", encoding="utf-8", newline="\n") as fh:
                fh.write("rebuilt\n")
        with unittest.mock.patch.object(rp, "bi_main", side_effect=rebuild), \
                unittest.mock.patch.object(rp, "verify_errors", return_value=set()):
            return rp.commit_and_push(root, "chore(review): test", files, set(), snap, redo=redo)

    def ingest_in(self, root, reviewer, scope, text):
        snap = rp.Snapshot(root)
        snap.track("README.md")
        entry = rp.ingest(self.SLUG, text, reviewer, "chrome" if reviewer == self.CHROME else "codex", "review", list(scope),
                          self.sha, root=root, snapshot=snap)
        return entry, rp.entry_files(self.SLUG, entry), snap

    def test_second_lane_is_redone_on_latest_main_instead_of_being_dropped(self):
        _, files1, snap1 = self.ingest_in(self.chrome_wt, self.CHROME, ["source"], report(scope=["source"]))
        self.commit_in(self.chrome_wt, files1, snap1)  # chrome 先推
        codex_scope = ["facts", "evidence", "task_impact"]
        codex_report = report(scope=codex_scope)
        _, files2, snap2 = self.ingest_in(self.wt, REVIEWER, codex_scope, codex_report)
        job = dict(slug=self.SLUG, report=codex_report, reviewer=REVIEWER, lane="codex", role="review", scopes=codex_scope,
                   sha=self.sha, source_ref="")
        self.commit_in(self.wt, files2, snap2, redo=rp.make_redo(self.wt, [job]))  # codex 後推：push 被拒、rebase 衝突
        log = self.origin_log()
        self.assertEqual(3, len(log))  # seed、chrome 的、codex 的（只多一個 commit）
        self.assertEqual(1, int(run_git(self.origin, "rev-list", "--count", f"{log[1]}..{log[0]}").strip()))
        ledger = json.loads(run_git(self.origin, "show", f"main:reviews/{self.SLUG}.json"))
        self.assertEqual([self.CHROME, REVIEWER], [r["reviewer"] for r in ledger["reviews"]])
        reports = run_git(self.origin, "ls-tree", "-r", "--name-only", "main", f"reviews/reports/{self.SLUG}").split()
        self.assertEqual(2, len(reports), reports)
        self.assertEqual("", run_git(self.wt, "status", "--porcelain", "--untracked-files=no").strip())

    def test_without_redo_the_conflict_is_given_up_and_reverted(self):
        _, files1, snap1 = self.ingest_in(self.chrome_wt, self.CHROME, ["source"], report(scope=["source"]))
        self.commit_in(self.chrome_wt, files1, snap1)
        _, files2, snap2 = self.ingest_in(self.wt, REVIEWER, ["facts", "evidence", "task_impact"],
                                          report(scope=["facts", "evidence", "task_impact"]))
        with self.assertRaises(rp.PipelineError) as ctx:
            self.commit_in(self.wt, files2, snap2)
        self.assertIn("已還原", str(ctx.exception))
        self.assertEqual(self.seed, run_git(self.wt, "rev-parse", "HEAD").strip())
        self.assertEqual(2, len(self.origin_log()))

    def test_redo_failure_such_as_a_changed_note_gives_up_and_reverts(self):
        _, files1, snap1 = self.ingest_in(self.chrome_wt, self.CHROME, ["source"], report(scope=["source"]))
        self.commit_in(self.chrome_wt, files1, snap1)
        other = self.t / "other"
        run_git(self.t, "clone", "-q", str(self.origin), str(other))
        note = other / "notes" / f"{self.SLUG}.md"
        note.write_text(note.read_text(encoding="utf-8").replace("本文主張", "別人改過的主張"), encoding="utf-8", newline="\n")
        run_git(other, "commit", "-q", "-am", "someone edited the note")
        run_git(other, "push", "-q", "origin", "main")
        scope = ["facts", "evidence", "task_impact"]
        text = report(scope=scope)
        _, files2, snap2 = self.ingest_in(self.wt, REVIEWER, scope, text)
        job = dict(slug=self.SLUG, report=text, reviewer=REVIEWER, lane="codex", role="review", scopes=scope, sha=self.sha)
        with self.assertRaises(rp.PipelineError) as ctx:
            self.commit_in(self.wt, files2, snap2, redo=rp.make_redo(self.wt, [job]))
        self.assertIn("被改過", str(ctx.exception))
        self.assertEqual(self.seed, run_git(self.wt, "rev-parse", "HEAD").strip())
        self.assertEqual(3, len(self.origin_log()))  # 沒有多推任何東西


class VerifyErrorsParsingTest(unittest.TestCase):
    def test_collects_error_lines_and_flags_broken_tool(self):
        out = "[*] x\n\n[FAIL] 驗證失敗，發現以下問題：\n  - a: 錯誤一\n  - b: 錯誤二\n"
        with unittest.mock.patch.object(rp.subprocess, "run", return_value=subprocess.CompletedProcess([], 1, out, "")):
            self.assertEqual({"a: 錯誤一", "b: 錯誤二"}, rp.verify_errors(Path(".")))
        with unittest.mock.patch.object(rp.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "[PASS]\n", "")):
            self.assertEqual(set(), rp.verify_errors(Path(".")))
        with unittest.mock.patch.object(rp.subprocess, "run", return_value=subprocess.CompletedProcess([], 1, "", "Traceback")):
            with self.assertRaises(rp.PipelineError):
                rp.verify_errors(Path("."))


if __name__ == "__main__":
    unittest.main()


class NoWindowTest(unittest.TestCase):
    """排程用 pythonw 執行：每個子行程都要帶 CREATE_NO_WINDOW，不然 git 等程式會各開一個終端機分頁。"""

    def test_every_subprocess_call_passes_no_window(self):
        import ast

        for name in ("review_pipeline.py", "review_ledger.py"):
            src = (Path(__file__).resolve().parent.parent / "tools" / name).read_text(encoding="utf-8")
            for node in ast.walk(ast.parse(src)):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) \
                        and node.func.attr in ("run", "Popen", "call", "check_output", "check_call") \
                        and isinstance(node.func.value, ast.Name) and node.func.value.id == "subprocess":
                    flags = [k for k in node.keywords if k.arg == "creationflags"]
                    self.assertTrue(flags, f"{name}:{node.lineno} 的 subprocess.{node.func.attr} 沒有 creationflags=NO_WINDOW")


class CodexLimitNotifyTest(unittest.TestCase):
    """Codex 撞額度：同一個重置時間只通知一次、不叫維護者換帳號（2027-01-01），且整批停下。"""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        self.stamp = self.tmp / "stamp"
        self.sender = self.tmp / "send.sh"
        self.sender.write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8")
        env = {"CODEX_LIMIT_STAMP": str(self.stamp), "AI_INBOX_TELEGRAM_SEND": str(self.sender)}
        p = unittest.mock.patch.dict(os.environ, env)
        p.start()
        self.addCleanup(p.stop)

    def test_limit_line_only_in_last_60_lines(self):
        log = "You've hit your usage limit. try again at 18:00\n" + "ok\n" * 60
        self.assertEqual("", rp.codex_limit_line(log))
        self.assertIn("usage limit", rp.codex_limit_line("ok\n" + log.splitlines()[0]))
        self.assertTrue(rp.codex_limit_line("Reconnecting... 5/5\n"))
        self.assertEqual("", rp.codex_limit_line("Reconnecting... 1/5\nfinished\n"))

    NOW = dt.datetime(2027, 1, 1, 0, 9)
    STATUS = "STATE QUOTA_EXHAUSTED: live: primary window at 100%; resets 2027-01-01 02:03"

    def notify(self, line, now=None, rc=0):
        """回傳有沒有發，以及送出的文字。戳記的修改時間設成 now，模擬當時寫入。"""
        now = now or self.NOW
        with unittest.mock.patch.object(rp.subprocess, "run", return_value=subprocess.CompletedProcess([], rc)) as run:
            sent = rp.notify_codex_limit(line, now)
        if sent:
            os.utime(self.stamp, (now.timestamp(),) * 2)
        return sent, (run.call_args.args[0][-1] if run.call_args else "")

    def test_one_notice_per_reset_time(self):
        sent, text = self.notify(self.STATUS)
        self.assertTrue(sent)
        self.assertIn("01-01 02:03", text)
        self.assertIn("不用處理", text)
        for unwanted in ("帳號", "AppData", "STATE", "自動接續"):
            self.assertNotIn(unwanted, text)
        self.assertEqual("2:03 AM", self.stamp.read_text(encoding="utf-8"))  # 與 Codex 當天的寫法相同，agent-relay 才認得
        later = self.NOW + dt.timedelta(minutes=90)
        self.assertFalse(self.notify(self.STATUS, later)[0])  # 超過 20 分鐘，仍是同一次
        self.assertFalse(self.notify("You've hit your usage limit. Try again at 2:03 AM.", later)[0])
        self.assertTrue(self.notify("You've hit your usage limit. Try again at 2:03 AM.", self.NOW + dt.timedelta(days=1))[0])

    def test_dated_reset_shared_with_agent_relay(self):
        self.stamp.write_text("Jan 6th, 2027 9:44 AM", encoding="utf-8")  # agent-relay 寫的
        self.assertFalse(self.notify("window at 100%; resets 2027-01-06 09:44")[0])
        self.assertTrue(self.notify("window at 100%; resets 2027-01-22 12:05")[0])
        self.assertEqual("Jan 22nd, 2027 12:05 PM", self.stamp.read_text(encoding="utf-8"))

    def test_time_only_reset_after_midnight_is_next_day(self):
        now = dt.datetime(2026, 12, 31, 23, 30)
        self.assertEqual(dt.datetime(2027, 1, 1, 0, 43), rp.codex_reset_time("Try again at 12:43 AM.", now))

    def test_old_empty_stamp_and_unknown_reset(self):
        self.stamp.touch()  # 舊版只留空檔
        self.assertFalse(self.notify("Reconnecting... 5/5")[0])  # 沒有重置時間：不通知
        self.assertTrue(self.notify(self.STATUS)[0])

    def test_failed_send_leaves_no_stamp(self):
        self.assertFalse(self.notify(self.STATUS, rc=1)[0])
        self.assertFalse(self.stamp.exists())

    def test_status_output_reduced_to_state_line(self):
        out = "codex.exe : C:\\Users\\x\\AppData\\codex.exe\nbridge    : bridge ok\n" + self.STATUS + "\n"
        status = self.tmp / "codex_status.py"
        status.touch()
        with unittest.mock.patch.dict(os.environ, {"AI_INBOX_CODEX_STATUS": str(status)}), \
                unittest.mock.patch.object(rp.shutil, "which", return_value="codex"), \
                unittest.mock.patch.object(rp.subprocess, "run", return_value=subprocess.CompletedProcess([], 3, out, "")):
            with self.assertRaises(rp.CodexLimitHit) as ctx:
                rp.codex_ready()
        self.assertEqual(self.STATUS, str(ctx.exception))

    def test_batch_stops_after_limit_hit(self):
        orders = [rp.WorkOrder(slug=f"s{i}", lane="codex", role="review", scopes=["facts"], sha="x", reason="") for i in range(3)]
        args = unittest.mock.Mock(lane="codex", commit=False, dry_run=False, slug=None, all=False, max=3, model="m", timeout=1)
        with unittest.mock.patch.object(rp, "require_dedicated_worktree"), \
                unittest.mock.patch.object(rp, "verify_errors", return_value=set()), \
                unittest.mock.patch.object(rp, "queue", return_value=orders), \
                unittest.mock.patch.object(rp.bi, "parse_note", return_value=None), \
                unittest.mock.patch.object(rp, "Snapshot"), \
                unittest.mock.patch.object(rp, "run_codex", side_effect=rp.CodexLimitHit("usage limit")) as run, \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(1, rp.cmd_run(args))
        self.assertEqual(1, run.call_count)
        self.assertIn("其餘 2 篇不跑", out.getvalue())
        self.assertIn("重置後請重新執行", out.getvalue())

    def test_jobs_run_in_parallel_and_ingest_one_at_a_time(self):
        """--jobs 3：codex 審查同時跑，入帳在主執行緒逐篇做；撞額度後不再開新篇。"""
        import threading
        orders = [rp.WorkOrder(slug=f"s{i}", lane="codex", role="review", scopes=["facts"], sha="x", reason="") for i in range(8)]
        args = unittest.mock.Mock(lane="codex", commit=False, dry_run=False, slug=None, all=False, max=8, model="m", timeout=1, jobs=3)
        gate, lock, live, peak, ingest_threads = threading.Barrier(3, timeout=5), threading.Lock(), [0], [0], set()

        def fake_review(o, *_):
            with lock:
                live[0] += 1
                peak[0] = max(peak[0], live[0])
            if o.slug in ("s0", "s1", "s2"):
                gate.wait()  # 前三篇必須同時在跑才放行
            with lock:
                live[0] -= 1
            if o.slug not in ("s0", "s1", "s2"):
                raise rp.CodexLimitHit("usage limit")  # 額度用完時，之後每篇都會撞到
            return "report", f"thread-{o.slug}"

        def fake_ingest(slug, *a, **k):
            ingest_threads.add(threading.get_ident())
            return {"verdict": "pass"}
        with unittest.mock.patch.object(rp, "require_dedicated_worktree"), \
                unittest.mock.patch.object(rp, "verify_errors", return_value=set()), \
                unittest.mock.patch.object(rp, "queue", return_value=orders), \
                unittest.mock.patch.object(rp.bi, "parse_note", return_value=None), \
                unittest.mock.patch.object(rp, "Snapshot"), \
                unittest.mock.patch.object(rp, "bi_main"), \
                unittest.mock.patch.object(rp, "entry_files", return_value=[]), \
                unittest.mock.patch.object(rp, "retire_review_request"), \
                unittest.mock.patch.object(rp, "accept_review", side_effect=lambda o, *a: fake_ingest(o.slug)), \
                unittest.mock.patch.object(rp, "run_codex", side_effect=fake_review) as run, \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(1, rp.cmd_run(args))
        self.assertEqual(3, peak[0])
        self.assertEqual({threading.get_ident()}, ingest_threads)
        # 前三篇跑完後最多補開 3 篇，它們全撞額度；看到額度用完後不再開新篇，所以 s6、s7 一定沒跑。
        self.assertLessEqual(run.call_count, 6)
        self.assertNotIn("s6", [c.args[0].slug for c in run.call_args_list])
        self.assertNotIn("s7", [c.args[0].slug for c in run.call_args_list])
        self.assertEqual(3, out.getvalue().count("[OK]"))
        self.assertIn("usage limit", out.getvalue())
