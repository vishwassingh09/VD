"""
Convert a Color Newspaper PDF (e.g., Vishwa Darpan exported from InDesign) into
a true 1-channel Full Black & White (DeviceGray / 100% K) print-ready PDF:
  - Rewrites vector text & rules/headlines in color to solid 100% Black (0 g / 0 G),
    while preserving reversed white text (1 g) and light box shading tints.
  - Protects text/background contrast inside shaded boxes using spatial overlap checks.
  - Converts embedded images to 1-channel DeviceGray with newsprint-optimized
    tone curves, shadow/highlight anchoring, logo sharpening, and watermark protection.
  - Forces page/form transparency groups to /DeviceGray so zero C/M/Y ink remains.
"""

from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path
from typing import Any

import cv2
import numpy as np
import pikepdf
import pymupdf
from PIL import Image


def clamp01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def rgb_luminance(r: float, g: float, b: float) -> float:
    return 0.299 * r + 0.587 * g + 0.114 * b


def rgb_saturation(r: float, g: float, b: float) -> float:
    return max(r, g, b) - min(r, g, b)


def cmyk_to_rgb(c: float, m: float, y: float, k: float) -> tuple[float, float, float]:
    c, m, y, k = clamp01(c), clamp01(m), clamp01(y), clamp01(k)
    r = (1.0 - c) * (1.0 - k)
    g = (1.0 - m) * (1.0 - k)
    b = (1.0 - y) * (1.0 - k)
    return (r, g, b)


def resolve_colorspace_info(cs_obj: Any) -> tuple[str, int, Any]:
    """Return (kind, num_components, detail) for a PDF ColorSpace object."""
    if isinstance(cs_obj, pikepdf.Name):
        name = str(cs_obj)
        if name in ("/DeviceGray", "/G"):
            return ("GRAY", 1, None)
        if name in ("/DeviceRGB", "/RGB"):
            return ("RGB", 3, None)
        if name in ("/DeviceCMYK", "/CMYK"):
            return ("CMYK", 4, None)
        if name == "/Pattern":
            return ("PATTERN", 0, None)
        return ("UNKNOWN", 3, name)

    if isinstance(cs_obj, pikepdf.Array) and len(cs_obj) > 0:
        head = str(cs_obj[0])
        if head == "/ICCBased" and len(cs_obj) >= 2:
            n = int(cs_obj[1].get("/N", 3))
            if n == 1:
                return ("GRAY", 1, None)
            if n == 4:
                return ("CMYK", 4, None)
            return ("RGB", n, None)
        if head == "/CalGray":
            return ("GRAY", 1, None)
        if head == "/CalRGB":
            return ("RGB", 3, None)
        if head == "/Lab":
            return ("LAB", 3, None)
        if head == "/Separation" and len(cs_obj) >= 3:
            sep_name = str(cs_obj[1])
            alt = resolve_colorspace_info(cs_obj[2])
            return ("SEPARATION", 1, (sep_name, alt))
        if head == "/DeviceN" and len(cs_obj) >= 3:
            names = [str(x) for x in cs_obj[1]]
            return ("DEVICEN", len(names), names)
        if head == "/Indexed" and len(cs_obj) >= 2:
            return ("INDEXED", 1, cs_obj)
        if head == "/Pattern":
            return ("PATTERN", 0, None)

    return ("UNKNOWN", 3, None)


def color_values_to_rgb(
    cs_info: tuple[str, int, Any], operands: list[Any]
) -> tuple[float, float, float] | None:
    """Convert numeric PDF color operands under cs_info into sRGB (0..1)."""
    kind, _, detail = cs_info
    nums: list[float] = []
    for op in operands:
        if isinstance(op, (int, float)) or type(op).__name__ == "Decimal":
            nums.append(float(op))

    if kind == "GRAY" and len(nums) >= 1:
        g = clamp01(nums[0])
        return (g, g, g)
    if kind == "RGB" and len(nums) >= 3:
        return (clamp01(nums[0]), clamp01(nums[1]), clamp01(nums[2]))
    if kind == "CMYK" and len(nums) >= 4:
        return cmyk_to_rgb(nums[0], nums[1], nums[2], nums[3])
    if kind == "SEPARATION" and len(nums) >= 1:
        tint = clamp01(nums[0])
        sep_name, _ = detail
        if sep_name in ("/Black", "/All"):
            v = 1.0 - tint
            return (v, v, v)
        if sep_name == "/None":
            return (1.0, 1.0, 1.0)
        # Fallback for colored spot ink: treat non-zero tint as dark enough to darken
        v = 1.0 - 0.7 * tint
        return (v, v, v)
    if kind == "DEVICEN" and len(nums) >= 1:
        # Approximate total ink density
        ink = min(1.0, sum(clamp01(x) for x in nums))
        v = 1.0 - ink
        return (v, v, v)
    if kind == "LAB" and len(nums) >= 1:
        l_norm = clamp01(nums[0] / 100.0)
        return (l_norm, l_norm, l_norm)
    return None


