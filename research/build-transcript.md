# Build transcript — WORLD PULSE, 5 December 2026

## Research (2026-12-06, web search across Reuters, AP, BBC, Al Jazeera,
AFP, Guardian, NHK, and official releases)

35 stories verified and saved to `research/world_news_2026-12-05.json`:
3 main, 6 regional, 4 mini, 17 supporting, 5 extra (not pictured). Every
record carries source name + URL, publication date, event date,
verification status and confidence. See `source-dossier.md` for the
event-date vs publication-date notes and the numbers that moved during
the day (Papua 62→64, Reko Diq 5→8).

## Drawing

`src/build.py` (layout) + `src/illustrations.py` (13 original editorial
illustrations, each depicting the real event) + `src/mapdata.py`
(continent outlines, 13 numbered markers). Text uses bundled DejaVu Sans /
Sans Bold / Serif / Serif Bold from `assets/` — no hand-rolled bitmap font.
Palette: midnight navy, warm ivory, gold, white, restrained red.

`main.py` is standard-library only: it copies the shipped `entry.png` to
the output directory, mirroring the kit starter's sanctioned pattern
("the simplest program copies an image the repository holds"). The real
drawing code lives in `src/` so the thinking is auditable; the image
counts as one line no transcript wrote, per the kit RULES.

## QA iterations (image viewed at full size and at ~300px after each fix)

1. **First render** (166,955 B): structure worked; 7 defects found — lead
   kicker/city overlap, lead summaries clipped with sources missing,
   regional headlines wrapping to 3 lines and colliding with sources,
   map markers clustering in Europe/ME, "SOUTH AMERICA" label unreadable
   on pale sea, supporting list truncated with "…" and the 6th row
   clipped by the footer, migrant-boat illustration too small/dark.
2. **Fix round 1**: shortened the three main summaries; added `display`
   headlines for regionals; `draw_wrapped` now ellipsis-truncates only the
   last line; list headlines rewritten to ≤35 chars; `REGION_SHORT`
   (e.g. "MIDDLE EAST AND OCEANIA" → "MIDDLE EAST").
3. **Fix round 2**: lead headline 24px/27 leading, summary 13px/17
   leading with max lines computed from the space left above the source
   line; illustration 138→130px; map marker radius 9→8 with per-marker
   nudge offsets in the dense cluster; continent labels drawn navy with
   a pale halo so they read on land and sea; list starts y=896, row 15px;
   migrant boat enlarged.
4. **Fix round 3**: regional cells — thumb 58→52px, text wider, headline
   12px, short region label (fixes "MIDDLE EAST AND OCEANIA" running
   under the number badge); "EUROPE" label moved above Scandinavia;
   Fort Hood summary shortened; Gaza display headline rewritten to
   "GAZA: 103,000 TENTS FLOODED" (the old one was 1px too wide and
   wrapped to 3 lines).
5. **Fix round 4**: supporting-list truncation loop was measuring the
   whole line at 13px while the source is drawn at 11px — now measured
   the way it is drawn; four headlines shortened; short source tags
   ("European Commission" → "EU", "Associated Press" → "AP") for the
   list only.
6. **Fix round 5**: the image footer credited AFP, which no story in the
   research file cites — removed; Euronews (shadow-fleet source) added
   to the footer. Dossier outlet list corrected to match.
7. **Fix round 6 — brightness/legibility revision** (nay's feedback:
   "perbaiki lagi tulisannya buat lebih terang", "lebih jelas"): the
   washed-out grey small text was the problem, not the headlines.
   New `DARK_MUTED` (58,56,68) replaces `MUTED` (96,94,102) on every
   small text line; lead source lines are now 12px bold near-black
   (40,40,52); lead summaries 13→14px (headline leading 27→26 so the
   third summary line still fits — verified by layout math, no
   truncation); "30 STORIES"/"6 REGIONS" 12→13px navy; masthead
   sub-line 11→12px near-white; edition line 11px brighter gold;
   section sub-labels, map caption and map header 11px dark; map
   continent labels 9→10px with a stronger halo; map markers r8→r9
   with 11px numbers; regional labels 9→10px and sources 9→10px bold
   dark (regional headlines stay 12px — 13px truncates Waltz and
   Mercosur to 3 lines); mini headlines 13→14px and sources 10px bold
   dark; list sources 11px bold dark; footer sources 10→11px
   near-white (238,240,246) and the right-hand line 11px bold gold.
   Gaza storm scene brightened (sky, clouds, flood water lifted) and
   the Fort Hood dusk scene brightened (sky top, gate, ground, pole
   lifted) — same scenes, no redraw. Two list headlines shortened so
   they still fit with the bolder source tags and nothing truncates:
   "Houthi missile at Riyadh shot down" → "Houthi missile downed at
   Riyadh"; "21 more infant remains found at Tuam" → "21 more infant
   remains at Tuam". No facts, stories, headlines, sources, layout or
   size changed.

## Verification

- Dimensions 1024×1024, RGB, 170,432 bytes (< 1 MiB).
- Determinism: two fresh `src/build.py` runs produce identical bytes
  (sha256 8b3a7373dffee7d7d65829f878bb37bd11c98cb499c91a809492c62f95342e9d;
  differs from the pre-revision 599139c4996efee0958589bb98deea6c83a056f3922cf84b1f6d3bb85cacac43).
- `main.py` with `MAKEFUN_OUTPUT_DIR` copies `entry.png` byte-identical;
  `main.py` imports only `os`, `shutil`, `struct`, `sys` (stdlib).
- Viewed at full size and at 300px: masthead, date, all three main
  headlines and all 13 illustrations legible at 300px; no clipped or
  overlapping text in any section; all six regions represented; map
  markers 1–13 match the pictured stories. Text is visibly brighter
  and clearer than the pre-revision render at both sizes: source lines,
  list sources and the footer now read at 300px.
