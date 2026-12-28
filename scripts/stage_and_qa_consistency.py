import os
import json
import shutil
import math
from PIL import Image, ImageDraw

SRC_DIR = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-26_A9Fg4ZAcslZagb48\consistency_out'
PROJ_DIR = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
QA_DIR = r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch\qa_consistency'

os.makedirs(QA_DIR, exist_ok=True)

with open(os.path.join(PROJ_DIR, 'data', 'consistency_prompts.json'), 'r', encoding='utf-8') as f:
    jobs = json.load(f)['jobs']

copied = 0
missing = []
for j in jobs:
    src = os.path.join(SRC_DIR, j['id'] + '.png')
    dst = os.path.join(PROJ_DIR, j['output_rel'].replace('/', os.sep))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(src) and os.path.getsize(src) >= 102400:
        shutil.copy2(src, dst)
        copied += 1
    else:
        missing.append(j['id'])

print(f'Copied {copied}/{len(jobs)} files. Missing: {missing}')


def make_sheet(items, out_name, cols=3, tw=640, th=360):
    rows = math.ceil(len(items) / cols)
    pad, hh = 12, 28
    canvas = Image.new('RGB', (cols * (tw + pad) + pad, rows * (th + hh + pad) + pad), (24, 24, 28))
    draw = ImageDraw.Draw(canvas)
    for idx, j in enumerate(items):
        r, c = idx // cols, idx % cols
        x0, y0 = pad + c * (tw + pad), pad + r * (th + hh + pad)
        draw.rectangle([x0, y0, x0 + tw, y0 + hh], fill=(45, 45, 55))
        draw.text((x0 + 8, y0 + 6), f"{j['id']} - {j['name'][:45]}", fill=(255, 220, 120))
        im = Image.open(os.path.join(PROJ_DIR, j['output_rel'].replace('/', os.sep))).convert('RGB')
        im.thumbnail((tw, th), Image.Resampling.LANCZOS)
        canvas.paste(im, (x0 + (tw - im.width) // 2, y0 + hh + (th - im.height) // 2))
    canvas.save(os.path.join(QA_DIR, out_name), quality=88)


chars = [j for j in jobs if j['category'] == 'character']
lineups = [j for j in jobs if j['category'] == 'lineup']
bgs = [j for j in jobs if j['category'] == 'background']

make_sheet(chars[:12], 'qa_chars_1.jpg', cols=3, tw=640, th=360)
make_sheet(chars[12:], 'qa_chars_2.jpg', cols=3, tw=640, th=360)
make_sheet(lineups, 'qa_lineups.jpg', cols=1, tw=1400, th=788)
make_sheet(bgs[:10], 'qa_bgs_1.jpg', cols=2, tw=800, th=450)
make_sheet(bgs[10:], 'qa_bgs_2.jpg', cols=2, tw=800, th=450)
print('Built 5 visual QA contact sheets in', QA_DIR)