def compute_page_box_constraints(page: pymupdf.Page) -> dict[tuple[int, int, int], str]:
    """
    Detect filled rectangles on a page and check whether enclosed text is white
    (reversed out) or dark, returning color->'dark'|'light' hints for medium fills.
    """
    hints: dict[tuple[int, int, int], str] = {}
    td = page.get_text("dict")
    text_spans: list[tuple[pymupdf.Rect, float]] = []
    for b in td.get("blocks", []):
        if b.get("type") != 0:
            continue
        for line in b.get("lines", []):
            for s in line.get("spans", []):
                if not s.get("text", "").strip():
                    continue
                c = s["color"]
                r = ((c >> 16) & 255) / 255.0
                g = ((c >> 8) & 255) / 255.0
                bl = (c & 255) / 255.0
                lum = rgb_luminance(r, g, bl)
                text_spans.append((pymupdf.Rect(s["bbox"]), lum))

    for d in page.get_drawings():
        fill = d.get("fill")
        if not fill or len(fill) < 3:
            continue
        rect = pymupdf.Rect(d["rect"])
        if rect.width < 25 or rect.height < 12:
            continue
        key = (round(fill[0] * 255), round(fill[1] * 255), round(fill[2] * 255))
        has_white = False
        has_dark = False
        for s_rect, s_lum in text_spans:
            # Check center of text span falls inside the filled drawing rect
            cx = 0.5 * (s_rect.x0 + s_rect.x1)
            cy = 0.5 * (s_rect.y0 + s_rect.y1)
            if rect.contains(pymupdf.Point(cx, cy)):
                if s_lum >= 0.85:
                    has_white = True
                elif s_lum < 0.60:
                    has_dark = True
        if has_white and not has_dark:
            hints[key] = "dark"
        elif has_dark and not has_white:
            # Only classify as light-box hint if it's a single rectangular fill (not masthead)
            if len(d.get("items", [])) <= 4:
                hints.setdefault(key, "light")
    return hints


def map_text_gray(rgb: tuple[float, float, float]) -> float:
    r, g, b = rgb
    lum = rgb_luminance(r, g, b)
    sat = rgb_saturation(r, g, b)
    if lum >= 0.85:
        return 1.0  # Keep white / reversed text pure white
    if sat <= 0.10 and lum >= 0.68:
        return round(lum, 3)  # Preserve intentional light gray watermark text
    return 0.0  # Force all colored & dark text to 100% solid Black


def map_stroke_gray(rgb: tuple[float, float, float]) -> float:
    r, g, b = rgb
    lum = rgb_luminance(r, g, b)
    sat = rgb_saturation(r, g, b)
    if lum >= 0.92:
        return 1.0  # White stroke
    if sat <= 0.10 and lum >= 0.65:
        return round(lum, 3)  # Neutral light-gray hairline
    return 0.0  # Force all colored rules/borders to 100% solid Black


def map_shape_gray(
    rgb: tuple[float, float, float],
    box_hints: dict[tuple[int, int, int], str] | None = None,
) -> float:
    r, g, b = rgb
    lum = rgb_luminance(r, g, b)
    sat = rgb_saturation(r, g, b)

    if lum >= 0.985:
        return 1.0  # Pure white

    # Very light shaded boxes (e.g. VD_Cream [1, 0.984, 0.799], VD_GrayBox [0.903, 0.907, 0.91])
    if lum >= 0.80:
        if sat > 0.10 and lum > 0.92:
            return 0.91  # 9% black tint so cream/yellow boxes stay visible on newsprint
        return round(min(lum, 0.92), 3)

    # Medium-light shaded colors (0.60 <= lum < 0.80): preserve contrast for enclosed text
    if lum >= 0.60:
        if box_hints:
            key = (round(r * 255), round(g * 255), round(b * 255))
            hint = box_hints.get(key)
            if hint == "dark":
                return 0.0
            if hint == "light":
                return 0.85
        return 0.85 if sat > 0.15 else round(lum, 3)

    # Dark or rich saturated fills (mastheads, banner bars, header pills): solid 100% Black
    if box_hints and lum >= 0.35:
        key = (round(r * 255), round(g * 255), round(b * 255))
        if box_hints.get(key) == "light":
            return 0.85
    return 0.0


