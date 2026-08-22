#!/usr/bin/env python3
"""Stack an original and styled image with a soft vertical transition."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from PIL import Image, ImageColor, ImageOps


RATIO_RE = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*[:x/]\s*(\d+(?:\.\d+)?)\s*$")


def parse_ratio(value: str) -> tuple[float, float]:
    match = RATIO_RE.match(value)
    if not match:
        raise argparse.ArgumentTypeError("ratio must look like W:H, for example 3:4")
    width, height = (float(part) for part in match.groups())
    if width <= 0 or height <= 0:
        raise argparse.ArgumentTypeError("ratio values must be positive")
    return width, height


def place(image: Image.Image, size: tuple[int, int], fit: str, background: str) -> Image.Image:
    image = ImageOps.exif_transpose(image).convert("RGB")
    if fit == "cover":
        return ImageOps.fit(image, size, method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))

    contained = ImageOps.contain(image, size, method=Image.Resampling.LANCZOS)
    panel = Image.new("RGB", size, ImageColor.getrgb(background))
    x = (size[0] - contained.width) // 2
    y = (size[1] - contained.height) // 2
    panel.paste(contained, (x, y))
    return panel


def vertical_blend_mask(size: tuple[int, int], blend_height: int) -> Image.Image:
    """Return a mask that fades from transparent to opaque at the top."""
    width, height = size
    mask = Image.new("L", size, 255)
    if blend_height <= 0:
        return mask

    blend_height = min(blend_height, height)
    for y in range(blend_height):
        t = y / max(1, blend_height - 1)
        smooth = t * t * (3.0 - 2.0 * t)
        value = round(255 * smooth)
        mask.paste(value, (0, y, width, y + 1))
    return mask


def save_image(image: Image.Image, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    suffix = output.suffix.lower()
    if suffix in {".jpg", ".jpeg"}:
        image.save(output, quality=95, subsampling=0, optimize=True)
    elif suffix == ".webp":
        image.save(output, quality=95, method=6)
    elif suffix == ".png":
        image.save(output, optimize=True)
    else:
        raise ValueError("output extension must be .png, .jpg, .jpeg, or .webp")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", required=True, type=Path)
    parser.add_argument("--styled", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--ratio", default="3:4", type=parse_ratio, metavar="W:H")
    parser.add_argument("--width", default=1536, type=int, help="final width in pixels")
    parser.add_argument(
        "--gap",
        default=0,
        type=int,
        help="optional gap in pixels; disables automatic blending when positive",
    )
    parser.add_argument(
        "--blend",
        type=int,
        help="crossfade height in pixels; defaults to about 8%% of canvas height",
    )
    parser.add_argument("--fit", choices=("contain", "cover"), default="contain")
    parser.add_argument("--background", default="#EFE9DC")
    args = parser.parse_args()

    if args.width < 64:
        parser.error("--width must be at least 64 pixels")
    if args.gap < 0:
        parser.error("--gap cannot be negative")
    if args.blend is not None and args.blend < 0:
        parser.error("--blend cannot be negative")

    ratio_w, ratio_h = args.ratio
    height = round(args.width * ratio_h / ratio_w)
    if args.gap >= height:
        parser.error("--gap must be smaller than the final height")

    blend = args.blend
    if blend is None:
        blend = 0 if args.gap > 0 else max(2, round(height * 0.08))
    if args.gap > 0 and blend > 0:
        parser.error("--gap and a positive --blend cannot be used together")
    if blend >= height:
        parser.error("--blend must be smaller than the final height")

    background = ImageColor.getrgb(args.background)
    canvas = Image.new("RGB", (args.width, height), background)

    if blend > 0:
        split = height // 2
        top_height = split + blend // 2
        bottom_y = split - (blend - blend // 2)
        bottom_height = height - bottom_y
        overlap = top_height - bottom_y

        with Image.open(args.original) as original:
            top = place(original, (args.width, top_height), args.fit, args.background)
        with Image.open(args.styled) as styled:
            bottom = place(styled, (args.width, bottom_height), args.fit, args.background)

        canvas.paste(top, (0, 0))
        mask = vertical_blend_mask(bottom.size, overlap)
        canvas.paste(bottom, (0, bottom_y), mask)
    else:
        top_height = (height - args.gap) // 2
        bottom_height = height - args.gap - top_height
        with Image.open(args.original) as original:
            top = place(original, (args.width, top_height), args.fit, args.background)
        with Image.open(args.styled) as styled:
            bottom = place(styled, (args.width, bottom_height), args.fit, args.background)

        canvas.paste(top, (0, 0))
        canvas.paste(bottom, (0, top_height + args.gap))
    save_image(canvas, args.output)


if __name__ == "__main__":
    main()
