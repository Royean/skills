#!/usr/bin/env python3
"""Deterministic series cover compositor for pathology-animation (3:4 and 16:9).

Matches the approved dark-slate medical-atlas series look (#0b1922, seamless 4-edge
feathered hero anatomy art, mint eyebrow, two-tone Songti SC Bold headline, and
Hiragino Sans GB bottom guide line) without requiring Chromium or Remotion.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Sequence

import numpy as np
from PIL import Image, ImageDraw, ImageFont

BG_RGB = (11, 25, 34)
EYEBROW_RGB = (167, 223, 205)  # #a7dfcd
IVORY_RGB = (243, 236, 224)    # #f3ece0
CORAL_RGB = (246, 176, 143)    # #f6b08f

SONGTI_SPEC = (
    "/System/Library/Fonts/Supplemental/Songti.ttc",
    ("Songti SC", "Bold"),
    1,
)

SANS_SPEC = (
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    ("Hiragino Sans GB", "W6"),
    2,
)


def load_font(spec: tuple[str, tuple[str, str], int], size: int) -> ImageFont.FreeTypeFont:
    path, wanted_name, fallback_idx = spec
    if Path(path).exists():
        for i in range(16):
            try:
                f = ImageFont.truetype(path, size=size, index=i)
            except OSError:
                break
            if f.getname() == wanted_name:
                return f
        try:
            return ImageFont.truetype(path, size=size, index=fallback_idx)
        except OSError:
            pass
    windows_fonts = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    windows_candidates = ("simsun.ttc", "msyhbd.ttc") if spec == SONGTI_SPEC else ("msyhbd.ttc", "simhei.ttf")
    alternatives = (
        *(windows_fonts / filename for filename in windows_candidates),
        Path("/System/Library/Fonts/STHeiti Medium.ttc"),
        Path("/System/Library/Fonts/Supplemental/Arial Unicode.ttf"),
    )
    for alt in alternatives:
        if Path(alt).exists():
            return ImageFont.truetype(str(alt), size=size)
    raise FileNotFoundError(f"No usable CJK font found for {spec}")


def fit_font(
    draw: ImageDraw.ImageDraw,
    spec: tuple[str, tuple[str, str], int],
    text: str,
    max_width: int,
    start_size: int,
    min_size: int = 28,
) -> ImageFont.FreeTypeFont:
    for size in range(start_size, min_size - 1, -2):
        font = load_font(spec, size)
        bbox = draw.textbbox((0, 0), text, font=font)
        if (bbox[2] - bbox[0]) <= max_width:
            return font
    return load_font(spec, min_size)


def make_feathered_art(art: Image.Image, box_w: int, box_h: int, feather_ratio: float = 0.14) -> Image.Image:
    """Resize hero art to fit inside (box_w, box_h) and feather all 4 edges smoothly."""
    src = art.convert("RGB")
    scale = min(box_w / src.width, box_h / src.height)
    new_w = max(1, round(src.width * scale))
    new_h = max(1, round(src.height * scale))
    resized = src.resize((new_w, new_h), Image.Resampling.LANCZOS)

    # Smooth cosine edge alpha ramp on all 4 sides so artwork melts into #0b1922.
    fx = max(16, int(new_w * feather_ratio))
    fy = max(16, int(new_h * feather_ratio))

    ax = np.ones(new_w, dtype=np.float32)
    ay = np.ones(new_h, dtype=np.float32)
    ramp_x = 0.5 * (1.0 - np.cos(np.linspace(0.0, np.pi, fx, dtype=np.float32)))
    ramp_y = 0.5 * (1.0 - np.cos(np.linspace(0.0, np.pi, fy, dtype=np.float32)))
    ax[:fx] = ramp_x
    ax[-fx:] = ramp_x[::-1]
    ay[:fy] = ramp_y
    ay[-fy:] = ramp_y[::-1]

    alpha = np.clip(np.outer(ay, ax) * 255.0, 0, 255).astype(np.uint8)
    rgba = resized.convert("RGBA")
    rgba.putalpha(Image.fromarray(alpha, mode="L"))
    return rgba


def render_3x4(
    art_path: Path,
    eyebrow: str,
    line1: str,
    line2: str,
    subtitle: str,
    out_path: Path,
) -> None:
    w, h = 1080, 1440
    left_x = 107
    max_text_w = 871  # keeps right margin symmetric (~102 px)

    canvas = Image.new("RGBA", (w, h), BG_RGB + (255,))
    art = Image.open(art_path)
    feathered = make_feathered_art(art, 960, 640, feather_ratio=0.14)
    art_x = 60 + (960 - feathered.width) // 2
    art_y = 397 + (640 - feathered.height) // 2
    canvas.alpha_composite(feathered, (art_x, art_y))

    draw = ImageDraw.Draw(canvas)
    f_eyebrow = fit_font(draw, SANS_SPEC, eyebrow, max_text_w, 33, 24)
    f_line1 = fit_font(draw, SONGTI_SPEC, line1, max_text_w, 90, 56)
    f_line2 = fit_font(draw, SONGTI_SPEC, line2, max_text_w, 90, 52)
    f_sub = fit_font(draw, SANS_SPEC, subtitle, max_text_w, 41, 28)

    draw.text((left_x, 78), eyebrow, font=f_eyebrow, fill=EYEBROW_RGB)
    draw.text((left_x, 204), line1, font=f_line1, fill=IVORY_RGB)
    draw.text((left_x, 314), line2, font=f_line2, fill=CORAL_RGB)
    draw.text((left_x, 1120), subtitle, font=f_sub, fill=IVORY_RGB)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(out_path, format="PNG", optimize=True)


def render_16x9(
    art_path: Path,
    eyebrow: str,
    line1: str,
    line2: str,
    subtitle: str,
    out_path: Path,
) -> None:
    """Render 1920x1080 Bilibili cover with all text and focal art inside 4:3 safe zone (x=240..1680)."""
    w, h = 1920, 1080
    safe_left = 276
    text_max_w = 650

    canvas = Image.new("RGBA", (w, h), BG_RGB + (255,))
    art = Image.open(art_path)
    feathered = make_feathered_art(art, 760, 760, feather_ratio=0.14)
    # Place hero art cleanly on the right side of the 4:3 safe zone (x=910..1670)
    art_x = 910 + (760 - feathered.width) // 2
    art_y = (h - feathered.height) // 2
    canvas.alpha_composite(feathered, (art_x, art_y))

    draw = ImageDraw.Draw(canvas)
    f_eyebrow = fit_font(draw, SANS_SPEC, eyebrow, text_max_w, 32, 22)
    f_line1 = fit_font(draw, SONGTI_SPEC, line1, text_max_w, 92, 54)
    f_line2 = fit_font(draw, SONGTI_SPEC, line2, text_max_w, 72, 44)
    f_sub = fit_font(draw, SANS_SPEC, subtitle, text_max_w, 36, 24)

    draw.text((safe_left, 235), eyebrow, font=f_eyebrow, fill=EYEBROW_RGB)
    draw.text((safe_left, 345), line1, font=f_line1, fill=IVORY_RGB)
    draw.text((safe_left, 465), line2, font=f_line2, fill=CORAL_RGB)
    draw.text((safe_left, 695), subtitle, font=f_sub, fill=IVORY_RGB)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(out_path, format="PNG", optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Composite pathology-animation series covers.")
    parser.add_argument("--art", required=True, type=Path, help="Path to clean medical illustration artwork (no text/labels).")
    parser.add_argument("--eyebrow", required=True, help="Top mint eyebrow, e.g. '痛风  /  机制图解'.")
    parser.add_argument("--line1", required=True, help="Headline line 1 in ivory, e.g. '痛风发作时'.")
    parser.add_argument("--line2", required=True, help="Headline line 2 in coral, e.g. '大脚趾关节里发生了什么？'.")
    parser.add_argument("--subtitle", required=True, help="Bottom guide sentence in ivory.")
    parser.add_argument("--out-3x4", type=Path, help="Output path for 1080x1440 (Xiaohongshu/Douyin) cover PNG.")
    parser.add_argument("--out-16x9", type=Path, help="Output path for 1920x1080 (Bilibili) cover PNG.")
    args = parser.parse_args()

    if not args.out_3x4 and not args.out_16x9:
        parser.error("Provide at least one of --out-3x4 or --out-16x9.")

    if args.out_3x4:
        render_3x4(args.art, args.eyebrow, args.line1, args.line2, args.subtitle, args.out_3x4)
        print(f"Wrote 3:4 cover: {args.out_3x4}")
    if args.out_16x9:
        render_16x9(args.art, args.eyebrow, args.line1, args.line2, args.subtitle, args.out_16x9)
        print(f"Wrote 16:9 cover: {args.out_16x9}")


if __name__ == "__main__":
    main()
