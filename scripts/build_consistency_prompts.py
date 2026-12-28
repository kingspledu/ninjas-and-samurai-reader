import os
import json

DATA_DIR = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader\data'
OUT_PATH = os.path.join(DATA_DIR, 'consistency_prompts.json')

with open(os.path.join(DATA_DIR, 'characters.json'), 'r', encoding='utf-8') as f:
    chars_data = json.load(f)
with open(os.path.join(DATA_DIR, 'backgrounds.json'), 'r', encoding='utf-8') as f:
    bgs_data = json.load(f)

STYLE_CHAR = (
    "Photorealistic 35mm Kodak film studio character turnaround reference sheet, "
    "neutral matte medium-gray studio backdrop, soft even diffused studio lighting, "
    "strictly zero text, zero labels, zero watermarks, zero borders, zero props display, zero expression grid"
)

HIST_GUARD = (
    "Historically accurate Japanese garment construction: any kimono or robe MUST be wrapped strictly left-over-right (migi-mae), "
    "any katana or wakizashi tucked at the left waist with cutting edge facing UP (ha-ue), "
    "authentic period fabrics and footwear (waraji/tabi), no modern zippers or fantasy anime elements"
)

jobs = []

# 1. 24 Standalone Character Turnaround Sheets (16:9)
for c in chars_data['characters']:
    is_modern = c['id'] in ('jack', 'annie')
    guard = (
        "Authentic modern 1990s/2000s American children's clothing, consistent face and age across all four views, no text or labels"
        if is_modern else HIST_GUARD
    )
    prompt = (
        f"16:9 horizontal editorial character consistency sheet of a single character ({c['age']}, {c['era']}): "
        f"{c['prompt_token']}. "
        f"Layout from left to right on seamless neutral medium-gray studio background: "
        f"(1) large sharp chest-up front portrait occupying the left 40% of the frame, "
        f"(2) smaller clean 90-degree side profile head-and-shoulders view showing nose, jawline, and hair silhouette, "
        f"(3) full-body front standing view from top of head to bottom of footwear with zero cropping, "
        f"(4) full-body rear standing view from head to footwear showing back of hair, clothing, and armor/sash details. "
        f"Identical face, hair, body build, clothing, and footwear across all four views. "
        f"{guard}. {STYLE_CHAR}."
    )
    jobs.append({
        'id': f"char_{c['id']}",
        'category': 'character',
        'ref_id': c['id'],
        'name': c['name'],
        'output_rel': f"assets/characters/{c['id']}.png",
        'prompt': prompt,
    })

# 2. 2 Height Comparison Lineup Sheets (16:9, tallest -> shortest left-to-right)
chars_by_id = {c['id']: c for c in chars_data['characters']}

lineup_groups = [
    (
        'lineup_1_historical_samurai',
        'Height Lineup 1 — Historical Figures & Samurai Society (176cm → 163cm)',
        [
            'miyamoto_musashi', 'portuguese_sailor_1543', 'oda_nobunaga', 'minamoto_no_yoshinaka',
            'daimyo_warlord', 'minamoto_yoshiie', 'minamoto_yoritomo', 'samurai_warrior',
            'hojo_soun', 'japanese_emperor', 'swordsmith', 'samurai_sword_master'
        ]
    ),
    (
        'lineup_2_ninja_family_guides',
        'Height Lineup 2 — Ninjas, Samurai Family & Fact Tracker Guides (164cm → 122cm)',
        [
            'ninja_master_jonin', 'komuso_flute_monk', 'tomoe_gozen', 'matsuo_basho',
            'shinobi_operative_genin', 'ashigaru_foot_soldier', 'disguised_farmer_kasa', 'samurai_wife',
            'jack', 'ninja_trainee_youth', 'samurai_boy_trainee', 'annie'
        ]
    )
]

for lid, lname, id_list in lineup_groups:
    # Sort strictly tallest -> shortest
    sorted_chars = sorted([chars_by_id[cid] for cid in id_list], key=lambda x: -x['height_cm'])
    roster_desc = "; ".join([
        f"({idx+1}, {c['height_cm']}cm) {c['name']}: {c['prompt_token']}"
        for idx, c in enumerate(sorted_chars)
    ])
    prompt = (
        f"16:9 wide horizontal photorealistic 35mm film casting height comparison lineup sheet of {len(sorted_chars)} characters "
        f"standing straight facing forward side-by-side on the exact same flat horizontal studio floor line, "
        f"full body from top of head to soles of shoes with zero cropping, strictly ordered from TALLEST on the far left to SHORTEST on the far right: "
        f"{roster_desc}. "
        f"Seamless neutral light-gray studio wall with very faint thin horizontal height-reference lines only, strictly NO numbers, NO text, NO labels, NO watermarks. "
        f"Soft even studio lighting. {HIST_GUARD}."
    )
    jobs.append({
        'id': lid,
        'category': 'lineup',
        'ref_id': lid,
        'name': lname,
        'output_rel': f"assets/lineups/{lid}.png",
        'prompt': prompt,
    })

# 3. 20 Background 4-View Consistency Sheets (16:9)
for b in bgs_data['backgrounds']:
    prompt = (
        f"16:9 horizontal 2x2 four-panel photorealistic 35mm Kodak film location consistency reference sheet "
        f"for {b['name']} ({b['era']}), separated by thin crisp white hairlines, zero text, zero labels, zero watermarks, no people foreground: "
        f"Top-Left panel: wide establishing panoramic view of {b['prompt_token']}. "
        f"Top-Right panel: medium architectural and environmental angle showing authentic period timber, stone, foliage, and spatial depth of {b['name']}. "
        f"Bottom-Left panel: close-up detail study of authentic historical materials, textures, joinery, stonework, or natural elements of {b['name']}. "
        f"Bottom-Right panel: atmospheric golden-hour or moonlit lighting mood study of {b['name']}. "
        f"Strictly historically accurate Japanese architecture and landscape for {b['era']}, no modern utility poles or anachronisms in feudal scenes."
    )
    jobs.append({
        'id': f"bg_{b['id']}",
        'category': 'background',
        'ref_id': b['id'],
        'name': b['name'],
        'output_rel': f"assets/backgrounds/{b['id']}.png",
        'prompt': prompt,
    })

with open(OUT_PATH, 'w', encoding='utf-8') as f:
    json.dump({'total_jobs': len(jobs), 'jobs': jobs}, f, ensure_ascii=False, indent=2)

print(f"Wrote {len(jobs)} consistency jobs -> {OUT_PATH}")
print("Breakdown:", {cat: sum(1 for j in jobs if j['category'] == cat) for cat in ['character', 'lineup', 'background']})
