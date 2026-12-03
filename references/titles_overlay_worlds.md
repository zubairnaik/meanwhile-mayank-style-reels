# Titles and notebook-page world (default)

Read `references/notebook_reference_style.md` before every new build. The notebook page is the permanent set; older tabletop worlds are optional legacy styling only.

## Page compositor — always on
- Base: warm off-white / aged-ivory paper, not pure white and not yellow mustard.
- Add subtle paper grain using the already bundled `assets/img/grain.png` (about 3–6% opacity).
- Add low-opacity blue-grey watercolor wash in one or two broad areas and a warm beige wash near an edge. Use CSS gradients or an existing local plate; do not generate a separate notebook background for each scene.
- Add a soft vertical centre fold around x = 50% (about 540 px at 1080 width), with a narrow shadow band and a wider light band. It must not look like a hard divider.
- Add 16–19 small punched holes along the left edge, x ≈ 34 px, spaced down the page. Keep them subtle but visible.
- Add soft edge falloff, not a dark vignette. Keep the top-left title area bright.
- Page texture, holes and fold live outside scene / camera wrappers so they stay fixed while content moves beneath them.

## Title system
- Font: bundled Anton. Uppercase, compact, heavy, high contrast.
- Anchor: x = 86–96 px, y = 220–270 px. Keep the title in the top 20–25%.
- Main ink: charcoal `#252321`; emphasis: warm orange `#E46A32`.
- Use one or two lines. Highlight one key word / phrase in orange, inline when possible. No neon glow, gradient or large shadow.
- Use short anchors rather than subtitle sentences. The spoken voice carries the full explanation.
- Line entrance: small vertical rise / opacity reveal in 0.16–0.24 s. The orange word may arrive 0.15–0.35 s later on the stressed word.
- Clear or replace the title cleanly at the next phrase. Measure each line with `scripts/fit_titles.py`.

## Image composition
- Photos, 3D objects and cut-out props sit on the paper page with a natural soft shadow. No thick white sticker border.
- Use thin charcoal outlines for simple diagrams, callouts and image windows.
- Doodles: pencil / fine-marker grey-blue (`#71818A`, low opacity), with smooth imperfect curves. Orange is reserved for a key route, focus ring or important answer.
- Keep title, image and diagram on separate layers so they animate independently.
- For real mechanisms, preserve part separation, continuity IDs, pivots and matched states. The page style changes the art direction, not causal checks.

## Motion and transitions
- Visible content change every 1.0–1.8 s; hard maximum 2.0 s.
- Animate doodles with SVG `stroke-dasharray` / `stroke-dashoffset`; hide paths until their reveal starts.
- Reveal arrows from source toward result. Pop the arrowhead only after the shaft reaches the target.
- Use crop-pan / masked image reveal / object entry / hand-drawn underline / circle / before-after state changes / restrained camera push.
- Use paper-edge wipes, line-led transitions or page-content slides between ideas. Avoid routine crossfades.
- The page remains steady as the identity; content and camera can move.

## Optional legacy mode: MM tabletop / studio
Use only when the user explicitly asks for the older Meanwhile Mayank tabletop look. That mode may use mustard paper, walnut desk, jewel-tone medical worlds, dark top vignette, seven holes, fold at x = 62.5%, cream-and-neon Anton titles, physical counters and stronger studio shadows. These settings must not leak into default notebook-page mode.
