import os
import json
from PIL import Image, ImageDraw

RAW_DIR = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader\scans_raw'
FIXED_DIR = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader\scans_fixed'
DATA_DIR = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader\data'
SCRATCH_DIR = r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch'

os.makedirs(FIXED_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(SCRATCH_DIR, exist_ok=True)

# 15 swapped left/right pairs (pdf_a <-> pdf_b) found by direct visual inspection
SWAPPED_PAIRS = [
    (8, 9),
    (12, 13),
    (14, 15),
    (22, 23),
    (28, 29),
    (32, 33),
    (34, 35),
    (36, 37),
    (38, 39),
    (40, 41),
    (42, 43),
    (58, 59),
    (64, 65),
    (70, 71),
    (76, 77),
]

# CCW rotation degrees for the 7 landscape PDF pages (PIL rotate: 90 = 90 deg CCW, 270 = 90 deg CW)
ROTATIONS_CCW = {
    6: 90,
    9: 90,
    13: 90,
    29: 90,
    42: 90,
    44: 90,
    104: 270,
}

book_to_pdf = {i: i for i in range(1, 126)}
swapped_set = set()
for a, b in SWAPPED_PAIRS:
    book_to_pdf[a] = b
    book_to_pdf[b] = a
    swapped_set.add(a)
    swapped_set.add(b)

records = []
for book_p in range(1, 126):
    pdf_p = book_to_pdf[book_p]
    rot = ROTATIONS_CCW.get(pdf_p, 0)
    src = os.path.join(RAW_DIR, f'pdf_p{pdf_p:03d}.png')
    dst = os.path.join(FIXED_DIR, f'book_p{book_p:03d}.png')
    im = Image.open(src)
    if rot:
        im = im.rotate(rot, expand=True)
    im.save(dst)
    records.append({
        'book_page': book_p,
        'pdf_page': pdf_p,
        'swapped': book_p in swapped_set,
        'rotation_ccw': rot,
        'file': f'scans_fixed/book_p{book_p:03d}.png',
        'raw_file': f'scans_raw/pdf_p{pdf_p:03d}.png',
        'width': im.width,
        'height': im.height,
    })

map_path = os.path.join(DATA_DIR, 'page_order_map.json')
with open(map_path, 'w', encoding='utf-8') as f:
    json.dump({
        'source_pdf': r'C:\Users\고보민\Downloads\antigravity\fact tracker ninjas and samurai\fact tracker ninjas and samurai.pdf',
        'total_pages': 125,
        'swapped_pairs_count': len(SWAPPED_PAIRS),
        'swapped_pages_count': len(swapped_set),
        'rotated_pages_count': len(ROTATIONS_CCW),
        'swapped_pairs': SWAPPED_PAIRS,
        'rotations_ccw': ROTATIONS_CCW,
        'pages': records,
    }, f, ensure_ascii=False, indent=2)

# Build verification contact sheet of the 7 rotated pages
rot_book_pages = [r['book_page'] for r in records if r['rotation_ccw'] != 0]
tw, th, pad, hh = 420, 620, 14, 34
cols, rows = 4, 2
canvas = Image.new('RGB', (cols * (tw + pad) + pad, rows * (th + hh + pad) + pad), (235, 235, 235))
draw = ImageDraw.Draw(canvas)
for idx, bp in enumerate(rot_book_pages):
    rec = records[bp - 1]
    r, c = idx // cols, idx % cols
    x0, y0 = pad + c * (tw + pad), pad + r * (th + hh + pad)
    draw.rectangle([x0, y0, x0 + tw, y0 + hh], fill=(25, 25, 25))
    label = f"book_p{bp:03d} (pdf_p{rec['pdf_page']:03d} rot={rec['rotation_ccw']})"
    draw.text((x0 + 8, y0 + 8), label, fill=(120, 255, 160))
    im = Image.open(os.path.join(FIXED_DIR, f'book_p{bp:03d}.png')).convert('RGB')
    im.thumbnail((tw, th), Image.Resampling.LANCZOS)
    canvas.paste(im, (x0 + (tw - im.width) // 2, y0 + hh + (th - im.height) // 2))
canvas.save(os.path.join(SCRATCH_DIR, 'verify_rotations.jpg'), quality=90)

# Also build verification contact sheet of all 15 swapped pairs (side-by-side: even | odd)
tw2, th2, pad2, hh2 = 340, 500, 12, 30
cols2 = 6  # 3 pairs per row
rows2 = 5  # 15 pairs = 30 pages
canvas2 = Image.new('RGB', (cols2 * (tw2 + pad2) + pad2, rows2 * (th2 + hh2 + pad2) + pad2), (235, 235, 235))
draw2 = ImageDraw.Draw(canvas2)
swapped_flat = []
for a, b in SWAPPED_PAIRS:
    swapped_flat.extend([a, b])
for idx, bp in enumerate(swapped_flat):
    rec = records[bp - 1]
    r, c = idx // cols2, idx % cols2
    x0, y0 = pad2 + c * (tw2 + pad2), pad2 + r * (th2 + hh2 + pad2)
    bg = (25, 65, 45) if bp % 2 == 0 else (45, 45, 90)
    draw2.rectangle([x0, y0, x0 + tw2, y0 + hh2], fill=bg)
    label = f"FIXED p{bp:03d} <- pdf_p{rec['pdf_page']:03d}"
    draw2.text((x0 + 8, y0 + 7), label, fill=(255, 240, 150))
    im = Image.open(os.path.join(FIXED_DIR, f'book_p{bp:03d}.png')).convert('RGB')
    im.thumbnail((tw2, th2), Image.Resampling.LANCZOS)
    canvas2.paste(im, (x0 + (tw2 - im.width) // 2, y0 + hh2 + (th2 - im.height) // 2))
canvas2.save(os.path.join(SCRATCH_DIR, 'verify_swaps.jpg'), quality=88)

print(f'Done! Fixed 125 pages -> {FIXED_DIR}')
print(f'Swapped pairs: {len(SWAPPED_PAIRS)} ({len(swapped_set)} pages), Rotated: {len(ROTATIONS_CCW)} pages')
