# Instagram Border Tool

Command-line tool to add white borders and export Instagram feed-ready `4:5` JPEGs.

## Requirements

- Python 3
- Pillow

Install Pillow:

```bash
python3 -m pip install Pillow
```

## Quick Start

1. Put source images in `input/` (`.jpg` or `.jpeg`).
2. Run:
   ```bash
   python3 insta_border.py
   ```
3. Get processed files from `output/`.

If `input/` or `output/` does not exist, the script creates them.

## Processing Rules

- Processes only `.jpg` and `.jpeg` files from `input/`.
- Keeps the original filename in `output/`.
- Converts non-RGB images to RGB before export.
- Saves as JPEG with `quality=95`.
- Uses a dynamic white border based on the shorter image side:
  - `border_size = 5%` of `min(width, height)` by default.
- Exports on an exact `4:5` canvas.
- Adds optional extra side whitespace so Instagram's centered `3:4` profile-grid preview crops border instead of subject content.

## Example Border Sizes

| Image Type | Input | Border | Output Ratio |
|------------|-------|--------|--------------|
| Portrait 3:4 | 2880×3840 | 144px | 4:5 |
| Near-square portrait | 3589×3840 | 179px | 4:5 |
| Landscape | 3840×3079 | 153px | 4:5 |

## Configuration

Edit constants in `insta_border.py`:

- `BORDER_PERCENT = 0.05`
- `ENFORCE_GRID_SAFE_ZONE = True`
- `GRID_PREVIEW_ASPECT_RATIO = 3 / 4`

## Git Notes

`.gitignore` is configured to ignore local working files and generated assets, including:

- `input/*`
- `output/*`
- `__pycache__/`
- `.DS_Store`

Optional placeholders can still be tracked with `input/.gitkeep` and `output/.gitkeep`.
