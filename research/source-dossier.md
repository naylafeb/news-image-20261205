# Source dossier — WORLD PULSE, 5 December 2026

35 stories verified against reporting published on Saturday 5 December 2026.
30 are pictured on the page; 4 (Man Utd bus protest, Channel girl, Cuba
leaflet plane, Botswana diamond) are verified but not pictured, and 1
(González return) is medium-confidence. The research file is
`research/world_news_2026-12-05.json` (one record per story, with
`source_name`, `source_url`, `publication_date`, `event_date`,
`verification_status`, `confidence`).

## Outlets used

Reuters, BBC (incl. BBC Sport), Associated Press, Al Jazeera, The Guardian,
NHK, U.S. Army (official release), European Commission, ANTARA, Euronews,
My Take. Wire copy was in
several cases read via syndication mirrors and digests that carry the
outlet's text verbatim (e.g. Sowetan carrying Reuters, europeaninterest.eu
carrying AP); the `source_url` in the JSON is the page actually read, and
the `source_name` is the reporting outlet. No URL was invented.

## Event date vs publication date

The bounty covers events that happened, or were first reported, on
5 December 2026. Several big stories are Friday events first reported on
Saturday — normal for a Saturday paper — and are labelled as such in the
JSON (`event_date` vs `publication_date`):

- F-16 downed in the Strait of Hormuz: crashed Friday 4 Dec; pilot rescue
  and reporting Saturday 5 Dec (BBC).
- Papua unrest: violence 1–2 Dec; police death toll (64) announced Friday
  4 Dec and reported Saturday 5 Dec.
- Mercosur summit: held Thursday–Friday; Lula's break reported 5 Dec (AP).
- U.S. jobs report, Nvidia slide, NBA Cup game: Friday events, Saturday
  reports.
- King Charles AI principles: unveiled Friday 4 Dec at Buckingham Palace;
  widely reported Saturday 5 Dec (BBC, Guardian, AP).
- TPNW review, EU/NATO/Ukraine statement, Japan–Pacific Forum: concluded
  Friday, reported Saturday.

Nothing in the image is dated before 5 December 2026 except where the story
itself says so ("on Friday", "two days of unrest"). No story predates
13 November 2026.

## Numbers that moved during the day

- **Papua:** early reports said 62 killed; the police toll announced
  Friday and carried Saturday is **64** (62 in Papua + 2 in Kendari),
  69 injured, 11,100+ displaced. The image uses 64.
- **Reko Diq:** early reports said five killed; the BBC's updated headline
  is **eight killed, including three foreigners**, with dozens held
  hostage. The image uses eight.
- **Gaza storm:** three successive waves since 7 Nov flooded **103,000+**
  tents in total; the third wave (Friday evening–Saturday 9 a.m.) flooded
  11,130 more. The image uses the cumulative 103,000 figure, as reported
  5 Dec.

## Headline / subtext consistency

Every pictured headline and its summary were checked against each other:
no headline number contradicts its summary (the failure mode of the
3 December entry, where "4 KILLED" sat above "24 killed").

## Map

Continent outlines are simplified but geographically faithful in relative
placement. Two marker badges in the crowded Europe/Middle East cluster are
nudged a few pixels from their true position so neighbouring numbers stay
readable (Hormuz −5px, Balochistan +9/−3px, Sarov +3/−4px, Kyiv −2/+3px,
Gaza 0/+4px, Paris 0/−3px); the places themselves are not moved and no
location was invented. Antarctica is drawn as the band along the bottom
edge of the map.

## Confidence

34 of 35 stories are high-confidence (named outlet, dated 5 Dec). One is
medium: the return of Edmundo González to Venezuela, reported 5 Dec by
My Take and corroborated by a Skardu Times summary; it is in the research
file only and is **not** pictured.

## What was left out

Four verified stories did not fit the page and are documented in the JSON
as `role: extra`: the Man Utd bus protest, the 11-year-old girl who died
crossing the Channel, Cuba's leaflet-plane protest, and the Botswana star
diamond unveiling. South America is thin on this day — the Mercosur summit
is its pictured story, with the González return as the second researched
story.
