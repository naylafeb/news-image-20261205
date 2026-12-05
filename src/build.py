#!/usr/bin/env python3
"""WORLD PULSE — build the 1024x1024 front page for 5 December 2026.

Reads research/world_news_2026-12-05.json (the verified story file) and draws
the whole page with PIL: masthead, three lead stories with illustrations,
a numbered world map, six regional stories, four illustrated briefs and the
supporting list. Deterministic: no randomness, no timestamps, no network.
Run from the repository root:  python3 src/build.py
Writes output/entry.png and output/world-pulse-2026-12-05.png (same bytes).
"""

import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from illustrations import ILLUSTRATIONS  # noqa: E402
import mapdata  # noqa: E402

W, H = 1024, 1024

NAVY = (14, 27, 51)
NAVY2 = (22, 38, 70)
IVORY = (247, 241, 227)
PAPER = (253, 249, 239)
GOLD = (201, 162, 39)
GOLD_LT = (227, 197, 101)
RED = (179, 32, 44)
INK = (26, 26, 34)
MUTED = (96, 94, 102)
DARK_MUTED = (58, 56, 68)   # small text on ivory/paper: dark enough to read at 300px
SRC_DARK = (40, 40, 52)     # source lines: near-black, bold
FOOT_TXT = (238, 240, 246)  # footer sources on navy: near-white
HAIR = (206, 196, 170)
CARD_LINE = (214, 202, 172)
MAP_LAND = (51, 80, 122)
MAP_LINE = (30, 50, 80)
MAP_SEA = (233, 226, 206)

ASSETS = os.path.join(ROOT, "assets")


def font(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)  # noqa: E731
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, leading=None, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        # ellipsis-truncate the last line to fit
        last = lines[-1]
        while last and draw.textlength(last + "…", font=fnt) > width:
            last = last[:-1].rstrip()
        lines[-1] = last + "…"
    lh = leading or int(fnt.size * 1.22)
    for i, ln in enumerate(lines):
        draw.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return len(lines) * lh


def text_h(draw, text, fnt, width, leading=None, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    return len(lines) * (leading or int(fnt.size * 1.22))


def num_badge(draw, x, y, n, r=11, fill=RED):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=(255, 255, 255), width=2)
    f = F_SANS_B(13 if r >= 11 else 11)
    tw = draw.textlength(str(n), font=f)
    th = f.size
    draw.text((x - tw / 2, y - th / 2 - 1), str(n), font=f, fill=(255, 255, 255))


def load_stories():
    with open(os.path.join(ROOT, "research", "world_news_2026-12-05.json")) as fh:
        data = json.load(fh)
    by_id = {s["id"]: s for s in data["stories"]}
    return by_id


# Short display lines for the supporting list (headline + source). Each headline
# is kept to ~35 characters so the line fits at 13px in a 312px column.
LIST_SHORT = {
    "houthi": "Houthi missile downed at Riyadh",
    "hezbollah": "Hezbollah vows disarm protests",
    "doha": "Guterres: Gaza 'punishment'",
    "nvidia": "Nvidia -7.8%, AI stocks slide",
    "rbi": "India lifts interest rates to 6%",
    "ioc": "India's IOC backs $1.8B ammonia",
    "eu_statement": "EU, NATO, Ukraine hold talks",
    "japan_pacific": "Japan, Pacific islands boost ties",
    "tpnw": "Nuclear-ban review ends with pledge",
    "king_charles": "King Charles sets 10 AI principles",
    "tallinn": "'Keep AI under human control'",
    "tuam": "21 more infant remains at Tuam",
    "holiday": "Trump pardons Billie Holiday",
    "wayne": "Trump renames forest for John Wayne",
    "f1": "Hadjar takes maiden F1 pole",
    "nba": "Wembanyama's 40 lifts Spurs",
    "wwc": "Ghana, S. Africa near World Cup",
}

# Short region labels for the lead kickers (the full region name is too long
# to sit beside the city name).
REGION_SHORT = {
    "Middle East and Oceania": "MIDDLE EAST",
    "North America": "NORTH AMERICA",
    "South America": "SOUTH AMERICA",
    "Europe": "EUROPE",
    "Africa": "AFRICA",
    "Asia": "ASIA",
}


