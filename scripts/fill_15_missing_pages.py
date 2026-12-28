import os
import json
import shutil
import concurrent.futures
import urllib.request

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-27_s374TvUakdAQ3WmZ'

# 1. Verify ALL 487 live scene URLs on GitHub Pages in parallel!
def check_url(i):
    url = f"https://kingspledu.github.io/ninjas-and-samurai-reader/assets/scenes/s{i:03d}.jpg"
    req = urllib.request.Request(url, method='HEAD')
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return (i, r.status)
    except Exception as e:
        return (i, str(e))

bad_live = []
with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
    for i, st in ex.map(check_url, range(1, 488)):
        if st != 200:
            bad_live.append((f"s{i:03d}", st))

print(f"Live GitHub Pages HTTP 200 check across all 487 scenes: {487 - len(bad_live)}/487 OK. Bad: {bad_live}")

# 2. Define the 15 missing full-page illustration scenes (p.12, 22, 27, 28, 43, 44, 58, 71, 76, 83, 84, 96, 103, 104, 111)
missing_art_scenes = [
    {
        "scene_id": "s_p012",
        "book_page": 12,
        "chapter": "Chapter 1: Ninjas and Samurai in Ancient Japan",
        "text": "[Chapter 1 Opener] A silent ninja climbs a rope beside a stone castle wall while proud armored samurai gallop across the countryside beneath Mount Fuji.",
        "camera_angle": "wide_panoramic",
        "camera_desc": "sweeping wide panoramic establishing shot",
        "prompt": "Sweeping wide panoramic 35mm film still of a steep ishigaki stone castle wall in feudal Japan with a dark-indigo shinobi climbing a hemp rope in the foreground, while armored Sengoku samurai gallop on horseback across green rice paddies below snow-capped Mount Fuji."
    },
    {
        "scene_id": "s_p022",
        "book_page": 22,
        "chapter": "Chapter 1: Ninjas and Samurai in Ancient Japan",
        "text": "In Japanese, the word *samurai* originally meant *one who serves*.",
        "camera_angle": "low_angle_heroic",
        "camera_desc": "dramatic low-angle heroic shot looking upward",
        "prompt": "Dramatic low-angle heroic 35mm film still of a dignified Sengoku samurai warrior in navy-laced tosei-gusoku armor and kabuto helmet standing guard before a wooden castle gate, katana and wakizashi tucked edge-up on left hip, embodying 'one who serves'."
    },
    {
        "scene_id": "s_p027",
        "book_page": 27,
        "chapter": "Chapter 1: Ninjas and Samurai in Ancient Japan",
        "text": "[Himeji Castle Architecture] Soaring white walls, curved dark roof tiles with decorative fish finials, loopholes, stone drops, and massive sloped stone foundations.",
        "camera_angle": "low_angle_heroic",
        "camera_desc": "dramatic low-angle architectural shot",
        "prompt": "Dramatic low-angle 35mm architectural film still looking up at historic Himeji Castle's massive sloped ishigaki stone foundation, gleaming white shikkui plaster walls with defensive loopholes, curved dark tile roofs and golden shachihoko fish roof finials against a clear sky."
    },
    {
        "scene_id": "s_p028",
        "book_page": 28,
        "chapter": "2. The Life of a Samurai",
        "text": "[Chapter 2 Opener] Inside a traditional samurai home with tatami mats and shoji screens, a samurai father, wife, and young son share a formal family meal.",
        "camera_angle": "medium_three_quarter",
        "camera_desc": "cinematic medium three-quarter interior shot",
        "prompt": "Warm cinematic medium three-quarter 35mm film still inside a feudal Japanese samurai home with tatami mats and shoji screens: samurai father with chonmage, samurai wife in indigo-plum kosode, and 8yo samurai boy seated politely at low lacquered dining trays, all kimonos wrapped strictly left-over-right."
    },
    {
        "scene_id": "s_p043",
        "book_page": 43,
        "chapter": "2. The Life of a Samurai",
        "text": "[Tests of Strength] Meditating calmly beneath a freezing mountain waterfall to build endurance and warrior self-control.",
        "camera_angle": "high_angle_overhead",
        "camera_desc": "elevated high-angle shot looking down",
        "prompt": "Elevated high-angle 35mm film still of an 8-year-old samurai boy trainee (or Jack in a white linen training kimono wrapped left-over-right) sitting cross-legged in calm meditation on a wet dark boulder beneath a freezing wintry mountain waterfall surrounded by snow-dusted cedars."
    },
    {
        "scene_id": "s_p044",
        "book_page": 44,
        "chapter": "3. Weapons",
        "text": "[Chapter 3 Opener] Three armored Sengoku samurai warriors standing ready with an asymmetric yumi longbow, katana sword, and long yari spear.",
        "camera_angle": "low_angle_heroic",
        "camera_desc": "dramatic low-angle heroic shot looking upward",
        "prompt": "Dramatic low-angle heroic 35mm film still of three armored Sengoku samurai warriors standing side-by-side on a misty highland plain: left warrior holding a 6-foot asymmetric yumi longbow, center warrior with hand on katana hilt worn edge-up at left hip, right warrior gripping a tall yari spear."
    },
    {
        "scene_id": "s_p058",
        "book_page": 58,
        "chapter": "4. Armor and Battles",
        "text": "[Chapter 4 Opener] Armored samurai on horseback and foot soldiers clash beneath fluttering clan banners on a misty feudal battlefield.",
        "camera_angle": "dynamic_diagonal_action",
        "camera_desc": "dynamic diagonal action-tracking shot",
        "prompt": "Dynamic diagonal action-tracking 35mm film still of a grand Sengoku battlefield with armored samurai cavalry charging alongside ashigaru spearmen in conical jingasa hats beneath tall vertical nobori clan banners and drifting mist."
    },
    {
        "scene_id": "s_p071",
        "book_page": 71,
        "chapter": "4. Armor and Battles",
        "text": "[Famous Samurai: Minamoto Yoshiie] The legendary 11th-century warrior commander in laced Heian o-yoroi armor.",
        "camera_angle": "medium_three_quarter",
        "camera_desc": "cinematic medium three-quarter heroic portrait",
        "prompt": "Cinematic medium three-quarter 35mm film still of Minamoto Yoshiie (late-30s Heian samurai commander) in authentic 11th-century crimson-and-black o-yoroi lamellar armor with wide boxy o-sode shoulder guards and gilt kuwagata kabuto helmet, looking alertly toward circling birds over a wooded valley."
    },
    {
        "scene_id": "s_p076",
        "book_page": 76,
        "chapter": "5. The Shadow Warriors",
        "text": "[Chapter 5 Opener] Two agile shinobi scale a sheer interlocking stone castle wall under moonlight.",
        "camera_angle": "high_angle_overhead",
        "camera_desc": "elevated high-angle vertigo shot looking down",
        "prompt": "Dramatic high-angle vertigo 35mm film still looking steeply down a towering curved ishigaki granite castle wall at night as two lean shinobi in loose dark-indigo cotton shinobi-shozoku and waraji straw sandals scale the stonework in cool moonlight."
    },
    {
        "scene_id": "s_p083",
        "book_page": 83,
        "chapter": "5. The Shadow Warriors",
        "text": "[Smoke and Light] Two shinobi kneel in the moonlit castle courtyard using a shielded candle inside a wooden bucket to read a secret map.",
        "camera_angle": "over_the_shoulder",
        "camera_desc": "cinematic over-the-shoulder nocturnal shot",
        "prompt": "Atmospheric over-the-shoulder 35mm nocturnal film still of two shinobi in dark-indigo cotton shinobi-shozoku kneeling behind a wooden fence in a moonlit castle courtyard, tilting a wooden bucket with a warm candle inside to illuminate a hand-drawn castle map on the ground."
    },
    {
        "scene_id": "s_p084",
        "book_page": 84,
        "chapter": "6. The Art of Being Sneaky",
        "text": "Can you spot the ninja? Along a busy feudal country road, disguised shinobi blend seamlessly among farmers, woodcutters, and wandering monks.",
        "camera_angle": "wide_panoramic",
        "camera_desc": "sweeping wide panoramic establishing shot",
        "prompt": "Sweeping wide panoramic 35mm film still of a busy unpaved feudal Japanese country road bordered by green rice paddies: everyday farmers in wide straw kasa hats, a woodcutter carrying firewood, and a wandering komuso monk in a woven basket hat with bamboo shakuhachi flute walking together in daylight."
    },
    {
        "scene_id": "s_p096",
        "book_page": 96,
        "chapter": "7. Ninja Fighting",
        "text": "[Chapter 7 Opener] Inside a shadowed wooden corridor lined with lattice sliding doors, a shinobi crouches alertly in stealth.",
        "camera_angle": "backlit_silhouette",
        "camera_desc": "atmospheric backlit rim-lit silhouette shot",
        "prompt": "Atmospheric backlit 35mm nocturnal film still inside a feudal Japanese wooden corridor lined with lattice shoji sliding doors, cool moonlight backlighting a crouched shinobi in dark-indigo shinobi-shozoku holding a short utility blade in total silence."
    },
    {
        "scene_id": "s_p103",
        "book_page": 103,
        "chapter": "7. Ninja Fighting",
        "text": "[Nightingale Floors] A shinobi creeps carefully across the polished cypress floorboards of Nijo Castle, where hidden nails chirp like birds at every step.",
        "camera_angle": "extreme_closeup_macro",
        "camera_desc": "low floor-level close-up tension shot",
        "prompt": "Dramatic low floor-level 35mm nocturnal film still along the polished cypress nightingale floorboards of Nijo Castle corridor as a dark-indigo clad shinobi inches forward lightly on fingertips and split-toe tabi in soft blue moonlight streaming through lattice doors."
    },
    {
        "scene_id": "s_p104",
        "book_page": 104,
        "chapter": "8. The End of Ninjas and Samurai",
        "text": "[Chapter 8 Opener] Modern Tokyo skyscrapers rise beneath snow-capped Mount Fuji and an airplane overhead, showing how Japan transformed into a modern nation.",
        "camera_angle": "wide_panoramic",
        "camera_desc": "sweeping wide panoramic modern cityscape shot",
        "prompt": "Sweeping wide panoramic 35mm film still of modern Tokyo's glass-and-steel skyscraper skyline stretching toward snow-capped Mount Fuji under sunlit clouds with a commercial jetliner flying high in the clear blue sky."
    },
    {
        "scene_id": "s_p111",
        "book_page": 111,
        "chapter": "8. The End of Ninjas and Samurai",
        "text": "[Living Heritage] Today, Japanese children visit historic shrines and stone water basins, preserving the timeless traditions of their ancestors.",
        "camera_angle": "medium_three_quarter",
        "camera_desc": "warm cinematic medium three-quarter shot",
        "prompt": "Warm cinematic 35mm film still of two young modern Japanese children standing respectfully beside a mossy carved stone water basin (chozubachi) with bamboo ladles inside a tranquil historic cedar shrine courtyard framed by stone lanterns and maple trees."
    }
]

