# Visual quality upgrade — notebook page first, existing pipeline retained

The default composition is now the user's notebook-page reference style. Keep the existing free/local HyperFrames
route, asset library, beat-sheet gates, music workflow and review step. Do not require extra software, repositories,
plugins, models, asset packs, cloud rendering or paid video credits. Read `notebook_reference_style.md` first. The
existing workflow continues to use generated stills, cut-outs, HTML/SVG layers, GSAP motion, HyperFrames and FFmpeg.

## 1. Visual target inside this skill

Keep the warm notebook page, left binding holes, subtle centre fold, charcoal/orange Anton titles, tactile sound and
dark-to-calm music switch. Improve the actual pictures and actions:

- Use premium CGI-looking props and anatomy stills: believable form, clean silhouette, realistic material response,
  directional key light, restrained rim light and grounded contact shadow.
- Use the notebook page as the consistent stage. Photos, 3D visuals and mechanism layers sit on top of it; do not
  introduce tabletop / jewel-tone full-frame worlds unless the user requests legacy mode.
- Use close mechanical details only when they explain the narration: bearing, hinge, piston, valve, rotor, chain,
  spring, fluid route, nerve or anatomical pathway.
- Keep the physical object recognizable in wide, close and cutaway views. Match its silhouette, material and
  colour from shot to shot.
- Avoid the generic "AI 3D look": excessive glow, mirror chrome everywhere, oversaturated neon, impossible parts,
  floating components without shadows, or random tiny details that do not explain anything.

## 2. Shot grammar for mechanisms and technical explainers

Use this sequence only when the topic contains a physical process; ordinary myth-buster / lifestyle reels keep
their original prop grammar.

1. **Hero context:** show the complete object in its environment so viewers know what they are looking at.
2. **Functional close-up:** move to the exact control/input (pedal, button, lever, valve, hand or sensor).
3. **Cutaway / exploded view:** reveal only the parts needed for the current sentence. Keep assembly axes aligned.
4. **Transfer path:** show force, liquid, air, heat, electrical signal or motion moving from source to destination.
5. **Working interaction:** animate the receiving component (piston slides, rotor turns, pads clamp, valve opens).
6. **Visible result:** show what changes in the whole object (wheel slows, light turns on, fluid exits, body responds).
7. **Return to context:** pull back to the whole system for the payoff.

Do not force all seven shots into a short reel. Choose the minimum shots needed to make each causal link understandable.

## 3. Asset and image-state standard

For every asset family, write a continuity key in `IMAGES_NEEDED.md`, e.g. `BRAKE_ROTOR_01`, `CALIPER_01`.

- Same object family = same camera angle, focal perspective, scale, silhouette, material, colour, light direction and
  crop. Reuse the first approved image as the reference when making a state variant.
- One moving component per image wherever possible. Separate the static housing from the rotor, lever, piston,
  pad, flap or wheel that must move.
- State pairs are `A = rest/open/off` and `B = active/closed/on`; use `C = result` only if a third state is required.
  If the pair cannot be aligned reliably, use a single image and draw the change as a code overlay rather than
  compositing misaligned geometry.
- For cut-out props, use a neutral background and inspect the alpha edge on the actual pale notebook page plus one
  darker diagnostic background. Use a soft grounded shadow so the cutout sits naturally on paper.
- Default notebook page is CSS-generated and fixed; subject photos / image windows must leave the top-left title zone
  clear. Overscan only the content layer that needs camera travel, not the notebook texture itself.
- Never bake text, arrows, labels, measurements, source cards or UI into the image. Draw those in HTML/SVG.

## 4. Animation rules

The object action must carry the explanation; camera movement supports it.

