# <Topic> — beat sheet (skill: meanwhile-mayank-style-reels)

Voice: `assets/audio/voiceover.mp3` (<length> s). Word times: `transcript/words.tsv` (scripts/transcribe.sh).
1080×1920, 30 fps. The fixed notebook page is CSS-generated; do not plan a new full-frame background plate per scene.
Image IDs: P = photo / subject / cut-out prop; D = SVG / HTML-drawn diagram or doodle.

| # | Time (s) | Spoken | Title (charcoal / orange word) | Page composition | Visual state / keyframe IDs | What visibly changes + pivot | Camera / transition | SFX | Rest box (x, y, w) |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 0.00–1.30 | <first words> | <charcoal phrase> | <main photo / diagram zone> | <P1_idle / D1_start> | <image reveal / draw-on / object entry> | gentle push | paper_whoosh | P1: 110, 620, 760 |
| A2 | 1.30–2.40 | <...> | <orange emphasis word> | <same page, close-up detail> | <P1_active / D1_complete> | <real action / arrow trace / state change> | push → named detail (on "<word>") | pencil / click | |
| B1 | 2.40–3.10 | <...> | <new phrase> | <page crop / next diagram region> | <new view / same continuity ID> | <meaningful image or sketch action> | page-slide / line-led wipe | whoosh | |
| … | | | | | | | | |
| **MUSIC SWITCH** | <t> | <first "fix" words> | | | dark bed → calm lo-fi (scripts/music_bed.sh) | | | |

**Title colours:** charcoal for the phrase; warm orange for the one key word / phrase. Use red/orange only when a real warning or result needs emphasis.

**Check before making any image:**
- [ ] No gap over 2 s without a meaningful visual action (reveal, movement, draw-on, state change or detail crop).
- [ ] Keep the same notebook page; recompose / reframe the content about every 2.5–4 s or when the idea changes.
- [ ] Every camera move points at what the words name, landing on that word (`references/camera_to_explain.md`);
      cause → effect = travel, how many = pull-back, a hit = shake; at least 5 kinds of move across the reel.
- [ ] Hook: 2–3 fast actions / reveals in the first 4 s before the main question title lands.
- [ ] Titles are compact charcoal phrases with one warm-orange emphasis; every line fits (`scripts/fit_titles.py`).
- [ ] Every resting object has its own box; no box crosses another or the upper 25% title zone.
- [ ] Every recurring object has one continuity ID; matching state images keep the same geometry, scale, angle and light.
- [ ] Every moving mechanical part has its own layer, pivot/anchor and direction; body/housing stays separate.
- [ ] Every process is shown in causal order (input → transfer → mechanism → visible result); camera-only motion does not substitute for object action.
- [ ] Every number on screen has a source, or no source card.
- [ ] The music switch row is marked.

**Facts on screen:** <each number, and the source the card will quote word for word>