# Pack 15 scenes into 3 sheets of 3x2 (6 + 6 + 3)
panel_labels = [
    "Panel 1 (Top-Left square)",
    "Panel 2 (Top-Center square)",
    "Panel 3 (Top-Right square)",
    "Panel 4 (Bottom-Left square)",
    "Panel 5 (Bottom-Center square)",
    "Panel 6 (Bottom-Right square)",
]

sheets = []
for si in range(3):
    chunk = missing_art_scenes[si * 6 : (si + 1) * 6]
    p_descs = []
    sids = []
    for pi in range(6):
        if pi < len(chunk):
            sc = chunk[pi]
            sids.append(sc['scene_id'])
            p_descs.append(f"{panel_labels[pi]} [{sc['camera_desc']}]: {sc['prompt']}")
        else:
            p_descs.append(f"{panel_labels[pi]} [sweeping wide panoramic shot]: Tranquil view of Mount Fuji and cedar forest at golden hour.")
    prompt = (
        "16:9 horizontal layout strictly divided into TWO regions: "
        "LEFT 84% of the canvas is a clean 3-column by 2-row (3x2) grid of SIX EQUAL 1:1 SQUARE photorealistic 35mm Kodak film stills "
        "separated by crisp thin pure-white (#FFFFFF) grid lines; "
        "RIGHT 16% of the canvas is COMPLETELY BLANK SOLID PURE WHITE (#FFFFFF) empty vertical margin with nothing in it. "
        "Zero text, zero labels, zero captions, zero borders, zero watermarks inside the 6 squares. "
        "Strict Japanese historical accuracy: all kimonos wrapped left-over-right (migi-mae), katana worn edge-up on left hip, authentic feudal armor and dark-indigo/earth-toned shinobi attire. "
        + " ".join(p_descs)
    )
    sheets.append({
        "sheet_id": f"sheet_art15_{si+1:02d}",
        "scene_ids": sids,
        "prompt": prompt
    })

out_json = os.path.join(DATA_DIR, 'missing_art15_sheets.json')
with open(out_json, 'w', encoding='utf-8') as f:
    json.dump({"scenes": missing_art_scenes, "sheets": sheets}, f, ensure_ascii=False, indent=2)

if os.path.exists(ASIDE_PWD):
    shutil.copy2(out_json, os.path.join(ASIDE_PWD, 'missing_art15_sheets.json'))
    print(f"Prepared 3 sheets for 15 missing illustration pages -> staged to {ASIDE_PWD}")
else:
    print(f"Prepared 3 sheets -> {out_json} (Aside pwd will be checked)")
