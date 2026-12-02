# Upgrade notes — source skill preserved

This archive is an upgrade of the user-provided `meanwhile-mayank-style-reels` skill, not a replacement skill.
The original `start` / `continue` commands, classic MM mode, science-story mode, questions, approval gates,
asset library, music switch, starter composition, HyperFrames rendering route and no-paid-credits rule remain.

## What was improved inside the existing workflow

- Added a mechanism/anatomy visual-quality reference that fits the original tactile studio / notebook look.
- Expanded beat sheets with continuity IDs, image states, moving-layer actions and pivots.
- Improved image prompts so related states keep the same angle, geometry, lighting, scale and materials.
- Added reusable GSAP helpers to the existing starter: `spinPart`, `slidePart`, `clampPair` and `swapState`.
- Added mechanism-specific motion, camera, cutaway, exploded-view and physical-readability rules.
- Added `frame_audit.py`, which scans every decoded frame numerically and writes CSV/JSON diagnostics.
- Updated `contact_sheet.sh` to produce a dense default 2 fps visual review sheet.
- Updated the skill and guide to require the final frame audit and dense visual review before delivery.

## What was deliberately not changed

- No mandatory Nano Banana, Google Flow, paid image-to-video tool, cloud render or new 3D engine.
- No replacement of the original HyperFrames + GSAP + FFmpeg workflow.
- No deletion of the original assets, examples, scripts, references or templates.
- No claim that layered stills become a fully rigged or physics-simulated 3D scene. The route remains layered 2.5D;
  strong 3D-looking stills and separated parts can improve its appearance and motion, but do not create hidden geometry.

The original package's files are retained; two focused reference/utility files were added, and the existing docs,
templates, starter and contact-sheet script were improved in place.