def rewrite_content_stream(
    pdf: pikepdf.Pdf,
    stream_owner: Any,
    resources: Any,
    box_hints: dict[tuple[int, int, int], str],
    stats: dict[str, int],
    parent_cs_map: dict[str, tuple[str, int, Any]] | None = None,
) -> dict[str, tuple[str, int, Any]]:
    """Parse and rewrite all color operators in a Page or Form XObject content stream."""
    cs_map: dict[str, tuple[str, int, Any]] = dict(parent_cs_map or {})
    if resources and "/ColorSpace" in resources:
        for k, v in resources["/ColorSpace"].items():
            cs_map[str(k)] = resolve_colorspace_info(v)

    instructions = list(pikepdf.parse_content_stream(stream_owner))
    new_instructions: list[tuple[list[Any], pikepdf.Operator]] = []

    default_state = {
        "cs_fill": ("GRAY", 1, None),
        "cs_stroke": ("GRAY", 1, None),
        "fill_rgb": (0.0, 0.0, 0.0),
        "stroke_rgb": (0.0, 0.0, 0.0),
        "emitted_fill_gray": 0.0,
        "emitted_stroke_gray": 0.0,
    }
    state = dict(default_state)
    state_stack: list[dict[str, Any]] = []
    in_text = False

    def current_target_fill() -> float:
        rgb = state["fill_rgb"]
        return map_text_gray(rgb) if in_text else map_shape_gray(rgb, box_hints)

    for operands, operator in instructions:
        op = str(operator)

        if op == "q":
            state_stack.append(dict(state))
            new_instructions.append((operands, operator))
            continue

        if op == "Q":
            if state_stack:
                state = state_stack.pop()
            new_instructions.append((operands, operator))
            continue

        if op == "BT":
            in_text = True
            new_instructions.append((operands, operator))
            target = map_text_gray(state["fill_rgb"])
            if abs(target - state["emitted_fill_gray"]) > 1e-4:
                new_instructions.append(([target], pikepdf.Operator("g")))
                state["emitted_fill_gray"] = target
            continue

        if op == "ET":
            in_text = False
            new_instructions.append((operands, operator))
            target = map_shape_gray(state["fill_rgb"], box_hints)
            if abs(target - state["emitted_fill_gray"]) > 1e-4:
                new_instructions.append(([target], pikepdf.Operator("g")))
                state["emitted_fill_gray"] = target
            continue

        # Fill ColorSpace selector
        if op == "cs" and operands:
            cs_name = str(operands[0])
            state["cs_fill"] = cs_map.get(cs_name, resolve_colorspace_info(operands[0]))
            if state["cs_fill"][0] == "PATTERN":
                new_instructions.append((operands, operator))
            # Otherwise drop cs; DeviceGray will be set directly via `g`
            continue

        # Stroke ColorSpace selector
        if op == "CS" and operands:
            cs_name = str(operands[0])
            state["cs_stroke"] = cs_map.get(cs_name, resolve_colorspace_info(operands[0]))
            if state["cs_stroke"][0] == "PATTERN":
                new_instructions.append((operands, operator))
            continue

        # Fill Color operators
        if op in ("g", "rg", "k", "sc", "scn"):
            if op == "g":
                cs_info = ("GRAY", 1, None)
            elif op == "rg":
                cs_info = ("RGB", 3, None)
            elif op == "k":
                cs_info = ("CMYK", 4, None)
            else:
                cs_info = state["cs_fill"]

            if cs_info[0] == "PATTERN":
                new_instructions.append((operands, operator))
                continue

            rgb = color_values_to_rgb(cs_info, operands)
            if rgb is not None:
                state["fill_rgb"] = rgb
                target = current_target_fill()
                state["emitted_fill_gray"] = target
                new_instructions.append(([target], pikepdf.Operator("g")))
                stats["fill_ops_converted"] += 1
                if rgb_saturation(*rgb) > 0.05 and target == 0.0:
                    stats["color_to_pure_black"] += 1
                continue

        # Stroke Color operators
        if op in ("G", "RG", "K", "SC", "SCN"):
            if op == "G":
                cs_info = ("GRAY", 1, None)
            elif op == "RG":
                cs_info = ("RGB", 3, None)
            elif op == "K":
                cs_info = ("CMYK", 4, None)
            else:
                cs_info = state["cs_stroke"]

            if cs_info[0] == "PATTERN":
                new_instructions.append((operands, operator))
                continue

            rgb = color_values_to_rgb(cs_info, operands)
            if rgb is not None:
                state["stroke_rgb"] = rgb
                target = map_stroke_gray(rgb)
                state["emitted_stroke_gray"] = target
                new_instructions.append(([target], pikepdf.Operator("G")))
                stats["stroke_ops_converted"] += 1
                continue

        new_instructions.append((operands, operator))

    stream_bytes = pikepdf.unparse_content_stream(new_instructions)
    if isinstance(stream_owner, pikepdf.Page):
        stream_owner.obj["/Contents"] = pdf.make_stream(stream_bytes)
    else:
        stream_owner.write(stream_bytes)

    # Ensure transparency group (if any) blends in DeviceGray
    target_dict = stream_owner.obj if isinstance(stream_owner, pikepdf.Page) else stream_owner
    if "/Group" in target_dict:
        grp = target_dict["/Group"]
        if "/CS" in grp:
            grp["/CS"] = pikepdf.Name("/DeviceGray")

    # Prune ColorSpace entries no longer referenced by any cs/CS operator
    if resources and "/ColorSpace" in resources:
        kept_cs = {
            str(ops[0])
            for ops, op_obj in new_instructions
            if str(op_obj) in ("cs", "CS") and ops
        }
        cs_dict = resources["/ColorSpace"]
        for key in list(cs_dict.keys()):
            if str(key) not in kept_cs:
                del cs_dict[key]
        if len(cs_dict) == 0:
            del resources["/ColorSpace"]
    return cs_map


