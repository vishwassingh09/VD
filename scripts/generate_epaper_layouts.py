"""
Extracts clickable article bounding boxes from Vishwa Darpan daily e-paper PDFs.

Usage:
    python scripts/generate_epaper_layouts.py            # generates missing JSONs only
    python scripts/generate_epaper_layouts.py --force    # regenerates all JSONs
    python scripts/generate_epaper_layouts.py --debug 24-12-2026  # writes overlay PNGs

Outputs one JSON per edition to: public/archive/layouts/<DD-MM-YYYY>.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE_DIR = ROOT / "public" / "archive"
OUT_DIR = ARCHIVE_DIR / "layouts"

MONTHS_EN = [
    "", "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]
MONTHS_MR = [
    "", "जानेवारी", "फेब्रुवारी", "मार्च", "एप्रिल", "मे", "जून",
    "जुलै", "ऑगस्ट", "सप्टेंबर", "ऑक्टोबर", "नोव्हेंबर", "डिसेंबर",
]
DEV_DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")


def to_mr_num(n: int) -> str:
    return str(n).translate(DEV_DIGITS)


def parse_edition_date(filename: str) -> dict:
    m = re.match(r"(\d{2})-(\d{2})-(\d{4})-VISHWADARPAN\.pdf$", filename, re.I)
    if not m:
        return {
            "key": Path(filename).stem,
            "dateEn": Path(filename).stem,
            "dateMr": Path(filename).stem,
            "editionEn": "Pune Edition",
            "editionMr": "पुणे आवृत्ती",
        }
    dd, mm, yyyy = int(m.group(1)), int(m.group(2)), int(m.group(3))
    key = f"{dd:02d}-{mm:02d}-{yyyy:04d}"
    return {
        "key": key,
        "iso": f"{yyyy:04d}-{mm:02d}-{dd:02d}",
        "dateEn": f"{MONTHS_EN[mm]} {dd}, {yyyy}",
        "dateMr": f"{to_mr_num(dd)} {MONTHS_MR[mm]} {to_mr_num(yyyy)}",
        "editionEn": "Pune Edition",
        "editionMr": "पुणे आवृत्ती",
    }


def merge_hlines(lines: list[tuple[float, float, float]], y_tol: float = 5.0, gap_tol: float = 8.0):
    """lines: list of (y, x0, x1). Returns merged list sorted by y."""
    if not lines:
        return []
    lines = sorted(lines, key=lambda t: (t[0], t[1]))
    groups: list[list[float]] = []
    for y, x0, x1 in lines:
        if x1 < x0:
            x0, x1 = x1, x0
        placed = False
        for g in groups:
            if abs(g[0] - y) <= y_tol and x0 <= g[2] + gap_tol and x1 >= g[1] - gap_tol:
                g[0] = (g[0] * g[3] + y) / (g[3] + 1)
                g[1] = min(g[1], x0)
                g[2] = max(g[2], x1)
                g[3] += 1
                placed = True
                break
        if not placed:
            groups.append([y, x0, x1, 1.0])
    return [(g[0], g[1], g[2]) for g in groups]


def merge_vlines(lines: list[tuple[float, float, float]], x_tol: float = 5.0, gap_tol: float = 8.0):
    """lines: list of (x, y0, y1). Returns merged list sorted by x."""
    if not lines:
        return []
    lines = sorted(lines, key=lambda t: (t[0], t[1]))
    groups: list[list[float]] = []
    for x, y0, y1 in lines:
        if y1 < y0:
            y0, y1 = y1, y0
        placed = False
        for g in groups:
            if abs(g[0] - x) <= x_tol and y0 <= g[2] + gap_tol and y1 >= g[1] - gap_tol:
                g[0] = (g[0] * g[3] + x) / (g[3] + 1)
                g[1] = min(g[1], y0)
                g[2] = max(g[2], y1)
                g[3] += 1
                placed = True
                break
        if not placed:
            groups.append([x, y0, y1, 1.0])
    return [(g[0], g[1], g[2]) for g in groups]


def extract_page_primitives(pg: fitz.Page):
    pw, ph = pg.rect.width, pg.rect.height
    raw_h, raw_v, stroked_rects, filled_rects = [], [], [], []

    for d in pg.get_drawings():
        r = d["rect"]
        has_stroke = d.get("color") is not None
        has_fill = d.get("fill") is not None

        if r.height <= 4.5 and r.width >= 35:
            raw_h.append(((r.y0 + r.y1) / 2.0, r.x0, r.x1))
        elif r.width <= 4.5 and r.height >= 35:
            raw_v.append(((r.x0 + r.x1) / 2.0, r.y0, r.y1))
        elif r.width >= 50 and r.height >= 50:
            if has_stroke and not has_fill:
                stroked_rects.append((r.x0, r.y0, r.x1, r.y1))
            if has_fill:
                filled_rects.append((r.x0, r.y0, r.x1, r.y1, d.get("fill")))
            # Treat explicit path borders of big rects as rule candidates
            if has_stroke and r.width < pw * 0.96 and r.height < ph * 0.96:
                raw_h.append((r.y0, r.x0, r.x1))
                raw_h.append((r.y1, r.x0, r.x1))
                raw_v.append((r.x0, r.y0, r.y1))
                raw_v.append((r.x1, r.y0, r.y1))

    hlines = merge_hlines(raw_h)
    vlines = merge_vlines(raw_v)

    # Extract text lines (keep font info & bbox)
    text_lines = []
    td = pg.get_text("dict")
    for blk in td["blocks"]:
        if blk["type"] != 0:
            continue
        for ln in blk["lines"]:
            spans = [sp for sp in ln["spans"] if sp["text"].strip()]
            if not spans:
                continue
            txt = "".join(sp["text"] for sp in ln["spans"]).strip()
            if not txt:
                continue
            b = ln["bbox"]
            if b[2] <= b[0] or b[3] <= b[1]:
                continue
            max_sz = max(sp["size"] for sp in spans)
            font_names = " ".join(sp["font"] for sp in spans)
            color = spans[0]["color"]
            is_legacy = "SHREE" in font_names.upper() or "DEV" in font_names.upper() and "ANEK" not in font_names.upper()
            is_bold = any(k in font_names for k in ("Bold", "Medium", "SemiBold", "Black", "ExtraBold"))
            text_lines.append({
                "x0": b[0], "y0": b[1], "x1": b[2], "y1": b[3],
                "size": max_sz,
                "font": font_names,
                "color": color,
                "bold": is_bold,
                "legacy": is_legacy,
                "text": txt,
            })

    # Extract visible non-background images
    images = []
    for info in pg.get_image_info(xrefs=False):
        b = info["bbox"]
        iw, ih = b[2] - b[0], b[3] - b[1]
        if iw < 24 or ih < 24:
            continue
        if iw > pw * 0.96 and ih > ph * 0.96:
            continue
        images.append((max(0, b[0]), max(0, b[1]), min(pw, b[2]), min(ph, b[3])))

    return hlines, vlines, text_lines, images, filled_rects, stroked_rects


def find_table_zones(hlines, vlines, pw, ph):
    """Detect clusters of densely stacked horizontal rules belonging to tender/data tables."""
    # Group hlines with very similar X-span (>= 140pt wide)
    wide_h = sorted([h for h in hlines if (h[2] - h[1]) >= 140 and h[0] > 180 and h[0] < ph - 40], key=lambda t: t[0])
    used = [False] * len(wide_h)
    zones = []
    for i in range(len(wide_h)):
        if used[i]:
            continue
        cluster = [wide_h[i]]
        used[i] = True
        for j in range(i + 1, len(wide_h)):
            if used[j]:
                continue
            y_prev = cluster[-1][0]
            y_cur, x0, x1 = wide_h[j]
            ref_x0, ref_x1 = cluster[0][1], cluster[0][2]
            ov = min(ref_x1, x1) - max(ref_x0, x0)
            min_w = min(ref_x1 - ref_x0, x1 - x0)
            if (y_cur - y_prev) <= 68 and ov >= 0.68 * min_w:
                cluster.append(wide_h[j])
                used[j] = True
        if len(cluster) >= 4:
            tx0 = min(c[1] for c in cluster)
            tx1 = max(c[2] for c in cluster)
            ty0 = min(c[0] for c in cluster)
            ty1 = max(c[0] for c in cluster)
            if (ty1 - ty0) >= 80:
                zones.append((tx0, ty0, tx1, ty1))
    # Merge overlapping/vertically adjacent table zones
    merged = True
    while merged:
        merged = False
        new_z = []
        used_z = [False] * len(zones)
        for i in range(len(zones)):
            if used_z[i]:
                continue
            a = zones[i]
            used_z[i] = True
            for j in range(i + 1, len(zones)):
                if used_z[j]:
                    continue
                b = zones[j]
                ov_x = min(a[2], b[2]) - max(a[0], b[0])
                min_w = min(a[2] - a[0], b[2] - b[0])
                gap_y = max(0.0, max(a[1], b[1]) - min(a[3], b[3]))
                if ov_x >= 0.65 * min_w and gap_y <= 55:
                    a = (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))
                    used_z[j] = True
                    merged = True
            new_z.append(a)
        zones = new_z
    # Expand each table zone outward to its enclosing tender/ad border box (if matching vlines+hlines exist)
    expanded = []
    for tx0, ty0, tx1, ty1 in zones:
        # Look for enclosing horizontal rules above (header <= 170pt) and below (footer <= 210pt)
        above_h = [
            (h[0], h[1], h[2]) for h in hlines
            if 0 < (ty0 - h[0]) <= 175 and (h[1] <= tx0 + 18) and (h[2] >= tx1 - 18)
        ]
        below_h = [
            (h[0], h[1], h[2]) for h in hlines
            if 0 < (h[0] - ty1) <= 215 and (h[1] <= tx0 + 18) and (h[2] >= tx1 - 18)
        ]
        # Prefer the closest enclosing full-ad top/bottom rule that also aligns with a tall left/right vline
        nx0, ny0, nx1, ny1 = tx0, ty0, tx1, ty1
        if above_h:
            top_cand = max(above_h, key=lambda h: h[0])  # closest rule above the table
            # Check if a tall vertical border goes from top_cand to below table
            left_v = [v[0] for v in vlines if abs(v[0] - top_cand[1]) <= 22 and v[1] <= top_cand[0] + 15 and v[2] >= ty1 - 10]
            right_v = [v[0] for v in vlines if abs(v[0] - top_cand[2]) <= 22 and v[1] <= top_cand[0] + 15 and v[2] >= ty1 - 10]
            if left_v or right_v:
                ny0 = top_cand[0]
                if left_v:
                    nx0 = min(nx0, min(left_v))
                if right_v:
                    nx1 = max(nx1, max(right_v))
        if below_h:
            bot_cand = min(below_h, key=lambda h: h[0])  # closest rule below the table
            left_v = [v[0] for v in vlines if abs(v[0] - nx0) <= 22 and v[1] <= ty0 + 15 and v[2] >= bot_cand[0] - 15]
            right_v = [v[0] for v in vlines if abs(v[0] - nx1) <= 22 and v[1] <= ty0 + 15 and v[2] >= bot_cand[0] - 15]
            if left_v or right_v:
                ny1 = bot_cand[0]
        expanded.append((nx0, ny0, nx1, ny1))
    return expanded


def rect_contains(outer, inner, tol=6.0):
    return (
        inner[0] >= outer[0] - tol and inner[1] >= outer[1] - tol
        and inner[2] <= outer[2] + tol and inner[3] <= outer[3] + tol
    )


def line_crosses_rect(is_h: bool, pos: float, s0: float, s1: float, rx0, ry0, rx1, ry1, margin=10.0) -> bool:
    if is_h:
        if pos <= ry0 + margin or pos >= ry1 - margin:
            return False
        return min(s1, rx1) - max(s0, rx0) >= 12.0
    else:
        if pos <= rx0 + margin or pos >= rx1 - margin:
            return False
        return min(s1, ry1) - max(s0, ry0) >= 12.0


def line_crosses_content(is_h, pos, s0, s1, text_lines, images, table_zones) -> bool:
    for z in table_zones:
        if line_crosses_rect(is_h, pos, s0, s1, z[0], z[1], z[2], z[3], margin=10.0):
            return True
    for im in images:
        if (im[2] - im[0]) >= 55 and (im[3] - im[1]) >= 45:
            if line_crosses_rect(is_h, pos, s0, s1, im[0], im[1], im[2], im[3], margin=12.0):
                return True
    # Allow a rule right between text lines; block if it cuts strictly through ANY text line (headline or body)
    for tl in text_lines:
        margin_use = max(2.5, (tl["y1"] - tl["y0"]) * 0.25) if is_h else 3.0
        if line_crosses_rect(is_h, pos, s0, s1, tl["x0"], tl["y0"], tl["x1"], tl["y1"], margin=margin_use):
            return True
    return False


def xy_cut(box, hlines, vlines, text_lines, images, table_zones, depth=0):
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    if bw < 95 or bh < 65 or depth > 12:
        return [box]

    # Skip splitting inside a box dominated by a single table zone
    for tz in table_zones:
        if rect_contains(tz, box, tol=15) or (
            min(tz[2], x1) - max(tz[0], x0) > 0.78 * bw
            and min(tz[3], y1) - max(tz[1], y0) > 0.55 * bh
        ):
            return [box]

    candidates = []

    # Candidate vertical cuts (check FULL region height y0..y1 so extrapolated cut never slices an article above/below!)
    for vx, vy0, vy1 in vlines:
        if vx <= x0 + 38 or vx >= x1 - 38:
            continue
        ov0, ov1 = max(y0, vy0), min(y1, vy1)
        span = (ov1 - ov0) / bh
        if span >= 0.55:
            if not line_crosses_content(False, vx, y0, y1, text_lines, images, table_zones):
                candidates.append(("v", vx, span + (0.15 if span >= 0.85 else 0.0)))

    # Candidate horizontal cuts (check FULL region width x0..x1 so extrapolated cut never slices a sidebar/headline!)
    for hy, hx0, hx1 in hlines:
        if hy <= y0 + 38 or hy >= y1 - 38:
            continue
        ov0, ov1 = max(x0, hx0), min(x1, hx1)
        span = (ov1 - ov0) / bw
        if span >= 0.55:
            if not line_crosses_content(True, hy, x0, x1, text_lines, images, table_zones):
                candidates.append(("h", hy, span + (0.12 if span >= 0.85 else 0.0)))

    if not candidates:
        return [box]

    # Pick strongest spanning cut
    candidates.sort(key=lambda c: c[2], reverse=True)
    axis, pos, _ = candidates[0]
    if axis == "v":
        return (
            xy_cut((x0, y0, pos, y1), hlines, vlines, text_lines, images, table_zones, depth + 1)
            + xy_cut((pos, y0, x1, y1), hlines, vlines, text_lines, images, table_zones, depth + 1)
        )
    else:
        return (
            xy_cut((x0, y0, x1, pos), hlines, vlines, text_lines, images, table_zones, depth + 1)
            + xy_cut((x0, pos, x1, y1), hlines, vlines, text_lines, images, table_zones, depth + 1)
        )


def is_banner_or_masthead(tl, pw, ph, pno) -> bool:
    txt = tl["text"]
    if tl["y1"] <= 55 and tl["size"] >= 20:
        return True
    if pno == 0 and tl["y0"] < 282:
        return True
    # Common masthead / date bar / sidebar header labels
    if any(k in txt for k in ("Date of Publication", "RNI No.", "Posted at BPC", "Postal Regd", "थोडक्यात", "थोडक्", "WmoS>", "दैनिक विश्वदर्पण - मालक", "मालक, मुद्रक, प्रकाशक", "E-mail : vishwadarpan")):
        return True
    # Date line beneath page 2/3/4 masthead
    if tl["y0"] < 252 and re.search(r"(सोमवार|मंगळवार|बुधवार|गुरुवार|शुक्रवार|शनिवार|रविवार|डिसेंबर|नोव्हेंबर|जानेवारी|२०२६|2026)", txt):
        if tl["size"] <= 22:
            return True
    return False


def split_stacked_articles(cell, text_lines, images, table_zones, pno, pw, ph):
    """Sub-splits a narrow sidebar OR unruled vertical column containing multiple stacked stories."""
    x0, y0, x1, y1 = cell
    cw, ch = x1 - x0, y1 - y0
    if ch < 240 or cw > 380:
        return [cell]

    # Do not split inside a tender/table zone
    for tz in table_zones:
        if min(tz[2], x1) - max(tz[0], x0) > 0.5 * cw and min(tz[3], y1) - max(tz[1], y0) > 0.25 * ch:
            return [cell]

    # Lines inside this cell (excluding masthead/banner header)
    clines = [
        tl for tl in text_lines
        if (tl["x0"] + tl["x1"]) / 2.0 >= x0 and (tl["x0"] + tl["x1"]) / 2.0 <= x1
        and (tl["y0"] + tl["y1"]) / 2.0 >= y0 and (tl["y0"] + tl["y1"]) / 2.0 <= y1
        and not is_banner_or_masthead(tl, pw, ph, pno)
    ]
    if len(clines) < 4:
        return [cell]

    # Determine headline threshold: narrow sidebar briefs use ~12.8pt+, wider columns use ~16pt+
    is_narrow = cw < 290
    hl_thresh = 12.2 if is_narrow else 16.5

    # Find typical body size inside cell
    sizes = sorted(tl["size"] for tl in clines)
    body_sz = sizes[len(sizes) // 3]
    if hl_thresh <= body_sz + 1.8:
        hl_thresh = body_sz + 2.2

    # Group candidate headline lines (bold or large relative to body)
    hl_lines = sorted(
        [
            tl for tl in clines
            if tl["size"] >= hl_thresh
            and (tl["bold"] or tl["size"] >= body_sz + 3.0)
            and tl["y0"] >= y0 + 8
            and (tl["x1"] - tl["x0"]) >= cw * 0.22
        ],
        key=lambda t: t["y0"],
    )
    if len(hl_lines) < 2:
        return [cell]

    # Merge contiguous headline lines into headline starts
    groups = []
    for tl in hl_lines:
        if not groups:
            groups.append([tl])
        else:
            prev = groups[-1][-1]
            if tl["y0"] - prev["y1"] <= max(14.0, prev["size"] * 0.9):
                groups[-1].append(tl)
            else:
                groups.append([tl])

    # Keep only genuine article starts: separated by body text or an image (>= 45pt) from previous start
    starts = []
    for g in groups:
        gy0 = min(t["y0"] for t in g)
        if not starts:
            starts.append(gy0)
            continue
        prev_y = starts[-1]
        if gy0 - prev_y < 95:
            continue
        # Confirm there is body text (or an image) between prev_y and gy0
        has_body = any(
            tl["size"] <= body_sz + 1.5 and prev_y + 12 < tl["y0"] < gy0 - 4
            for tl in clines
        )
        if has_body:
            # Make sure cut line doesn't slice through an image
            cut_y = gy0 - 4.0
            # Check if there is an image right above the headline (within 10pt) belonging to this new item!
            # Avoid splitting between a brief's own lead photo and its headline
            for im in images:
                if (im[2] + im[0]) / 2.0 >= x0 and (im[2] + im[0]) / 2.0 <= x1 and (im[2] - im[0]) >= cw * 0.35:
                    if prev_y + 30 < im[1] and im[3] <= gy0 + 8 and (gy0 - im[3]) <= 18:
                        # Check if there's body text between previous headline and im[1]
                        if any(tl["size"] <= body_sz + 1.5 and prev_y + 12 < tl["y0"] < im[1] - 2 for tl in clines):
                            cut_y = im[1] - 4.0
                            break
            # Never slice across an image straddling cut_y
            blocked = False
            for im in images:
                if line_crosses_rect(True, cut_y, x0, x1, im[0], im[1], im[2], im[3], margin=10):
                    blocked = True
                    break
            if not blocked:
                starts.append(cut_y)

    if len(starts) < 2:
        return [cell]

    # Check if the first start should keep an intro photo right above it inside the cell
    cuts = [y0]
    for s in starts[1:]:
        if s > cuts[-1] + 55 and s < y1 - 55:
            cuts.append(s)
    cuts.append(y1)
    if len(cuts) <= 2:
        return [cell]
    return [(x0, cuts[i], x1, cuts[i + 1]) for i in range(len(cuts) - 1)]


def snap_to_content(box, text_lines, images, table_zones, pno, pw, ph):
    x0, y0, x1, y1 = box
    items = []
    headline_cand = None

    for tl in text_lines:
        cx, cy = (tl["x0"] + tl["x1"]) / 2.0, (tl["y0"] + tl["y1"]) / 2.0
        if x0 <= cx <= x1 and y0 <= cy <= y1:
            if is_banner_or_masthead(tl, pw, ph, pno):
                continue
            items.append((tl["x0"], tl["y0"], tl["x1"], tl["y1"]))
            if not tl["legacy"] and tl["size"] >= 12.5:
                if headline_cand is None or tl["size"] > headline_cand[0] or (
                    tl["size"] == headline_cand[0] and tl["y0"] < headline_cand[1]
                ):
                    headline_cand = (tl["size"], tl["y0"], tl["text"])

    for im in images:
        cx, cy = (im[0] + im[2]) / 2.0, (im[1] + im[3]) / 2.0
        if x0 <= cx <= x1 and y0 <= cy <= y1:
            # Skip masthead top banner / small corner logo
            if pno == 0 and im[3] < 275:
                continue
            if pno >= 1 and im[3] < 185 and (im[2] - im[0]) > 100 and cy < 150 and len(items) == 0:
                continue
            items.append(im)

    for tz in table_zones:
        if min(tz[2], x1) - max(tz[0], x0) > 40 and min(tz[3], y1) - max(tz[1], y0) > 40:
            items.append((max(x0, tz[0]), max(y0, tz[1]), min(x1, tz[2]), min(y1, tz[3])))

    if not items:
        return None

    # Require minimum real content (at least a decent text block or image)
    ix0 = max(x0 + 1.0, min(it[0] for it in items) - 6.0)
    iy0 = max(y0 + 1.0, min(it[1] for it in items) - 6.0)
    ix1 = min(x1 - 1.0, max(it[2] for it in items) + 6.0)
    iy1 = min(y1 - 1.0, max(it[3] for it in items) + 6.0)

    # Discard masthead-only, tiny dust, or footer strips
    w, h = ix1 - ix0, iy1 - iy0
    if w < 75 or h < 45:
        return None
    if pno == 0 and iy1 < 292:
        return None
    if pno >= 1 and iy1 < 240 and w > pw * 0.45:
        return None
    if iy0 > ph - 65:
        return None
    # Skip editorial Page 2 imprint box (bottom strip)
    if pno == 1 and iy0 >= 1405 and w > pw * 0.65:
        return None

    # Ignore masthead logo cell on P3/P4 (contains very few text spans & top y < 245)
    body_in_box = sum(
        1 for tl in text_lines
        if x0 <= (tl["x0"] + tl["x1"]) / 2 <= x1 and y0 <= (tl["y0"] + tl["y1"]) / 2 <= y1
        and not is_banner_or_masthead(tl, pw, ph, pno)
    )
    if iy0 < 200 and iy1 < 255 and body_in_box <= 2:
        return None

    # Clean Marathi/English preview label (optional)
    label = ""
    if headline_cand:
        label = re.sub(r"\s+", " ", headline_cand[2]).strip()[:90]

    return {
        "x0": ix0, "y0": iy0, "x1": ix1, "y1": iy1,
        "label": label,
    }


def extract_page_articles(pg: fitz.Page, pno: int) -> list[dict]:
    pw, ph = pg.rect.width, pg.rect.height
    hlines, vlines, text_lines, images, filled_rects, stroked_rects = extract_page_primitives(pg)
    table_zones = find_table_zones(hlines, vlines, pw, ph)

    # Initial page canvas bounds (trim outer page margins + top masthead on P1 + bottom footer line)
    px0, py0, px1, py1 = 24.0, 28.0, pw - 24.0, ph - 28.0

    # Clamp bottom above main page footer rule (around y=1513.5)
    foot_candidates = [h[0] for h in hlines if (h[2] - h[1]) >= pw * 0.70 and 1475 <= h[0] <= ph - 12]
    if foot_candidates:
        py1 = min(py1, min(foot_candidates) - 2.0)

    # On Page 2, cut above publisher imprint strip (~y=1414) if full-width rule exists
    if pno == 1:
        imp_candidates = [h[0] for h in hlines if (h[2] - h[1]) >= pw * 0.70 and 1380 <= h[0] <= 1445]
        if imp_candidates:
            py1 = min(py1, min(imp_candidates) - 2.0)

    # On Page 1, masthead + date strip occupies top ~286pt
    if pno == 0:
        date_lines = [tl for tl in text_lines if "Date of Publication" in tl["text"] or "RNI No." in tl["text"]]
        if date_lines:
            py0 = max(tl["y1"] for tl in date_lines) + 4.0
        else:
            py0 = 288.0

    # On Pages 2/3/4, if NO full-height vertical sidebar rule goes up past y=170, start below masthead rule
    full_v_sidebar = any(
        (vx < pw * 0.35 and vy0 <= 120 and (vy1 - vy0) >= ph * 0.70)
        for vx, vy0, vy1 in vlines
    )
    if pno >= 1 and not full_v_sidebar:
        top_rules = [h[0] for h in hlines if (h[2] - h[1]) >= pw * 0.70 and 155 <= h[0] <= 255]
        if top_rules:
            py0 = max(top_rules) + 2.0

    # Recursively partition using drawn horizontal/vertical rules
    leaves = xy_cut((px0, py0, px1, py1), hlines, vlines, text_lines, images, table_zones)

    # For each leaf, if it holds multiple stacked unruled stories (like left sidebar briefs or P4 left col), split them
    expanded = []
    for lf in leaves:
        # Remove masthead top strip inside right-side column of P3 if masthead wasn't separated by a rule
        if pno >= 1 and lf[0] > pw * 0.20 and lf[1] < 180:
            date_y = [
                tl["y1"] for tl in text_lines
                if tl["x0"] >= lf[0] - 20 and tl["y0"] < 252
                and re.search(r"(सोमवार|मंगळवार|बुधवार|गुरुवार|शुक्रवार|शनिवार|रविवार|डिसेंबर|नोव्हेंबर|जानेवारी|२०२६|2026)", tl["text"])
            ]
            if date_y:
                lf = (lf[0], max(date_y) + 6.0, lf[2], lf[3])
        expanded.extend(split_stacked_articles(lf, text_lines, images, table_zones, pno, pw, ph))

    # Snap tightly to content & filter junk
    articles = []
    for box in expanded:
        snapped = snap_to_content(box, text_lines, images, table_zones, pno, pw, ph)
        if snapped:
            articles.append(snapped)

    # Sort reading order: sidebar/top-left first, then main top-to-bottom, left-to-right
    articles.sort(key=lambda a: (round(a["y0"] / 30), a["x0"]))

    # Convert to clean normalized percentages
    result = []
    for idx, a in enumerate(articles, 1):
        result.append({
            "id": f"p{pno + 1}-a{idx}",
            "x": round(a["x0"] / pw * 100.0, 2),
            "y": round(a["y0"] / ph * 100.0, 2),
            "w": round((a["x1"] - a["x0"]) / pw * 100.0, 2),
            "h": round((a["y1"] - a["y0"]) / ph * 100.0, 2),
            "label": a["label"],
        })
    return result


def process_pdf(pdf_path: Path, force: bool = False, debug_out: Path | None = None):
    meta = parse_edition_date(pdf_path.name)
    out_file = OUT_DIR / f"{meta['key']}.json"
    if out_file.exists() and not force and debug_out is None:
        return meta["key"], 0, "skipped"

    doc = fitz.open(pdf_path)
    pages_data = {}
    total_boxes = 0
    for pno in range(len(doc)):
        pg = doc[pno]
        boxes = extract_page_articles(pg, pno)
        pages_data[str(pno + 1)] = boxes
        total_boxes += len(boxes)

        if debug_out is not None:
            pw, ph = pg.rect.width, pg.rect.height
            shape = pg.new_shape()
            for idx, b in enumerate(boxes, 1):
                r = fitz.Rect(
                    b["x"] / 100.0 * pw,
                    b["y"] / 100.0 * ph,
                    (b["x"] + b["w"]) / 100.0 * pw,
                    (b["y"] + b["h"]) / 100.0 * ph,
                )
                shape.draw_rect(r)
                shape.finish(color=(0.85, 0.05, 0.05), fill=(0.9, 0.1, 0.1), fill_opacity=0.06, width=2.5)
                shape.insert_text((r.x0 + 6, r.y0 + 22), f"#{idx}", fontsize=20, color=(0.8, 0.0, 0.0))
            shape.commit()
            pix = pg.get_pixmap(dpi=85, alpha=False)
            debug_out.mkdir(parents=True, exist_ok=True)
            pix.save(debug_out / f"{meta['key']}_p{pno + 1}.png")

    doc.close()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "edition": meta["key"],
        "dateEn": meta["dateEn"],
        "dateMr": meta["dateMr"],
        "editionEn": meta["editionEn"],
        "editionMr": meta["editionMr"],
        "pageCount": len(pages_data),
        "pages": pages_data,
    }
    out_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return meta["key"], total_boxes, "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="Regenerate all edition layout JSONs")
    ap.add_argument("--debug", type=str, default=None, help="Edition key (e.g. 24-12-2026) to render overlay PNGs")
    ap.add_argument("--debug-dir", type=str, default=None, help="Directory for debug PNG overlays")
    args = ap.parse_args()

    pdfs = sorted(ARCHIVE_DIR.glob("*-VISHWADARPAN.pdf"))
    if not pdfs:
        print("No PDFs found in", ARCHIVE_DIR)
        sys.exit(0)

    debug_dir = Path(args.debug_dir) if args.debug_dir else (ROOT / "scratch_debug_layouts")
    done = 0
    for p in pdfs:
        meta = parse_edition_date(p.name)
        is_dbg = args.debug is not None and meta["key"] == args.debug
        if args.debug is not None and not is_dbg:
            continue
        key, count, status = process_pdf(p, force=args.force or is_dbg, debug_out=debug_dir if is_dbg else None)
        print(f"[{status}] {key}: {count} clickable article boxes")
        done += 1
    print(f"Processed {done} edition(s) -> {OUT_DIR}")


if __name__ == "__main__":
    main()
