"""Unit and optional live-browser tests for tools/verify_visual_qa.py."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

import verify_visual_qa as vqa  # noqa: E402


class TestVisualQAMathAndPixelAudit(unittest.TestCase):
    def test_wcag_contrast_black_on_white_is_21(self) -> None:
        self.assertAlmostEqual(vqa.contrast_ratio((0, 0, 0), (255, 255, 255)), 21.0, places=2)
        self.assertAlmostEqual(vqa.contrast_ratio((128, 128, 128), (128, 128, 128)), 1.0, places=2)

    def test_parse_css_color_supports_rgb_rgba_and_hex(self) -> None:
        self.assertEqual(vqa.parse_css_color("#fff"), ((255.0, 255.0, 255.0), 1.0))
        self.assertEqual(vqa.parse_css_color("#0f172a"), ((15.0, 23.0, 42.0), 1.0))
        self.assertEqual(vqa.parse_css_color("rgba(10, 20, 30, 0.5)"), ((10.0, 20.0, 30.0), 0.5))
        self.assertIsNone(vqa.parse_css_color("not-a-color"))

    def test_pixel_contrast_passes_high_contrast_and_fails_low_contrast(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            img_path = Path(td) / "sample.png"
            img = Image.new("RGB", (400, 200), (15, 23, 42))
            draw = ImageDraw.Draw(img)
            # Dark card background around box 1 and light card around box 2
            draw.rectangle([20, 20, 180, 70], fill=(15, 23, 42))
            draw.rectangle([20, 100, 180, 150], fill=(220, 220, 220))
            img.save(img_path)

            good = vqa.audit_pixel_contrast_on_image(
                img_path,
                [{"label": "White on slate", "color": "rgb(248, 250, 252)", "x0": 30, "y0": 30, "x1": 170, "y1": 60, "fontSize": 16}],
            )
            self.assertTrue(good["passed"], good)

            bad = vqa.audit_pixel_contrast_on_image(
                img_path,
                [{"label": "Grey on light grey", "color": "rgb(180, 180, 180)", "x0": 30, "y0": 110, "x1": 170, "y1": 140, "fontSize": 16}],
            )
            self.assertFalse(bad["passed"], bad)
            self.assertEqual(bad["failedCount"], 1)


@unittest.skipUnless(
    os.environ.get("AI_INBOX_BROWSER_TESTS") == "1",
    "Set AI_INBOX_BROWSER_TESTS=1 to run live Playwright visual QA checks",
)
class TestVisualQABrowserE2E(unittest.TestCase):
    def test_positive_and_negative_html_pages(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            # 1) Positive clean page (high contrast, responsive, zero overflow)
            good_html = td_path / "good.html"
            good_html.write_text(
                "<!doctype html><html lang='zh-TW'><head><meta charset='utf-8'>"
                "<meta name='viewport' content='width=device-width,initial-scale=1'>"
                "<style>body{margin:0;padding:32px;background:#0f172a;color:#f8fafc;font-family:sans-serif}"
                "h1{font-size:32px;margin:0 0 12px}p{font-size:16px;color:#e2e8f0;max-width:60ch}</style></head>"
                "<body><main><h1>清晰高對比標題</h1><p>這是一段符合 WCAG 2.1 AA 對比門檻且在手機寬度下不溢位的正文。</p></main></body></html>",
                encoding="utf-8",
            )
            rep_good = vqa.run_browser_visual_qa(str(good_html), td_path / "out_good")
            self.assertTrue(rep_good["passed"], rep_good)

            # 2) Negative broken page (low contrast + 1800px horizontal overflow)
            bad_html = td_path / "bad.html"
            bad_html.write_text(
                "<!doctype html><html lang='zh-TW'><head><meta charset='utf-8'>"
                "<style>body{margin:0;padding:24px;background:#e5e7eb;font-family:sans-serif}"
                ".wide{width:1800px;background:#e5e7eb;color:#cbd5e1;font-size:16px}</style></head>"
                "<body><p class='wide'>刻意設計之低對比且橫向爆版文字</p></body></html>",
                encoding="utf-8",
            )
            rep_bad = vqa.run_browser_visual_qa(str(bad_html), td_path / "out_bad")
            self.assertFalse(rep_bad["passed"], rep_bad)
            desktop = rep_bad["viewports"][0]
            self.assertGreater(desktop["overflowPx"], 100)
            self.assertFalse(desktop["contrast"]["passed"])

            # 3) Smoke test on repo's existing shader-hero-demo (asserts zero JS/console errors & zero overflow)
            demo = ROOT / "assets" / "shader-hero-demo" / "index.html"
            if demo.is_file():
                rep_demo = vqa.run_browser_visual_qa(str(demo), td_path / "out_demo")
                for vp in rep_demo["viewports"]:
                    self.assertEqual(vp["consoleErrors"], [], vp)
                    self.assertLessEqual(vp["overflowPx"], 1, vp)


if __name__ == "__main__":
    unittest.main()
