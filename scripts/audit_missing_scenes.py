import os
import json
import urllib.request
import numpy as np
from PIL import Image

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SCENES_DIR = os.path.join(PROJ, 'assets', 'scenes')

with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

# 1. Parse illustrations_manifest.js
with open(os.path.join(DATA_DIR, 'illustrations_manifest.js'), 'r', encoding='utf-8') as f:
    txt = f.read()
man_json = txt.split('=', 1)[1].strip().rstrip(';')
manifest = json.loads(man_json)

print(f"Total scenes in scenes.json: {len(scenes)}")
print(f"Total keys in local illustrations_manifest.js: {len(manifest)}")

# Check live manifest on GitHub Pages!
try:
    live_txt = urllib.request.urlopen('https://kingspledu.github.io/ninjas-and-samurai-reader/data/illustrations_manifest.js', timeout=10).read().decode('utf-8')
    live_man = json.loads(live_txt.split('=', 1)[1].strip().rstrip(';'))
    print(f"Total keys in LIVE GitHub Pages illustrations_manifest.js: {len(live_man)}")
    live_missing = [s['scene_id'] for s in scenes if s['scene_id'] not in live_man]
    print(f"Missing in LIVE manifest ({len(live_missing)}): {live_missing[:20]}")
except Exception as e:
    print("LIVE manifest fetch error:", e)

# 2. Pixel-level quality audit of ALL 487 local scene images (detect blank/white/solid/bad crops!)
suspects = []
for sc in scenes:
    sid = sc['scene_id']
    p = os.path.join(SCENES_DIR, f"{sid}.jpg")
    if not os.path.exists(p):
        suspects.append((sid, 'MISSING_FILE', 0, 0, 0))
        continue
    im = Image.open(p).convert('RGB')
    arr = np.array(im, dtype=np.float32)
    gray = arr.mean(axis=2)
    white_ratio = float((gray > 245).mean())
    near_white_ratio = float((gray > 235).mean())
    std = float(gray.std())
    # Also check right 15% strip for white margin bleed
    right_white = float((gray[:, int(gray.shape[1]*0.85):] > 245).mean())
    left_white = float((gray[:, :int(gray.shape[1]*0.15)] > 245).mean())
    if white_ratio > 0.45 or std < 18 or right_white > 0.85 or left_white > 0.85:
        suspects.append((sid, f"w={white_ratio:.2f} nw={near_white_ratio:.2f} std={std:.1f} rw={right_white:.2f} lw={left_white:.2f}", white_ratio, std, right_white))

print(f"\nPixel-level SUSPECT scenes ({len(suspects)}):")
for s in suspects:
    print(" ", s)
