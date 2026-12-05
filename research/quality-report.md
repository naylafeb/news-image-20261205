# Quality report — WORLD PULSE, 5 December 2026

Checked 2026-12-06 on the final render after the brightness/legibility
revision (`output/entry.png`, sha256
`8b3a7373dffee7d7d65829f878bb37bd11c98cb499c91a809492c62f95342e9d`).
Pre-revision hash was
`599139c4996efee0958589bb98deea6c83a056f3922cf84b1f6d3bb85cacac43`.

## Hard requirements

| Check | Result |
|---|---|
| Dimensions | 1024 × 1024 px — PASS |
| Format / colour | PNG, RGB — PASS |
| File size | 170,432 bytes (< 1 MiB) — PASS |
| Determinism | Two fresh `src/build.py` runs → identical sha256 — PASS |
| `main.py` entrypoint | stdlib only (`os`, `shutil`, `struct`, `sys`); copies `entry.png` byte-identical with `MAKEFUN_OUTPUT_DIR` — PASS |
| Offline | No network in `main.py` or `src/build.py` — PASS |

## Content

| Check | Result |
|---|---|
| Verified stories | 35 in `research/world_news_2026-12-05.json` (34 high-confidence, 1 medium) — PASS |
| Stories pictured | 30 (3 main + 6 regional + 4 mini + 17 list) — PASS |
| Countries | 25 — PASS |
| Regions | All 6 (Europe 9, North America 8, Middle East & Oceania 7, Asia 5, Africa 4, South America 2 in research; 1 pictured) — PASS |
| Sources on every story | Lead + regional + mini sources on the cards; every list line carries a source; footer names all outlets — PASS |
| Illustrations | 13, one per major/regional/mini story, each depicting the real event — PASS |
| Headline/subtext numbers agree | Checked: Hormuz, Papua 64, Fort Hood 13, tunnel 26, Sarov 5, Kyiv 4, Tunisia 23, Gaza 103,000 — PASS |
| Map | Real continent outlines, markers 1–13 match the pictured stories — PASS |
| Spelling / dates / locations | Reviewed on the full-size render — PASS (see limitations) |

## Legibility (viewed at full size and at ~300px)

- Masthead, date, "THE WORLD IN ONE DAY" readable at 300px — PASS
- All three main headlines readable at 300px — PASS
- Regional headlines readable at 300px — PASS
- No clipped or overlapping text in any section (final render) — PASS
- Supporting list is fine print at 300px (by design — the detail layer) — acceptable

## Brightness revision (nay's feedback, 2026-12-06 02:45 WIB)

- Small text is now dark-on-ivory instead of washed-out grey:
  `DARK_MUTED` (58,56,68) on all captions, labels and source lines;
  lead source lines 12px bold near-black; list sources bold dark.
- Lead summaries 13→14px; "30 STORIES"/"6 REGIONS" 13px navy;
  footer sources 11px near-white on navy — all confirmed brighter and
  clearer than the pre-revision render at full size and at 300px.
- Map labels 10px with a stronger halo; marker badges r9 with 11px
  numbers — PASS
- Gaza and Fort Hood illustrations brightened (same scenes, colours
  lifted) — PASS
- Two list display headlines shortened to fit the bolder source tags
  ("Houthi missile downed at Riyadh", "21 more infant remains at
  Tuam"); no headline on the page truncates — PASS

## Fixes made during QA (vs the 3 December entry's five failures)

1. 13 drawn scenes + sources on every story — fixed.
2. Real DejaVu typeface, verified legible at 300px — fixed.
3. 30 pictured / 35 verified stories (vs 19) — fixed.
4. Headline/subtext numbers consistent — fixed.
5. Real world map with numbered markers — fixed.

## Remaining limitations

- South America is thin: one pictured story (Mercosur summit); the second
  researched story (González return) is medium-confidence and not pictured.
- The Fort Hood illustration's right-hand "gate" shape is slightly
  ambiguous at small size; the flag and the headline carry the story.
  (Brightened in this revision: lighter sky, gate and ground.)
- The Gaza regional thumbnail is a dark storm scene; readable as tents
  and rain, but less bright than the other thumbnails. (Brightened in
  this revision: lighter sky, clouds and flood water.)
- Six map badges in the Europe/Middle East cluster are nudged a few
  pixels from their true positions so the numbers stay readable (places
  themselves are not moved).
- Four verified stories (Man Utd bus protest, Channel girl, Cuba leaflet
  plane, Botswana diamond) are in the research file but not on the page —
  there was no room.
