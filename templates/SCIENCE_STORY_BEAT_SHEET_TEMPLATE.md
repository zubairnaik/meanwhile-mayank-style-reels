# Science-story beat sheet template

Topic: ____________________  Length: _____ s  Study: ____________________

One row per beat. A beat is one phrase — never more than ~2 s without a
picture change. Tick the checklist at the bottom before asking for images.

| Time | Act | Spoken words | Title L1 / L2 (colour) | Set / world | Continuity ID + state | Moving part + pivot/action | Camera (move → target, on "word") | SFX |
|------|-----|--------------|------------------------|-------------|-----------------------|---------------------------|-----------------------------------|-----|
| 0:00 | 1 Hook | | / (cream) | | <human/object ID + start state> | <visible action> | | |
| | 2 Question | | / (gold) | | | | | |
| | 3 Mechanism | | / (cyan) | | <part A / rest> | <part A action + pivot> | | |
| | 3 Mechanism | | / (cyan) | | <part B / active> | <part B action + pivot> | | |
| | 3 Mechanism | | / (cyan) | | <path / state> | <flow or signal direction> | | |
| | 4 Problem | | / (pink) | | <problem state> | <what changes visibly> | | |
| | 5 Fix | | / (lime) | | <fix part state> | <part-by-part action> | | |
| | 5 Fix | | / (lime) | | <result state> | <visible result> | | |
| | 6 Study | | / (gold) | | <evidence card ID> | <number/card reveal> | | |
| | 6 Payoff | | / (cream) | | <return to opening ID> | <closing action> | | |

## Checklist (tick before images)

- [ ] Hook ≤ 8 s, one human, no explanation in Act 1
- [ ] Mechanism is a chain in order, one step per shot
- [ ] Problem comes before the fix; music switch marked on the first fix line
- [ ] Fix is parts in order, each part appears on its own beat
- [ ] One real study on screen (title + authors + journal) — no unsourced number
- [ ] A growing object shows time/age (shoes, calendar, height mark)
- [ ] No picture unchanged for > 2 s; a framing change every ~3 s
- [ ] Titles fit 80% width (`scripts/fit_titles.py`); 2–4 words per line
- [ ] No rest boxes crossing; no face looking at the camera
- [ ] Recurring objects keep the same continuity ID, geometry, scale, camera angle and light
- [ ] Moving parts are separated from static housings; each pivot/anchor and motion direction is written down
- [ ] Mechanism is shown in causal order; camera-only movement does not count as component animation
- [ ] Total 95–120 s

## Reused from the library

- Anatomy assets already in `assets/library/` (the supplied package has no prebuilt anatomy subfolder): ...
- Classic library (`assets/library/`): ...

## Still missing (write one prompt per still in IMAGES_NEEDED.md)

- ...
