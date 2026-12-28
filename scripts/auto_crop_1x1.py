import os
import json
import numpy as np
from PIL import Image

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SHEETS_DIR = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-27_s374TvUakdAQ3WmZ\scene_sheets_out'
OUT_SCENES = os.path.join(PROJ, 'assets', 'scenes')
os.makedirs(OUT_SCENES, exist_ok=True)


def find_art_bbox(arr):
    """
    16:9 canvas (1600x900) has 2x2 square grid on LEFT (~56% = ~900px)
    and pure-white watermark isolation margin on RIGHT (~44%).
    Reverse-scan leftward from 89% width to cut off right watermark margin completely!
    """
    h, w, _ = arr.shape
    # A column is "non-white" if at least 2% of its pixels have brightness < 242
    gray = arr.mean(axis=2)
    non_white = gray < 240

    # Reverse-scan from 88% width leftward to skip any bottom-right Gemini sparkle watermark
    scan_start = int(w * 0.88)
    col_ratio = non_white.mean(axis=0)

    # Find right edge of artwork (first column from scan_start going left with >8% non-white pixels)
    right = scan_start
    while right > int(w * 0.40) and col_ratio[right] < 0.08:
        right -= 1
    # Safety cap: if right edge somehow went too far right (watermark artifact), cap near left square region
    # Wait: also check if there's a wide white gap between 50% and 88%
    for x in range(int(w * 0.50), right):
        # If we see a pure white band of >= 20px, the artwork ended before it!
        if col_ratio[x : x + 20].max() < 0.02:
            right = x - 1
            break

    left = 0
    while left < right - 100 and col_ratio[left] < 0.05:
        left += 1

    row_ratio = non_white[:, left : right + 1].mean(axis=1)
    top = 0
    while top < h - 100 and row_ratio[top] < 0.05:
        top += 1
    bottom = h - 1
    while bottom > top + 100 and row_ratio[bottom] < 0.05:
        bottom -= 1

    return left, top, right + 1, bottom + 1


def find_center_split(crop_arr):
    """Detect central white divider line (horizontal & vertical) inside the 2x2 artwork block."""
    h, w, _ = crop_arr.shape
    gray = crop_arr.mean(axis=2)

    # Search around 44%..56% for the brightest (whitest) row & col
    x0, x1 = int(w * 0.44), int(w * 0.56)
    y0, y1 = int(h * 0.44), int(h * 0.56)

    col_means = gray[:, x0:x1].mean(axis=0)
    row_means = gray[y0:y1, :].mean(axis=1)

    cx = x0 + int(np.argmax(col_means))
    cy = y0 + int(np.argmax(row_means))

    # Measure white band half-width around cx, cy so zero white divider bleeds into panels
    vx_left = cx
    while vx_left > x0 and gray[:, vx_left].mean() > 235:
        vx_left -= 1
    vx_right = cx
    while vx_right < x1 - 1 and gray[:, vx_right].mean() > 235:
        vx_right += 1

    hy_top = cy
    while hy_top > y0 and gray[hy_top, :].mean() > 235:
        hy_top -= 1
    hy_bot = cy
    while hy_bot < y1 - 1 and gray[hy_bot, :].mean() > 235:
        hy_bot += 1

    # Add 4px clean inner trim
    vx_left = max(10, vx_left - 3)
    vx_right = min(w - 10, vx_right + 3)
    hy_top = max(10, hy_top - 3)
    hy_bot = min(h - 10, hy_bot + 3)
    return vx_left, vx_right, hy_top, hy_bot


def to_exact_1x1(pil_img, target_size=640):
    """Trim any 2px edge haze and enforce exact 1:1 square aspect ratio with zero distortion."""
    w, h = pil_img.size
    # Trim 3px outer border for clean edge
    pad = 3
    if w > 40 and h > 40:
        pil_img = pil_img.crop((pad, pad, w - pad, h - pad))
        w, h = pil_img.size
    side = min(w, h)
    x0 = (w - side) // 2
    y0 = (h - side) // 2
    sq = pil_img.crop((x0, y0, x0 + side, y0 + side))
    if side != target_size:
        sq = sq.resize((target_size, target_size), Image.Resampling.LANCZOS)
    return sq


def process_all_sheets():
    with open(os.path.join(DATA_DIR, 'scene_sheets.json'), 'r', encoding='utf-8') as f:
        sheets = json.load(f)['sheets']

    manifest = {}
    cropped_sheets = 0
    cropped_scenes = 0

    for sh in sheets:
        raw_path = os.path.join(SHEETS_DIR, f"{sh['sheet_id']}.png")
        if not os.path.exists(raw_path) or os.path.getsize(raw_path) < 102400:
            # Check if scenes already exist on disk
            for sid in sh['scene_ids']:
                sp = os.path.join(OUT_SCENES, f"{sid}.jpg")
                if os.path.exists(sp):
                    manifest[sid] = f"assets/scenes/{sid}.jpg"
            continue

        # Skip re-cropping if all scenes of this sheet already exist
        all_exist = all(os.path.exists(os.path.join(OUT_SCENES, f"{sid}.jpg")) for sid in sh['scene_ids'])
        if all_exist:
            for sid in sh['scene_ids']:
                manifest[sid] = f"assets/scenes/{sid}.jpg"
            continue

        im = Image.open(raw_path).convert('RGB')
        arr = np.array(im)
        l, t, r, b = find_art_bbox(arr)
        art = im.crop((l, t, r, b))
        art_arr = np.array(art)
        vx_l, vx_r, hy_t, hy_b = find_center_split(art_arr)
        aw, ah = art.size

        panels = [
            art.crop((0, 0, vx_l, hy_t)),           # Top-Left
            art.crop((vx_r, 0, aw, hy_t)),          # Top-Right
            art.crop((0, hy_b, vx_l, ah)),          # Bottom-Left
            art.crop((vx_r, hy_b, aw, ah)),         # Bottom-Right
        ]

        for pi, sid in enumerate(sh['scene_ids']):
            sq = to_exact_1x1(panels[pi], target_size=640)
            out_p = os.path.join(OUT_SCENES, f"{sid}.jpg")
            sq.save(out_p, 'JPEG', quality=88, optimize=True)
            manifest[sid] = f"assets/scenes/{sid}.jpg"
            cropped_scenes += 1
        cropped_sheets += 1

    # Write illustrations_manifest.js
    man_path = os.path.join(DATA_DIR, 'illustrations_manifest.js')
    with open(man_path, 'w', encoding='utf-8') as f:
        f.write('window.ILLUSTRATIONS_MANIFEST = ' + json.dumps(manifest, ensure_ascii=False) + ';\n')

    print(f"Auto-crop complete: +{cropped_sheets} sheets (+{cropped_scenes} 1:1 scenes). Total ready: {len(manifest)}/487")


if __name__ == '__main__':
    process_all_sheets()