def enhance_image_for_newsprint(
    rgb_or_gray: np.ndarray, is_soft_bg: bool = False
) -> tuple[np.ndarray, str]:
    """
    Convert an image array (RGB or Grayscale) to a newsprint-optimized 8-bit
    grayscale array, returning (gray_u8, classification_tag).
    """
    if rgb_or_gray.ndim == 2:
        gray = rgb_or_gray.astype(np.uint8)
    elif rgb_or_gray.shape[2] == 1:
        gray = rgb_or_gray[:, :, 0].astype(np.uint8)
    else:
        # Perceptual lightness via CIE Lab L* (better separation for saturated reds/blues)
        rgb = rgb_or_gray[:, :, :3].astype(np.uint8)
        lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)
        l_chan = lab[:, :, 0].astype(np.float32)
        # Blend slightly with Rec.601 luma so natural tones stay familiar
        luma = (
            0.299 * rgb[:, :, 0].astype(np.float32)
            + 0.587 * rgb[:, :, 1].astype(np.float32)
            + 0.114 * rgb[:, :, 2].astype(np.float32)
        )
        gray = np.clip(0.55 * l_chan + 0.45 * luma, 0, 255).astype(np.uint8)

    std = float(gray.std())
    mean = float(gray.mean())
    pct_white = float((gray >= 242).mean())

    # 1. Soft background / watermark (e.g., header_bokeh_soft.jpg behind masthead)
    if is_soft_bg or std < 24.0:
        # Keep soft and light so overlaid black masthead text stays crisp
        f = gray.astype(np.float32)
        f = 255.0 - (255.0 - f) * 0.72
        return np.clip(f, 0, 255).astype(np.uint8), "soft_bg"

    # 2. White-background logo / graphic (e.g., Crystal/FMC logo, "16" badge)
    if pct_white >= 0.52:
        p_dark = float(np.percentile(gray, 1.5))
        f = gray.astype(np.float32)
        # Keep pure paper background clean white
        bg_mask = f >= 240.0
        # Stretch colored/dark strokes strongly toward crisp black
        denom = max(30.0, 240.0 - p_dark)
        norm = np.clip((f - p_dark) / denom, 0.0, 1.0)
        # Gamma > 1 darkens colored logo strokes (red/blue) without darkening white
        boosted = np.power(norm, 1.45) * 240.0
        out = np.where(bg_mask, 255.0, boosted)
        out_u8 = np.clip(out, 0, 255).astype(np.uint8)
        # Subtle sharpening for crisp logo edges
        blur = cv2.GaussianBlur(out_u8, (0, 0), 0.9)
        sharp = cv2.addWeighted(out_u8, 1.35, blur, -0.35, 0)
        return np.clip(sharp, 0, 255).astype(np.uint8), "logo_graphic"

    # 3. Regular news photo
    f = gray.astype(np.float32)
    p_low = float(np.percentile(f, 1.5))
    p_high = float(np.percentile(f, 98.8))

    # Avoid over-stretching flat dark/bright extremes
    in_black = min(p_low, 48.0) if p_low > 12.0 else p_low * 0.7
    in_white = max(p_high, 195.0) if p_high < 245.0 else p_high
    span = max(40.0, in_white - in_black)

    # Map shadows to ~8 (rich newsprint black without full shadow plugging) and highlights to ~250
    norm = np.clip((f - in_black) / span, 0.0, 1.0)

    if mean < 70.0:
        # Dark-stage photo (e.g., dancer on black backdrop): lift midtones so details don't plug
        toned = np.power(norm, 0.76)
        tag = "photo_dark_lift"
    else:
        # Standard/pale news photo: gentle S-curve + slight shadow anchor for newsprint punch
        # First slight gamma adjustment if photo is overall bright/washed
        gamma = 1.08 if mean > 140.0 else 0.98
        g_norm = np.power(norm, gamma)
        # Smooth S-curve: x - k * sin(2*pi*x)/(2*pi)
        toned = np.clip(g_norm - 0.14 * np.sin(2.0 * np.pi * g_norm) / (2.0 * np.pi) * 2.2, 0.0, 1.0)
        tag = "photo_standard"

    out_f = 6.0 + toned * 244.0  # Range [6 .. 250]
    out_u8 = np.clip(out_f, 0, 255).astype(np.uint8)

    # Subtle local contrast (20% blend of gentle CLAHE) so faces & clothing pop on newsprint
    clahe = cv2.createCLAHE(clipLimit=1.25, tileGridSize=(8, 8))
    clahe_u8 = clahe.apply(out_u8)
    blended = cv2.addWeighted(out_u8, 0.80, clahe_u8, 0.20, 0)

    # Newsprint unsharp mask to counter halftone softening
    blur = cv2.GaussianBlur(blended, (0, 0), 1.1)
    sharp = cv2.addWeighted(blended, 1.45, blur, -0.45, 0)
    return np.clip(sharp, 0, 255).astype(np.uint8), tag


