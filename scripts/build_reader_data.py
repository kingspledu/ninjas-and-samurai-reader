import os
import json
from PIL import Image

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\ninjas-and-samurai-reader'
DATA_DIR = os.path.join(PROJ, 'data')
FIXED_SCANS = os.path.join(PROJ, 'scans_fixed')
WEB_SCANS = os.path.join(PROJ, 'assets', 'scans')
os.makedirs(WEB_SCANS, exist_ok=True)

with open(os.path.join(DATA_DIR, 'book_text.json'), 'r', encoding='utf-8') as f:
    book = json.load(f)
with open(os.path.join(DATA_DIR, 'scenes.json'), 'r', encoding='utf-8') as f:
    scenes = json.load(f)['scenes']

# 1. Generate compact web-optimized scan thumbnails (520px wide JPEG quality 72) for Scan Comparison
scan_bytes = 0
for bp in range(1, 126):
    src = os.path.join(FIXED_SCANS, f'book_p{bp:03d}.png')
    dst = os.path.join(WEB_SCANS, f'book_p{bp:03d}.jpg')
    if os.path.exists(src) and not os.path.exists(dst):
        im = Image.open(src).convert('RGB')
        if im.width > 520:
            nh = int(im.height * (520 / im.width))
            im = im.resize((520, nh), Image.Resampling.LANCZOS)
        im.save(dst, 'JPEG', quality=72, optimize=True)
    if os.path.exists(dst):
        scan_bytes += os.path.getsize(dst)

# 2. Build TOC
toc = [
    {"title": "Dear Readers (Jack & Annie)", "page": 10},
    {"title": "1. Ninjas and Samurai in Ancient Japan", "page": 13},
    {"title": "2. The Life of a Samurai", "page": 29},
    {"title": "3. Weapons", "page": 45},
    {"title": "4. Armor and Battles", "page": 59},
    {"title": "5. The Shadow Warriors", "page": 77},
    {"title": "6. The Art of Being Sneaky", "page": 85},
    {"title": "7. Ninja Fighting", "page": 97},
    {"title": "8. The End of Ninjas and Samurai", "page": 105},
    {"title": "Doing More Research", "page": 112},
    {"title": "Index", "page": 120},
]

# 3. Build reader_bundle.js
pages_compact = []
for p in book['pages']:
    pages_compact.append({
        'book_page': p['book_page'],
        'pdf_page': p['pdf_page'],
        'swapped': p['swapped'],
        'rotation_ccw': p['rotation_ccw'],
        'chapter': p.get('chapter', ''),
        'page_type': p.get('page_type', 'body'),
        'headings': p.get('headings', []),
        'body_paragraphs': p.get('body_paragraphs', []),
        'sidebars': p.get('sidebars', []),
        'captions': p.get('captions', []),
        'scan': f"assets/scans/book_p{p['book_page']:03d}.jpg",
    })

bundle = {
    'title': 'Ninjas and Samurai',
    'subtitle': 'Magic Tree House Fact Tracker (pp. 1–125)',
    'toc': toc,
    'pages': pages_compact,
    'scenes': scenes,
}

with open(os.path.join(DATA_DIR, 'reader_bundle.js'), 'w', encoding='utf-8') as f:
    f.write('window.READER_DATA = ' + json.dumps(bundle, ensure_ascii=False) + ';\n')

