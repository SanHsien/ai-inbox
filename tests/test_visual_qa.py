"""Unit and optional live-browser tests for tools/verify_visual_qa.py."""

from __future__ import annotations

import os
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

import verify_visual_qa as vqa  # noqa: E402


def _write_png(path: Path, pixels: list[list[tuple[int, ...]]], modes: tuple[int, ...] = (0,)) -> None:
    """Write 8-bit RGB/RGBA rows, cycling through the given PNG filter types."""
    height, width, bpp = len(pixels), len(pixels[0]), len(pixels[0][0])
    raw, prev = bytearray(), bytes(width * bpp)
    for y, line in enumerate(pixels):
        row = bytes(c for px in line for c in px)
        mode = modes[y % len(modes)]
        raw.append(mode)
        for i, value in enumerate(row):
            a, c = (row[i - bpp], prev[i - bpp]) if i >= bpp else (0, 0)
            b = prev[i]
            paeth = min((a, b, c), key=lambda v: abs(a + b - c - v))
            raw.append((value - (0, a, b, (a + b) // 2, paeth)[mode]) & 255)
        prev = row

    def chunk(kind: bytes, body: bytes) -> bytes:
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    header = struct.pack(">IIBBBBB", width, height, 8, 2 if bpp == 3 else 6, 0, 0, 0)
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", header)
        + chunk(b"IDAT", zlib.compress(bytes(raw)))
        + chunk(b"IEND", b"")
    )


class TestVisualQAMathAndPixelAudit(unittest.TestCase):
    def test_png_reader_undoes_every_filter_type(self) -> None:
        for bpp in (3, 4):
            pixels = [
                [tuple((x * 37 + y * 91 + c * 53 + x * y) % 256 for c in range(bpp)) for x in range(9)]
                for y in range(15)
            ]
            with self.subTest(bpp=bpp), tempfile.TemporaryDirectory() as td:
                path = Path(td) / "filters.png"
                _write_png(path, pixels, modes=(4, 0, 1, 2, 3))
                w, h, got_bpp, rows = vqa._read_png_rows(path)
                self.assertEqual((w, h, got_bpp), (9, 15, bpp))
                self.assertEqual(rows, [bytes(c for px in line for c in px) for line in pixels])

    def test_png_reader_rejects_other_files(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "not.png"
            path.write_bytes(b"GIF89a")
            with self.assertRaises(ValueError):
                vqa._read_png_rows(path)

    def test_wcag_contrast_black_on_white_is_21(self) -> None:
        self.assertAlmostEqual(vqa.contrast_ratio((0, 0, 0), (255, 255, 255)), 21.0, places=2)
        self.assertAlmostEqual(vqa.contrast_ratio((128, 128, 128), (128, 128, 128)), 1.0, places=2)

    def test_required_ratio_large_text_threshold(self) -> None:
        self.assertEqual(vqa.required_contrast_ratio(16), 4.5)
        self.assertEqual(vqa.required_contrast_ratio(24), 3.0)
        self.assertEqual(vqa.required_contrast_ratio(19, 700), 3.0)
        self.assertEqual(vqa.required_contrast_ratio(18, 700), 4.5)

    def test_parse_css_color_supports_rgb_rgba_and_hex(self) -> None:
        self.assertEqual(vqa.parse_css_color("#fff"), ((255.0, 255.0, 255.0), 1.0))
        self.assertEqual(vqa.parse_css_color("#0f172a"), ((15.0, 23.0, 42.0), 1.0))
        self.assertEqual(vqa.parse_css_color("rgba(10, 20, 30, 0.5)"), ((10.0, 20.0, 30.0), 0.5))
        self.assertIsNone(vqa.parse_css_color("not-a-color"))

    def test_pixel_contrast_passes_high_contrast_and_fails_low_contrast(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            img_path = Path(td) / "sample.png"
            # Dark page around box 1 and a light card around box 2
            dark, light = (15, 23, 42), (220, 220, 220)
            _write_png(
                img_path,
                [
                    [light if 20 <= x <= 180 and 100 <= y <= 150 else dark for x in range(400)]
                    for y in range(200)
                ],
            )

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
            narrow = vqa.audit_pixel_contrast_on_image(img_path, [
                {"label": "i", "color": "rgb(170, 170, 170)", "x0": 30, "y0": 110, "x1": 32, "y1": 125},
            ])
            self.assertEqual(narrow["failedCount"], 1)
            outside = vqa.audit_pixel_contrast_on_image(img_path, [
                {"label": "offscreen", "color": "rgb(15,23,42)", "x0": x, "y0": 20, "x1": x + 2, "y1": 35}
                for x in (-10, 410)
            ])
            self.assertEqual(outside["checkedCount"], 0)


class TestExternalHost(unittest.TestCase):
    def test_only_requests_that_leave_the_file_count(self) -> None:
        for url in ("file:///C:/a.html", "data:text/css,a", "blob:null/1", "about:blank"):
            self.assertIsNone(vqa.external_host(url), url)
        for url, host in (("https://fonts.example/x.css", "fonts.example"), ("wss://s.example/", "s.example"),
                          ("http://127.0.0.1:1/x", "127.0.0.1")):
            self.assertEqual(vqa.external_host(url), host)


@unittest.skipUnless(
    os.environ.get("AI_INBOX_BROWSER_TESTS") == "1",
    "Set AI_INBOX_BROWSER_TESTS=1 to run live Playwright visual QA checks",
)
class TestVisualQABrowserE2E(unittest.TestCase):
    def test_background_sample_ring_stays_inside_padded_button(self) -> None:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            try:
                page = browser.new_page()
                page.set_content('<button style="padding:16px;background:white;color:black">Copy</button>')
                bounds = page.locator("button").bounding_box()
                box, = page.evaluate(vqa._DOM_DIAGNOSTICS_JS, "button")["boxes"]
                self.assertGreaterEqual(box["x0"] - bounds["x"], 4)
                self.assertGreaterEqual(box["y0"] - bounds["y"], 4)
                self.assertLessEqual(box["x1"] + 4, bounds["x"] + bounds["width"])
                self.assertLessEqual(box["y1"] + 4, bounds["y"] + bounds["height"])
                page.set_content('<button style="padding:16px;background:white;color:#aaa;font:12px Arial">i</button>')
                narrow, = page.evaluate(vqa._DOM_DIAGNOSTICS_JS, "button")["boxes"]
                self.assertLess(narrow["x1"] - narrow["x0"], 4)
            finally:
                browser.close()

    def test_interaction_detects_resize_but_ignores_auto_scroll(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            toggle = td_path / "toggle.html"
            toggle.write_text(
                '<button onclick="this.style.width=\'101px\'" style="width:100px">Toggle</button>',
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                vqa.run_browser_visual_qa(str(toggle), td_path, click_selector="button")
            changed = vqa.run_browser_visual_qa(
                str(toggle), td_path / "changed", click_selector="button", stable_selector="button"
            )
            for viewport in changed["viewports"]:
                self.assertEqual(viewport["maxLayoutShiftPx"], 1)
                self.assertFalse(viewport["passed"])
            toggle.write_text(
                '<div id="stable" style="height:20px">Stable</div>'
                '<div style="height:1800px"></div><button>Toggle without shifting</button>',
                encoding="utf-8",
            )
            scrolled = vqa.run_browser_visual_qa(
                str(toggle), td_path / "scroll", click_selector="button", stable_selector="#stable"
            )
            for viewport in scrolled["viewports"]:
                self.assertEqual(viewport["maxLayoutShiftPx"], 0)
                self.assertTrue(viewport["passed"], viewport)

    def test_offline_fails_on_any_external_request(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            page = Path(td) / "page.html"
            head = "<!doctype html><meta charset='utf-8'><title>t</title><h1>標題</h1>"
            page.write_text(head + "<img src='data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA='>", encoding="utf-8")
            report = vqa.run_browser_visual_qa(str(page), Path(td) / "a", offline=True)
            self.assertFalse([e for v in report["viewports"] for e in v["consoleErrors"]], report)
            # .invalid 不會解析到任何主機，測試不會真的連出去
            page.write_text(head + "<link rel='stylesheet' href='https://cdn.invalid/a.css'>", encoding="utf-8")
            report = vqa.run_browser_visual_qa(str(page), Path(td) / "b", offline=True)
            self.assertFalse(report["passed"])
            self.assertIn("對外請求：cdn.invalid", report["viewports"][0]["consoleErrors"])
            with self.assertRaises(ValueError):
                vqa.run_browser_visual_qa("https://example.invalid/", Path(td) / "c", offline=True)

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
