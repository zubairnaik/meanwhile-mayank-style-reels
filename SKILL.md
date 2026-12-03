---
name: meanwhile-mayank-style-reels
description: >-
  Makes 9:16 science / myth-buster explainer Reels and Shorts in a continuous notebook-page editorial style
  based on the user's uploaded reference video: warm off-white paper, left binding holes, a subtle centre fold,
  charcoal condensed titles with orange word emphasis, photographic / 3D visuals and animated hand-drawn diagrams.
  Every beat visibly progresses, not a slideshow. It preserves the existing free HyperFrames + GSAP + FFmpeg
  workflow and bundled assets. The older MM tabletop / studio look is optional only when explicitly requested. For
  mechanism or anatomy topics, it improves the same workflow with photoreal 3D-looking layered parts, cutaways,
  matched states, causal component motion and denser frame QC. Free and local (HyperFrames, rembg, whisper.cpp,
  ffmpeg), no paid credits; it does not silently switch to a paid cloud video pipeline. "/meanwhile-mayank-style-reels start"
  runs a guided start for beginners: setup check and install, then all questions at once (topic, script or
  voice-over, length, images, music); "continue" resumes a reel from its PROGRESS.md. Use it whenever the user
  says "Meanwhile Mayank style", "MM style", "like the chai video", "tactile 3D explainer reel", "science reel
  with props", or wants a Hindi/Hinglish voice-over or topic turned into a reel like this, or to fix a reel in
  this style that looks like a slideshow. It also has a science-story mode for 95-120 s body-mystery reels
  (one human, one mechanism chain, one real study, photoreal 3D anatomy instead of flat props): after install,
  show the 10 topics first and let the user pick by number; after the pick, build the reel directly with no
  further questions and no intermediate approvals.
---

# Notebook-page explainer reels

Turn a voice-over into a moving editorial notebook page: the same warm paper, binding holes and centre fold remain
visible while photos, realistic 3D objects, hand-drawn scientific marks and concise charcoal/orange headings evolve
with every spoken phrase. The page is the set, not a decorative overlay on a tabletop. Use
`references/notebook_reference_style.md` for the default art direction. Use legacy MM tabletop mode only when the
user explicitly asks for it.

## First use — show the topics

Right after installing this skill, show the user these 10 science-story
topics and let them pick by number. Do not ask anything else first. The full
one-line brief for each is in `references/topic_ideas.md`.

1. Why do we shake our legs?
2. How does a cochlear implant let a deaf child hear?
3. Why do so many kids need glasses now?
4. Why do we get goosebumps?
5. What happens inside you when you hold your breath?
6. Why does your stomach growl when you're hungry?
7. How does a vaccine train your immune system?
8. Why do we sneeze — and why can't we keep our eyes open?
9. What happens in your brain when you sleep?
10. Why do cuts heal — and why do scars stay?

**Hard rule 8 — No approval gates in science-story mode.** After the topic
pick, build the reel DIRECTLY: script → voice-over → beat sheet → images →
build → music → check → render → deliver. No further questions, no
intermediate approvals (no script OK, no beat-sheet OK, no stills gate).
Defaults: 95–120 s, ~200–250 words, English titles, voice-over in the
language of the topic (Hinglish where the audience is Indian), one real study
cited on screen, dark → calm music switch on the first fix line. The classic
MM mode (§0–§6) keeps its gates; science-story mode does not have them.

## 0. `start` and `continue`: the guided way in (assume a beginner)

The user may have never used a terminal. Explain each step in one or two plain sentences, say what happens next
and exactly what you need from them, and never leave them guessing which file or folder you mean (give full paths).

