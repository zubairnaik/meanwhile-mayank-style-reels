# Meanwhile Mayank Style Reels — Skill

Makes 9:16 science / myth-buster explainer Reels and Shorts in a continuous
notebook-page editorial style, based on an uploaded reference video: warm
off-white paper, left binding holes, a subtle centre fold, charcoal condensed
titles with one orange emphasis word, photographic / 3D visuals and animated
hand-drawn diagrams. Every beat visibly progresses — not a slideshow. Free and
local (HyperFrames + GSAP + FFmpeg), no paid credits.

## Modes

1. **Notebook-page reels** (~40 s) — the page is the set: one warm paper
   surface across the full timeline, photos, realistic 3D objects and
   hand-drawn diagrams evolving on it, something meaningful changing every
   1.0–1.8 s. The older MM tabletop / studio look is optional only when
   explicitly requested.
2. **Science-story mode** (95–120 s) — body-mystery story reels: one human,
   one mechanism chain, one real study on screen, photoreal 3D anatomy and
   real photos arranged on the paper. 10 topics included (legs shaking,
   cochlear implant, glasses, goosebumps, breath-hold, stomach growl, vaccine,
   sneeze, sleep, scars). After install, show the 10 topics first and let the
   user pick by number; after the pick, build the reel directly — no
   intermediate approvals.

After install, the skill shows the topics, then builds the reel directly.

## Use

- **Muse / Claude:** copy this folder into your skills directory and read
  `SKILL.md`. Start with `GUIDE.md` for the plain step-by-step version.
- **Gemini:** upload `SKILL.md` in a chat, or paste it into a Gem as
  instructions (a ZIP upload does not install a skill). Rendering needs a
  computer — phone Gemini is planning only.

## Contents

- `SKILL.md` — the full workflow (read this first)
- `GUIDE.md` — the same workflow as a plain guide
- `references/` — notebook reference style, camera, motion, script, sound,
  anatomy, topics
- `scripts/` — setup check, new reel, cutout, titles, loudness, music, SFX,
  motion check, frame audit, transcribe
- `templates/` — script, beat sheet, shot list, starter project
- `assets/` — Anton font, backgrounds, props, music beds, SFX
- `examples/chai_v4/` — the approved "Chai & Iron" demo reel

## Notes

- The centre fold is part of this style — the paper, fold and binding holes
  stay visible in every frame.
- Full glossy 3D animation is not feasible on a CPU-only machine; the free
  path is stills + camera moves + glow overlays, with separate layers for the
  parts that actually move.
- Facts are verified before scripting; a number with no source is dropped,
  never invented.
- Quality gates: motion check (no long freezes) and `frame_audit.py` across
  every decoded frame of the export.
