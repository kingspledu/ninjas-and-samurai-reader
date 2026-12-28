import os
import re
import json
import math

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')

with open(os.path.join(DATA_DIR, 'book_text.json'), 'r', encoding='utf-8') as f:
    book = json.load(f)
with open(os.path.join(DATA_DIR, 'characters.json'), 'r', encoding='utf-8') as f:
    chars_list = json.load(f)['characters']
with open(os.path.join(DATA_DIR, 'backgrounds.json'), 'r', encoding='utf-8') as f:
    bgs_list = json.load(f)['backgrounds']

chars_by_id = {c['id']: c for c in chars_list}
bgs_by_id = {b['id']: b for b in bgs_list}

# 8 Cinematic Dynamic Camera Angles (No consecutive duplicates EVER!)
CAMERA_POOL = [
    ("low_angle_heroic", "dramatic low-angle heroic shot looking upward"),
    ("wide_panoramic", "sweeping wide panoramic establishing shot"),
    ("extreme_closeup_macro", "intimate extreme close-up macro detail shot with shallow depth of field"),
    ("over_the_shoulder", "cinematic over-the-shoulder (OTS) perspective shot"),
    ("high_angle_overhead", "elevated high-angle bird's-eye shot looking down"),
    ("dynamic_diagonal_action", "dynamic diagonal action-tracking shot with kinetic energy"),
    ("backlit_silhouette", "atmospheric backlit rim-lit silhouette shot"),
    ("medium_three_quarter", "cinematic medium three-quarter character-in-environment shot"),
]

# Short locked visual anchors for compact, high-adherence 2x2 prompts
CHAR_SHORT = {
    'jack': 'Jack (8yo boy, round tortoiseshell glasses, red polo, navy hoodie, backpack)',
    'annie': 'Annie (7yo girl, wavy blonde pigtails, sage-green tee, denim overalls)',
    'minamoto_yoshiie': 'Minamoto Yoshiie (Heian samurai commander, crimson-black o-yoroi armor, gilt kuwagata kabuto)',
    'minamoto_yoritomo': 'Minamoto Yoritomo (Kamakura shogun, tall black eboshi cap, black sokutai robe left-over-right)',
    'tomoe_gozen': 'Tomoe Gozen (female samurai onna-musha, white hachimaki headband, indigo-gold o-yoroi over crimson brocade)',
    'minamoto_no_yoshinaka': 'Minamoto no Yoshinaka (Heian warlord, gold-navy o-yoroi armor, black kabuto)',
    'hojo_soun': 'Hojo Soun (elder Sengoku samurai patriarch, chonmage, dark charcoal kimono left-over-right, hakama)',
    'oda_nobunaga': 'Oda Nobunaga (Sengoku warlord, sharp features, black tosei-gusoku armor, crimson-gold jinbaori)',
    'miyamoto_musashi': 'Miyamoto Musashi (tall rugged ronin, untamed tied-back hair, dark indigo kimono left-over-right, two swords edge-up on left hip)',
    'matsuo_basho': 'Matsuo Basho (shaved-head Edo poet, earth-brown cotton kimono left-over-right)',
    'samurai_warrior': 'Sengoku samurai warrior (chonmage, navy-laced tosei-gusoku armor, kabuto, katana edge-up on left hip)',
    'daimyo_warlord': 'feudal daimyo lord (gilded black armor, forest-green brocade jinbaori, iron gunbai fan)',
    'japanese_emperor': 'Kyoto emperor (russet-gold silk sokutai court robes left-over-right, black kanmuri crown)',
    'samurai_wife': 'samurai wife (neat low bun, indigo-plum silk kosode kimono left-over-right, brocade obi)',
    'samurai_boy_trainee': '8yo samurai boy trainee (boy topknot, dark-blue cotton kimono left-over-right, gray hakama)',
    'samurai_sword_master': 'elder samurai sword master (graying chonmage, slate-gray kimono left-over-right, oak bokken)',
    'swordsmith': 'master swordsmith (white priest-style shiro-shozoku robe left-over-right, black eboshi, hammer)',
    'ashigaru_foot_soldier': 'ashigaru peasant foot soldier (conical iron jingasa hat, iron breastplate over brown hemp tunic)',
    'ninja_master_jonin': 'ninja master jonin (silver-streaked hair, weathered dark-indigo mountain clothes left-over-right)',
    'shinobi_operative_genin': 'shinobi operative (loose dark-indigo/charcoal cotton shinobi-shozoku left-over-right, cloth hood, kyahan, waraji)',
    'ninja_trainee_youth': '9yo mountain ninja trainee (tied-back black hair, muted-brown hemp work tunic left-over-right, waraji)',
    'disguised_farmer_kasa': 'feudal farmer/disguised shinobi (wide conical straw kasa hat, patched indigo-brown hemp tunic left-over-right)',
    'komuso_flute_monk': 'wandering komuso monk (deep woven reed tengai basket hat, dark-slate monk robe left-over-right, bamboo shakuhachi flute)',
    'portuguese_sailor_1543': '1543 Portuguese sailor (bearded mariner, wool doublet, wooden-stock matchlock arquebus)',
}

