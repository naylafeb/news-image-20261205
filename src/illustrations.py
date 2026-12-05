"""Thirteen original editorial illustrations, drawn programmatically with PIL.
Every scene depicts a real selected story. Design space is 320x140; each
function scales its drawing to the requested (w, h). Flat editorial style:
solid shapes, limited palette, strong silhouettes, no text inside scenes."""

from PIL import Image, ImageDraw


def _lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


class P:
    """Painter in a 320x140 design space, scaled to (w, h)."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.sx = w / 320.0
        self.sy = h / 140.0
        self.img = Image.new("RGB", (w, h))
        self.d = ImageDraw.Draw(self.img, "RGBA")
        self.ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.od = ImageDraw.Draw(self.ov)

    def X(self, x):
        return x * self.sx

    def Y(self, y):
        return y * self.sy

    def rect(self, x0, y0, x1, y1, fill, outline=None, width=1):
        self.d.rectangle([self.X(x0), self.Y(y0), self.X(x1), self.Y(y1)],
                         fill=fill, outline=outline, width=max(1, int(width * self.sx)))

    def ellipse(self, x0, y0, x1, y1, fill, outline=None, width=1):
        self.d.ellipse([self.X(x0), self.Y(y0), self.X(x1), self.Y(y1)],
                       fill=fill, outline=outline, width=max(1, int(width * self.sx)))

    def circle(self, cx, cy, r, fill, outline=None, width=1):
        self.ellipse(cx - r, cy - r, cx + r, cy + r, fill, outline, width)

    def poly(self, pts, fill, outline=None):
        self.d.polygon([(self.X(x), self.Y(y)) for x, y in pts], fill=fill, outline=outline)

    def line(self, pts, fill, width=1):
        self.d.line([(self.X(x), self.Y(y)) for x, y in pts], fill=fill,
                    width=max(1, int(width * self.sx)))

    def arc(self, x0, y0, x1, y1, a0, a1, fill, width=1):
        self.d.arc([self.X(x0), self.Y(y0), self.X(x1), self.Y(y1)], a0, a1,
                   fill=fill, width=max(1, int(width * self.sx)))

    def sky(self, top, bottom, split=140):
        for yy in range(0, int(split), 2):
            c = _lerp(top, bottom, yy / max(1, split))
            self.d.rectangle([0, self.Y(yy), self.w, self.Y(yy + 2)], fill=c)

    def ground(self, y0, color):
        self.rect(0, y0, 320, 140, color)

    def smoke(self, cx, y_top, y_bot, wdt, color=(90, 90, 96, 150)):
        """A translucent rising smoke column."""
        steps = 6
        for i in range(steps):
            t = i / (steps - 1)
            y = y_bot - (y_bot - y_top) * t
            r = (wdt / 2) * (0.7 + 0.9 * t)
            x = cx + (i % 2) * 4 - 4
            self.od.ellipse([self.X(x - r), self.Y(y - r * 0.7), self.X(x + r), self.Y(y + r * 0.7)],
                            fill=color)

    def done(self):
        self.img = Image.alpha_composite(self.img.convert("RGBA"), self.ov).convert("RGB")
        return self.img


def _flame(p, cx, base, s=1.0):
    p.poly([(cx - 14 * s, base), (cx - 6 * s, base - 26 * s), (cx, base - 12 * s),
            (cx + 7 * s, base - 30 * s), (cx + 15 * s, base)], (255, 122, 26))
    p.poly([(cx - 8 * s, base), (cx - 3 * s, base - 16 * s), (cx + 2 * s, base - 8 * s),
            (cx + 8 * s, base)], (255, 205, 80))


def hormuz(w, h):
    p = P(w, h)
    p.sky((43, 58, 92), (232, 145, 58), 92)
    p.circle(248, 78, 17, (255, 224, 160))
    # strait cliffs left and right
    p.poly([(0, 92), (52, 88), (66, 140), (0, 140)], (38, 44, 60))
    p.poly([(320, 92), (272, 86), (258, 140), (320, 140)], (38, 44, 60))
    # sea
    p.rect(0, 92, 320, 140, (22, 50, 74))
    for yy, cc in ((102, (120, 160, 200)), (116, (90, 135, 180)), (130, (70, 115, 160))):
        p.line([(58, yy), (262, yy)], cc, 2)
    # rescue boat
    p.poly([(86, 108), (128, 108), (120, 118), (94, 118)], (240, 240, 235))
    p.rect(100, 98, 116, 108, (200, 60, 50))
    p.line([(84, 120), (70, 124), (130, 120), (144, 124)], (220, 230, 240), 2)
    # fighter jet silhouette with contrail
    p.line([(150, 44), (196, 38)], (255, 255, 255), 2)
    p.poly([(198, 30), (226, 38), (198, 46), (206, 38)], (20, 22, 30))
    p.poly([(206, 38), (216, 26), (222, 38)], (20, 22, 30))
    p.poly([(206, 38), (216, 50), (222, 38)], (20, 22, 30))
    return p.done()


def papua(w, h):
    p = P(w, h)
    p.sky((201, 191, 168), (138, 127, 106), 140)
    # highland mountains
    p.poly([(0, 78), (60, 42), (120, 74), (190, 40), (250, 72), (320, 48), (320, 140), (0, 140)], (96, 104, 88))
    p.poly([(0, 96), (80, 66), (160, 94), (240, 64), (320, 92), (320, 140), (0, 140)], (74, 82, 68))
    # town rooftops
    for x, rw, rh, c in ((30, 34, 16, (150, 70, 55)), (72, 28, 13, (120, 90, 60)), (108, 36, 17, (150, 70, 55)),
                         (152, 30, 14, (110, 80, 60)), (190, 34, 15, (150, 70, 55)), (232, 30, 13, (120, 90, 60)),
                         (268, 36, 16, (140, 65, 50))):
        p.poly([(x, 118), (x + rw / 2, 118 - rh), (x + rw, 118)], c)
        p.rect(x + 2, 118, x + rw - 2, 132, (60, 52, 44))
    p.ground(132, (52, 46, 40))
    # fire glow + smoke columns
    p.ellipse(176, 96, 216, 122, (255, 140, 40))
    _flame(p, 196, 120, 0.8)
    p.smoke(90, 20, 108, 26)
    p.smoke(250, 30, 112, 22)
    p.smoke(196, 8, 96, 30, (70, 66, 62, 170))
    return p.done()


def fort_hood(w, h):
    p = P(w, h)
    p.sky((32, 46, 76), (224, 178, 110), 100)
    p.circle(262, 82, 15, (255, 226, 160))
    # base gate silhouette, right
    p.rect(238, 62, 250, 118, (40, 42, 56))
    p.rect(296, 62, 308, 118, (40, 42, 56))
    p.rect(238, 56, 308, 64, (40, 42, 56))
    p.ground(118, (54, 56, 66))
    # flag pole + waving flag
    p.rect(108, 14, 112, 118, (62, 62, 70))
    p.circle(110, 12, 3, (201, 162, 39))
    p.poly([(112, 18), (196, 26), (196, 58), (112, 52)], (255, 255, 255))
    for i in range(4):
        y0 = 18 + i * 9 + (4 if i % 2 else 0)
        p.poly([(112, y0), (196, y0 + 8), (196, y0 + 13), (112, y0 + 5)], (178, 34, 52))
    p.poly([(112, 18), (152, 22), (152, 38), (112, 35)], (32, 52, 110))
    for sx in (120, 130, 140):
        for sy in (22, 28, 34):
            p.circle(sx, sy, 1, (255, 255, 255))
    return p.done()


def reko_diq(w, h):
    p = P(w, h)
    p.sky((216, 201, 168), (190, 170, 130), 70)
    p.poly([(0, 70), (70, 34), (140, 62), (210, 30), (280, 60), (320, 44), (320, 140), (0, 140)], (122, 104, 82))
    # terraced open pit
    cx, cy = 150, 108
    for i, (rw, rh, c) in enumerate(((120, 26, (146, 96, 52)), (96, 22, (128, 82, 44)),
                                     (72, 18, (112, 70, 38)), (48, 14, (96, 60, 34)))):
        p.ellipse(cx - rw / 2, cy - rh / 2 - i * 4, cx + rw / 2, cy + rh / 2 - i * 4, c, outline=(70, 48, 28), width=1)
    p.ellipse(cx - 16, cy - 8, cx + 16, cy + 2, (70, 46, 28))
    # haul road switchback
    p.line([(30, 84), (90, 96), (150, 88), (210, 100), (270, 92)], (230, 210, 170), 2)
    # rescue helicopter
    p.ellipse(238, 26, 268, 40, (40, 44, 52))
    p.poly([(268, 30), (292, 26), (292, 32), (268, 36)], (40, 44, 52))
    p.line([(232, 24), (274, 24)], (30, 32, 40), 2)
    p.line([(252, 40), (252, 48)], (30, 32, 40), 1)
    # dust
    p.ellipse(30, 108, 90, 128, (220, 205, 170))
    return p.done()


def mercosur(w, h):
    p = P(w, h)
    p.sky((232, 217, 176), (210, 190, 140), 140)
    # wall + floor
    p.rect(0, 0, 320, 92, (233, 220, 184))
    p.rect(0, 92, 320, 140, (120, 88, 58))
    # long summit table
    p.poly([(30, 96), (290, 96), (306, 140), (14, 140)], (74, 48, 30))
    p.rect(30, 92, 290, 100, (96, 64, 40))
    # documents on the table
    for x in (70, 150, 230):
        p.poly([(x, 108), (x + 26, 108), (x + 30, 124), (x + 4, 124)], (245, 242, 230))
    # three flags on poles: Brazil, Argentina, Uruguay
    for x, kind in ((86, "bra"), (160, "arg"), (234, "uru")):
        p.rect(x, 22, x + 2, 92, (60, 52, 40))
        if kind == "bra":
            p.rect(x + 2, 26, x + 46, 54, (0, 130, 70))
            p.poly([(x + 24, 30), (x + 42, 40), (x + 24, 50), (x + 6, 40)], (255, 220, 0))
            p.circle(x + 24, 40, 6, (0, 40, 120))
        elif kind == "arg":
            p.rect(x + 2, 26, x + 46, 35, (116, 190, 230))
            p.rect(x + 2, 35, x + 46, 44, (255, 255, 255))
            p.rect(x + 2, 44, x + 46, 54, (116, 190, 230))
            p.circle(x + 24, 40, 4, (255, 210, 60))
        else:
            for i in range(5):
                p.rect(x + 2, 26 + i * 6, x + 46, 26 + i * 6 + 3, (255, 255, 255) if i % 2 == 0 else (0, 90, 170))
            p.rect(x + 2, 26, x + 18, 40, (255, 255, 255))
            p.circle(x + 10, 33, 4, (255, 210, 60))
    return p.done()


def shadow_fleet(w, h):
    p = P(w, h)
    p.sky((10, 20, 40), (16, 34, 62), 88)
    p.circle(272, 26, 12, (230, 232, 220))
    p.circle(272, 26, 18, (200, 205, 195))
    # searchlight beam
    p.poly([(250, 34), (120, 96), (170, 100)], (240, 230, 170))
    # sea
    p.rect(0, 88, 320, 140, (14, 42, 68))
    for yy in (100, 114, 128):
        p.line([(0, yy), (320, yy)], (60, 110, 150), 1)
    # tanker: dark hull, red waterline, containers, funnel
    p.poly([(52, 96), (268, 96), (252, 122), (68, 122)], (12, 14, 20))
    p.rect(52, 118, 268, 124, (140, 40, 36))
    for x, c in ((76, (90, 60, 50)), (104, (70, 80, 90)), (132, (110, 70, 50)), (160, (80, 90, 80)), (188, (100, 70, 60)), (216, (70, 80, 90))):
        p.rect(x, 82, x + 24, 96, c)
    p.rect(238, 70, 258, 96, (180, 180, 170))
    p.rect(238, 66, 258, 72, (200, 60, 50))
    p.line([(30, 126), (290, 126)], (200, 215, 230), 2)
    return p.done()


def gambia(w, h):
    p = P(w, h)
    p.sky((240, 228, 196), (214, 196, 150), 140)
    p.ground(104, (168, 138, 96))
    # voter silhouette
    p.circle(52, 52, 13, (40, 34, 30))
    p.poly([(28, 104), (40, 66), (64, 66), (76, 104)], (46, 52, 74))
    # arm dropping a marble
    p.line([(72, 72), (128, 56)], (46, 52, 74), 7)
    p.circle(132, 54, 6, (46, 52, 74))
    # falling marble + motion lines
    p.line([(168, 30), (168, 44)], (120, 120, 120), 1)
    p.circle(168, 52, 7, (30, 90, 170))
    # metal ballot drum
    p.rect(150, 62, 200, 104, (150, 152, 158))
    p.ellipse(148, 54, 202, 70, (190, 192, 196))
    p.ellipse(160, 58, 190, 66, (60, 62, 66))
    p.line([(150, 62), (150, 104)], (110, 112, 116), 1)
    p.line([(200, 62), (200, 104)], (110, 112, 116), 1)
    # ballot box beside
    p.rect(224, 78, 272, 104, (150, 110, 60))
    p.rect(224, 72, 272, 80, (120, 88, 48))
    p.rect(242, 74, 254, 78, (30, 30, 34))
    # sun
    p.circle(286, 24, 12, (255, 210, 90))
    return p.done()


def gaza_storm(w, h):
    p = P(w, h)
    p.sky((118, 120, 132), (152, 154, 162), 78)
    # storm clouds
    for cx, cy, r in ((70, 26, 34), (150, 18, 42), (230, 28, 36), (290, 20, 30), (110, 40, 30), (200, 44, 32)):
        p.ellipse(cx - r, cy - r * 0.55, cx + r, cy + r * 0.55, (98, 100, 112))
    # rain
    for x in range(10, 320, 26):
        p.line([(x, 62), (x - 8, 92)], (170, 180, 195), 1)
    # flood water
    p.rect(0, 78, 320, 140, (112, 142, 170))
    for yy in (92, 108, 124):
        p.line([(0, yy), (320, yy)], (172, 196, 216), 1)
    # tents half-submerged, tilted
    for x, tilt, c in ((40, -6, (216, 203, 176)), (130, 5, (200, 186, 158)), (220, -4, (216, 203, 176))):
        p.poly([(x, 96), (x + 26, 96 - 26 + tilt), (x + 52, 96)], c, outline=(90, 80, 66))
        p.line([(x + 26, 96 - 26 + tilt), (x + 26, 96)], (90, 80, 66), 1)
    # a leaning pole
    p.line([(286, 60), (296, 100)], (70, 60, 50), 2)
    return p.done()


def tunnel_fire(w, h):
    p = P(w, h)
    p.sky((42, 42, 51), (90, 88, 92), 140)
    # mountain mass
    p.poly([(0, 140), (0, 60), (90, 18), (200, 30), (320, 12), (320, 140)], (44, 44, 52))
    p.poly([(0, 140), (0, 96), (120, 70), (240, 88), (320, 66), (320, 140)], (58, 58, 66))
    # tunnel mouth with fire glow
    p.ellipse(96, 62, 204, 132, (30, 28, 34))
    p.ellipse(112, 76, 188, 132, (255, 130, 30))
    p.ellipse(126, 90, 174, 132, (255, 205, 90))
    _flame(p, 150, 132, 1.1)
    # road + truck
    p.poly([(0, 132), (320, 132), (320, 140), (0, 140)], (70, 70, 78))
    p.line([(0, 136), (320, 136)], (220, 220, 210), 1)
    p.rect(228, 108, 268, 128, (30, 32, 38))
    p.rect(268, 114, 282, 128, (30, 32, 38))
    # smoke
    p.smoke(150, 6, 66, 30, (110, 108, 108, 160))
    return p.done()


def sarov(w, h):
    p = P(w, h)
    p.sky((58, 63, 85), (150, 128, 100), 96)
    # facility silhouettes
    p.rect(20, 66, 90, 118, (52, 54, 62))
    p.rect(100, 80, 150, 118, (62, 64, 72))
    p.rect(236, 70, 300, 118, (52, 54, 62))
    p.ellipse(168, 58, 232, 118, (72, 74, 84))
    p.rect(162, 44, 170, 118, (60, 62, 70))
    p.rect(66, 52, 74, 66, (60, 62, 70))
    for x in (30, 46, 62, 78):
        p.rect(x, 76, x + 8, 86, (220, 200, 120))
    # blast glow
    p.circle(200, 74, 30, (255, 170, 60))
    p.circle(200, 74, 20, (255, 220, 120))
    p.circle(200, 74, 10, (255, 245, 200))
    p.smoke(200, 4, 52, 34, (96, 94, 96, 170))
    # fence
    for x in range(10, 320, 22):
        p.line([(x, 118), (x, 132)], (30, 30, 36), 1)
    p.line([(0, 120), (320, 120)], (30, 30, 36), 1)
    p.ground(132, (38, 38, 44))
    return p.done()


def kyiv_mall(w, h):
    p = P(w, h)
    p.sky((168, 178, 190), (205, 205, 200), 140)
    # shopping centre block with glass facade
    p.rect(60, 44, 260, 122, (120, 140, 165))
    for yy in (56, 72, 88, 104):
        p.rect(68, yy, 252, yy + 10, (170, 195, 215))
        for xx in range(76, 252, 22):
            p.line([(xx, yy), (xx, yy + 10)], (120, 140, 165), 1)
    # damaged roof edge, jagged
    p.poly([(60, 44), (120, 44), (132, 34), (150, 46), (176, 36), (196, 46), (260, 44), (260, 52), (60, 52)], (70, 80, 95))
    # smoke + fire glow at roof
    p.smoke(150, 2, 40, 26, (80, 80, 84, 165))
    p.ellipse(168, 36, 196, 50, (255, 150, 40))
    # street + car
    p.ground(122, (96, 96, 100))
    p.rect(40, 126, 76, 136, (40, 60, 120))
    p.circle(50, 136, 4, (20, 20, 24))
    p.circle(68, 136, 4, (20, 20, 24))
    return p.done()


def migrant_boat(w, h):
    p = P(w, h)
    p.sky((176, 196, 214), (214, 222, 230), 64)
    for cx, cy, r in ((60, 22, 26), (150, 16, 32), (250, 24, 28)):
        p.ellipse(cx - r, cy - r * 0.5, cx + r, cy + r * 0.5, (235, 238, 242))
    # rough sea
    p.rect(0, 64, 320, 140, (18, 62, 108))
    p.poly([(0, 84), (60, 66), (120, 86), (180, 68), (240, 88), (320, 70), (320, 140), (0, 140)], (26, 84, 134))
    p.line([(0, 108), (320, 108)], (140, 180, 215), 1)
    # small overcrowded boat, tilted on a wave
    p.poly([(78, 96), (212, 82), (202, 104), (88, 114)], (24, 22, 22))
    p.rect(78, 92, 212, 98, (52, 48, 44))
    for x, y in ((96, 84), (114, 81), (132, 79), (150, 77), (168, 76), (186, 75), (200, 76)):
        p.circle(x, y, 5, (40, 36, 32))
    # distant rescue ship
    p.rect(238, 74, 300, 88, (235, 235, 230))
    p.rect(258, 62, 276, 74, (200, 60, 50))
    # life ring
    p.ellipse(52, 112, 76, 134, (255, 130, 30))
    p.ellipse(60, 119, 68, 127, (18, 62, 108))
    return p.done()


def white_house(w, h):
    p = P(w, h)
    p.sky((170, 198, 226), (226, 232, 238), 100)
    p.ground(100, (96, 140, 84))
    # White House: main block, portico, columns, wings
    p.rect(76, 62, 244, 104, (244, 244, 238))
    p.poly([(140, 62), (160, 44), (180, 62)], (250, 250, 244))
    p.circle(160, 56, 4, (201, 162, 39))
    for x in (96, 118, 140, 162, 184, 206):
        p.rect(x, 68, x + 9, 104, (214, 214, 204))
    for x in (84, 228):
        p.rect(x, 78, x + 8, 104, (230, 230, 222))
    for x in (100, 128, 172, 200):
        p.rect(x, 72, x + 8, 84, (70, 80, 100))
    # flags: U.S. flag left, plain flag right
    for fx in (56, 258):
        p.rect(fx, 30, fx + 2, 104, (60, 60, 66))
        p.rect(fx + 2, 32, fx + 34, 52, (255, 255, 255))
        for i in range(4):
            p.rect(fx + 2, 32 + i * 5, fx + 34, 32 + i * 5 + 2, (178, 34, 52))
        p.rect(fx + 2, 32, fx + 14, 42, (32, 52, 110))
    # podium with microphones, centre front
    p.poly([(140, 104), (180, 104), (186, 128), (134, 128)], (74, 52, 36))
    p.line([(150, 104), (146, 92)], (40, 40, 46), 2)
    p.line([(170, 104), (174, 92)], (40, 40, 46), 2)
    p.circle(146, 90, 3, (30, 30, 36))
    p.circle(174, 90, 3, (30, 30, 36))
    return p.done()


ILLUSTRATIONS = {
    "hormuz": hormuz,
    "papua": papua,
    "forthood": fort_hood,
    "waltz": white_house,
    "rekodiq": reko_diq,
    "mercosur": mercosur,
    "shadowfleet": shadow_fleet,
    "gambia": gambia,
    "gaza": gaza_storm,
    "tunnel": tunnel_fire,
    "sarov": sarov,
    "kyiv": kyiv_mall,
    "tunisia": migrant_boat,
}
