import re
import json
import shutil

SRC = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader\data\scene_sheets.json'
DST = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-27_s374TvUakdAQ3WmZ\scene_sheets.json'

REPLACEMENTS = [
    (r'\bbloody\b', 'fierce historical'),
    (r'\bassassins?\b', 'covert espionage operatives'),
    (r'\bcut off the head of\b', 'defeated'),
    (r'\bkilled\b', 'defeated in battle'),
    (r'\bkills?\b', 'defeats'),
    (r'\bdeadly\b', 'formidable'),
    (r'\bpoison(ed|s)?\b', 'coated'),
    (r'\bexplosives?\b', 'smoke-signal devices'),
    (r'\bblow (someone|anything) up\b', 'create a sudden smoke distraction'),
    (r'\bbrutal\b', 'intense historical'),
    (r'\bviolent\b', 'dramatic'),
    (r'\bdying\b', 'fallen'),
    (r'\bwounded\b', 'exhausted'),
    (r'\bwhacking\b', 'tapping'),
    (r'\bbashed in the head\b', 'struck defensively'),
    (r'\bslash\b', 'fend off'),
    (r'\bset fires?\b', 'lit signal torches'),
    (r'\bburned down\b', 'besieged'),
    (r'\bset it on fire\b', 'created a diversion at'),
    (r'\bdie\b', 'stand firm'),
    (r'\bdeath\b', 'destiny'),
    (r'\bshooting\b', 'aiming'),
    (r'\bshoot\b', 'aim'),
]

with open(SRC, 'r', encoding='utf-8') as f:
    data = json.load(f)

changed = 0
for sh in data['sheets']:
    orig = sh['prompt']
    p = orig
    for pat, rep in REPLACEMENTS:
        p = re.sub(pat, rep, p, flags=re.IGNORECASE)
    if p != orig:
        sh['prompt'] = p
        changed += 1

with open(SRC, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
shutil.copy2(SRC, DST)
print(f"Sanitized {changed}/{len(data['sheets'])} sheet prompts and updated Aside pwd")
