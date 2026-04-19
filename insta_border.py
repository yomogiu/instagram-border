#!/usr/bin/env python3
"""
Instagram-friendly image processor.
Adds white borders while exporting fixed 4:5 feed images.
"""

import math
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow is required. Install it with: pip install Pillow")
    sys.exit(1)


INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")

# Border percentage on each side, based on the shorter image dimension.
BORDER_PERCENT = 0.05

# Export feed posts as a fixed 4:5 canvas.
TARGET_WIDTH_UNITS = 4
TARGET_HEIGHT_UNITS = 5

# Instagram profile grids preview posts in a center-cropped tall rectangle.
# Keep enough horizontal whitespace so this preview crop trims border, not subject.
ENFORCE_GRID_SAFE_ZONE = True
GRID_PREVIEW_ASPECT_RATIO = 3 / 4


def get_canvas_size(width: int, height: int, border_size: int) -> tuple[int, int]:
    """Return a bordered canvas size with an exact 4:5 output ratio."""
    required_width = width + (2 * border_size)
    required_height = height + (2 * border_size)

    # Scale factor that makes required content fit in a 4:5 canvas.
    scale = max(
        required_width / TARGET_WIDTH_UNITS,
        required_height / TARGET_HEIGHT_UNITS,
    )

    if ENFORCE_GRID_SAFE_ZONE:
        # On a 4:5 canvas, the centered 3:4 grid preview is narrower.
        # Ensure the photo + border fits within that preview width.
        safe_zone_width_units = TARGET_HEIGHT_UNITS * GRID_PREVIEW_ASPECT_RATIO
        scale = max(scale, required_width / safe_zone_width_units)

    scale = math.ceil(scale)
    return TARGET_WIDTH_UNITS * scale, TARGET_HEIGHT_UNITS * scale


def add_white_border(img: Image.Image) -> Image.Image:
    """Add white borders while exporting an Instagram feed-ready 4:5 image."""
    width, height = img.size

    # Size the visible border from the shorter side so the frame stays
    # proportional across portrait and landscape images.
    min_dim = min(width, height)
    border_size = max(1, int(min_dim * BORDER_PERCENT))
    canvas_width, canvas_height = get_canvas_size(width, height, border_size)

    # Create white canvas
    bordered_img = Image.new("RGB", (canvas_width, canvas_height), (255, 255, 255))

    # Calculate position to center the original image
    x = (canvas_width - width) // 2
    y = (canvas_height - height) // 2

    # Paste original image onto white canvas
    bordered_img.paste(img, (x, y))

    return bordered_img


def process_images():
    """Process all JPEGs in input folder and save to output folder."""
    # Create directories if they don't exist
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Find all JPEG files
    jpeg_extensions = {".jpg", ".jpeg"}
    images = [f for f in INPUT_DIR.iterdir() if f.suffix.lower() in jpeg_extensions]

    if not images:
        print(f"No JPEG files found in {INPUT_DIR}/")
        return

    print(f"Processing {len(images)} image(s)...")

    processed = 0
    for img_path in images:
        try:
            with Image.open(img_path) as img:
                # Convert to RGB if necessary (handles RGBA, etc.)
                if img.mode != "RGB":
                    img = img.convert("RGB")

                bordered_img = add_white_border(img)

                # Save to output folder
                output_path = OUTPUT_DIR / img_path.name
                bordered_img.save(output_path, "JPEG", quality=95)

                print(f"  ✓ {img_path.name}")
                processed += 1

        except Exception as e:
            print(f"  ✗ {img_path.name}: {e}")

    print(f"\nDone! {processed}/{len(images)} images processed.")
    print(f"Output saved to: {OUTPUT_DIR.absolute()}")


if __name__ == "__main__":
    process_images()
