# Anatomy visuals — science-story mode

Science-story reels use realistic 3D anatomy and real photographs arranged on the same notebook page used by every reel. The page, left binding holes, centre fold and charcoal/orange headings remain the fixed visual identity.

## The look

- **Anatomy is dimensional and readable.** Use believable cross-sections, tissue layers, cochlea, hair cells, eyes, retina, brain, vessels and nerves. Material response and soft lighting should feel credible; avoid a flat textbook vector when the narration needs a realistic internal view.
- **Humans are photographs / natural scene inserts.** Keep the page visible around the image. Use a person from behind, from above, hands, shoes or a relevant setting; do not use a talking-head composition unless asked.
- **The notebook stays.** Warm off-white paper, many small left binding holes, a subtle centre fold near 50%, restrained grain and faint blue-grey / beige watercolor washes. No strong dark vignette or sudden full-frame world changes.
- **Page composition stays coherent.** Use clean crops, soft natural shadows and thin charcoal / blue-grey diagram marks. A full photographic environment can appear inside a framed image insert, but the notebook remains visible around it.

## Shot grammar

| Move | What it shows | How |
|------|---------------|-----|
| Peel-open cross-section | Inside the body: muscle opens to show a vein, skin opens to show an implant | Matched closed/open states, registered to the same geometry; reveal with a clean mask / wipe |
| Zoom-through | A path: down the ear canal, into the cochlea, along the nerve | Controlled camera scale + a route marker that travels ahead of the camera |
| Signal flow | Sound / blood / nerve signal moving | Draw a thin path from source to destination; move a marker along it in the correct direction |
| Pencil / orange highlight | The one detail that matters | Thin grey or orange circle / underline draws on, holds briefly, then fades |
| Number note | A sourced fact: electrodes, age, months | Small paper callout with charcoal text and one orange number; no metallic split-flap UI |
| Growing object | Time passing: baby shoes → red sandals → school shoes | Same object family, matched scale / angle, revealed left-to-right on the beat |
| Study card | The research evidence | A real document card on the notebook page, with genuine title / authors / journal and a hand-drawn underline at the key line |

## Motion rules

- One mechanism step per beat. Each beat must show a visible image / part / route / state action, not a still with a slow zoom.
- Maintain the causal chain: input → transfer → mechanism → visible result.
- For a part that must move, separate the stable anatomy / device body from the moving sub-part (valve, flap, electrode wire, lens, piston or signal marker).
- Keep the same camera angle, scale, light and geometry for matching states. Generate state B from A or register it before compositing.
- A decorative glow cannot replace the route or the part that actually moves. Use orange / glow only as supporting emphasis.
- Keep the page holes and fold visible in every shot; the page itself does not move with a `.cam` wrapper.

## Existing local pipeline

Use the existing HyperFrames + GSAP + FFmpeg workflow already present in this package. Build movement from stills, separated layers, matched states, SVG paths, parallax and camera travel. This is layered 2.5D, not a fully rigged anatomical simulation. Do not silently introduce another renderer, plugin, model or paid service.

1. Prepare one visual per mechanism step and the matching states required by the beat sheet.
2. Place those images on the CSS notebook page; keep the title zone clear.
3. Animate component layers / path drawing / image crops with the existing starter helpers.
4. Review the 1–2 fps contact sheet and play the full video. A motion metric does not confirm anatomical accuracy.

## Anatomy library

The package may accumulate anatomy assets under `assets/library/anatomy/` as useful visuals are made. Keep descriptive names, a row in `CATALOG.md`, originals in `sources/`, and continuity IDs in the beat sheet. Do not create a new library folder or fetch a pack unless the user explicitly asks for it.

| System | Useful visuals |
|--------|----------------|
| Ear | ear canal, eardrum, 3 ossicles, cochlea, hair-cell row, auditory nerve, implant processor, coil + magnet, electrode array |
| Eye | eyeball, retina, lens, glasses, eye chart, indoor room, sunlight window |
| Blood / muscle | calf muscle, vein cross-section with valves, blood cells, foot / leg, airplane seat |
| Brain / nerve | brain, neuron, signal path, sleep / dream setting |
| Body general | skin cross-section, stomach, immune cell, vaccine vial, scar / healing skin |
| Human scenes | people from behind / above, hands, shoes, classroom desk, home interior |

## Image prompt rule

Use a prompt such as: “realistic 3D medical anatomy render, believable geometry and tissue, soft natural studio lighting, consistent angle and materials, isolated cleanly for placement on a warm off-white notebook page, no labels, no text, no watermark.” For matching states, explicitly keep the exact same object, camera, scale, lighting and crop; change only the named state.

## What fails the look

- The page disappears and the reel turns into unrelated full-frame backgrounds.
- A still sits unchanged for more than 2 s.
- A device is shown whole while the voice lists internal parts; show each named part in order.
- The body mechanism has no causal direction or the animated signal takes the wrong route.
- Matching states jump in scale, angle or geometry.
- A full-screen glow or neon effect hides the anatomy instead of explaining it.
