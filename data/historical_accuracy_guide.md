# Historical Accuracy & Multi-Stage Verification Bible
## *Magic Tree House Fact Tracker: Ninjas and Samurai* (Feudal Japan to Modern Japan)

This bible governs **every** character sheet, background 4-view sheet, and 1:1 sentence illustration. All images use a **photorealistic 35mm Kodak film still** aesthetic with strict historical fidelity to Japanese history.

---

## 1. Non-Negotiable Historical Rules (Zero-Tolerance QA Checklist)

| # | Domain | Historically Accurate Rule (REQUIRED) | Common AI / Hollywood Error (FORBIDDEN) |
|---|---|---|---|
| 1 | **Kimono Wrapping (`Migi-mae`)** | **Left lapel ALWAYS crosses OVER the right lapel** (forms a lowercase `y` shape on the chest). | Right-over-left (`hidari-mae`) — reserved exclusively for dressing the deceased in Japan. **Immediate FAIL.** |
| 2 | **Katana / Wakizashi Wear** | Worn tucked into the *obi* sash on the **left hip**, **cutting edge facing UP (`ha-ue`)** for quick draw; *daishō* = long *katana* + shorter *wakizashi*. | Edge facing down (except *tachi* slung from cords in Heian/Kamakura armor), worn on the right hip, or strapped across the back. **Immediate FAIL.** |
| 3 | **True Shinobi (Ninja) Attire** | In daylight/public: **ordinary peasant/farmer clothes, *komusō* monk robes, merchant/woodcutter outfits, or *kasa* straw hats**. For night infiltration: loose, practical **dark indigo (`kon`), charcoal-brown, or muted earth-toned** *shinobi shōzoku* with *kyahan* shin wraps and *waraji* straw sandals. | Glossy modern spandex/tight black Hollywood ninja pajamas, bright red sashes, fantasy glowing blades, or straight "ninjato" strapped on the back in broad daylight. **Immediate FAIL.** |
| 4 | **Samurai Armor by Era** | **Heian / Kamakura (1039–1247 — Minamoto Yoshiie, Yoritomo, Tomoe Gozen):** boxy *ō-yoroi* laced lamellar armor (`kozane`) with large rectangular *ō-sode* shoulder guards and *kabuto* with sweeping *kuwagata* crests. **Sengoku / Azuchi-Momoyama (1467–1603 — Oda Nobunaga, Hojo Soun, Musashi era):** streamlined *tōsei-gusoku* iron-plate & laced scale armor (`do`), *menpō* iron face mask, *sashimono* back banner. | Fantasy spiked armor, Western plate mail, or mixing Heian *ō-yoroi* with Edo/Meiji modern uniforms. |
| 5 | **Samurai Hair (`Chonmage`)** | Adult Sengoku/Edo samurai: shaved pate (`sakayaki`) with oiled topknot tied back (`chonmage`). Heian/Kamakura warriors: full hair tied in topknot often under an *eboshi* cap. | Modern undercut fades, anime spiky hair, or anachronistic hairstyles. |
| 6 | **Weapons Accuracy** | ***Yumi* bow:** asymmetric Japanese longbow over 6 feet (2+ meters) tall, gripped ~1/3 from the bottom. ***Yari* spear:** straight double-edged blade on long lacquered shaft. ***Tanegashima* matchlock (1543+):** brass/iron barrel, burning slow-match cord, no flintlock/modern rifle scope. ***Tessen* & *Gunbai*:** authentic folding iron fan / solid metal-wood war fan. ***Shuriken* & *Fukiya*:** forged dark iron stars/spikes (not shiny plastic props), simple lacquered bamboo blowgun. | Symmetric European short bows, modern firearms, oversized fantasy anime swords. |
| 7 | **Architecture & Interiors** | Castles: sloped interlocking stone foundation (*ishigaki*), white plaster walls (*shikkui*), curved dark clay roof tiles (*kawara*), golden *shachihoko* roof ornaments (Himeji/Sawayama/Nijo). Interiors: woven *tatami* mats with dark cloth borders, translucent *shoji* paper screens, painted *fusuma* sliding doors, cedar *engawa* verandas, *uguisubari* wooden nightingale floorboards. | Chinese Ming/Qing red-pillar palaces, European stone castles with crenellations, modern electrical switches/glass windows in feudal scenes. |
| 8 | **Footwear & Props** | Woven straw sandals (*waraji*), split-toe socks (*tabi*), wooden *geta* or *zōri* outdoors; **barefoot or *tabi* ONLY indoors on *tatami***. Authentic wooden buckets, ceramic tea bowls (*chawan*), bamboo whisk (*chasen*), hand-forged tools. | Wearing outdoor shoes/sandals on *tatami* mats, modern zippers, plastic props, or legible gibberish pseudo-kanji text. |
| 9 | **Jack & Annie (Guides)** | Modern American siblings (Jack: 8yo boy, brown hair, round tortoiseshell glasses, backpack/notebook; Annie: 7yo girl, shoulder-length blonde/light-brown hair). When depicted in historical costume segments (e.g., samurai school or disguised in ninja gear per book illustrations), keep their exact faces/ages while ensuring the Japanese garments follow Rule #1–#3. | Aging them into teenagers, losing Jack's glasses, or inconsistent faces across scenes. |

---

## 2. Multi-Stage Verification Protocol

1. **Stage A — Bible & Entity Approval (Phase 1):** Verify every character, height, era, and background against the exact transcribed text of *Ninjas and Samurai*.
2. **Stage B — Pre-Generation Prompt Audit (Phase 2 & 3):** Automated check + expert review of every prompt before sending to Aside `FLOW`:
   - Contains locked `prompt_token` for all present characters & backgrounds.
   - Contains explicit era-accurate historical cues (`left-over-right kimono`, `katana edge-up on left hip`, `no text/watermarks`).
   - Enforces **cinematic dynamic camera angle** and **0% consecutive duplicate angles** (`camera_angle[N] != camera_angle[N-1]`).
3. **Stage C — Post-Generation Visual Historical QA (Phase 2 & 3):** Direct visual inspection of generated sheets and 1:1 cropped PNGs against Rules #1–#9.
4. **Stage D — Quarantine & Auto-Regeneration:** Any image failing historical accuracy, anatomy, character consistency, watermark isolation, or aspect ratio (1:1) is logged to `data/qa_rejects.json` with exact failure reason and regenerated with strengthened corrective tokens until **PASS**.
