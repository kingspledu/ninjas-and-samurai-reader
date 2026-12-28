import os
import json
import subprocess
import numpy as np
from PIL import Image

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SCENES_DIR = os.path.join(PROJ, 'assets', 'scenes')

# 1. Check git-tracked scene files
tracked = subprocess.check_output(['git', '-C', PROJ, 'ls-files', 'assets/scenes/'], text=True).splitlines()
print(f"Git-tracked files in assets/scenes/: {len(tracked)}")
tracked_set = set(os.path.basename(p) for p in tracked)
missing_in_git = [f"s{i:03d}.jpg" for i in range(1, 488) if f"s{i:03d}.jpg" not in tracked_set]
print(f"Missing in git ({len(missing_in_git)}): {missing_in_git[:30]}")

# 2. Check which book pages (1..125) have 0 scenes vs body_paragraphs / sidebars / captions
with open(os.path.join(DATA_DIR, 'book_text.json'), 'r', encoding='utf-8') as f:
    pages = json.load(f)['pages']
with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

scenes_by_page = {}
for s in scenes:
    scenes_by_page.setdefault(s['book_page'], []).append(s['scene_id'])

print("\nPages 10..111 with 0 scenes in scenes.json:")
for p in pages:
    bp = p['book_page']
    if 10 <= bp <= 111 and bp not in scenes_by_page:
        print(f"  p.{bp:03d} ({p['page_type']}) | headings={p['headings']} | body={len(p['body_paragraphs'])} | sidebars={len(p['sidebars'])} | captions={len(p['captions'])}")

# 3. Tighter pixel audit: check if ANY of the 487 scenes has white-margin bleed (>35% white on any edge) or split-line artifacts
edge_issues = []
for i in range(1, 488):
    sid = f"s{i:03d}"
    p = os.path.join(SCENES_DIR, f"{sid}.jpg")
    if not os.path.exists(p):
        edge_issues.append((sid, "MISSING"))
        continue
    arr = np.array(Image.open(p).convert('RGB'), dtype=np.float32)
    g = arr.mean(axis=2)
    w_all = (g > 245).mean()
    w_right = (g[:, -64:] > 245).mean()
    w_left = (g[:, :64] > 245).mean()
    w_top = (g[:64, :] > 245).mean()
    w_bot = (g[-64:, :] > 245).mean()
    # Check if there's an internal pure-white vertical/horizontal divider line inside the cropped panel
    col_w = (g > 245).mean(axis=0)
    row_w = (g > 245).mean(axis=1)
    mid_v_line = col_w[60:-60].max() > 0.92
    mid_h_line = row_w[60:-60].max() > 0.92
    if w_all > 0.30 or w_right > 0.65 or w_left > 0.65 or mid_v_line or mid_h_line:
        edge_issues.append((sid, f"all={w_all:.2f} R={w_right:.2f} L={w_left:.2f} T={w_top:.2f} B={w_bot:.2f} midV={mid_v_line} midH={mid_h_line}"))

print(f"\nTighter crop/bleed/divider issues ({len(edge_issues)}):")
for e in edge_issues:
    print(" ", e)
