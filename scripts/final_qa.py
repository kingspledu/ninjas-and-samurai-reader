import os
import json
import math
from PIL import Image, ImageDraw

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SCENES_DIR = os.path.join(PROJ, 'assets', 'scenes')
QA_OUT = r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch\final_scenes_qa.jpg'

with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

missing = []
bad_ratio = []
too_small = []
dup_angles = []

for i, sc in enumerate(scenes):
    if i > 0 and sc['camera_angle'] == scenes[i - 1]['camera_angle']:
        dup_angles.append(sc['scene_id'])
    p = os.path.join(SCENES_DIR, f"{sc['scene_id']}.jpg")
    if not os.path.exists(p):
        missing.append(sc['scene_id'])
        continue
    sz = os.path.getsize(p)
    if sz < 8000:
        too_small.append((sc['scene_id'], sz))
    with Image.open(p) as im:
        if im.width != im.height or im.width != 640:
            bad_ratio.append((sc['scene_id'], im.size))

print(f"TOTAL_SCENES: {len(scenes)}")
print(f"MISSING: {len(missing)} {missing[:10]}")
print(f"BAD_1x1_RATIO: {len(bad_ratio)} {bad_ratio[:10]}")
print(f"TOO_SMALL: {len(too_small)} {too_small[:10]}")
print(f"CONSECUTIVE_DUP_ANGLES: {len(dup_angles)}")

# Build 24-scene visual QA contact sheet sampled across the entire book (Ch 1-8)
sample_ids = [f"s{n:03d}" for n in [1, 15, 35, 60, 85, 110, 140, 165, 190, 215, 240, 265, 290, 315, 340, 365, 390, 415, 435, 450, 465, 475, 482, 487]]
cols, rows = 6, 4
tw, th, pad, hh = 260, 260, 10, 24
canvas = Image.new('RGB', (cols * (tw + pad) + pad, rows * (th + hh + pad) + pad), (20, 20, 24))
draw = ImageDraw.Draw(canvas)
sc_map = {s['scene_id']: s for s in scenes}

for idx, sid in enumerate(sample_ids):
    r, c = idx // cols, idx % cols
    x0, y0 = pad + c * (tw + pad), pad + r * (th + hh + pad)
    draw.rectangle([x0, y0, x0 + tw, y0 + hh], fill=(40, 40, 48))
    ang = sc_map[sid]['camera_angle'].replace('_', ' ')[:22]
    draw.text((x0 + 6, y0 + 5), f"{sid} p.{sc_map[sid]['book_page']} {ang}", fill=(255, 225, 130))
    im = Image.open(os.path.join(SCENES_DIR, f"{sid}.jpg")).convert('RGB')
    im.thumbnail((tw, th), Image.Resampling.LANCZOS)
    canvas.paste(im, (x0, y0 + hh))

canvas.save(QA_OUT, quality=88)
print("Saved final visual QA sample sheet:", QA_OUT)
