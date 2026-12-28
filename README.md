# Magic Tree House Fact Tracker: *Ninjas and Samurai* — Interactive Reader & Complete Production Hub

Full-featured photorealistic English reading website, Character & Background Consistency Bible, and 100% reproducible production pipeline built from the 125-page scanned book *Magic Tree House Fact Tracker: Ninjas and Samurai*.

## 🌐 Live Public Websites (GitHub Pages)
- **📖 Interactive Landscape Reader (502 1:1 Scenes · Fullscreen · Pinch-Zoom · TTS · Scan Compare):**  
  https://kingspledu.github.io/ninjas-and-samurai-reader/
- **🎭 Character & Background Consistency Bible (24 Characters · 2 Height Lineups · 20 Backgrounds):**  
  https://kingspledu.github.io/ninjas-and-samurai-reader/consistency.html
- **📦 Complete Production & Reproduction Hub (All Scripts, Prompts v3/v4, Historical Bible & JSON Data):**  
  https://kingspledu.github.io/ninjas-and-samurai-reader/hub.html

## 📊 Verified Production Metrics
- **PDF Direct Visual Audit (Phase 0):** 125 pages audited · **15 swapped left/right pairs (30 pages)** restored · **7 rotated 90° pages** corrected · 125 web scan thumbnails deployed for original scan comparison.
- **Consistency Bible (Phase 2):** **46 sheets** (24 character turnaround sheets + 2 tallest-to-shortest height lineups `176cm → 122cm` + 20 4-view background sheets), 1600×900 photorealistic 35mm Kodak film style.
- **1:1 Cinematic Illustrations (Phase 3):** **502 / 502 scenes** (487 sentence-by-sentence narrative scenes + 15 full-page chapter/diagram illustration scenes) · exact `640×640` 1:1 square · **0% watermark intrusion** · **0% consecutive duplicate camera angles** · **0 empty pages across pp. 10–111**.
- **3×2 High-Speed Watermark Isolation:** 16:9 (`1600×900`) canvas with left 84% (`1350×900`) holding 6 equal `450×450` 1:1 panels + right 16% (`250×900`) pure-white `#FFFFFF` watermark isolation margin (1.5× faster throughput at identical per-panel resolution).

## 📁 Repository Structure
- `index.html` — Full-featured Landscape Reader (`[Page | Landscape | Scroll | Fullscreen]`, Pinch-to-Zoom `1×–4×`, independent right scroll up to `70pt`, click-only Korean vocab popup up to `8.0×`, Web Speech TTS, original scan comparison).
- `consistency.html` — Interactive Character & Background Consistency Bible with height scale bar chart, filters, search, lightbox, and one-click token copy.
- `hub.html` — Complete Production & Reproduction Hub webpage with copyable v4/v3 master guidelines, Aside 10-account runner, historical accuracy rules, and links to every script & dataset.
- `data/` — Verified JSON datasets & JS bundles (`book_text.json`, `page_order_map.json`, `characters.json`, `backgrounds.json`, `scenes.json`, `historical_accuracy_guide.md`, `consistency_prompts.json`, `scene_sheets_3x2.json`, `reader_bundle.js`, `vocab_dict.js`, `illustrations_manifest.js`).
- `scripts/` — All Python automation, cropping, sanitization, and QA verification scripts.
- `docs/` — Reusable v4 & v3 Flow pipeline guidelines and Aside Browser 10-account JavaScript runner (`aside_flow_runner_v4.js`).
- `assets/` — 46 consistency sheets (`characters/`, `lineups/`, `backgrounds/`), 502 1:1 square scenes (`scenes/`), and 125 corrected scan comparison thumbnails (`scans/`).
