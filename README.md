# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/naylafeb/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/naylafeb/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

WORLD PULSE — The World in One Day: a premium international newspaper front page summing up Saturday 5 December 2026 in one 1024×1024 image. 30 pictured stories, 35 verified, 25 countries, 6 regions.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=nxwnbx2d&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>

## What this is

**Saturday, 5 December 2026.** One page, 30 pictured stories, 35 verified in
the research file. Entry for the make.fun bounty
[`news-image-20261205`](https://make.fun/bounty/news-image-20261205)
("Sum up 5 December's world news in one image").

A premium international newspaper front page as a single 1024×1024 image:

- **Three lead stories**, each with an original drawn illustration:
  1. U.S. F-16 down in the Strait of Hormuz — pilot rescued (BBC)
  2. Papua riots kill 64 (Al Jazeera)
  3. Fort Hood shooter executed by firing squad (U.S. Army)
- **A numbered world map** (markers 1–13 match the pictured stories).
- **Six regional stories** with illustrations: Waltz named press secretary
  (N. America), Mercosur splits (S. America), 40 nations hunt the shadow
  fleet (Europe), Gambia votes (Africa), Reko Diq siege (Asia), Gaza storm
  floods 103,000 tents (Middle East & Oceania).
- **Four illustrated briefs**: China tunnel fire, Sarov blast, Kyiv mall
  strike, Tunisia migrant boat.
- **17 supporting stories** with a source on every line, plus a source
  footer naming all outlets.

Every story carries its source on the page. All 13 illustrations were drawn
programmatically for the actual events they depict — no stock art, no
generated images, no copied artwork.

## Reproduce it offline

Requirements: Python 3.12+ with Pillow (`PIL`). No network is used at any
point; fonts are bundled in `assets/`.

```sh
python3 src/build.py
# writes output/entry.png and output/world-pulse-2026-12-05.png (same bytes)
```

The build reads `research/world_news_2026-12-05.json` (the verified story
file) and draws the whole page deterministically — two runs produce
identical bytes (sha256 verified).

## The submitted program

`main.py` (Python 3.13, standard library only — no Pillow needed) copies the
shipped `entry.png` to `/output/entry.png`, exactly as the kit's starter
does. This is the sanctioned pattern for this bounty: the grader runs with
no network and standard library only, so the drawing program lives in
`src/` for transparency and the verified render ships beside it.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# main.py: copied entry.png (170432 bytes, 1024x1024 pixels)
```

## Layout

- `main.py` — stdlib-only entrypoint (copies `entry.png` to the output dir).
- `entry.png` — the shipped final image (1024×1024, < 1 MiB).
- `src/build.py` — the page layout engine (reads the research JSON).
- `src/illustrations.py` — the 13 original editorial illustrations.
- `src/mapdata.py` — continent outlines and the 13 numbered map markers.
- `assets/` — bundled DejaVu fonts (Sans, Sans Bold, Serif, Serif Bold).
- `research/world_news_2026-12-05.json` — 35 verified stories with sources.
- `research/source-dossier.md` — verification notes and caveats.
- `research/build-transcript.md` — how the page was built and revised.
- `research/quality-report.md` — QA checklist results.

## License

MIT — see `LICENSE`.
