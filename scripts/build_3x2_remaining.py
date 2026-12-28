import os
import re
import json
import math
import shutil

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SCENES_OUT = os.path.join(PROJ, 'assets', 'scenes')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-27_s374TvUakdAQ3WmZ'

# Import short anchors from build_scene_prompts
import sys
sys.path.insert(0, os.path.join(PROJ, 'scripts'))
from build_scene_prompts import CHAR_SHORT, BG_SHORT
from sanitize_prompts import REPLACEMENTS

with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

remaining = [sc for sc in scenes if not os.path.exists(os.path.join(SCENES_OUT, f"{sc['scene_id']}.jpg"))]

panel_labels = [
    "Panel 1 (Top-Left square)",
    "Panel 2 (Top-Center square)",
    "Panel 3 (Top-Right square)",
    "Panel 4 (Bottom-Left square)",
    "Panel 5 (Bottom-Center square)",
    "Panel 6 (Bottom-Right square)",
]

sheets_3x2 = []
num_sheets = math.ceil(len(remaining) / 6)

for si in range(num_sheets):
    chunk = remaining[si * 6 : (si + 1) * 6]
    panel_descs = []
    scene_ids = []
    for pi in range(6):
        if pi < len(chunk):
            sc = chunk[pi]
            scene_ids.append(sc['scene_id'])
            c_txt = " & ".join(CHAR_SHORT[c] for c in sc['characters'])
            bg_txt = BG_SHORT[sc['background']]
            clean_sent = sc['text'].replace('*', '')
            panel_descs.append(
                f"{panel_labels[pi]} [{sc['camera_desc']}]: Depict \"{clean_sent}\" featuring {c_txt} in {bg_txt}."
            )
        else:
            panel_descs.append(
                f"{panel_labels[pi]} [sweeping wide panoramic shot]: Peaceful misty view of Mount Fuji and historic Japanese cedar forest."
            )

    prompt = (
        "16:9 horizontal layout strictly divided into TWO regions: "
        "LEFT 84% of the canvas is a clean 3-column by 2-row (3x2) grid of SIX EQUAL 1:1 SQUARE photorealistic 35mm Kodak film stills "
        "separated by crisp thin pure-white (#FFFFFF) grid lines; "
        "RIGHT 16% of the canvas is COMPLETELY BLANK SOLID PURE WHITE (#FFFFFF) empty vertical margin with nothing in it. "
        "Zero text, zero labels, zero captions, zero borders, zero watermarks inside the 6 squares. "
        "Strict Japanese historical accuracy: all kimonos wrapped left-over-right (migi-mae), katana worn edge-up on left hip, authentic feudal armor and dark-indigo/earth-toned shinobi attire. "
        + " ".join(panel_descs)
    )
    for pat, rep in REPLACEMENTS:
        prompt = re.sub(pat, rep, prompt, flags=re.IGNORECASE)

    sheets_3x2.append({
        'sheet_id': f"sheet3x2_{si+1:03d}",
        'sheet_index': si + 1,
        'scene_ids': scene_ids,
        'angles': [sc['camera_angle'] for sc in chunk],
        'prompt': prompt,
    })

out_path = os.path.join(DATA_DIR, 'scene_sheets_3x2.json')
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump({'total_sheets': len(sheets_3x2), 'remaining_scenes': len(remaining), 'sheets': sheets_3x2}, f, ensure_ascii=False, indent=2)

shutil.copy2(out_path, os.path.join(ASIDE_PWD, 'scene_sheets_3x2.json'))
print(f"Built {len(sheets_3x2)} 3x2 sheets covering all {len(remaining)} remaining scenes -> staged to Aside pwd!")
