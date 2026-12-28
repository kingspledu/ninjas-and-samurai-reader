import os
import json
import numpy as np
from PIL import Image

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SCENES_DIR = os.path.join(PROJ, 'assets', 'scenes')
ART15_RAW = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-27_wnULbdFm8eoFZiiP\art15_out'

import sys
sys.path.insert(0, os.path.join(PROJ, 'scripts'))
from auto_crop_3x2 import find_art_bbox_3x2, find_split_band, to_exact_1x1

with open(os.path.join(DATA_DIR, 'missing_art15_sheets.json'), 'r', encoding='utf-8') as f:
    art15 = json.load(f)

# 1. Crop all 15 scenes to 640x640 1:1 JPG
for sh in art15['sheets']:
    raw_p = os.path.join(ART15_RAW, f"{sh['sheet_id']}.png")
    im = Image.open(raw_p).convert('RGB')
    arr = np.array(im)
    l, t, r, b = find_art_bbox_3x2(arr)
    art = im.crop((l, t, r, b))
    art_arr = np.array(art)
    aw, ah = art.size
    gray = art_arr.mean(axis=2)
    v1_l, v1_r = find_split_band(gray.mean(axis=0), 1 / 3)
    v2_l, v2_r = find_split_band(gray.mean(axis=0), 2 / 3)
    h_t, h_b = find_split_band(gray.mean(axis=1), 1 / 2)
    x_ranges = [(0, v1_l), (v1_r, v2_l), (v2_r, aw)]
    y_ranges = [(0, h_t), (h_b, ah)]
    panels = [art.crop((xr[0], yr[0], xr[1], yr[1])) for yr in y_ranges for xr in x_ranges]
    for pi, sid in enumerate(sh['scene_ids']):
        sq = to_exact_1x1(panels[pi], target_size=640)
        sq.save(os.path.join(SCENES_DIR, f"{sid}.jpg"), 'JPEG', quality=88, optimize=True)
        print(f"Cropped 1:1 -> {sid}.jpg")

# 2. Merge into scenes.json in exact book_page reading order (without duplicating if re-run)
with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
    orig_scenes = [s for s in json.load(f)['scenes'] if not s['scene_id'].startswith('s_p')]

new_entries = []
for sc in art15['scenes']:
    new_entries.append({
        'scene_id': sc['scene_id'],
        'index': 0,
        'book_page': sc['book_page'],
        'chapter': sc['chapter'],
        'text': sc['text'],
        'characters': [],
        'background': '',
        'camera_angle': sc['camera_angle'],
        'camera_desc': sc['camera_desc'],
        'image': f"assets/scenes/{sc['scene_id']}.jpg",
    })

combined = orig_scenes + new_entries
# Sort stably by book_page (keeping original order within same page)
combined.sort(key=lambda s: (s['book_page'], 0 if s['scene_id'].startswith('s_p') else int(s['scene_id'][1:])))
for idx, s in enumerate(combined):
    s['index'] = idx + 1

with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
    json.dump({'total_scenes': len(combined), 'scenes': combined}, f, ensure_ascii=False, indent=2)

# 3. Rebuild illustrations_manifest.js
manifest = {}
missing_files = []
for s in combined:
    sid = s['scene_id']
    p = os.path.join(SCENES_DIR, f"{sid}.jpg")
    if os.path.exists(p):
        manifest[sid] = f"assets/scenes/{sid}.jpg"
    else:
        missing_files.append(sid)

with open(os.path.join(DATA_DIR, 'illustrations_manifest.js'), 'w', encoding='utf-8') as f:
    f.write('window.ILLUSTRATIONS_MANIFEST = ' + json.dumps(manifest, ensure_ascii=False) + ';\n')

# 4. Rebuild reader_bundle.js with all 502 scenes
with open(os.path.join(DATA_DIR, 'book_text.json'), 'r', encoding='utf-8') as f:
    book = json.load(f)

toc = [
    {"title": "Dear Readers (Jack & Annie)", "page": 10},
    {"title": "1. Ninjas and Samurai in Ancient Japan", "page": 13},
    {"title": "2. The Life of a Samurai", "page": 29},
    {"title": "3. Weapons", "page": 45},
    {"title": "4. Armor and Battles", "page": 59},
    {"title": "5. The Shadow Warriors", "page": 77},
    {"title": "6. The Art of Being Sneaky", "page": 85},
    {"title": "7. Ninja Fighting", "page": 97},
    {"title": "8. The End of Ninjas and Samurai", "page": 105},
    {"title": "Doing More Research", "page": 112},
    {"title": "Index", "page": 120},
]
pages_compact = [{
    'book_page': p['book_page'],
    'pdf_page': p['pdf_page'],
    'swapped': p['swapped'],
    'rotation_ccw': p['rotation_ccw'],
    'chapter': p.get('chapter', ''),
    'page_type': p.get('page_type', 'body'),
    'headings': p.get('headings', []),
    'body_paragraphs': p.get('body_paragraphs', []),
    'sidebars': p.get('sidebars', []),
    'captions': p.get('captions', []),
    'scan': f"assets/scans/book_p{p['book_page']:03d}.jpg",
} for p in book['pages']]

with open(os.path.join(DATA_DIR, 'reader_bundle.js'), 'w', encoding='utf-8') as f:
    f.write('window.READER_DATA = ' + json.dumps({
        'title': 'Ninjas and Samurai',
        'subtitle': 'Magic Tree House Fact Tracker (pp. 1–125)',
        'toc': toc,
        'pages': pages_compact,
        'scenes': combined,
    }, ensure_ascii=False) + ';\n')

# Verify 0 empty pages across pp. 10..111!
pages_with_scenes = set(s['book_page'] for s in combined)
empty_10_111 = [bp for bp in range(10, 112) if bp not in pages_with_scenes]
print(f"Integrated total scenes: {len(combined)} | Manifest keys: {len(manifest)} | Missing files: {missing_files}")
print(f"Empty pages in pp. 10..111: {empty_10_111}")