- Rotary part: rotate only the isolated part around its real centre/axle. Keep the casing, frame and support still.
- Slider/piston: translate only along its guide; do not scale/stretch it to imitate motion.
- Hinge/lever: rotate around the hinge; the hinge anchor must stay fixed.
- Clamp/pads: move the two sides toward the contact surface; show the gap before contact and the contact moment.
- Flow/signal: draw a path from source to destination in the correct direction; animate the marker and glow together.
- Exploded view: move components along plausible assembly axes, keep spacing tidy, and preserve the reassembly alignment.
- Heat/glow/particles: add only after the cause that creates them is shown. Effects are secondary, not a substitute
  for movement.
- Never animate the entire machine as one flat image when the narration names moving internal components.
- No unmotivated wobble, random rotation, elastic stretching or camera shake throughout the shot.

Use the starter's `spinPart`, `slidePart`, `clampPair`, `swapState` and existing `draw` helper for isolated
mechanism layers. These are GSAP transform/opacity helpers, not physics simulation. Make a 2–3 second test of
the pivot, alignment and easing before depending on a new combination in the full reel. If a new filter is not
already proven in `references/motion_vocabulary.md`, test it separately first.

## 5. Frame and continuity QC

Run the original checks plus the new technical scan:

1. `npx hyperframes check --json > check.json`; fix every error.
2. `npx hyperframes snapshot --at <beat-end-times>`; inspect every beat-end still.
3. `"$MMPY" scripts/frame_audit.py <video.mp4>`; this decodes every video frame and writes per-frame time,
   luma and frame-difference data to CSV plus a JSON summary. It flags long exact/near freezes, black frames,
   decode issues and low-change windows. It cannot judge whether a mechanism is physically correct.
4. `scripts/contact_sheet.sh <video.mp4>`; default sheet is 2 fps (one image every 0.5 s). Inspect the entire
   sheet sequence for missing actions, continuity jumps, wrong pivots, clipping, unexpected props and abrupt
   scene changes.
5. Run `"$MMPY" scripts/qc_motion.py <video.mp4>`; it must PASS. This remains a motion-density gate, not a
   realism score.
6. Listen to voice, music and SFX; run `scripts/loudnorm.sh` on a copy for the final audio level.

**What "frame-by-frame" means here:** the script scans all decoded frames numerically; visual review uses all
beat-end snapshots plus a dense 2 fps sheet and playback of any flagged interval. It does not claim that a human
has individually judged every pixel of every 30 fps frame. If a flag appears, inspect that interval at full speed
and frame-step around the timestamp before delivery.

## 6. Reject / repair checklist

| Failure | Repair inside this workflow |
|---|---|
| Looks like a slideshow | Add a real object/state action every ≤2 s; camera-only drift does not count |
| Whole machine zooms but the mechanism is not moving | Separate static body and the moving layer; animate the true part |
| Rotor rotates around the wrong point | Correct `transformOrigin` from the axle centre; inspect the first/middle/final snapshots |
| Piston moves diagonally or changes length | Use a straight translation on its guide; never stretch it |
| Matching states jump in size or angle | Generate state B from A or align with a measured registration offset before animating |
| Parts float or overlap | Add contact shadows, correct depth order, use rest boxes and keep assembly axes aligned |
| Fluid/signal goes the wrong way | Check the real source → destination route against the script before drawing the SVG path |
| Excessive glow hides the object | Lower glow opacity/blur; restore material highlights and silhouette readability |
| The text covers the mechanism | Keep the title-safe top 30%, move the object lower, and check title fit |
| A single frame goes black/frozen | Inspect the timecode from the audit CSV, repair the source/tween, rerun the audit |

## 7. Honest capability boundary

This is still the original **layered 2.5D HyperFrames pipeline**. It can produce convincing 3D-looking educational
shots by combining strong 3D-rendered still assets, separated parts, matched states, GSAP motion, parallax, SVG
paths, shadows and sound. It does not create a fully modelled, rigged, physically simulated 3D world by itself.
If the requested action cannot be represented cleanly with the available stills and layers, say so and use a clear
cutaway/state comparison instead of pretending to have produced true 3D simulation.