**`/meanwhile-mayank-style-reels start`** (or any first request for a reel in this style):
1. **Setup check.** Run `scripts/check_setup.sh` (from this skill's folder; `scripts/` paths below are relative to it).
   It prints a table and writes `~/.mm-reels/env.sh`.
   - **READY:** say so in one line and go on.
   - **Something missing:** show the user the missing items in plain words, what each is for, and the total
     download (about 1.5 GB if everything is missing), and **ask: "Can I install these now?"** Only after a clear
     yes, run `scripts/check_setup.sh --install` (in the background if it is slow), then run the check again.
   - **Homebrew missing** (macOS): it needs the user's Mac password, so you cannot install it. Give them the one
     command the script prints, ask them to paste it into Terminal and tell you when it's done, then re-run the check.
   - **Linux / Windows (WSL2):** `check_setup.sh` has an apt branch (ffmpeg, Node 22 via NodeSource, python3-venv,
     whisper.cpp built from source). It needs zsh (`sudo apt install -y zsh`) and a sudo password the user types
     themselves. **Native Windows (PowerShell) cannot run the scripts:** tell them to open **Ubuntu in WSL2**
     (`wsl --install -d Ubuntu` in an admin PowerShell, once, then restart) and run the skill from there; their
     Windows files are under `/mnt/c/Users/<name>/`. Say plainly that Linux/WSL is less tested than macOS.
   - **Phone only (Gemini app, Claude app without a computer):** the render cannot run on a phone. Offer script,
     beat-sheet and image-prompt preparation directly in chat, and tell them the final render needs a computer.
   - **Other agents (Gemini CLI, Antigravity, Codex):** this same SKILL.md works; `AGENTS.md` / `GEMINI.md` at the
     repo root point to it. Where a step says "ask the user", ask in chat; where it says "background", use that
     agent's own way of running a long command.
   - Before running any script later in the session: `source ~/.mm-reels/env.sh`, and run Python scripts with
     `"$MMPY" scripts/<name>.py` (that Python has Pillow + numpy).
2. **Ask all the start questions in ONE message:** copy the message in `references/start_questions.md`. Wait
   for the answers. Don't ask again for what they answered; use the defaults for what they skipped and say so.
3. **Restate the plan** in 3–4 lines, create the reel folder with `scripts/new_reel.sh <folder> <length>`, and
   write the answers into its `PROGRESS.md`.
4. **Branch on what they have** (`references/start_questions.md`, "After the answers"):
   - topic only → write the script (`references/script_writing.md`), get an OK, ask them to record it;
   - a script → check it and suggest fixes, then ask them to record it;
   - a voice-over → convert it into the reel and continue with Workflow step 2 below.
5. From here follow **§4 Workflow**. After every step, tick it in `PROGRESS.md` and write what you are waiting for
   under "Waiting on the user". Stop and wait at each user step: script OK, recording, beat sheet OK, missing
   images, music preview, review notes, "render".

**`/meanwhile-mayank-style-reels continue`**: ask for the reel folder if it isn't clear, read its `PROGRESS.md`,
re-run the setup check quickly (silently if READY), say in two lines where it stands, and carry on from the
first unticked step.

**What is in this skill**

| Path | What it is | When to open it |
|---|---|---|
| `GUIDE.md` | The same workflow as a plain step-by-step guide for the user (what the user does, what Claude does) | When the user asks how the skill works |
| `examples/chai_v4/` | The approved V4 chai demo: full `index.html`, images, SFX, silent voice + music placeholders, beat sheet, image prompts | Before building: copy moves from it |
| `templates/starter/` | A clean 10 s composition with the core helpers; also includes reusable mechanism helpers (`spinPart`, `slidePart`, `clampPair`, `swapState`) | Start of every new reel |
| `templates/*_TEMPLATE.md` | Script, beat sheet, image-prompt list and progress checklist (copied in by `new_reel.sh`) | Start, then workflow steps 3–4 |
| `references/start_questions.md` | The one message of start questions, and what to do with each answer | `start` |
| `references/script_writing.md` | How to write or check the script: length → words, the 6 steps, the ★ Fix line | When the user has no voice-over yet |
| `references/motion_vocabulary.md` | Every camera move, prop move and counter, with GSAP values | While writing the beat sheet and the timeline |
| `references/camera_to_explain.md` | Which camera move explains which kind of line (push = name it, travel = cause → effect, pull-back = how many…), rules, the `look`/`follow`/`shake`/`rack`/`depth` helpers | While filling the beat sheet's Camera column |
| `references/notebook_reference_style.md` | The user's uploaded notebook-video reference: page look, typography, composition, transitions and motion rules | Before every new reel; default art direction |
| `references/titles_overlay_worlds.md` | Notebook compositor, charcoal/orange titles and motion; optional legacy tabletop settings | Titles and overlay |
| `references/sound_and_music.md` | SFX placement, levels, the dark → calm music switch | Sound |
| `references/mistakes_and_layout.md` | The user's review notes, layout rules, mechanical continuity mistakes and fixes | **Before building and again before showing** |
| `references/visual_quality_upgrade.md` | How to raise realism and mechanism readability inside this exact free HyperFrames workflow; layered parts, matching states, causal motion and frame audit | Before beat-sheet, image and build work |
| `references/reference_reels.md` | What each of the 12 reference reels teaches, and where to look | When you need an idea for a beat |
| `references/style_analysis.md`, `reference_gaps.md` | The first study of the style, and why the slideshow version failed | Background reading |
| `references/science_story_arc.md` | **Science-story mode:** the 6-act arc (Hook → Question → Mechanism → Problem → Fix → Timing science + payoff) with the cochlear-implant reel as the worked example | Science-story mode, before writing the script |
| `references/anatomy_visuals.md` | **Science-story mode:** photoreal 3D anatomy look, shot grammar (peel, zoom-through, signal flow), the free stills + camera-moves pipeline, the anatomy library to build | Science-story mode, before collecting images |
| `references/topic_ideas.md` | **Science-story mode:** the 10 first-use topics with hook + mechanism + timing angle, and rules for new topics | First use, and when the user asks for topics |
| `templates/SCIENCE_STORY_SCRIPT_TEMPLATE.md` | **Science-story mode:** 6-act script template (95–120 s, ~200–250 words) with the ★ Fix line | Science-story script |
| `templates/SCIENCE_STORY_BEAT_SHEET_TEMPLATE.md` | **Science-story mode:** beat sheet with an Act column and the science-story checklist | Science-story beat sheet |
| `assets/library/` | **Every plate and prop already made** (10 plates, 21 cut-out props, 7 old baked scenes, 24 uncut originals) with `CATALOG.md` and preview sheets | Workflow step 4, before asking for any image |
| `scripts/` | `check_setup.sh` (check + install), `new_reel.sh`, `transcribe.sh`, `fit_titles.py`, `prep_plate.py`, `cutout.py`, `library_preview.py`, `music_bed.sh`, `qc_motion.py`, `frame_audit.py`, `contact_sheet.sh`, `loudnorm.sh` | At their workflow step |
| `assets/` | Anton font (OFL), grain, 4 world plates, 8 SFX made in code (`scripts/make_sfx.sh`), music beds (`assets/music/bgm_dark_epic.mp3` dark, `assets/music/circle_lofi.mp3` calm) for the dark → calm switch (licences: `assets/LICENSES.md`) | Copied in by `new_reel.sh` |
| `assets/library/anatomy/` | **Science-story mode:** anatomy plates and props, built per reel (ear, eye, vein/muscle, brain, device) — starts empty, grows with every reel; see `references/anatomy_visuals.md` | Science-story mode, workflow step 4 |

---

## DEFAULT ART DIRECTION — NOTEBOOK PAGE (overrides legacy MM look)

For every new reel, including science-story mode, follow `references/notebook_reference_style.md` and the current
starter template. Keep one warm off-white notebook page across the full timeline, with many small left binding holes,
a subtle centre fold, light watercolor / paper texture, charcoal uppercase titles and one warm-orange emphasis word.
Place actual photos / 3D assets and fine hand-drawn diagrams on that page. The page itself must not switch to tabletop
or jewel-tone sets by default.

The old tabletop measurements, seven-hole overlay, heavy top vignette, neon title glow and mustard / walnut / emerald
worlds remain documented only for explicitly requested **legacy MM tabletop mode**. Where later legacy examples
conflict with the notebook reference, this section and `references/notebook_reference_style.md` win.

## 1. Core visual rules (notebook page + real motion)

The notebook page stays as the visual identity; the story elements move across it. A video made from one still per
sentence with only a slow zoom is a slideshow.

1. **The page is the set.** Build one consistent off-white paper surface in HTML/CSS. Keep the left binding holes,
   centre fold, subtle grain and faint watercolor marks visible in every frame. Do not change to walnut, emerald,
   teal-cloth or mustard tabletop worlds unless legacy mode is explicitly requested.
2. **Use real story visuals.** Photos, 3D-looking anatomy, cut-out objects and diagrams belong in separate layers on
   the page. Give them clean crops and natural soft shadows; do not add thick white sticker borders. Keep the title
   area clear. Hand-drawn line art should be light and purposeful.
3. **Something meaningful changes every 1.0–1.8 s.** Reveal a photo, move a real object, draw an arrow, underline a
   word, circle a detail, change a matched state, expose a cutaway, or reframe to a new diagram. Hard maximum gap:
   2.0 s. A slow camera drift alone is never a beat.
4. **The camera supports the explanation.** Push in on the thing named, travel from cause to effect, pull back to
   reveal a complete diagram, or use a short page-content slide / paper wipe between ideas. The notebook frame stays
   steady; image layers and camera can move beneath the fixed page texture.
5. **Mechanism clarity.** Show the causal chain in order: input/action → transfer path → moving component → visible
   result. A mechanism beat needs actual component movement or a matched state change, not only a zoom.
6. **State and identity continuity.** Reuse the same asset IDs, scale, perspective, material, light direction and
   geometry across related shots. Each moving part needs a named pivot/anchor and direction in the beat sheet.

Use `references/motion_vocabulary.md` for GSAP actions and `references/camera_to_explain.md` for camera intent.
The legacy V4 tabletop examples can still teach object timing and layering, but not the default page art direction.

**Motion gate:** `"$MMPY" scripts/qc_motion.py out.mp4` must PASS (median picture motion per 2 s ≥ 6.0 with the
title zone ignored, ≤ 5% still windows). This catches long freezes; it does not prove the layout or explanation is
good. Always inspect the full contact-sheet sequence and play the export.

## 2. Pacing

| | Notebook reference rule |
|---|---|
| Content change | every 1.0–1.8 s; never over 2.0 s |
| New composition / reframing | about every 2.5–4 s, or sooner when the idea changes |
| Title anchors | one short phrase per spoken thought; key word turns orange |
| Hook | 2–3 fast visual actions / reveals in the first 4 s before the main question lands |
| Page identity | same paper, fold and binding holes in 100% of frames |

The title clears or changes cleanly at the next thought. A transition may be a drawn line, image crop, page-content
slide or object carry-through; avoid a plain dissolve as the default.

## 3. The look in one screen

- **Page:** warm off-white paper, subtle grain, low-opacity blue-grey / beige washes, soft centre fold near x = 50%,
  and 16–19 small punched holes down the left edge.
- **Titles:** Anton, charcoal `#252321` with one orange emphasis word `#E46A32`; top-left, compact, one or two lines,
  no neon glow and no large gradient.
- **Visuals:** real photos, cut-out props, realistic 3D / anatomy and clear line drawings arranged on the page.
  Use light pencil-grey doodles and orange only for meaningful emphasis.
- **Motion:** every ≤2 s use an actual image / object / diagram / text action. Use page-content wipes, drawn paths,
  object entries, crop moves, before/after reveals and explanatory camera travel.
- **Audio:** keep the existing voice-first mix, tactile SFX and dark-to-calm switch when the story has a real fix / relief turn.

Legacy tabletop mode is documented in `references/titles_overlay_worlds.md`; do not activate it by default.

## 4. Workflow

Everything is free and local. Run scripts from the skill folder (paths below are relative to it).

1. **Start the reel** (done by `start`, §0). `scripts/new_reel.sh <reel_folder> <seconds>` copies the starter
   composition, Anton, grain, the SFX and the four templates. Legacy world plates are copied only for optional backward compatibility. Default folder: `mm_reels/<topic>_v1`
   in the current working folder (in AST_BTS: `09_Videos/<ID>/06_Edit/<topic>_v1`). Bring the voice-over in with
   `ffmpeg -i <their file> -ar 48000 -b:a 192k <reel_folder>/assets/audio/voiceover.mp3` (any format works).
   Never reuse an old folder: each attempt is a new `_vN`.
2. **Voice first.** `scripts/transcribe.sh <reel_folder>/assets/audio/voiceover.mp3 <reel_folder>/transcript`
   writes `words.tsv` (start, end, word). Find the pauses between phrases; they are the beat boundaries.
   If it warns that a word lasts over 1.5 s, whisper lost sync there (it did on the chai voice at 17–30 s):
   re-run that span alone as it prints, and add the offset back.
3. **Beat sheet before any image** (`BEAT_SHEET.md`, one row per beat): time, spoken words, compact charcoal title
   plus its orange emphasis word, the page composition, visual state/keyframe IDs, the moving layer + exact
   action/pivot, camera intent (`move → target (on "word")`, from `references/camera_to_explain.md`), SFX, and
   the rest box (x, y, width) of every object that comes to rest. Tick the checklist at its bottom (no meaningful
   change gap over 2 s, reframe about every 2.5–4 s, 2–3-action hook, title fit, no rest-box collisions, every
   number sourced) and **mark the music switch row** (the first "fix" line). **Show the beat sheet to the user
   and wait for an OK** before asking for images.
4. **Images: page first, library second.** The notebook page is generated by the starter CSS; do not generate a
   fresh page background for every scene. Read `assets/library/CATALOG.md` and inspect the available image previews.
   Reuse relevant subject / prop / medical images that fit the topic. Old tabletop plates are optional legacy assets,
   not default backgrounds. Write one prompt per missing photo / subject / prop / matched state / hand. Prompts must
   fit the notebook-page composition and leave the top-left title area clear. Keep labels, doodles, arrows and titles
   in HTML/SVG, not baked into images. The user generates them with a free tool
   (ChatGPT or Gemini: paste one prompt, download the image, save it with the exact file name) into
   `<reel>/assets/images_in/`; tell a beginner exactly that. If they said they can't make images, build from the
   library and code-drawn things only. Never spend credits. Then:
   - photo inserts / full-frame source images: `"$MMPY" scripts/prep_plate.py --all <reel>/assets/images_in
     <reel>/assets/img` (1080x1920, or overscan for travel). These are content inserts, not replacements for the
     fixed notebook-page background;
   - props: `"$MMPY" scripts/cutout.py IN.png <reel>/assets/img/P1_x.png --check`; for pale objects and paper
     sheets add `--mode color`. **Look at every `_check.png`** (dark + yellow) for halos and holes.
   - states: check that A and B line up; if not, make one from the other or shift it. For a moving mechanism,
     test the part's pivot and the first/middle/final states before animating the full shot.
   - after the reel is approved, add its good new plates and props to `assets/library/` (descriptive names, a
     row in `CATALOG.md`, originals in `sources/`) and run `"$MMPY" scripts/library_preview.py`, so the next reel
     needs fewer new images.
5. **Build** `index.html` (1080x1920, 30 fps) from the beat sheet, using the starter's helpers (`show`,
   `drop`, `roll`, `draw`, `whipIn/Out`, `tiltIn/Out`, `title`) and motion patterns adapted from
   `examples/chai_v4/index.html`. The fixed `#paper` page sits behind every scene. Inside each scene, order content
   layers as: page photo / illustration insert (only when needed) → back props → contact shadows → static
   machine/body → individually moving parts → hands → fluid/signal/heat overlays → particles. The fixed page
   details (holes, fold, paper texture) stay consistent across scenes; add titles and a subtle paper-grain overlay
   above content without a heavy vignette. Give each moving layer an explicit transform origin; use rotation for a
   real axle, translation for a slider/piston, and a drawn path for a flow/signal. Do not fake several independent
   actions with one whole-object zoom. Use `roll` only for a deliberately requested counter treatment; for the
   default look, use a quiet paper callout. All randomness seeded. Before writing the timeline, reread
   `references/mistakes_and_layout.md` and `references/visual_quality_upgrade.md`.
