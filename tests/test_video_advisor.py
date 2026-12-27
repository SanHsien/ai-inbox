"""Offline smoke checks for the single-file video workflow advisor."""

import importlib.util
import os
import unittest
from itertools import product
from pathlib import Path
from urllib.parse import urlencode

PAGE = Path(__file__).resolve().parents[1] / "assets/ai-video-workflow-advisor/index.html"


@unittest.skipUnless(os.environ.get("AI_INBOX_BROWSER_TESTS") == "1", "Optional browser checks")
@unittest.skipUnless(importlib.util.find_spec("playwright"), "Requires Playwright")
class VideoAdvisorTest(unittest.TestCase):
    def test_offline_decisions_and_shared_state(self):
        from playwright.sync_api import sync_playwright

        with sync_playwright() as driver:
            browser = driver.chromium.launch()
            try:
                page = browser.new_page(viewport={"width": 375, "height": 812})
                errors, requests = [], []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
                page.on("request", lambda request: requests.append(request.url)
                        if not request.url.startswith("file:") else None)
                page.context.set_offline(True)
                url = PAGE.as_uri()
                page.goto(url)
                links = page.locator("footer a").evaluate_all("links => links.map(a => a.href)")
                self.assertEqual(len(links), 2)
                for link in links:
                    self.assertTrue(link.startswith("https://github.com/SanHsien/ai-inbox/blob/main/notes/"))
                    self.assertTrue((PAGE.parents[2] / "notes" / link.split("/")[-1]).is_file())
                page.evaluate("""async () => {
                    const pending = [];
                    Object.defineProperty(navigator, 'clipboard', {value: {
                        writeText: text => new Promise((resolve,reject) => pending.push({
                            resolve: () => {window.copied = text; resolve();}, reject
                        }))
                    }});
                    for (const fail of [true, false]) {
                        const first = document.querySelector('#copy').onclick();
                        await Promise.resolve();
                        const last = document.querySelector('#share').onclick();
                        if (pending.length !== 1) throw Error('overlapping writes');
                        const head = pending.shift();
                        fail ? head.reject() : head.resolve();
                        await first;
                        await Promise.resolve();
                        pending.shift().resolve();
                        await last;
                        if (!window.copied.startsWith('#')) throw Error('stale clipboard');
                    }
                }""")
                self.assertEqual(page.locator("#status").inner_text(), "已複製")
                self.assertTrue(page.locator("textarea").is_hidden())
                page.set_viewport_size({"width": 1440, "height": 900})
                settings_box = page.locator("#settings").bounding_box()
                page.locator("label", has_text="動態圖卡").click()
                self.assertEqual(page.locator("#settings").bounding_box(), settings_box)
                page.set_viewport_size({"width": 375, "height": 812})
                self.assertEqual(page.locator("#route").inner_text(), "HyperFrames")
                page.reload()
                self.assertEqual(page.locator("input[name=t]:checked").input_value(), "motion")
                page.locator("#reset").click()
                self.assertEqual(page.locator("input[name=t]:checked").input_value(), "talk")
                choices = [["talk", "motion", "batch", "mix"], ["editor", "html", "react", "cli"],
                           ["one", "many"], ["video", "timeline", "review"]]
                results = set()
                for values in product(*choices):
                    query = urlencode(dict(zip("tfnp", values)))
                    page.goto(url + "?" + query)
                    results.add(page.locator("#route").inner_text())
                    self.assertEqual(page.locator("#others li").count(), 5)
                    self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                self.assertEqual(len(results), 6)
                for value in ["", "<img src=x onerror=alert(1)>", "__proto__", "constructor", "%ZZ"]:
                    page.goto(url + "?" + urlencode(dict.fromkeys("tfnp", value)))
                    self.assertEqual(page.locator("#route").inner_text(), "剪輯軟體 + MCP 粗剪")
                    self.assertEqual(page.locator("img").count(), 0)
                self.assertEqual(errors, [])
                self.assertEqual(requests, [])
            finally:
                browser.close()