# 4. Build comprehensive English -> Korean vocabulary dictionary for click-only vocab popup
vocab = {
    "samurai": ["사무라이 (일본 봉건시대의 무사)", "SAM-uh-rye"],
    "ninja": ["닌자 (첩보·잠입·암살을 맡은 비밀 전사)", "NIN-juh"],
    "ninjas": ["닌자들 (비밀 첩보 전사들)", "NIN-juhz"],
    "shinobi": ["시노비 (닌자의 전통 일본어 명칭, '몰래 행동하다')", "shee-NOH-bee"],
    "shogun": ["쇼군 (일본의 최고 군사 통치자, 장군)", "SHOW-gun"],
    "shoguns": ["쇼군들 (일본 막부의 최고 무가 통치자들)", "SHOW-gunz"],
    "daimyo": ["다이묘 (성과 영지를 다스리던 봉건 영주)", "DIME-yoh"],
    "daimyos": ["다이묘들 (일본 봉건 시대의 지방 영주들)", "DIME-yohz"],
    "emperor": ["천황, 황제", "EM-per-er"],
    "feudal": ["봉건제의 (영주가 땅을 빌려주고 충성과 수확을 받는 제도)", "FYOO-dull"],
    "clan": ["씨족, 가문", "klan"],
    "clans": ["씨족들, 가문들", "klanz"],
    "koku": ["고쿠 (성인 1명이 1년 먹을 쌀의 양, 약 180리터)", "KOH-koo"],
    "bushido": ["무사도 (사무라이의 명예와 충성 규범)", "boo-SHEE-doh"],
    "bushi": ["부시 (무사, 전사)", "BOO-shee"],
    "kendo": ["검도 (목검·죽도로 익히는 일본 검술)", "KEN-doh"],
    "jujitsu": ["유술 (상대를 제압하고 넘어뜨리는 맨손 무술)", "joo-JIT-soo"],
    "waka": ["와카 (일본의 전통 정형시)", "WAH-kah"],
    "haiku": ["하이쿠 (5-7-5 음절의 일본 짧은 시)", "HYE-koo"],
    "yumi": ["유미 (2미터가 넘는 일본 전통 비대칭 장궁)", "YOO-mee"],
    "yari": ["야리 (일본 전통 직선형 창)", "YAH-ree"],
    "katana": ["카타나 (사무라이의 긴 일본도)", "kah-TAH-nah"],
    "wakizashi": ["와키자시 (카타나와 함께 차는 짧은 일본도)", "wah-kee-ZAH-shee"],
    "daisho": ["다이쇼 (긴 칼과 짧은 칼 한 쌍, '대소')", "DYE-show"],
    "matchlock": ["화승총 (심지에 불을 붙여 쏘는 초기 총기)", "MATCH-lok"],
    "gunsen": ["군센 (더위를 식히거나 신호용으로 쓴 접이식 부채)", "GOON-sen"],
    "tessen": ["텟센 (무기·방패로 쓰던 무거운 철제 접이식 부채)", "TES-sen"],
    "gumbai": ["군바이 (지휘관이 부대에 신호를 보내던 넓은 금속 부채)", "GOOM-bye"],
    "kimono": ["기모노 (일본 전통 의복)", "kee-MOH-noh"],
    "armor": ["갑옷, 방어구", "AR-mer"],
    "helmet": ["투구 (카부토)", "HEL-mit"],
    "chomage": ["촌마게 (사무라이 특유의 상투 머리)", "choh-MAH-geh"],
    "horo": ["호로 (전령이 화살을 막고 식별되도록 등에 맨 풍선형 망토)", "HOH-roh"],
    "horos": ["호로 (전령용 망토들)", "HOH-rohz"],
    "duel": ["결투 (두 무사가 무기로 겨루는 일대일 승부)", "DOO-ul"],
    "ninjutsu": ["인술 (은신·첩보·변장을 다루는 닌자의 기술)", "nin-JOOT-soo"],
    "noroshi": ["노로시 (연막탄·신호용 연기통)", "noh-ROH-shee"],
    "noroshis": ["노로시 (연막통들)", "noh-ROH-sheez"],
    "bo": ["보 (닌자가 훈련하던 긴 나무 봉)", "boh"],
    "kasa": ["카사 (얼굴과 무기를 숨길 수 있는 원뿔형 삿갓)", "KAH-sah"],
    "kasas": ["카사 (원뿔형 삿갓들)", "KAH-sahz"],
    "shakuhachi": ["샤쿠하치 (대나무 세로 피리, 닌자가 변장·무기로 활용)", "shah-koo-HAH-chee"],
    "shakuhachis": ["샤쿠하치 (대나무 피리들)", "shah-koo-HAH-cheez"],
    "jonin": ["조닌 (닌자 가문·길드의 우두머리, 상급 닌자)", "JOH-nin"],
    "genin": ["게닌 (실제 임무를 수행하던 하급 닌자)", "GEH-nin"],
    "chigiriki": ["치기리키 (속이 빈 막대 끝에 쇠사슬·철구를 숨긴 무기)", "chee-gee-REE-kee"],
    "shuriken": ["수리검 (던지거나 찌르는 금속 별·침 무기)", "shoo-REE-ken"],
    "fukiya": ["후키야 (독침을 불어 쏘는 대나무 바람총)", "foo-KEE-yah"],
    "nightingale": ["꾀꼬리 (밟으면 새소리가 나는 니조성의 경보 마루)", "NYE-ting-gayl"],
    "assassin": ["암살자 (중요한 인물을 몰래 해치는 사람)", "uh-SAS-in"],
    "assassins": ["암살자들", "uh-SAS-inz"],
    "ancient": ["고대의, 아주 오래된", "AYN-shunt"],
    "warrior": ["전사, 무사", "WOR-ee-er"],
    "warriors": ["전사들, 무사들", "WOR-ee-erz"],
    "sword": ["검, 칼", "sord"],
    "swords": ["검들, 칼들", "sordz"],
    "castle": ["성, 성곽", "KAS-ul"],
    "castles": ["성들, 성곽들", "KAS-ulz"],
    "honor": ["명예, 존엄", "ON-er"],
    "loyalty": ["충성, 충직함", "LOY-ul-tee"],
    "disguise": ["변장, 위장", "dis-GYZE"],
    "disguises": ["변장들, 위장들", "dis-GYZ-iz"],
    "secretive": ["비밀스러운, 은밀한", "SEE-krih-tiv"],
    "explosives": ["폭발물, 화약", "ik-SPLOH-sivz"],
    "volcanic": ["화산의", "vol-KAN-ik"],
    "merchant": ["상인", "MER-chunt"],
    "merchants": ["상인들", "MER-chunts"],
    "craftsmen": ["장인들, 수공업자들", "KRAFTS-mun"],
    "quiver": ["화살통", "KWIV-er"],
    "archery": ["궁술, 활쏘기", "AR-cher-ee"],
    "ceremony": ["의식, 예식 (다도 등)", "SER-uh-moh-nee"],
    "poetry": ["시, 시가", "POH-ih-tree"],
    "peasant": ["농민, 소작농", "PEZ-unt"],
    "battlefield": ["전장, 싸움터", "BAT-ul-feeld"],
    "weapon": ["무기", "WEP-un"],
    "weapons": ["무기들", "WEP-unz"],
    "fortress": ["요새, 산성", "FOR-tris"],
    "duckweed": ["개구리밥 (연못 수면을 덮는 작은 수생식물)", "DUK-weed"],
    "lantern": ["등불, 초롱", "LAN-tern"],
    "lanterns": ["등불들, 초롱들", "LAN-ternz"],
    "guild": ["길드, 동업 조합 (닌자 조직)", "gild"],
    "guilds": ["길드들, 조직들", "gildz"],
    "poison": ["독, 독약", "POY-zun"],
    "stealth": ["은신, 은밀한 움직임", "stelth"],
    "heritage": ["유산, 전통", "HER-ih-tij"],
    "ancestors": ["조상들, 선조들", "AN-ses-terz"],
    "respect": ["존중, 경의", "rih-SPEKT"],
    "glinting": ["반짝이는, 번쩍이는", "GLINT-ing"],
    "galloped": ["질주했다 (말이 힘차게 달렸다)", "GAL-upt"],
    "brutal": ["잔혹한, 치열한", "BROO-tul"],
    "undercover": ["비밀리에, 잠복하여", "un-der-KUV-er"],
    "guerrilla": ["게릴라 (기습·유격전)", "guh-RIL-uh"],
    "limber": ["유연한, 몸이 부드러운", "LIM-ber"],
    "quail": ["메추라기 (닌자가 몸을 웅크려 숨는 '메추라기 은신')", "kwayl"],
    "hammocks": ["해먹 (나무 사이에 매달아 쉬는 그물 침대)", "HAM-uks"],
    "shrine": ["신사, 사당", "shryne"],
    "teahouse": ["다실, 찻집", "TEE-hows"],
    "teahouses": ["다실들, 찻집들", "TEE-how-ziz"],
    "loopholes": ["총안·화살구멍 (성벽에서 화살과 총을 쏘는 틈)", "LOOP-hohlz"],
    "foundation": ["기초, 토대 (성의 석축)", "fown-DAY-shun"],
    "bamboo": ["대나무", "bam-BOO"],
    "arrow": ["화살", "AR-oh"],
    "arrows": ["화살들", "AR-ohz"],
    "spear": ["창", "speer"],
    "spears": ["창들", "speerz"],
    "shield": ["방패", "sheeld"],
    "shields": ["방패들", "sheeldz"],
    "banner": ["깃발, 군기", "BAN-er"],
    "banners": ["깃발들, 군기들", "BAN-erz"],
    "conch": ["소라고둥 (전장에서 신호용으로 불던 뿔나팔)", "konk"],
    "buddhist": ["불교의, 승려의", "BOO-dist"],
    "monk": ["승려, 스님", "munk"],
    "monks": ["승려들, 스님들", "munks"],
    "priest": ["사제, 승려", "preest"],
    "priests": ["사제들, 승려들", "preests"],
}

with open(os.path.join(DATA_DIR, 'vocab_dict.js'), 'w', encoding='utf-8') as f:
    f.write('window.VOCAB_DICT = ' + json.dumps(vocab, ensure_ascii=False) + ';\n')

print(f"Built reader_bundle.js ({len(pages_compact)} pages, {len(scenes)} scenes), vocab_dict.js ({len(vocab)} entries), web scans ({scan_bytes/(1024*1024):.1f} MB)")