6. **Music bed.** `scripts/music_bed.sh assets/music/bgm_dark_epic.mp3 assets/music/circle_lofi.mp3
   <reel>/assets/audio/voiceover.mp3 <switch_s> <length_s> <reel>/assets/audio/bgm_mix.wav` (any other dark /
   calm pair works; check the calm track's first 10 s for a quiet intro and pass its beat as CALM_START).
   If the skill has no music (a shared copy) and the user has none, skip the bed: the reel runs on voice + SFX.
   Add `<audio id="bgm" src="assets/audio/bgm_mix.wav" … data-volume="1.0">`. Send the user the `_preview.mp3`,
   because the live preview plays only the voice.
7. **Check without rendering.**
   - `npx hyperframes check --json > check.json` (never pipe it into `head`), fix every error.
   - `npx hyperframes snapshot --at <the end of every beat>` and look at each still for overlaps, peeking
     props, early dots, plate edges, unreadable titles and incorrect object states.
   - If a short test export already exists, run `"$MMPY" scripts/frame_audit.py <test-export>.mp4` and
     `scripts/contact_sheet.sh <test-export>.mp4`. The audit scans every decoded frame; the sheet samples 2 fps.
     Do not render the whole reel just to make these pre-review files. Always run both again on the final render.
   - Inspect every beat-end snapshot for geometry, pivots, continuity, clipping, shadows and labels.
   - Go through `references/mistakes_and_layout.md` and `references/visual_quality_upgrade.md` item by item.
8. **Review, then render once.** Open the live preview for the user: VideoHub `hub_live` if its tools are
   available (AST_BTS, §6), otherwise `npx hyperframes preview` in the reel folder (it opens in the browser; tell
   the user to write notes as "at 0:12, …"). Wait for notes, fix them in code, mark them done. Render only when the user asks. Then:
   `"$MMPY" scripts/qc_motion.py <render>.mp4` (must PASS), `"$MMPY" scripts/frame_audit.py <render>.mp4`,
   `scripts/contact_sheet.sh <render>.mp4` (compare with `../reference_sheets/`), and
   `scripts/loudnorm.sh <render>.mp4 <final>.mp4` (−14 LUFS / −1 dBTP on a copy). If the frame audit finds a
   frozen/black section or the dense sheet shows a continuity defect, fix the project and render a new `_vN`;
   do not silently ship the failed file.

`source ~/.mm-reels/env.sh` puts Node 22 first for the HyperFrames CLI. Render locally only
(`npx hyperframes render --output <reel>/<topic>_v1.mp4 --fps 30` in the reel folder, or `hub_render` in AST_BTS), never in the cloud.

## 5. Facts and honesty

- Put a source card only on a number you can source, and quote the source exactly (V4: NFHS-5, "57.0% of women
  aged 15–49 in India are anaemic"). A number from the user's script with no study gets no card.
- Some reference hook shots are real footage (a foot splashing, water pouring). Without paid image-to-video,
  build them as layered cut-out actions or use a free stock clip, and tell the user it is not 1:1.
- The style is studied from another creator. Build original sets and words; never use their footage, images,
  titles or voice, and never present a reel as theirs.

## 6. In the AST_BTS project (Grow With AST)

- Reel folders go in the video's folder (`09_Videos/<ID_Name>/06_Edit/<reel>_vN/`), not inside the skill.
- Review: `hub_live({project: "<reel folder>"})`, then stop and ask the user to leave notes in VideoHub and
  press "Send to Claude". Notes: `hub_notes` → fix the code → `hub_note_update`. Render only on request with
  `hub_render({project, mode: "full"})`; HyperFrames projects need no render script. Copy the render into the
  delivery folder under a new `_vN` name.
- rembg is installed at `07_Scripts/rembg_venv/bin/rembg` (`export REMBG=…` for `cutout.py`). Whisper model:
  `~/.whisper-models/ggml-large-v3-turbo-q5_0.bin`. More SFX and music: `02_Audio/Edit sound/`.
- Scripts follow `08_Styles/00_SCRIPT_RULES.md` (Pain → Poke → Fix → Payoff → Recap → CTA). The music switch
  sits on the first Fix line.
- `.hyperframes/credit-limit.json` stays `{"credits": 0}`; `media-use` only with `--local-only`. No captions unless asked.

## 7. Science-story mode (95–120 s body-mystery reels)

The upgrade that makes longer body-mystery reels (cochlear implant, leg
shaking, myopia): the same notebook-page reference style and charcoal/orange
title system as §3, but a longer story-first reel with photoreal 3D anatomy
and real photographs arranged on the paper.

**When to use it:** the user picks a science-story topic (first-use list at
the top of this file), or says "science story", "body mystery", "like the
cochlear video", "like the leg shaking video". Classic MM mode (§0–§6) is
for ~40 s tactile prop reels; science-story mode is for 95–120 s human
stories about the body.

**The arc** (`references/science_story_arc.md` — read it before writing):
Hook (one human, ≤ 8 s) → Question ("BUT HOW?") → Mechanism (chain, step by
step, the longest act) → Problem (the bad news, music stays dark) → Fix /
device (parts in order, music switches dark → calm on the first fix line) →
Timing science (one real study shown on screen) + payoff (the human returns,
closing line, comment CTA). 95–120 s, ~200–250 words.

**The look** (`references/anatomy_visuals.md` — read it before collecting
images): realistic 3D anatomy stills + real photographs arranged on the
notebook page, cross-section peels, zoom-throughs along the mechanism path,
hand-drawn signal routes, orange circle / underline highlights, simple
source cards, and a growing object (shoes, calendar) for age / time. The
existing HyperFrames + GSAP pipeline moves separate layers, draws paths and
uses camera travel; it is layered 2.5D, not a fully rigged anatomical
simulation. Keep paper, holes and fold visible through every shot.

**Workflow (direct — hard rule 8, no gates):**
1. Topic picked → write the script from
   `templates/SCIENCE_STORY_SCRIPT_TEMPLATE.md`. Verify the study and every
   number BEFORE writing; a topic with no real source is dropped, not fudged.
2. Voice-over: free gTTS / Gemini TTS (or the user's own recording).
   Transcribe it (`scripts/transcribe.sh`) — the pauses are the beat
   boundaries.
3. Beat sheet from `templates/SCIENCE_STORY_BEAT_SHEET_TEMPLATE.md`
   (Act column, checklist at the bottom).
4. Images: check `assets/library/` first. This supplied package does not
   contain a prebuilt `assets/library/anatomy/` folder, so create it only as
   approved anatomy assets are added. Then write one prompt per missing still;
   keep matching anatomy states/angles consistent; prep plates (`prep_plate.py`),
   cut out device props (`cutout.py`). Add good new anatomy to the library after approval.
5. Build `index.html` (1080×1920, 30 fps) from the beat sheet, starter
   helpers + moves copied from `examples/chai_v4/index.html` and the shot
   grammar in `references/anatomy_visuals.md`.
6. Music bed (`scripts/music_bed.sh` with `assets/music/bgm_dark_epic.mp3`
   + `assets/music/circle_lofi.mp3`, switch on the ★ Fix line), SFX, then
   the §4 step 7–8 checks (HyperFrames check, snapshots per beat, dense 2 fps
   motion gate `qc_motion.py` must PASS; if a draft export is available, scan it too, but do not render early just
   to create a contact sheet).
7. Render once; run `frame_audit.py` across every decoded frame, visually
   inspect the dense sheet/beat snapshots, then loudness-normalise. Deliver
   the MP4 + an upload package (title, hashtags, pin comment). Offer the next
   topic by number.

**Evidence rule (hard):** every reel cites exactly one real study, shown on
screen with its real title, authors and journal/year. A number with no source
gets no card and no title. Never invent a study, a number or a mechanism step.