def find_soft_alpha_image_xrefs(pdf: pikepdf.Pdf) -> set[int]:
    """Identify image xrefs drawn under low opacity (ca < 0.5) such as header watermarks."""
    soft_xrefs: set[int] = set()

    def scan_stream_for_soft_forms(owner: Any, res: Any, inherited_alpha: float = 1.0) -> None:
        if not res:
            return
        extgs = res.get("/ExtGState", {})
        xobjs = res.get("/XObject", {})
        alpha_stack: list[float] = []
        cur_alpha = inherited_alpha
        for operands, operator in pikepdf.parse_content_stream(owner):
            op = str(operator)
            if op == "q":
                alpha_stack.append(cur_alpha)
            elif op == "Q":
                if alpha_stack:
                    cur_alpha = alpha_stack.pop()
            elif op == "gs" and operands:
                gs_obj = extgs.get(operands[0])
                if gs_obj and "/ca" in gs_obj:
                    cur_alpha = min(cur_alpha, float(gs_obj["/ca"]))
            elif op == "Do" and operands:
                xo = xobjs.get(operands[0])
                if xo is None:
                    continue
                subtype = xo.get("/Subtype")
                if subtype == pikepdf.Name("/Image"):
                    if cur_alpha < 0.5:
                        soft_xrefs.add(xo.objgen[0])
                elif subtype == pikepdf.Name("/Form"):
                    scan_stream_for_soft_forms(xo, xo.get("/Resources"), cur_alpha)

    for page in pdf.pages:
        scan_stream_for_soft_forms(page, page.get("/Resources"), 1.0)
    return soft_xrefs