BG_SHORT = {
    'bg_countryside_fuji': 'feudal Japanese countryside with terraced rice paddies and Mount Fuji',
    'bg_fishing_farming_village': 'small thatched feudal Japanese coastal/mountain village',
    'bg_kyoto_imperial_court': 'Kyoto Imperial Palace courtyard with white gravel and cypress roofs',
    'bg_castle_town_jokamachi': 'bustling feudal wooden castle town street below hilltop castle',
    'bg_himeji_castle': 'soaring white-plaster Himeji Castle atop sloped ishigaki stone walls',
    'bg_samurai_mansion_interior': 'samurai residence interior with tatami mats, painted fusuma and shoji screens',
    'bg_samurai_dojo_grounds': 'traditional dark-cypress samurai dojo opening onto outdoor training yard',
    'bg_kyoto_garden_teahouse': 'rustic thatched Kyoto garden teahouse in mossy bamboo grove',
    'bg_mountain_waterfall_snow': 'freezing wintry mountain waterfall over snow-dusted dark granite rocks',
    'bg_swordsmith_forge': 'dimly lit Japanese swordsmith forge with glowing charcoal hearth and shimenawa rope',
    'bg_island_coast_1543': 'rocky 1543 southern Japanese island coast with shipwrecked Portuguese caravel',
    'bg_sengoku_battlefield': 'misty Sengoku battlefield plain with fluttering clan nobori banners and smoke',
    'bg_duel_shore_night_ricefield': 'windswept pebble shore with wooden boat and moonlit rural rice fields',
    'bg_stone_castle_wall': 'steep curved ishigaki granite castle wall rising above dark moonlit moat',
    'bg_iga_mountain_ninja_village': 'fog-shrouded Iga mountain ninja village with thatched houses and hilltop timber fort',
    'bg_moonlit_castle_rooftops': 'moonlit feudal castle tiled rooftops, cedar fences, and warm distant lanterns',
    'bg_rural_feudal_road': 'unpaved feudal Japanese country road bordered by tall cedars and rice fields',
    'bg_duckweed_pond': 'still forest pond thickly covered in green floating duckweed',
    'bg_nijo_castle_nightingale_floor': 'polished cypress wooden corridor of Nijo Castle with lattice shoji doors',
    'bg_modern_japan_heritage': 'modern Japan blending Tokyo skyline, Mount Fuji, preserved castles and autumn festival',
}


def split_sentences(text):
    text = re.sub(r'\s+', ' ', text).strip()
    if not text:
        return []
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z"\'\*0-9])', text)
    return [s.strip() for s in parts if s.strip()]


