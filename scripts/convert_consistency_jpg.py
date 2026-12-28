import os
from PIL import Image

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
dirs = [
    os.path.join(PROJ, 'assets', 'characters'),
    os.path.join(PROJ, 'assets', 'lineups'),
    os.path.join(PROJ, 'assets', 'backgrounds'),
]

count = 0
total_bytes = 0
for d in dirs:
    for fname in sorted(os.listdir(d)):
        if fname.endswith('.png'):
            src = os.path.join(d, fname)
            dst = os.path.join(d, fname[:-4] + '.jpg')
            im = Image.open(src).convert('RGB')
            im.save(dst, 'JPEG', quality=90, optimize=True)
            os.remove(src)
            total_bytes += os.path.getsize(dst)
            count += 1

print(f'Converted {count} sheets to true JPEG. Total size: {total_bytes / (1024*1024):.1f} MB')