def convert_pdf_to_bw_print(input_pdf: Path, output_pdf: Path) -> dict[str, Any]:
    doc_meta = pymupdf.open(str(input_pdf))
    page_hints: list[dict[tuple[int, int, int], str]] = [
        compute_page_box_constraints(p) for p in doc_meta
    ]

    # Collect image xrefs and SMask xrefs via PyMuPDF
    smask_xrefs: set[int] = set()
    image_xrefs: set[int] = set()
    for page in doc_meta:
        for img in page.get_images(full=True):
            xref, smask = img[0], img[1]
            image_xrefs.add(xref)
            if smask:
                smask_xrefs.add(smask)

    with pikepdf.open(str(input_pdf)) as pdf:
        soft_xrefs = find_soft_alpha_image_xrefs(pdf)

        stats: dict[str, Any] = {
            "pages": len(pdf.pages),
            "fill_ops_converted": 0,
            "stroke_ops_converted": 0,
            "color_to_pure_black": 0,
            "images_processed": 0,
            "image_tags": {},
        }

        # 1. Process all embedded images into 1-channel DeviceGray newsprint JPEGs
        for xref in sorted(image_xrefs):
            if xref in smask_xrefs:
                continue
            pix = pymupdf.Pixmap(doc_meta, xref)
            if pix.n > 3 or pix.colorspace not in (pymupdf.csRGB, pymupdf.csGRAY):
                pix = pymupdf.Pixmap(pymupdf.csRGB, pix)

            arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.h, pix.w, pix.n)
            gray_u8, tag = enhance_image_for_newsprint(arr, is_soft_bg=(xref in soft_xrefs))

            buf = io.BytesIO()
            Image.fromarray(gray_u8, mode="L").save(
                buf, format="JPEG", quality=92, optimize=True
            )
            jpg_bytes = buf.getvalue()

            obj = pdf.get_object((xref, 0))
            obj.write(jpg_bytes, filter=pikepdf.Name("/DCTDecode"))
            obj["/Width"] = pix.w
            obj["/Height"] = pix.h
            obj["/ColorSpace"] = pikepdf.Name("/DeviceGray")
            obj["/BitsPerComponent"] = 8
            for stale_key in ("/DecodeParms", "/Decode", "/Intent"):
                if stale_key in obj:
                    del obj[stale_key]

            stats["images_processed"] += 1
            stats["image_tags"][tag] = stats["image_tags"].get(tag, 0) + 1

        # 2. Rewrite vector color operators in Pages and nested Form XObjects
        visited_forms: set[tuple[int, int]] = set()

        def process_form_xobjects(
            res: Any,
            hints: dict[tuple[int, int, int], str],
            parent_cs_map: dict[str, tuple[str, int, Any]],
        ) -> None:
            if not res or "/XObject" not in res:
                return
            for _, xo in res["/XObject"].items():
                if xo.get("/Subtype") == pikepdf.Name("/Form"):
                    og = xo.objgen
                    if og in visited_forms:
                        continue
                    visited_forms.add(og)
                    xo_res = xo.get("/Resources")
                    xo_cs_map = rewrite_content_stream(
                        pdf, xo, xo_res, hints, stats, parent_cs_map
                    )
                    process_form_xobjects(xo_res, hints, xo_cs_map)

        for idx, page in enumerate(pdf.pages):
            res = page.get("/Resources")
            hints = page_hints[idx]
            page_cs_map = rewrite_content_stream(pdf, page, res, hints, stats)
            process_form_xobjects(res, hints, page_cs_map)

        # Remove color OutputIntents if present so PDF reports clean Grayscale
        if "/OutputIntents" in pdf.Root:
            del pdf.Root["/OutputIntents"]

        output_pdf.parent.mkdir(parents=True, exist_ok=True)
        pdf.save(str(output_pdf))

    doc_meta.close()
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Convert a Color Newspaper PDF into a full 100% Black & White print PDF."
    )
    parser.add_argument("input_pdf", type=Path, help="Path to source Color PDF")
    parser.add_argument(
        "output_pdf",
        type=Path,
        nargs="?",
        help="Output B&W PDF path (defaults to <name>_BW_PRINT.pdf beside input)",
    )
    args = parser.parse_args()

    in_path: Path = args.input_pdf
    if not in_path.exists():
        print(f"Error: Input file not found: {in_path}", file=sys.stderr)
        return 1

    out_path = args.output_pdf or in_path.with_name(f"{in_path.stem}_BW_PRINT.pdf")
    stats = convert_pdf_to_bw_print(in_path, out_path)
    print(f"Saved B&W print PDF: {out_path}")
    print(f"Stats: {stats}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