def draw_map(draw, x0, y0, w, h):
    """Equirectangular world map, lon -180..180, lat 83..-90."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=MAP_SEA)
    lon0, lon1, lat0, lat1 = -180.0, 180.0, 83.0, -90.0

    def px(lon, lat):
        return (x0 + (lon - lon0) / (lon1 - lon0) * w,
                y0 + (lat0 - lat) / (lat0 - lat1) * h)

    for poly in mapdata.CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=MAP_LAND, outline=MAP_LINE)
    # continent names (navy with a pale halo so they read on land and sea)
    f = F_SANS_B(10)
    for name, lon, lat in (("NORTH AMERICA", -100, 55), ("SOUTH AMERICA", -60, -15),
                           ("EUROPE", 18, 68), ("AFRICA", 20, 4), ("ASIA", 88, 52),
                           ("OCEANIA", 134, -25)):
        cx, cy = px(lon, lat)
        tw = draw.textlength(name, font=f)
        draw.text((cx - tw / 2, cy - 5), name, font=f, fill=NAVY,
                  stroke_width=3, stroke_fill=(240, 235, 220))
    # numbered markers (dx, dy nudge the badge where Europe/Middle East is dense)
    for n, lon, lat, _label, _side, dx, dy in mapdata.MARKERS:
        cx, cy = px(lon, lat)
        num_badge(draw, cx + dx, cy + dy, n, r=9, fill=RED)
    draw.rectangle([x0, y0, x0 + w, y0 + h], outline=MAP_LINE, width=1)


def build():
    stories = load_stories()
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img, "RGBA")

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.text((24, 14), "WORLD PULSE", font=F_SERIF_B(54), fill=GOLD)
    d.text((24, 66), "ONE DAY  ·  ONE PAGE  ·  THE WORLD", font=F_SANS_B(12), fill=(232, 236, 244))
    d.text((1000, 12), "SATURDAY", font=F_SANS_B(17), fill=(255, 255, 255), anchor="ra")
    d.text((1000, 32), "5 DECEMBER 2026", font=F_SANS_B(27), fill=(255, 255, 255), anchor="ra")
    d.text((1000, 64), "EDITION FOR 5 DEC 2026", font=F_SANS_B(11), fill=(240, 214, 130), anchor="ra")
    d.rectangle([0, 84, W, 87], fill=GOLD)

    # ---------- title strip ----------
    d.text((512, 92), "THE WORLD IN ONE DAY", font=F_SERIF_B(29), fill=NAVY, anchor="ma")
    d.text((24, 99), "30 STORIES", font=F_SANS_B(13), fill=NAVY)
    d.text((1000, 99), "6 REGIONS", font=F_SANS_B(13), fill=NAVY, anchor="ra")
    d.line([(24, 118), (1000, 118)], fill=HAIR, width=1)

    # ---------- three lead stories ----------
    mains = [stories["hormuz"], stories["papua"], stories["forthood"]]
    col_x = [16, 356, 696]
    col_w = 312
    top, bot = 126, 468
    for i, s in enumerate(mains):
        x = col_x[i]
        d.rectangle([x, top, x + col_w, bot], fill=(255, 255, 255), outline=CARD_LINE, width=1)
        # kicker: number badge + short region label + city
        num_badge(d, x + 18, top + 18, i + 1, r=12)
        d.text((x + 38, top + 9), REGION_SHORT.get(s["region"], s["region"].upper()),
               font=F_SANS_B(12), fill=RED)
        d.text((x + col_w - 10, top + 9), s["city"].upper(), font=F_SANS_B(11), fill=DARK_MUTED, anchor="ra")
        # illustration
        illo = ILLUSTRATIONS[s["id"]](col_w - 20, 130)
        img.paste(illo, (x + 10, top + 36))
        d.rectangle([x + 10, top + 36, x + col_w - 10, top + 166], outline=CARD_LINE, width=1)
        # headline
        hy = top + 176
        hh = draw_wrapped(d, x + 12, hy, s["headline"], F_SANS_B(24), col_w - 24, NAVY,
                          leading=26, max_lines=3)
        # summary: only as many lines as fit above the source line
        sy = hy + hh + 6
        room = (bot - 26) - sy
        max_sum = max(2, room // 18)
        draw_wrapped(d, x + 12, sy, s["summary"], F_SANS(14), col_w - 24, INK,
                     leading=18, max_lines=max_sum)
        # source at card bottom
        d.text((x + 12, bot - 22), "Source: %s  ·  5 Dec 2026" % s["source_name"],
               font=F_SANS_B(12), fill=SRC_DARK)

    # ---------- section header: around the world ----------
    d.text((16, 476), "AROUND THE WORLD", font=F_SANS_B(16), fill=NAVY)
    d.text((1000, 478), "SIX REGIONS, ONE DAY", font=F_SANS_B(12), fill=DARK_MUTED, anchor="ra")
    d.line([(16, 496), (1008, 496)], fill=GOLD, width=2)

    # ---------- map ----------
    d.rectangle([16, 504, 576, 748], fill=(255, 255, 255), outline=CARD_LINE, width=1)
    d.text((28, 512), "WHERE IT HAPPENED", font=F_SANS_B(12), fill=NAVY)
    d.text((564, 512), "1–13: THE STORIES PICTURED", font=F_SANS_B(11), fill=DARK_MUTED, anchor="ra")
    draw_map(d, 24, 534, 544, 188)
    d.text((300, 728), "Numbers match the numbered stories on this page.",
           font=F_SANS(11), fill=DARK_MUTED, anchor="ma")

    # ---------- six regional stories ----------
    regionals = [stories[k] for k in ("waltz", "mercosur", "shadowfleet", "gambia", "rekodiq", "gaza")]
    rx0, ry0, cw, chh, gap = 592, 504, 204, 78, 8
    for i, s in enumerate(regionals):
        cx = rx0 + (i % 2) * (cw + gap)
        cy = ry0 + (i // 2) * (chh + 4)
        d.rectangle([cx, cy, cx + cw, cy + chh], fill=(255, 255, 255), outline=CARD_LINE, width=1)
        illo = ILLUSTRATIONS[s["id"]](52, 52)
        img.paste(illo, (cx + 6, cy + 13))
        d.rectangle([cx + 6, cy + 13, cx + 58, cy + 65], outline=CARD_LINE, width=1)
        tx = cx + 64
        d.text((tx, cy + 7), REGION_SHORT.get(s["region"], s["region"].upper()), font=F_SANS_B(10), fill=RED)
        num = 4 + i
        num_badge(d, cx + cw - 14, cy + 14, num, r=9, fill=NAVY2)
        draw_wrapped(d, tx, cy + 20, s.get("display", s["headline"]), F_SANS_B(12),
                     cw - 70, NAVY, leading=14, max_lines=2)
        d.text((tx, cy + chh - 14), s["source_name"], font=F_SANS_B(10), fill=DARK_MUTED)

    # ---------- section header: also today ----------
    d.text((16, 756), "ALSO TODAY", font=F_SANS_B(16), fill=NAVY)
    d.line([(16, 776), (1008, 776)], fill=GOLD, width=2)

    # ---------- four illustrated briefs ----------
    minis = [stories[k] for k in ("tunnel", "sarov", "kyiv", "tunisia")]
    mx = [16, 266, 516, 766]
    mw = 242
    for i, s in enumerate(minis):
        x = mx[i]
        illo = ILLUSTRATIONS[s["id"]](mw, 62)
        img.paste(illo, (x, 784))
        d.rectangle([x, 784, x + mw, 846], outline=CARD_LINE, width=1)
        num_badge(d, x + 14, 798, 10 + i, r=10, fill=RED)
        draw_wrapped(d, x + 2, 852, s["headline"], F_SANS_B(14), mw - 4, NAVY,
                     leading=16, max_lines=2)
        d.text((x + 2, 884), s["source_name"] + "  ·  5 Dec", font=F_SANS_B(10), fill=DARK_MUTED)

    # ---------- supporting list ----------
    list_ids = ["houthi", "hezbollah", "doha", "nvidia", "rbi", "ioc", "eu_statement",
                "japan_pacific", "tpnw", "king_charles", "tallinn", "tuam", "holiday",
                "wayne", "f1", "nba", "wwc"]
    lx = [16, 356, 696]
    f_list = F_SANS(13)
    f_src = F_SANS_B(11)
    SRC_SHORT = {"European Commission": "EU", "Associated Press": "AP"}
    per_col = 6
    for ci in range(3):
        x = lx[ci]
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(list_ids):
                break
            s = stories[list_ids[idx]]
            y = 896 + ri * 15
            bullet = "•  "
            head = LIST_SHORT[s["id"]]
            src = " — " + SRC_SHORT.get(s["source_name"], s["source_name"])
            # truncate headline to fit the column with its source
            while (d.textlength(bullet + head, font=f_list)
                   + d.textlength(src, font=f_src) > col_w - 4 and len(head) > 12):
                head = head[:-2]
            head = head.rstrip() + ("…" if head != LIST_SHORT[s["id"]] else "")
            d.text((x, y), bullet + head, font=f_list, fill=INK)
            tw = d.textlength(bullet + head, font=f_list)
            d.text((x + tw, y + 1), src, font=f_src, fill=DARK_MUTED)

    # ---------- footer ----------
    d.rectangle([0, 992, W, 1024], fill=NAVY)
    d.text((16, 1002), "Sources: Reuters · BBC · Associated Press · Al Jazeera · Euronews · The Guardian · NHK · U.S. Army · European Commission · ANTARA",
           font=F_SANS(11), fill=FOOT_TXT)
    d.text((1008, 1002), "30 STORIES PICTURED · 35 VERIFIED", font=F_SANS_B(11), fill=GOLD_LT, anchor="ra")

    out = os.path.join(ROOT, "output")
    os.makedirs(out, exist_ok=True)
    p1 = os.path.join(out, "entry.png")
    img.save(p1, format="PNG", optimize=True)
    p2 = os.path.join(out, "world-pulse-2026-12-05.png")
    img.save(p2, format="PNG", optimize=True)
    return p1, p2


if __name__ == "__main__":
    a, b = build()
    for p in (a, b):
        print(p, os.path.getsize(p), "bytes")
    from PIL import Image as _I
    im = _I.open(a)
    print("size:", im.size, im.mode)
