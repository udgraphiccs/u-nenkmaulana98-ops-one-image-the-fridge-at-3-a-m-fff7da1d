#!/usr/bin/env python3
"""Draw entry.png: the inside of a fridge at 3 a.m.

One frame, one joke: the leftovers are holding a board meeting around a
cheese-wedge table. The spaghetti container chairs it, pointer raised;
a carrot, a pickle, a yogurt and a broccoli attend. The milk carton
stands guard in a bottle-cap helmet with a toothpick spear, the cake
pretends it was never touched (a slice is missing, a fork trail leads
to it, and it is whistling innocently), and the eggs sleep through it.
A wall clock reads 3:00.
"""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; final image is 1024x1024
W = 1024 * S
OUT = (23, 34, 48)          # outline ink
NIGHT = (10, 15, 38)        # dark kitchen around the fridge
FRIDGE = (168, 196, 209)    # fridge body
WALL = (222, 240, 244)      # interior back wall
SHELF = (188, 216, 226)
SHELF_EDGE = (140, 175, 192)
GLOW = (255, 214, 110)

img = Image.new("RGB", (W, W), NIGHT)
d = ImageDraw.Draw(img, "RGBA")


def X(v):
    return v * S


def box(x0, y0, x1, y1):
    return [X(x0), X(y0), X(x1), X(y1)]


def rrect(x0, y0, x1, y1, r, fill, outline=None, width=5):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=X(r), fill=fill,
                        outline=outline, width=X(width) if outline else 1)


def ell(x0, y0, x1, y1, fill, outline=None, width=5):
    d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline,
              width=X(width) if outline else 1)


def line(pts, fill=OUT, width=6):
    d.line([(X(x), X(y)) for x, y in pts], fill=fill, width=X(width),
           joint="curve")


