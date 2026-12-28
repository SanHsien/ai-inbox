#!/usr/bin/env python3
"""零 API 金鑰「實渲染前端視覺 QA 閘門」（Rendered Frontend Visual QA Gate）。

設計靈感與致謝：
- 多視口截圖（1440×900 / 1366×768 / 390×844 / prefers-reduced-motion）與 WCAG 2.1
  像素級對比度檢核思路借鏡 google-gemini/demolab（Apache-2.0，qa_capture.mjs 與
  layer_pipeline.mjs check-contrast）。
- 水平溢位（scrollWidth <= innerWidth）與 0px 版面位移穩態斷言借鏡
  kevintsai1202/immersive-web-skills（MIT）。
- 單檔離線檢查（--offline）的觀念借鏡 romanticamaj/cinematic-deck（MIT）的 verify.py；
  該套件整包沒通過安全掃描，沒有安裝或執行，這裡自行撰寫。
- 本工具以 Python 標準函式庫 + 可選 Playwright 重新實作，零付費 API 依賴，
  CI 預設不強制要求瀏覽器（測試端以 AI_INBOX_BROWSER_TESTS=1 控制）。

用法：
    python tools/verify_visual_qa.py <html_path_or_url> [--out-dir <dir>] [--json]
    [--min-body-ratio 4.5] [--min-large-ratio 3.0] [--max-shift-px 0] [--offline] [--click <locator> --stable <css>]
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics
import struct
import sys
import zlib
from urllib.parse import urlsplit
from pathlib import Path
from typing import Any, Sequence

VIEWPORTS: tuple[dict[str, Any], ...] = (
    {"name": "desktop-1440", "width": 1440, "height": 900, "reduced_motion": False, "audit_contrast": True},
    {"name": "desktop-1366", "width": 1366, "height": 768, "reduced_motion": False, "audit_contrast": True},
    {"name": "mobile-390", "width": 390, "height": 844, "reduced_motion": False, "audit_contrast": False},
    {"name": "reduced-motion", "width": 1440, "height": 900, "reduced_motion": True, "audit_contrast": False},
)

TEXT_BOX_SELECTOR = (
    "h1, h2, h3, h4, p, a, button, li, figcaption, address, [data-qa-text]"
)

_RGB_RE = re.compile(
    r"rgba?\(\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)(?:\s*,\s*([0-9.]+))?\s*\)",
    re.IGNORECASE,
)
_HEX_RE = re.compile(r"^#([0-9a-f]{3}|[0-9a-f]{6})$", re.IGNORECASE)


def _srgb_channel_to_linear(c: float) -> float:
    s = max(0.0, min(1.0, c / 255.0))
    return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4


def relative_luminance(rgb: Sequence[float]) -> float:
    """依 WCAG 2.1 計算 sRGB (0..255) 的相對亮度 L ∈ [0, 1]。"""
    r, g, b = float(rgb[0]), float(rgb[1]), float(rgb[2])
    return (
        0.2126 * _srgb_channel_to_linear(r)
        + 0.7152 * _srgb_channel_to_linear(g)
        + 0.0722 * _srgb_channel_to_linear(b)
    )


def contrast_ratio(fg_rgb: Sequence[float], bg_rgb: Sequence[float]) -> float:
    """依 WCAG 2.1 計算前景與背景之對比度（1.0 .. 21.0）。"""
    l1 = relative_luminance(fg_rgb)
    l2 = relative_luminance(bg_rgb)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def composite_rgba(fg_rgb: Sequence[float], alpha: float, bg_rgb: Sequence[float]) -> tuple[float, float, float]:
    """將帶透明度的前景文字色合成到背景色上。"""
    a = max(0.0, min(1.0, float(alpha)))
    return (
        float(fg_rgb[0]) * a + float(bg_rgb[0]) * (1.0 - a),
        float(fg_rgb[1]) * a + float(bg_rgb[1]) * (1.0 - a),
        float(fg_rgb[2]) * a + float(bg_rgb[2]) * (1.0 - a),
    )


def parse_css_color(value: str) -> tuple[tuple[float, float, float], float] | None:
    """解析 rgb()/rgba()/#rgb/#rrggbb 字串為 ((r, g, b), alpha)。"""
    s = (value or "").strip()
    m = _RGB_RE.fullmatch(s)
    if m:
        r, g, b = float(m.group(1)), float(m.group(2)), float(m.group(3))
        a = float(m.group(4)) if m.group(4) is not None else 1.0
        return (r, g, b), max(0.0, min(1.0, a))
    hm = _HEX_RE.fullmatch(s)
    if hm:
        h = hm.group(1)
        if len(h) == 3:
            r, g, b = (int(c * 2, 16) for c in h)
        else:
            r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        return (float(r), float(g), float(b)), 1.0
    return None