def detect_characters(text, bp):
    t = text.lower()
    found = []
    rules = [
        ('jack', ['jack', 'our ', 'we ', 'us ']),
        ('annie', ['annie']),
        ('minamoto_yoshiie', ['yoshiie']),
        ('minamoto_yoritomo', ['yoritomo']),
        ('tomoe_gozen', ['tomoe', 'gozen']),
        ('minamoto_no_yoshinaka', ['yoshinaka']),
        ('hojo_soun', ['hojo', 'soun']),
        ('oda_nobunaga', ['nobunaga', 'oda ']),
        ('miyamoto_musashi', ['musashi', 'yoshioka']),
        ('matsuo_basho', ['basho', 'haiku', 'old pond']),
        ('portuguese_sailor_1543', ['portugal', 'portuguese', 'shipwreck']),
        ('swordsmith', ['sword maker', 'swordsmith', 'hammered layers', 'forged']),
        ('japanese_emperor', ['emperor']),
        ('daimyo_warlord', ['daimyo', 'warlord', 'lord']),
        ('samurai_wife', ['wives', 'wife', 'mother', 'women', 'girls']),
        ('samurai_boy_trainee', ['samurai boy', 'samurai kids', 'samurai students', 'age of five', 'student']),
        ('samurai_sword_master', ['sword master', 'tea master', 'teacher', 'teachers']),
        ('ashigaru_foot_soldier', ['foot soldier', 'horo', 'messenger', 'draft', 'cone-shaped metal']),
        ('komuso_flute_monk', ['flute', 'shakuhachi', 'monk', 'priest']),
        ('disguised_farmer_kasa', ['kasa', 'straw hat', 'farmer', 'merchant', 'woodcutter', 'disguise']),
        ('ninja_master_jonin', ['jonin', 'ninja master', 'head ninja', 'guild']),
        ('ninja_trainee_youth', ['ninja children', 'ninja girls', 'young ninja', 'five or six', 'balance']),
        ('shinobi_operative_genin', ['ninja', 'shinobi', 'genin', 'spy', 'spies', 'spying', 'sneak', 'shuriken', 'fukiya', 'chigiriki', 'noroshi', 'blowgun', 'nightingale']),
        ('samurai_warrior', ['samurai', 'warrior', 'shogun', 'sword', 'katana', 'wakizashi', 'yumi', 'spear', 'yari', 'armor', 'helmet', 'bushido', 'tessen', 'gumbai', 'gun', 'cannon', 'battle']),
    ]
    for cid, kws in rules:
        if any(kw in t for kw in kws):
            if cid not in found:
                found.append(cid)
    if not found:
        if bp in (10, 11):
            found = ['jack', 'annie']
        elif 76 <= bp <= 104:
            found = ['shinobi_operative_genin']
        elif bp in (70, 71):
            found = ['minamoto_yoshiie']
        elif bp in (72, 73):
            found = ['miyamoto_musashi']
        elif bp in (74, 75):
            found = ['tomoe_gozen']
        else:
            found = ['samurai_warrior']
    return found[:2]