def poly(pts, fill, outline=OUT, width=5):
    p = [(X(x), X(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=X(width), joint="curve")


def shadow(cx, cy, rx, ry=14):
    ell(cx - rx, cy - ry, cx + rx, cy + ry, (90, 120, 140, 90))


# ---------------- face helpers ----------------
def eyes(cx, cy, gap=26, r=13, look=(0, 0), closed=False, sleepy=False):
    for sgn in (-1, 1):
        ex = cx + sgn * gap
        if closed:
            d.arc(box(ex - r, cy - r, ex + r, cy + r), start=200, end=340,
                  fill=OUT, width=X(5))
        else:
            ell(ex - r, cy - r, ex + r, cy + r, (255, 255, 255), OUT, 4)
            pr = r * 0.45
            ell(ex + look[0] - pr, cy + look[1] - pr, ex + look[0] + pr,
                cy + look[1] + pr, OUT)
            if sleepy:  # heavy lid
                d.chord(box(ex - r, cy - r, ex + r, cy + r), start=180,
                        end=360, fill=(255, 255, 255))
                line([(ex - r, cy), (ex + r, cy)], OUT, 4)


def mouth(cx, cy, kind="smile", w=26):
    if kind == "smile":
        d.arc(box(cx - w, cy - w * 0.7, cx + w, cy + w * 0.7), start=15,
              end=165, fill=OUT, width=X(5))
    elif kind == "flat":
        line([(cx - w * 0.7, cy), (cx + w * 0.7, cy)], OUT, 5)
    elif kind == "o":
        ell(cx - 9, cy - 11, cx + 9, cy + 11, OUT)
    elif kind == "open":
        d.pieslice(box(cx - w, cy - w * 0.8, cx + w, cy + w * 0.9), start=0,
                   end=180, fill=(120, 50, 50), outline=OUT, width=X(4))
    elif kind == "smirk":
        d.arc(box(cx - w, cy - w * 0.6, cx + w, cy + w * 0.6), start=0,
              end=120, fill=OUT, width=X(5))


def cheeks(cx, cy, gap=44):
    for sgn in (-1, 1):
        ell(cx + sgn * gap - 13, cy - 8, cx + sgn * gap + 13, cy + 8,
            (250, 150, 150, 130))


def arm(x0, y0, x1, y1, bend=0, width=9):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + bend
    line([(x0, y0), (mx, my), (x1, y1)], OUT, width)
    ell(x1 - 8, y1 - 8, x1 + 8, y1 + 8, OUT)


# ---------------- fridge shell ----------------
rrect(56, 44, 968, 980, 46, FRIDGE, OUT, 7)
rrect(86, 74, 880, 950, 30, WALL, OUT, 5)
# open door strip on the right
rrect(884, 74, 952, 950, 26, (196, 220, 230), OUT, 5)
rrect(900, 430, 918, 560, 8, (120, 150, 168), OUT, 4)  # handle
# crescent-moon magnet on the door
ell(896, 150, 940, 194, (250, 220, 120), OUT, 4)
ell(908, 142, 944, 186, (196, 220, 230))

# bulb glow (layered translucent discs)
for r, a in [(420, 26), (330, 34), (245, 44), (165, 56), (100, 70)]:
    ell(483 - r, 120 - r, 483 + r, 120 + r, GLOW + (a,))
# bulb
rrect(468, 78, 498, 96, 5, (120, 130, 140), OUT, 4)
ell(462, 92, 504, 140, (255, 240, 170), OUT, 5)

# shelves
for sy in (352, 716, 884):
    rrect(86, sy, 880, sy + 16, 6, SHELF, SHELF_EDGE, 4)
# crisper drawer
rrect(110, 900, 856, 946, 12, (205, 230, 238, 200), SHELF_EDGE, 4)

# ---------------- clock: 3:00 ----------------
ell(128, 116, 244, 232, (255, 255, 255), OUT, 6)
for i in range(12):
    a = i * math.pi / 6
    r1, r2 = 44, 52
    line([(186 + r1 * math.sin(a), 174 - r1 * math.cos(a)),
          (186 + r2 * math.sin(a), 174 - r2 * math.cos(a))], OUT, 4)
line([(186, 174), (186, 132)], OUT, 7)          # minute hand up
line([(186, 174), (222, 174)], (200, 60, 60), 8)  # hour hand at 3
ell(180, 168, 192, 180, OUT)

# ---------------- top shelf: sleeping eggs + jam ----------------
shadow(430, 352, 150)
rrect(300, 300, 560, 350, 12, (210, 190, 160), OUT, 5)  # egg carton
for ex in (348, 430, 512):
    ell(ex - 36, 238, ex + 36, 312, (255, 250, 240), OUT, 5)
    eyes(ex, 282, gap=15, r=9, closed=True)
    mouth(ex, 296, "o", 8)
# little Z's drifting up
try:
    zfont = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", X(34))
    d.text((X(560), X(200)), "z", font=zfont, fill=(90, 120, 160))
    d.text((X(586), X(168)), "z", font=zfont, fill=(90, 120, 160))
except OSError:
    pass
# jam jar, wide awake
shadow(716, 352, 66)
rrect(664, 238, 768, 350, 14, (196, 60, 90), OUT, 5)
rrect(656, 218, 776, 244, 8, (240, 200, 90), OUT, 5)
eyes(716, 292, gap=20, r=11, look=(0, -3))
mouth(716, 316, "open", 16)
cheeks(716, 308, 38)

# ---------------- main shelf: the board meeting ----------------
# cake (left): a slice is missing, it whistles innocently
shadow(212, 716, 130)
ell(96, 612, 328, 700, (250, 240, 230), OUT, 5)          # plate
rrect(116, 556, 308, 664, 16, (255, 205, 220), OUT, 5)   # cake body
rrect(116, 556, 308, 596, 16, (255, 150, 185), OUT, 4)   # frosting top
# the missing slice: a wedge cut diagonally from the corner — the
# slice itself is gone, sponge layers show along the cut face
poly([(236, 554), (312, 554), (312, 666)], WALL, None)
line([(236, 556), (310, 664)], OUT, 5)
for t in (0.3, 0.55, 0.8):  # sponge layer ticks along the cut
    cx2, cy2 = 236 + 74 * t, 556 + 108 * t
    line([(cx2 - 14, cy2), (cx2, cy2)], (220, 150, 120), 5)
# crumbs where the slice used to be
for cx2, cy2 in [(296, 584), (304, 616), (292, 644)]:
    ell(cx2 - 4, cy2 - 4, cx2 + 4, cy2 + 4, (220, 150, 120))
# frosting drips
for dx in (140, 180, 222):
    ell(dx - 10, 590, dx + 10, 622, (255, 150, 185))
# guilty cherry hiding on top
ell(146, 506, 196, 556, (215, 40, 70), OUT, 5)
line([(171, 508), (186, 484)], (90, 140, 70), 6)
eyes(171, 532, gap=13, r=8, look=(4, 0))
# cake face: eyes dart away from the missing slice, whistling
eyes(196, 622, gap=24, r=12, look=(-6, -2))
mouth(196, 648, "o", 10)
cheeks(196, 640, 42)
# fork lying on the plate in front of the cake, frosting still on
# its tines, with a frosting trail leading away across the shelf
line([(168, 692), (252, 678)], (150, 160, 170), 9)
for fx, fy in [(252, 678), (258, 688), (246, 670)]:
    line([(fx, fy), (fx + 16, fy - 8)], (150, 160, 170), 5)
ell(260, 658, 278, 674, (255, 150, 185))  # frosting blob on the tines
for tx, ty in [(330, 700), (352, 708), (318, 712)]:
    ell(tx - 7, ty - 5, tx + 7, ty + 5, (255, 150, 185))

# cheese-wedge table (centre)
shadow(520, 716, 170)
poly([(392, 716), (648, 716), (648, 618), (392, 660)], (250, 200, 80), OUT, 6)
for hx, hy, hr in [(470, 682, 16), (560, 668, 12), (610, 692, 10),
                   (430, 700, 9)]:
    ell(hx - hr, hy - hr, hx + hr, hy + hr, (232, 170, 60), OUT, 3)
# tiny papers on the table
rrect(452, 632, 506, 656, 4, (255, 255, 255), OUT, 3)
rrect(530, 628, 584, 652, 4, (255, 255, 255), OUT, 3)

# presentation board on the back wall: a pie chart (of cheese, naturally)
rrect(612, 376, 740, 480, 8, (255, 255, 255), OUT, 5)
d.pieslice(box(640, 392, 712, 464), start=-90, end=60, fill=(250, 200, 80),
           outline=OUT, width=X(3))
d.pieslice(box(640, 392, 712, 464), start=60, end=200, fill=(245, 130, 50),
           outline=OUT, width=X(3))
d.pieslice(box(640, 392, 712, 464), start=200, end=270, fill=(110, 180, 90),
           outline=OUT, width=X(3))

# chair: leftover spaghetti container, calling the meeting to order
shadow(520, 716, 120)
rrect(448, 428, 592, 640, 18, (235, 245, 250, 235), OUT, 6)  # tub
rrect(448, 428, 592, 470, 14, (120, 190, 230), OUT, 5)       # lid band
# spaghetti inside
for i in range(5):
    yy = 492 + i * 22
    pts = [(466 + j * 14, yy + (8 if j % 2 else -8)) for j in range(8)]
    line(pts, (240, 170, 70), 9)
for mx, my in [(492, 540), (548, 556), (516, 580)]:  # meatballs
    ell(mx - 15, my - 15, mx + 15, my + 15, (160, 90, 60), OUT, 3)
# chair's face on the lid band
eyes(520, 450, gap=24, r=12, look=(4, 1))
mouth(520, 466, "open", 15)
# noodle arm raised, toothpick pointer tapping the pie chart
arm(586, 520, 636, 450, bend=-16, width=10)
line([(636, 450), (670, 432)], (190, 150, 100), 7)
# other arm on the table
arm(452, 540, 404, 622, bend=10, width=10)

# attendee: carrot (left of table), hand up
shadow(362, 716, 52)
poly([(330, 540), (394, 540), (362, 706)], (245, 130, 50), OUT, 5)
for gx, gy in [(362, 540), (344, 532), (380, 532)]:  # green top
    line([(362, 542), (gx, gy - 34)], (80, 170, 80), 9)
eyes(362, 592, gap=17, r=10, look=(5, -2))
mouth(362, 614, "smile", 16)
arm(388, 606, 428, 548, bend=-8, width=8)

# attendee: pickle (right of table), taking notes
shadow(686, 716, 52)
rrect(650, 520, 722, 712, 34, (110, 180, 90), OUT, 5)
for bx, by in [(668, 560), (700, 600), (672, 648), (702, 672)]:
    ell(bx - 6, by - 6, bx + 6, by + 6, (90, 155, 70))
eyes(686, 584, gap=17, r=10, look=(-5, -2))
mouth(686, 606, "flat", 14)
arm(656, 620, 624, 656, bend=6, width=8)
rrect(596, 648, 636, 680, 4, (255, 255, 255), OUT, 3)  # notepad

# attendee: yogurt cup (front left of table)
shadow(430, 716, 46)
poly([(396, 628), (464, 628), (452, 712), (408, 712)], (250, 240, 245), OUT, 5)
rrect(392, 614, 468, 634, 8, (240, 120, 160), OUT, 4)
eyes(430, 666, gap=15, r=9, look=(4, -3))
mouth(430, 684, "smile", 13)

# attendee: broccoli (front right of table)
shadow(612, 716, 46)
poly([(598, 668), (626, 668), (620, 712), (604, 712)], (150, 200, 120), OUT, 4)
for bx, by, br in [(586, 646, 26), (612, 632, 30), (638, 646, 26)]:
    ell(bx - br, by - br, bx + br, by + br, (70, 160, 80), OUT, 4)
eyes(612, 652, gap=14, r=8, look=(-4, -3))
mouth(612, 668, "smile", 11)

# ---------------- milk on guard (right) ----------------
shadow(800, 716, 62)
poly([(762, 520), (838, 520), (852, 470), (748, 470)], (255, 255, 255), OUT, 5)
rrect(748, 520, 852, 716, 10, (255, 255, 255), OUT, 5)
rrect(748, 600, 852, 650, 6, (90, 150, 230), OUT, 4)  # label band
# bottle-cap helmet
poly([(772, 472), (828, 472), (820, 440), (780, 440)], (170, 180, 190), OUT, 4)
for hx in range(776, 828, 9):
    line([(hx, 472), (hx, 460)], OUT, 3)
# stern face, watching the door
eyes(800, 556, gap=20, r=11, look=(6, 0))
line([(772, 538), (792, 546)], OUT, 6)   # brows
line([(828, 538), (808, 546)], OUT, 6)
mouth(800, 582, "flat", 16)
# toothpick spear
line([(856, 716), (856, 452)], (190, 150, 100), 8)
poly([(856, 420), (844, 456), (868, 456)], (190, 200, 210), OUT, 4)
arm(848, 620, 856, 576, bend=0, width=9)
# feet
ell(766, 706, 796, 720, OUT)
ell(806, 706, 836, 720, OUT)

# ---------------- bottom shelf: the crisper crew ----------------
shadow(300, 884, 110)
for lx, ly, lr in [(228, 852, 34), (278, 838, 40), (330, 838, 40),
                   (380, 852, 34)]:
    ell(lx - lr, ly - lr, lx + lr, ly + lr, (130, 205, 120), OUT, 4)
ell(262, 822, 346, 884, (165, 220, 150), OUT, 4)  # lettuce heart
eyes(304, 856, gap=16, r=9, look=(0, -4))
mouth(304, 872, "smile", 12)
# a shy tomato beside it
shadow(520, 884, 52)
ell(476, 806, 564, 884, (225, 70, 60), OUT, 5)
poly([(504, 808), (536, 808), (520, 788)], (80, 170, 80), OUT, 3)
eyes(520, 842, gap=16, r=9, look=(-5, 0))
mouth(520, 860, "smirk", 12)
cheeks(520, 854, 34)
# a sleepy onion in a nightcap, missing the whole meeting
shadow(700, 884, 56)
ell(650, 796, 750, 884, (250, 244, 230), OUT, 5)
poly([(664, 806), (724, 782), (700, 748)], (90, 120, 200), OUT, 4)
ell(694, 740, 712, 758, (255, 240, 170), OUT, 3)
eyes(700, 840, gap=16, r=9, closed=True)
mouth(700, 858, "o", 8)

img = img.resize((1024, 1024), Image.LANCZOS)
# flat colours quantize cleanly; fewer bytes wins exact ties
img = img.quantize(colors=256, method=Image.MEDIANCUT)
img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