def required_contrast_ratio(
    font_size_px: float,
    font_weight: float = 400.0,
    min_body: float = 4.5,
    min_large: float = 3.0,
) -> float:
    """WCAG 2.1 AA 門檻：大字（≥24px 或粗體 ≥18.67px）為 3.0:1，一般內文為 4.5:1。"""
    is_large = font_size_px >= 24.0 or (font_weight >= 700.0 and font_size_px >= 18.67)
    return min_large if is_large else min_body


def _read_png_rows(path: Path) -> tuple[int, int, int, list[bytes]]:
    """讀取 8-bit RGB/RGBA 非交錯 PNG（Playwright 截圖格式），回傳 (寬, 高, 每像素位元組, 各列)。"""
    data = Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"不是 PNG：{path}")
    pos, idat, header = 8, [], None
    while pos + 8 <= len(data):
        length, kind = struct.unpack(">I4s", data[pos : pos + 8])
        body = data[pos + 8 : pos + 8 + length]
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            break
        pos += 12 + length
    if header is None:
        raise ValueError(f"PNG 缺少 IHDR：{path}")
    width, height, depth, color, _, _, interlace = header
    if depth != 8 or color not in (2, 6) or interlace:
        raise ValueError(f"只支援 8-bit RGB/RGBA 非交錯 PNG：{path}")
    bpp = 3 if color == 2 else 4
    stride = width * bpp
    raw = zlib.decompress(b"".join(idat))
    if len(raw) != (stride + 1) * height:
        raise ValueError(f"PNG 像素資料不完整：{path}")

    rows: list[bytes] = []
    prev = bytearray(stride)
    for y in range(height):
        start = y * (stride + 1)
        mode = raw[start]
        row = bytearray(raw[start + 1 : start + 1 + stride])
        if mode == 1:
            for i in range(bpp, stride):
                row[i] = (row[i] + row[i - bpp]) & 255
        elif mode == 2:
            row = bytearray((a + b) & 255 for a, b in zip(row, prev))
        elif mode == 3:
            for i in range(stride):
                left = row[i - bpp] if i >= bpp else 0
                row[i] = (row[i] + (left + prev[i]) // 2) & 255
        elif mode == 4:
            for i in range(stride):
                a, c = (row[i - bpp], prev[i - bpp]) if i >= bpp else (0, 0)
                b = prev[i]
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                row[i] = (row[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        elif mode != 0:
            raise ValueError(f"未知的 PNG 濾波類型 {mode}：{path}")
        rows.append(bytes(row))
        prev = row
    return width, height, bpp, rows


def _pixels(rows: Sequence[bytes], bpp: int, x0: int, y0: int, x1: int, y1: int) -> list[bytes]:
    return [row[x * bpp : x * bpp + 3] for row in rows[y0:y1] for x in range(x0, x1)]


def _sample_ring_background(
    rows: Sequence[bytes], w: int, h: int, bpp: int, x0: int, y0: int, x1: int, y1: int
) -> list[bytes]:
    """優先取文字框外緣 4px 環帶估計背景色（避開文字本身筆畫），無環帶則回退框內像素。"""
    rx0, ry0 = max(0, x0 - 4), max(0, y0 - 4)
    rx1, ry1 = min(w, x1 + 4), min(h, y1 + 4)
    ring = (
        _pixels(rows, bpp, rx0, ry0, rx1, y0)
        + _pixels(rows, bpp, rx0, y1, rx1, ry1)
        + _pixels(rows, bpp, rx0, y0, x0, y1)
        + _pixels(rows, bpp, x1, y0, rx1, y1)
    )
    return ring if len(ring) >= 12 else _pixels(rows, bpp, x0, y0, x1, y1)


def audit_pixel_contrast_on_image(
    image_path: Path,
    boxes: Sequence[dict[str, Any]],
    *,
    min_body: float = 4.5,
    min_large: float = 3.0,
) -> dict[str, Any]:
    """對截圖 PNG 逐一檢核每個文字框的 WCAG 2.1 像素對比度（零 API 金鑰）。"""
    w, h, bpp, rows = _read_png_rows(image_path)

    checked: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []

    for box in boxes:
        parsed = parse_css_color(str(box.get("color", "")))
        if parsed is None:
            continue
        fg_rgb, fg_alpha = parsed
        left, top, right, bottom = (float(box.get(k, 0)) for k in ("x0", "y0", "x1", "y1"))
        if min(w, right) <= max(0, left) or min(h, bottom) - max(0, top) < 4:
            continue
        x0, y0 = max(0, math.floor(left)), max(0, math.floor(top))
        x1, y1 = min(w, math.ceil(right)), min(h, math.ceil(bottom))

        bg_pixels = _sample_ring_background(rows, w, h, bpp, x0, y0, x1, y1)
        if not bg_pixels:
            continue
        med_bg = [statistics.median(p[c] for p in bg_pixels) for c in range(3)]
        eff_fg = composite_rgba(fg_rgb, fg_alpha, med_bg)
        ratio = contrast_ratio(eff_fg, med_bg)

        font_size = float(box.get("fontSize", 16.0))
        font_weight = float(box.get("fontWeight", 400.0))
        req = required_contrast_ratio(font_size, font_weight, min_body=min_body, min_large=min_large)
        passed = ratio >= req

        entry = {
            "label": str(box.get("label", ""))[:48],
            "fontSize": round(font_size, 1),
            "fontWeight": int(font_weight),
            "fg": [round(float(c), 1) for c in eff_fg],
            "bgMedian": [round(float(c), 1) for c in med_bg],
            "ratio": round(ratio, 2),
            "required": round(req, 2),
            "passed": passed,
        }
        checked.append(entry)
        if not passed:
            failures.append(entry)

    return {
        "image": str(image_path),
        "checkedCount": len(checked),
        "failedCount": len(failures),
        "passed": len(failures) == 0,
        "failures": failures,
    }


def _to_target_url(target: str) -> str:
    if re.match(r"^https?://|^file://", target, re.IGNORECASE):
        return target
    return Path(target).resolve().as_uri()


_DOM_DIAGNOSTICS_JS = """(selector) => {
  const effectiveOpacity = (el) => {
    let cur = el, op = 1;
    while (cur && cur.nodeType === 1) {
      const cs = getComputedStyle(cur);
      if (cs.display === 'none' || cs.visibility === 'hidden' || cs.visibility === 'collapse') return 0;
      op *= parseFloat(cs.opacity || '1');
      if (op <= 0) return 0;
      cur = cur.parentElement;
    }
    return op;
  };

  const brokenImages = [];
  for (const img of document.querySelectorAll('img')) {
    if (effectiveOpacity(img) === 0) continue;
    if (!img.complete || img.naturalWidth === 0) {
      brokenImages.push(img.getAttribute('src') || img.id || 'img');
    }
  }

  const overflowPx = Math.max(0, Math.round(document.documentElement.scrollWidth - window.innerWidth));

  const canvas = document.createElement('canvas');
  canvas.width = 1; canvas.height = 1;
  const ctx = canvas.getContext('2d', { willReadFrequently: true });
  const resolveRgba = (cssColor, extraOp) => {
    ctx.clearRect(0, 0, 1, 1);
    ctx.fillStyle = cssColor;
    ctx.fillRect(0, 0, 1, 1);
    const [r, g, b, aByte] = ctx.getImageData(0, 0, 1, 1).data;
    const a = Math.max(0, Math.min(1, (aByte / 255) * extraOp));
    return `rgba(${r}, ${g}, ${b}, ${a.toFixed(4)})`;
  };

  const boxes = [];
  const seen = new Set();
  for (const el of document.querySelectorAll(selector)) {
    const op = effectiveOpacity(el);
    if (op <= 0.05) continue;
    const cs = getComputedStyle(el);
    // Measure the glyph line, so padding and borders stay outside the sample ring.
    for (const node of el.childNodes) {
      if (node.nodeType !== Node.TEXT_NODE || !node.textContent.trim()) continue;
      const range = document.createRange();
      range.selectNodeContents(node);
      for (const rect of range.getClientRects()) {
        if (rect.width <= 0 || rect.height < 4) continue;
        if (rect.bottom <= 0 || rect.top >= window.innerHeight) continue;
        if (rect.right <= 0 || rect.left >= window.innerWidth) continue;
        const key = `${Math.round(rect.left)},${Math.round(rect.top)},${Math.round(rect.width)},${Math.round(rect.height)}`;
        if (seen.has(key)) continue;
        seen.add(key);
        const wNum = parseFloat(cs.fontWeight);
        boxes.push({
          label: node.textContent.trim().slice(0, 48),
          color: resolveRgba(cs.color, op),
          x0: Math.max(0, rect.left),
          y0: Math.max(0, rect.top),
          x1: Math.min(window.innerWidth, rect.right),
          y1: Math.min(window.innerHeight, rect.bottom),
          fontSize: parseFloat(cs.fontSize) || 16,
          fontWeight: Number.isFinite(wNum) ? wNum : (cs.fontWeight === 'bold' ? 700 : 400),
        });
      }
    }
  }
  return {
    brokenImages,
    overflowPx,
    innerWidth: window.innerWidth,
    scrollWidth: document.documentElement.scrollWidth,
    boxes,
  };
}"""


def external_host(url: str) -> str | None:
    """請求會離開這個檔案時回傳目標主機；本機檔案與內嵌資源回傳 None。"""
    parts = urlsplit(url)
    return None if parts.scheme in ("file", "data", "blob", "about") else (parts.hostname or parts.scheme)


def run_browser_visual_qa(
    target: str,
    out_dir: Path,
    *,
    min_body: float = 4.5,
    min_large: float = 3.0,
    max_shift_px: float = 0.0,
    click_selector: str | None = None,
    stable_selector: str | None = None,
    offline: bool = False,
    timeout_ms: int = 20000,
) -> dict[str, Any]:
    """啟動無頭 Chromium 執行四視口截圖、溢位、0px 穩態與像素對比度檢核。"""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise RuntimeError(
            "找不到 Python playwright；請先安裝 playwright 或在無瀏覽器環境僅跑單元測試"
        ) from exc

    if bool(click_selector) != bool(stable_selector):
        raise ValueError("--click 和 --stable 必須一起指定")
    url = _to_target_url(target)
    if offline and external_host(url):
        raise ValueError("--offline 只接受本機檔案")
    out_dir.mkdir(parents=True, exist_ok=True)
    vp_reports: list[dict[str, Any]] = []
    all_passed = True

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            for vp in VIEWPORTS:
                ctx = browser.new_context(
                    viewport={"width": vp["width"], "height": vp["height"]},
                    reduced_motion="reduce" if vp["reduced_motion"] else "no-preference",
                )
                page = ctx.new_page()
                errors: list[str] = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)

                if offline:
                    page.on("request", lambda req: errors.append(f"對外請求：{external_host(req.url)}")
                            if external_host(req.url) else None)
                    page.on("websocket", lambda ws: errors.append(f"對外請求：{external_host(ws.url)}"))

                response = page.goto(url, wait_until="load", timeout=timeout_ms)
                if response is not None and response.status >= 400:
                    errors.append(f"HTTP {response.status}")
                page.wait_for_timeout(350)

                # 明確指定互動時，檢查所有指定元件的位置與尺寸；靜態預覽只取前六個地標。
                def geometry():
                    return page.evaluate("""selector => {
                        let nodes = Array.from(document.querySelectorAll(selector || 'h1,h2,main,section'));
                        if (!selector) nodes = nodes.slice(0, 6);
                        return nodes.map(e => {
                            const r = e.getBoundingClientRect();
                            return [r.left, r.top, r.width, r.height];
                        });
                    }""", stable_selector)

                control = page.locator(click_selector) if click_selector else None
                if control is not None:
                    # Playwright 會在點擊前捲動至元素，先完成捲動，讓兩次量測共用視窗基準。
                    control.scroll_into_view_if_needed(timeout=timeout_ms)
                pos_before = geometry()
                if control is not None:
                    control.click(timeout=timeout_ms)
                page.wait_for_timeout(250)
                pos_after = geometry()
                if len(pos_after) != len(pos_before) or (stable_selector and not pos_before):
                    errors.append("穩定元件缺失或數量改變")
                if stable_selector and any(min(r[2:]) <= 0 for r in pos_before + pos_after):
                    errors.append("穩定元件沒有可見尺寸")
                max_shift = 0.0
                for a, b in zip(pos_before, pos_after):
                    max_shift = max(max_shift, *(abs(x - y) for x, y in zip(a, b)))

                diag = page.evaluate(_DOM_DIAGNOSTICS_JS, TEXT_BOX_SELECTOR)
                shot_path = out_dir / f"{vp['name']}.png"
                page.screenshot(path=str(shot_path), full_page=False)

                contrast = None
                if vp["audit_contrast"]:
                    contrast = audit_pixel_contrast_on_image(
                        shot_path, diag["boxes"], min_body=min_body, min_large=min_large
                    )

                vp_ok = (
                    len(errors) == 0
                    and len(diag["brokenImages"]) == 0
                    and diag["overflowPx"] == 0
                    and max_shift <= max_shift_px
                    and (contrast is None or contrast["passed"])
                )
                if not vp_ok:
                    all_passed = False

                vp_reports.append(
                    {
                        "name": vp["name"],
                        "viewport": f"{vp['width']}x{vp['height']}",
                        "reducedMotion": vp["reduced_motion"],
                        "screenshot": str(shot_path),
                        "overflowPx": diag["overflowPx"],
                        "maxLayoutShiftPx": round(max_shift, 2),
                        "brokenImages": diag["brokenImages"],
                        "consoleErrors": errors,
                        "contrast": contrast,
                        "passed": vp_ok,
                    }
                )
                ctx.close()
        finally:
            browser.close()

    report = {
        "target": url,
        "passed": all_passed,
        "viewports": vp_reports,
    }
    (out_dir / "visual_qa_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return report


def main(argv: Sequence[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="零 API 金鑰實渲染前端視覺 QA 閘門")
    ap.add_argument("target", help="本機 HTML 路徑或 http(s):// 網址")
    ap.add_argument("--out-dir", default="qa-visual-out", help="截圖與報告輸出資料夾")
    ap.add_argument("--min-body-ratio", type=float, default=4.5, help="正文 WCAG 對比門檻（預設 4.5）")
    ap.add_argument("--min-large-ratio", type=float, default=3.0, help="大字 WCAG 對比門檻（預設 3.0）")
    ap.add_argument("--max-shift-px", type=float, default=0.0, help="位置與尺寸差異上限（預設 0px）")
    ap.add_argument("--click", help="只在可信測試頁點擊一次此控制項")
    ap.add_argument("--stable", help="切換前後需維持位置與尺寸的 CSS 選擇器，搭配 --click")
    ap.add_argument("--offline", action="store_true", help="單檔交付用：頁面發出任何對外請求就失敗（只接受本機檔案）")
    ap.add_argument("--json", action="store_true", dest="as_json", help="以 JSON 輸出完整報告")
    args = ap.parse_args(argv)

    report = run_browser_visual_qa(
        args.target,
        Path(args.out_dir),
        min_body=args.min_body_ratio,
        min_large=args.min_large_ratio,
        max_shift_px=args.max_shift_px,
        click_selector=args.click,
        stable_selector=args.stable,
        offline=args.offline,
    )
    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for vp in report["viewports"]:
            c_info = ""
            if vp["contrast"] is not None:
                c = vp["contrast"]
                c_info = f" contrast={c['checkedCount'] - c['failedCount']}/{c['checkedCount']}"
            tag = "PASS" if vp["passed"] else "FAIL"
            print(
                f"[{tag}] {vp['name']:14s} ({vp['viewport']}) "
                f"overflow={vp['overflowPx']}px shift={vp['maxLayoutShiftPx']}px "
                f"broken_img={len(vp['brokenImages'])} errs={len(vp['consoleErrors'])}{c_info}"
            )
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
