# Upgrade notes — notebook-page style upgrade

This archive keeps the existing `meanwhile-mayank-style-reels` skill and its local HyperFrames + GSAP + FFmpeg workflow. It changes the default visual direction to match the user's uploaded notebook-style reference video.

## What changed

- Locked a consistent warm off-white notebook page as the default set: subtle paper grain / watercolor wash, many small left binding holes and a soft centre fold.
- Replaced the default neon / glowing title treatment with charcoal condensed titles and one warm-orange emphasis word.
- Updated the starter HTML/CSS so the paper page stays fixed while scene content, photos, props and diagrams animate above it.
- Added hand-drawn SVG path examples to the starter and retained the existing camera, object and mechanism helpers.
- Updated beat-sheet and image-prompt templates to plan the same page across the video and avoid generating a new full-frame page background for every scene.
- Added `references/notebook_reference_style.md` as the authoritative analysis of the uploaded reference clip.
- Updated science-story anatomy guidance to use the same page identity.
- Updated title-fit measurements for the charcoal/orange notebook title system.

## What stays

- Existing local rendering tools, scripts, bundled assets, music and SFX remain in the package.
- Mechanism continuity, matched states, separate moving components, pivot notes and frame-audit rules remain.
- The older MM tabletop / studio design remains available as an explicitly requested legacy option, but it is no longer the default.
- No new renderer, repository, plugin, model, asset pack or paid cloud pipeline is required.

## Reference-derived design rules

The uploaded example is a vertical 720×1280 video lasting about 94.27 seconds. Its dominant visual identity is a consistent light notebook page, a left row of small binding holes, a subtle central fold, charcoal uppercase title text with orange emphasis, sketch-like line art and changing photographic / illustrative inserts. The revised skill treats the notebook page as the set itself rather than a small overlay on dark tabletop worlds.