def detect_background(text, bp):
    t = text.lower()
    if any(k in t for k in ['himeji', 'white heron', 'stone drop', 'loophole']):
        return 'bg_himeji_castle'
    if any(k in t for k in ['nijo', 'nightingale']):
        return 'bg_nijo_castle_nightingale_floor'
    if any(k in t for k in ['tea ceremony', 'teahouse', 'tea bowl', 'whisk']):
        return 'bg_kyoto_garden_teahouse'
    if any(k in t for k in ['waterfall', 'barefoot in the snow', 'freezing']):
        return 'bg_mountain_waterfall_snow'
    if any(k in t for k in ['sword maker', 'hammered', 'steel', 'blade']) and bp in (52, 53, 54):
        return 'bg_swordsmith_forge'
    if any(k in t for k in ['portugal', 'shipwreck']) or bp == 54 and 'matchlock' in t:
        return 'bg_island_coast_1543'
    if any(k in t for k in ['duckweed', 'underwater', 'pond']):
        return 'bg_duckweed_pond'
    if any(k in t for k in ['emperor', 'kyoto']) and bp <= 18:
        return 'bg_kyoto_imperial_court'
    if any(k in t for k in ['iga', 'hilltop fort', 'mountain']):
        return 'bg_iga_mountain_ninja_village'
    if any(k in t for k in ['sawayama', 'lantern', 'roof', 'wall', 'candle', 'smoke', 'chalk', 'night']):
        return 'bg_moonlit_castle_rooftops'
    if any(k in t for k in ['modern', 'today', 'tv', 'festival', '1868', '1876', 'government office', 'cities grew']):
        return 'bg_modern_japan_heritage'
    if bp in (72, 73):
        return 'bg_duel_shore_night_ricefield'
    if bp in (58, 59, 62, 66, 67, 68, 69, 70, 74, 75, 106):
        return 'bg_sengoku_battlefield'
    if bp in (28, 31, 32, 36, 37, 38, 39):
        return 'bg_samurai_mansion_interior'
    if bp in (33, 34, 35, 42, 46, 47):
        return 'bg_samurai_dojo_grounds'
    if bp in (19, 20, 65):
        return 'bg_castle_town_jokamachi'
    if bp in (84, 85, 86, 87, 88, 90, 92):
        return 'bg_rural_feudal_road'
    if bp in (76, 96, 97, 98, 99, 100, 101):
        return 'bg_stone_castle_wall'
    if bp in (78, 79, 80, 81, 94, 95, 105, 107):
        return 'bg_iga_mountain_ninja_village'
    if bp in (15, 21, 23):
        return 'bg_fishing_farming_village'
    return 'bg_countryside_fuji'


def pick_camera_angle(text, prev_angle, used_in_sheet):
    t = text.lower()
    # Semantic preference order based on sentence content
    prefs = []
    if any(k in t for k in ['sword', 'blade', 'shuriken', 'dart', 'fan', 'brush', 'ink', 'tea', 'helmet', 'teeth', 'hair', 'rice', 'chalk', 'koku', 'nail', 'floor', 'mask', 'arrow', 'flute', 'kasa']):
        prefs.append('extreme_closeup_macro')
    if any(k in t for k in ['gallop', 'charge', 'jump', 'climb', 'leap', 'fight', 'battle', 'duel', 'attack', 'shoot', 'throw', 'slash', 'escape', 'burn', 'fire']):
        prefs.append('dynamic_diagonal_action')
    if any(k in t for k in ['castle', 'emperor', 'shogun', 'daimyo', 'warlord', 'noble', 'proud', 'tall', 'wall', 'tower']):
        prefs.append('low_angle_heroic')
    if any(k in t for k in ['night', 'shadow', 'secret', 'dark', 'smoke', 'candle', 'hide', 'hiding', 'silent', 'invisible', 'moon']):
        prefs.append('backlit_silhouette')
    if any(k in t for k in ['island', 'mountain', 'japan', 'village', 'field', 'forest', 'army', 'armies', '30,000', '40,000', 'clan', 'country', 'city', 'cities']):
        prefs.append('wide_panoramic')
    if any(k in t for k in ['birds', 'tree', 'branch', 'pond', 'roof', 'map', 'trap', 'surround', 'march']):
        prefs.append('high_angle_overhead')
    if any(k in t for k in ['bow', 'teacher', 'master', 'spy', 'watch', 'guard', 'enemy', 'talk', 'order', 'rule']):
        prefs.append('over_the_shoulder')

    # Add remaining angles in deterministic rotated order
    for code, _ in CAMERA_POOL:
        if code not in prefs:
            prefs.append(code)

    # First try: not equal to prev_angle AND not already used in current 2x2 sheet
    for code in prefs:
        if code != prev_angle and code not in used_in_sheet:
            return code
    # Fallback: at minimum strictly not equal to prev_angle
    for code in prefs:
        if code != prev_angle:
            return code
    return CAMERA_POOL[0][0]


camera_desc_map = dict(CAMERA_POOL)

# Build scenes (1 sentence = 1 scene) across pp. 10-110
scenes = []
prev_angle = None
sheet_used = set()

