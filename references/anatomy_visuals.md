# Anatomy visuals — science-story mode

The classic MM reel builds its world from flat cut-out props on plates. The
science-story reel builds its world from **photorealistic 3D anatomy and real
photographs**. Same notebook background, same titles, same motion gate — a
different picture underneath.

## The look

- **Anatomy is glossy 3D, not flat.** Vein cross-section with valves, calf
  muscle that peels open, cochlea like a glowing snail shell, hair cells in a
  row, eyeballs, brain with firing neurons. Smooth shading, soft studio light,
  deep colour (blood red, teal, navy). If it looks like a textbook diagram,
  it is wrong; if it looks like a medical animation still, it is right.
- **Humans are real photographs.** A child from behind, legs under a desk,
  hands, a classroom, an airplane window. Real people only from behind, from
  above, or hands only — never a face looking at the camera.
- **The notebook stays.** Yellow ruled paper, punched holes at x = 4%, fold
  crease at x = 62.5%, grain at 7%, top vignette — same overlay as §3. The
  anatomy floats on the notebook, it does not replace it.
- **Plates are worlds, not backdrops.** Each act has one world (red wall for
  the child, blue void for the cochlea, teal tunnel for the hair cells, mustard
  paper for the study). The camera travels inside a world; a world never
  changes mid-sentence.

## Shot grammar (copy these moves)

| Move | What it shows | How |
|------|---------------|-----|
| Peel-open cross-section | Inside the body: muscle opens to show the vein, skin opens to show the implant | Two states of one image (closed / open), crossfade masked by a wipe line, 0.4 s |
| Zoom-through | Travelling a path: down the ear canal, into the cochlea, along the nerve | Camera scale 1.00 → 1.6 over the phrase, with a glow point travelling ahead of it |
| Signal flow | Sound / blood / nerve signal moving | Glowing rings or a dotted line travelling the path, on the word that names it ("vibrates", "signal", "code") |
| Red-circle highlight | "Look here" — the one detail that matters | Thin red rounded outline draws on in 0.3 s, holds 1 s, fades |
| Split-flap number | A fact with a number: 12–22 electrodes, 3½ years, 6 months | Cream plate, red double border, red unit; digits roll like a split-flap board |
| Growing object | Time passing: baby shoes → red sandals → school shoes | Same object, three sizes/states, swapped on the beat, left to right |
| Paper on screen | The study | Real paper (title + authors + journal) pinned on the mustard world, red arrow to the key line, camera pushes in slowly |

## The free pipeline (no paid credits)

This is the honest part. The reference reels are glossy 3D animation — that
takes a render farm or a paid AI video tool. On a free local setup, build it
as **stills + camera moves + glow overlays**, the same trick as the satellites
preview:

1. **Anatomy stills:** one still per mechanism step. Sources, in order:
   free stock 3D renders / public-domain medical art first; AI image
   generation second (Gemini image — note the free-tier 429 quota risk, so
   generate early and keep every good still); Blender third, only for hero
   shots (a cochlea, a vein) — a single still at 540×960 EEVEE is ~30 s, a
   full animation is not feasible on a CPU-only VM, so Blender gives stills,
   never motion.
2. **Motion in post:** HyperFrames (or Remotion) camera moves over the stills
   — push-in, travel, zoom-through — plus the glow/signal layer drawn in code.
   The picture must change every ≤ 2 s (motion gate, §1). A still with only a
   slow zoom is a slideshow — fail.
3. **Real photos:** free stock (Pexels / Pixabay / Unsplash) for the human
   scenes; never AI faces. Hands, backs, feet, rooms — never a face.
4. **Cut-outs where they help:** a device (implant processor, coil) or a
   prop (shoes, glasses) can be a cut-out PNG like the classic mode
   (`scripts/cutout.py`), dropped onto the notebook world.

## Anatomy library (starts empty — grows per reel)

The classic library (chai, thali, stomach) does not serve this mode. Build a
second library under `assets/library/anatomy/` as reels are made, same rules
as §4 step 4 (descriptive names, a row in `CATALOG.md`, originals in
`sources/`, re-run `library_preview.py`).

| System | Plates / props to collect |
|--------|---------------------------|
| Ear | ear canal, eardrum, 3 ossicles, cochlea (snail), hair cells row, auditory nerve, implant processor, coil + magnet, electrode array |
| Eye | eyeball, retina, lens, glasses, eye chart, indoor room, sunlight window |
| Blood / muscle | calf muscle, vein cross-section with valves, blood cells, foot / leg, airplane seat |
| Brain / nerve | brain, neuron firing, signal waves, sleep / dream set |
| Body general | skin cross-section, stomach, immune cell, vaccine vial, scar / healing skin |
| Human scenes | child from behind, classroom desk, hands, shoes (baby / child / school), home interior |

## Image prompts (one per still)

Write them like `examples/chai_v4/IMAGES_NEEDED.md` — one prompt per plate,
prop or state, with the exact file name. Rules: "photorealistic 3D medical
animation still, glossy, soft studio lighting, deep saturated colour, plain
dark background, no text, no watermark". A state pair (closed/open, lit/dead)
must be prompted as two images of the same object, same angle, same light —
or make state B from state A in code.

## What fails the look

- A textbook diagram or a flat vector organ — the reference is glossy 3D.
- A face looking at the camera — breaks the "real people from behind" rule.
- A device shown whole while the voice lists its parts — parts appear in
  order, each on its own beat.
- A timeline graphic for age — use the growing object instead.
- Any still that sits unchanged for more than 2 s — motion gate.


## Better continuity and moving-part preparation

- Give every repeated body part/device a continuity ID in the beat sheet and image list.
- For a part that must move, separate the stable anatomy/device body from the moving sub-part (valve, flap,
  electrode wire, lens, piston or signal marker). Keep the same camera angle and light for all matching states.
- Plan the states before generating images: rest → active → result. Generate only the states the narration needs.
- Keep the anatomical route accurate to the script: the moving signal/flow path must connect the correct start and
  end points. A decorative glow cannot replace a real mechanism step.
- Use a peel/cutaway only when the underlying layer is actually visible in the next state. Keep the boundary clean;
  if the two states do not register, show a labelled cutaway card instead of a broken morph.
- Run the same all-frame technical audit and dense visual contact-sheet review described in
  `references/visual_quality_upgrade.md` before delivery.
