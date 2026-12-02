#!/usr/bin/env python3
"""Check the alpha pixels of a transparent calligraphy PNG."""

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="PNG to validate")
    args = parser.parse_args()

    try:
        from PIL import Image
    except ImportError:
        parser.exit(2, "Pillow is required for this optional check.\n")

    try:
        with Image.open(args.image) as image:
            if image.format != "PNG":
                parser.exit(1, f"{args.image}: expected a PNG.\n")
            alpha = image.convert("RGBA").getchannel("A")
    except OSError as error:
        parser.exit(1, f"{args.image}: {error}\n")

    width, height = alpha.size
    counts = alpha.histogram()
    transparent = counts[0]
    translucent = sum(counts[1:255])
    opaque = counts[255]
    corners = [(0, 0), (width - 1, 0), (0, height - 1), (width - 1, height - 1)]
    clear_corners = all(alpha.getpixel(point) == 0 for point in corners)

    print(f"{args.image.name}: {width} × {height}")
    print(f"Transparent: {transparent}; translucent: {translucent}; opaque: {opaque}")
    if transparent == 0 or translucent + opaque == 0 or not clear_corners:
        parser.exit(1, "Expected visible ink, fully transparent pixels, and four clear corners.\n")
    print("Alpha check passed. Inspect the image on light and dark backgrounds.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