for p in book['pages']:
    bp = p['book_page']
    if not (10 <= bp <= 110):
        continue
    ch = p.get('chapter', '')
    for para in p.get('body_paragraphs', []):
        for sent in split_sentences(para):
            idx = len(scenes)
            if idx % 4 == 0:
                sheet_used = set()
            angle = pick_camera_angle(sent, prev_angle, sheet_used)
            assert angle != prev_angle, f"Duplicate consecutive angle at s{idx+1:03d}"
            prev_angle = angle
            sheet_used.add(angle)

            cids = detect_characters(sent, bp)
            bgid = detect_background(sent, bp)
            sid = f"s{idx+1:03d}"
            scenes.append({
                'scene_id': sid,
                'index': idx + 1,
                'book_page': bp,
                'chapter': ch,
                'text': sent,
                'characters': cids,
                'background': bgid,
                'camera_angle': angle,
                'camera_desc': camera_desc_map[angle],
                'image': f"assets/scenes/{sid}.jpg",
            })

# Verify 0% consecutive duplicate camera angles
for i in range(1, len(scenes)):
    assert scenes[i]['camera_angle'] != scenes[i - 1]['camera_angle'], f"Consecutive duplicate at {i}"

with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
    json.dump({'total_scenes': len(scenes), 'scenes': scenes}, f, ensure_ascii=False, indent=2)

# Build 2x2 Sheet Prompts (16:9 canvas: LEFT 56% = exact 1:1 square 2x2 grid, RIGHT 44% = pure white #FFFFFF watermark margin)
sheets = []
num_sheets = math.ceil(len(scenes) / 4)
panel_labels = [
    "Panel 1 (Top-Left square)",
    "Panel 2 (Top-Right square)",
    "Panel 3 (Bottom-Left square)",
    "Panel 4 (Bottom-Right square)",
]

for si in range(num_sheets):
    chunk = scenes[si * 4 : (si + 1) * 4]
    # Pad last sheet cleanly if < 4
    panel_descs = []
    scene_ids = []
    for pi in range(4):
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
                f"{panel_labels[pi]} [sweeping wide panoramic shot]: Peaceful misty view of Mount Fuji and historic Japanese pine forest."
            )

    prompt = (
        f"16:9 horizontal layout strictly divided into TWO regions: "
        f"LEFT 56% of the canvas is a clean 2x2 grid of FOUR EQUAL 1:1 SQUARE photorealistic 35mm Kodak film stills "
        f"separated by crisp thin pure-white (#FFFFFF) cross lines; "
        f"RIGHT 44% of the canvas is COMPLETELY BLANK SOLID PURE WHITE (#FFFFFF) empty margin with nothing in it. "
        f"Zero text, zero labels, zero captions, zero borders, zero watermarks inside the 4 squares. "
        f"Strict Japanese historical accuracy: all kimonos wrapped left-over-right (migi-mae), katana worn edge-up on left hip, authentic feudal armor and dark-indigo/earth-toned shinobi attire. "
        + " ".join(panel_descs)
    )
    sheets.append({
        'sheet_id': f"sheet_{si+1:03d}",
        'sheet_index': si + 1,
        'scene_ids': scene_ids,
        'angles': [sc['camera_angle'] for sc in chunk],
        'prompt': prompt,
    })

# Verify every 4-panel sheet has 4 distinct camera angles
distinct_4 = sum(1 for sh in sheets if len(set(sh['angles'])) == len(sh['angles']))

with open(os.path.join(DATA_DIR, 'scene_sheets.json'), 'w', encoding='utf-8') as f:
    json.dump({'total_sheets': len(sheets), 'total_scenes': len(scenes), 'sheets': sheets}, f, ensure_ascii=False, indent=2)

print(f"Scenes built: {len(scenes)} (0 consecutive duplicate camera angles verified!)")
print(f"2x2 Sheets built: {len(sheets)} ({distinct_4}/{len(sheets)} sheets have 100% distinct panel angles)")
