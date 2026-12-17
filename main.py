#!/usr/bin/env python3
"""Deny Everything, entry 2: "Him."

One 1024x1024 editorial cartoon drawn with PIL. An owner's accusing
finger jabs in from the left at a golden retriever sitting proud in the
crater of an exploded teal sofa cushion. The dog, perfectly calm,
points one paw the other way at a small grey cat sitting in the fluff
drift with a single puff on its head. The whole defense is one word.
Deterministic; standard library plus PIL only.
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample, downscaled at the end for smooth edges
W = H = 1024

INK = (74, 44, 24)
WALL_TOP = (250, 238, 214)
WALL_BOT = (243, 219, 178)
FLOOR = (196, 138, 92)
FLOOR_LINE = (168, 112, 70)
RUG = (224, 122, 95)
RUG_RING = (240, 166, 120)
TEAL_DARK = (23, 84, 84)
TEAL = (31, 122, 120)
TEAL_LIGHT = (52, 152, 148)
TEAL_PALE = (96, 184, 176)
CORAL = (228, 87, 46)
GOLD = (232, 163, 61)
GOLD_LIGHT = (246, 198, 103)
GOLD_DARK = (201, 123, 45)
CREAM = (255, 241, 214)
FLUFF = (255, 255, 255)
FLUFF_SHADE = (214, 229, 240)
FLUFF_LINE = (170, 196, 214)
PINK = (232, 150, 140)
SKIN = (243, 194, 155)
SKIN_DARK = (214, 152, 110)
SLEEVE = (58, 74, 128)
CAT = (128, 134, 146)
CAT_DARK = (92, 98, 112)
CAT_LIGHT = (176, 182, 194)


def sc(v):
    return v * S


def pts(seq):
    return [(x * S, y * S) for x, y in seq]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def smooth_closed(points, steps=16):
    """Catmull-Rom spline through points, closed loop."""
    out = []
    n = len(points)
    for i in range(n):
        p0, p1, p2, p3 = (points[(i - 1) % n], points[i],
                          points[(i + 1) % n], points[(i + 2) % n])
        for j in range(steps):
            t = j / steps
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t
                       + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                       + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3)
                for k in (0, 1)))
    return out


def smooth_open(points, steps=16):
    return smooth_closed(points + points[::-1], steps)[:len(points) * steps]


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), WALL_TOP)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def poly(self, points, fill, outline=None, width=5, smooth=True):
        p = smooth_closed(points) if smooth else points
        self.d.polygon(pts(p), fill=fill)
        if outline:
            self.d.line(pts(p + [p[0]]), fill=outline, width=sc(width),
                        joint="curve")

    def ellipse(self, box, fill, outline=None, width=5):
        b = [sc(v) for v in box]
        self.d.ellipse(b, fill=fill)
        if outline:
            self.d.ellipse(b, outline=outline, width=sc(width))

    def rrect(self, box, radius, fill, outline=None, width=5):
        b = [sc(v) for v in box]
        self.d.rounded_rectangle(b, radius=sc(radius), fill=fill)
        if outline:
            self.d.rounded_rectangle(b, radius=sc(radius), outline=outline,
                                     width=sc(width))

    def line(self, points, fill, width=5, smooth=True):
        p = smooth_open(points) if smooth and len(points) > 2 else points
        self.d.line(pts(p), fill=fill, width=sc(width), joint="curve")

    def arc(self, box, start, end, fill, width=6):
        self.d.arc([sc(v) for v in box], start, end, fill=fill,
                   width=sc(width))

    def puff(self, cx, cy, r, rng, shade=True):
        """One ball of cushion fluff: clustered circles, soft shade below."""
        blobs = []
        for _ in range(7):
            a = rng.uniform(0, 2 * math.pi)
            dist = rng.uniform(0, r * 0.55)
            blobs.append((cx + math.cos(a) * dist,
                          cy + math.sin(a) * dist * 0.8,
                          r * rng.uniform(0.42, 0.68)))
        if shade:
            for x, y, br in blobs:
                self.ellipse([x - br, y - br * 0.8 + r * 0.22,
                              x + br, y + br * 0.8 + r * 0.22],
                             FLUFF_SHADE)
        for x, y, br in blobs:
            self.ellipse([x - br, y - br * 0.85, x + br, y + br * 0.85],
                         FLUFF)
        x = cx + rng.uniform(-r * 0.4, r * 0.4)
        y = cy + rng.uniform(-r * 0.25, r * 0.25)
        self.arc([x - r * 0.22, y - r * 0.16, x + r * 0.22, y + r * 0.16],
                 rng.uniform(0, 180), rng.uniform(200, 360),
                 FLUFF_LINE, width=3)


def draw_room(c):
    for y in range(0, 712):
        c.d.line([(0, sc(y)), (sc(W), sc(y))],
                 fill=lerp(WALL_TOP, WALL_BOT, y / 712))
    c.d.rectangle([0, sc(712), sc(W), sc(H)], fill=FLOOR)
    for i, y in enumerate(range(748, H, 56)):
        c.line([(0, y), (W, y)], FLOOR_LINE, width=3, smooth=False)
        for x in range((i * 173) % 340, W, 340):
            c.line([(x, y), (x - 18, y + 56)], FLOOR_LINE, width=3,
                   smooth=False)
    c.line([(0, 712), (W, 712)], (214, 178, 128), width=8, smooth=False)
    c.ellipse([70, 812, 954, 1010], RUG)
    c.ellipse([130, 838, 894, 990], RUG_RING)
    c.ellipse([196, 860, 828, 968], RUG)
    # picture knocked crooked by the blast, top left above the hand
    cx, cy, ang = 196, 112, math.radians(-6)

    def rot(x, y):
        dx, dy = x - cx, y - cy
        return (cx + dx * math.cos(ang) - dy * math.sin(ang),
                cy + dx * math.sin(ang) + dy * math.cos(ang))

    c.poly([rot(102, 28), rot(290, 28), rot(290, 196), rot(102, 196)],
           (146, 96, 52), INK, width=5, smooth=False)
    c.poly([rot(120, 46), rot(272, 46), rot(272, 178), rot(120, 178)],
           (188, 222, 226), None, smooth=False)
    c.poly([rot(120, 178), rot(176, 102), rot(228, 148), rot(256, 120),
            rot(272, 142), rot(272, 178)], (122, 176, 128), None,
           smooth=False)
    sun = rot(242, 80)
    c.ellipse([sun[0] - 20, sun[1] - 20, sun[0] + 20, sun[1] + 20],
              (250, 204, 84), INK, width=4)


def draw_sofa(c):
    c.rrect([118, 438, 906, 712], 56, TEAL, INK, width=6)
    c.rrect([150, 466, 492, 676], 40, TEAL_LIGHT, TEAL_DARK, width=5)
    c.rrect([532, 466, 874, 676], 40, TEAL_LIGHT, TEAL_DARK, width=5)
    for x in (238, 404, 620, 786):
        c.ellipse([x - 9, 556, x + 9, 574], TEAL_DARK)
    c.rrect([104, 676, 920, 838], 34, TEAL_DARK, INK, width=6)
    for x in (150, 842):
        c.poly([(x, 838), (x + 34, 838), (x + 28, 884), (x + 6, 884)],
               (120, 76, 44), INK, width=4, smooth=False)
    # intact left seat cushion: pristine contrast with the crater
    c.rrect([150, 640, 392, 742], 30, TEAL_PALE, INK, width=5)
    c.line([(170, 668), (372, 668)], TEAL, width=4)
    c.rrect([66, 556, 216, 826], 52, TEAL, INK, width=6)
    c.rrect([808, 556, 958, 826], 52, TEAL, INK, width=6)
    c.ellipse([86, 548, 196, 626], TEAL_LIGHT, TEAL_DARK, width=5)
    c.ellipse([828, 548, 938, 626], TEAL_LIGHT, TEAL_DARK, width=5)


def draw_crater(c, rng):
    """The burst cushion under the dog: torn flaps, springs, fluff mound."""
    c.ellipse([300, 668, 820, 822], (16, 52, 52), INK, width=5)
    for sx, flip in ((368, 1), (748, -1)):
        zig = [(sx + flip * (18 if i % 2 else -18), 742 - i * 17)
               for i in range(5)]
        c.line(zig, (150, 158, 166), width=8)
        c.line(zig, (96, 104, 112), width=3)
    left_flap = [(316, 742), (378, 668), (468, 700), (500, 768),
                 (420, 806), (340, 792)]
    right_flap = [(806, 736), (736, 662), (652, 696), (622, 766),
                  (708, 804), (786, 788)]
    for flap in (left_flap, right_flap):
        c.poly(flap, TEAL_PALE, INK, width=5)
        inner = [(x + (560 - x) * 0.16, y - 12) for x, y in flap]
        c.poly(inner, CORAL, None)
    for i in range(9):
        x = 348 + i * 52
        y = 800 - 26 * math.sin(i / 8 * math.pi)
        c.line([(x, y), (x + 24, y - 4)], CREAM, width=5, smooth=False)
    for cx, cy, r in [(378, 742, 74), (488, 766, 88), (608, 770, 92),
                      (716, 748, 78), (788, 776, 58), (330, 788, 54)]:
        c.puff(cx, cy, r, rng)


def draw_dog(c, rng):
    # tail sweeping out to the left, thumping with innocence
    tail = [(404, 726), (288, 700), (206, 748), (198, 806), (288, 830),
            (380, 800), (420, 764)]
    c.poly(tail, GOLD, INK, width=6)
    for i in range(4):
        c.line([(344 - i * 34, 742 + i * 6), (302 - i * 30, 792 + i * 4)],
               GOLD_DARK, width=5)
    # haunches spread wide, sitting proud (dog centre x=512)
    c.poly([(372, 596), (300, 676), (292, 788), (372, 832), (452, 800),
            (452, 668)], GOLD, INK, width=6)
    c.poly([(652, 596), (724, 676), (732, 788), (652, 832), (572, 800),
            (572, 668)], GOLD, INK, width=6)
    for cx in (330, 694):
        c.ellipse([cx - 58, 792, cx + 58, 848], GOLD_LIGHT, INK, width=5)
        for dx in (-30, 0, 30):
            c.line([(cx + dx, 806), (cx + dx, 832)], GOLD_DARK, width=4,
                   smooth=False)
    torso = [(512, 430), (606, 478), (640, 612), (612, 764), (512, 800),
             (412, 764), (384, 612), (418, 478)]
    c.poly(torso, GOLD, INK, width=6)
    ruff = [(512, 452), (558, 508), (536, 522), (562, 578), (534, 590),
            (550, 648), (520, 652), (528, 710), (512, 688), (496, 710),
            (504, 652), (474, 648), (490, 590), (462, 578), (488, 522),
            (466, 508)]
    c.poly(ruff, CREAM, None, smooth=False)
    # left front leg planted straight down
    c.poly([(424, 596), (478, 596), (484, 776), (430, 776)], GOLD_LIGHT,
           INK, width=6)
    c.ellipse([412, 756, 502, 812], GOLD_LIGHT, INK, width=5)
    for dx in (-24, 4, 32):
        c.line([(457 + dx, 776), (457 + dx, 800)], GOLD_DARK, width=4,
               smooth=False)
    # right front leg extended sideways, pointing at the cat:
    # a long tapered arm ending in one accusing toe
    c.poly([(586, 566), (664, 612), (748, 664), (760, 700), (716, 716),
            (636, 668), (588, 632)], GOLD_LIGHT, INK, width=6)
    # pointing paw: rounded fist with one toe stretched toward the cat,
    # ending well short of it so the point reads, not a pat
    c.ellipse([706, 632, 788, 716], GOLD_LIGHT, INK, width=6)
    c.poly([(758, 650), (812, 672), (816, 698), (762, 700)], GOLD_LIGHT,
           INK, width=5)
    for dx, dy in [(-16, 18), (14, 26)]:
        c.line([(758 + dx, 676 + dy), (766 + dx, 700 + dy)], GOLD_DARK,
               width=4, smooth=False)
    # collar and tag
    c.poly([(428, 452), (596, 452), (584, 496), (440, 496)], CORAL, INK,
           width=5)
    c.ellipse([488, 488, 536, 536], (250, 204, 84), INK, width=4)
    c.ellipse([504, 504, 520, 520], CORAL)

    # ---- head ----
    c.poly([(402, 262), (322, 318), (316, 448), (366, 508), (436, 470),
            (440, 348)], GOLD_DARK, INK, width=6)
    c.poly([(622, 262), (702, 318), (708, 448), (658, 508), (588, 470),
            (584, 348)], GOLD_DARK, INK, width=6)
    for side in (-1, 1):
        ex = 512 + side * 128
        c.line([(ex, 330), (ex - side * 18, 430), (ex + side * 8, 486)],
               (168, 98, 36), width=5)
    c.poly([(512, 196), (616, 232), (650, 340), (612, 452), (512, 486),
            (412, 452), (374, 340), (408, 232)], GOLD, INK, width=6)
    c.ellipse([420, 356, 604, 492], GOLD_LIGHT)
    c.ellipse([446, 384, 578, 486], CREAM)
    c.poly([(512, 210), (544, 268), (530, 344), (512, 322), (494, 344),
            (480, 268)], GOLD_LIGHT, None)
    c.poly([(512, 382), (552, 392), (546, 428), (512, 440), (478, 428),
            (472, 392)], (52, 34, 28), INK, width=4)
    c.ellipse([490, 394, 514, 408], (150, 120, 110))
    # smug mouth: corner lifted on the cat side
    c.line([(512, 440), (512, 456)], INK, width=5, smooth=False)
    c.line([(512, 456), (478, 468), (454, 462)], INK, width=6)
    c.line([(512, 456), (548, 470), (578, 446)], INK, width=6)
    # eyes: half-lidded, pupils slid left toward the accusing finger
    for cx in (448, 576):
        c.ellipse([cx - 34, 306, cx + 34, 352], (255, 252, 246), INK,
                  width=5)
        c.ellipse([cx - 32, 312, cx - 2, 348], (52, 34, 28))
        c.ellipse([cx - 26, 316, cx - 14, 328], (255, 255, 255))
        c.poly([(cx - 38, 300), (cx + 38, 300), (cx + 34, 322),
                (cx - 34, 326)], GOLD, None, smooth=False)
        c.line([(cx - 38, 322), (cx, 330), (cx + 38, 320)], INK, width=7)
        c.line([(cx - 36, 276), (cx, 262), (cx + 38, 274)], GOLD_DARK,
               width=9)
    # one puff stuck on top of the head, one on the cheek: evidence
    c.puff(560, 196, 38, rng)
    c.puff(392, 420, 28, rng)


def draw_cat(c, rng):
    """Small grey cat sitting in the fluff drift, front right, deadpan."""
    cx, base = 888, 934
    # tail curling round the front
    c.line([(cx + 62, base - 30), (cx + 96, base - 6), (cx + 60, base + 18),
            (cx - 6, base + 22)], CAT_DARK, width=20)
    c.line([(cx + 62, base - 30), (cx + 96, base - 6), (cx + 60, base + 18),
            (cx - 6, base + 22)], CAT, width=13)
    # body
    c.poly([(cx, base - 168), (cx + 66, base - 120), (cx + 74, base - 20),
            (cx + 40, base + 6), (cx - 40, base + 6), (cx - 74, base - 20),
            (cx - 66, base - 120)], CAT, INK, width=5)
    c.ellipse([cx - 34, base - 104, cx + 34, base - 6], CAT_LIGHT)
    # front legs and paws
    for dx in (-30, 30):
        c.poly([(cx + dx - 15, base - 84), (cx + dx + 15, base - 84),
                (cx + dx + 17, base), (cx + dx - 17, base)], CAT, INK,
               width=4)
        c.ellipse([cx + dx - 24, base - 14, cx + dx + 24, base + 12],
                  CAT_LIGHT, INK, width=4)
    # ears
    c.poly([(cx - 58, base - 238), (cx - 66, base - 306),
            (cx - 12, base - 262)], CAT, INK, width=5, smooth=False)
    c.poly([(cx + 58, base - 238), (cx + 66, base - 306),
            (cx + 12, base - 262)], CAT, INK, width=5, smooth=False)
    c.poly([(cx - 50, base - 252), (cx - 54, base - 288),
            (cx - 24, base - 260)], PINK, None, smooth=False)
    c.poly([(cx + 50, base - 252), (cx + 54, base - 288),
            (cx + 24, base - 260)], PINK, None, smooth=False)
    # head
    c.ellipse([cx - 72, base - 272, cx + 72, base - 140], CAT, INK, width=5)
    for dx in (-28, 0, 28):  # forehead stripes
        c.line([(cx + dx, base - 268), (cx + dx, base - 238)], CAT_DARK,
               width=6, smooth=False)
    # deadpan half-lidded eyes, pupils slid left at the dog
    for dx in (-34, 34):
        c.ellipse([cx + dx - 20, base - 222, cx + dx + 20, base - 192],
                  (255, 252, 246), INK, width=4)
        c.ellipse([cx + dx - 18, base - 218, cx + dx - 4, base - 196],
                  (52, 34, 28))
        c.poly([(cx + dx - 22, base - 226), (cx + dx + 22, base - 226),
                (cx + dx + 20, base - 210), (cx + dx - 20, base - 210)],
               CAT, None, smooth=False)
        c.line([(cx + dx - 22, base - 210), (cx + dx + 22, base - 210)],
               INK, width=5, smooth=False)
    # nose, flat mouth, whiskers
    c.poly([(cx - 10, base - 182), (cx + 10, base - 182), (cx, base - 168)],
           PINK, INK, width=3, smooth=False)
    c.line([(cx - 16, base - 156), (cx + 16, base - 156)], INK, width=5,
           smooth=False)
    for side in (-1, 1):
        for dy in (-8, 6):
            c.line([(cx + side * 44, base - 176 + dy),
                    (cx + side * 104, base - 184 + dy * 2)], CAT_DARK,
                   width=3, smooth=False)
    # the single incriminating puff on its head
    c.puff(cx + 30, base - 282, 30, rng)


def draw_owner_hand(c):
    """Accusing hand jabbing in from the left edge at the dog."""
    # forearm and sleeve
    c.poly([(-10, 196), (118, 210), (150, 330), (-10, 352)], SKIN, INK,
           width=6, smooth=False)
    c.poly([(-10, 188), (64, 196), (80, 344), (-10, 360)], SLEEVE, INK,
           width=6, smooth=False)
    c.line([(66, 198), (82, 342)], (240, 240, 240), width=8, smooth=False)
    # fist mass
    c.ellipse([96, 208, 252, 348], SKIN, INK, width=6)
    # curled fingers: three bumps along the bottom of the fist
    for cx in (140, 182, 222):
        c.ellipse([cx - 27, 300, cx + 27, 356], SKIN, INK, width=5)
        c.arc([cx - 16, 312, cx + 16, 344], 20, 160, SKIN_DARK, width=4)
    # thumb across the top
    c.poly([(150, 216), (228, 196), (262, 228), (220, 262), (158, 256)],
           SKIN, INK, width=5)
    # index finger extended, pointing right-down at the dog's head
    c.poly([(196, 232), (330, 282), (356, 306), (338, 334), (214, 292)],
           SKIN, INK, width=6)
    c.ellipse([322, 284, 360, 332], SKIN, INK, width=5)
    c.ellipse([334, 292, 354, 310], (250, 222, 205), None)  # nail
    c.line([(238, 252), (246, 286)], SKIN_DARK, width=4, smooth=False)


def draw_shreds(c):
    for flap in ([(206, 748), (262, 706), (292, 736), (330, 700),
                  (366, 776), (318, 858), (238, 844), (210, 796)],
                 [(818, 748), (762, 706), (732, 736), (694, 700),
                  (658, 776), (706, 858), (786, 844), (814, 796)]):
        c.poly(flap, TEAL_PALE, INK, width=5, smooth=False)
        strip = [flap[4], flap[5], flap[6],
                 (flap[6][0], flap[6][1] - 30), (flap[5][0], flap[5][1] - 36),
                 (flap[4][0], flap[4][1] + 4)]
        c.poly(strip, CORAL, None, smooth=False)
        for i in range(4):
            x = flap[0][0] + (flap[5][0] - flap[0][0]) * i / 3
            y = flap[0][1] + (flap[5][1] - flap[0][1]) * i / 3
            c.line([(x, y), (x + 20, y + 10)], CREAM, width=5, smooth=False)
    for sx in (336, 742):
        zig = [(sx + (16 if i % 2 else -16), 756 - i * 17) for i in range(6)]
        c.line(zig, (150, 158, 166), width=8)
        c.line(zig, (96, 104, 112), width=3)


def draw_fluff_field(c, rng):
    ring = [(196, 470, 44), (150, 600, 52), (866, 478, 42),
            (262, 356, 36), (782, 348, 34), (120, 726, 46)]
    for cx, cy, r in ring:
        c.puff(cx, cy, r, rng)
    for _ in range(24):
        x = rng.uniform(60, 964)
        y = rng.uniform(120, 700)
        if 300 < x < 800 and 140 < y < 840:
            continue
        c.puff(x, y, rng.uniform(9, 22), rng, shade=False)
    # fluff heaped on the seat around the dog's hips: the exploded
    # cushion must read even with the dog sitting in the middle of it
    for cx, cy, r in [(316, 726, 62), (700, 726, 60), (262, 776, 54),
                      (756, 780, 50), (404, 800, 56), (620, 802, 56)]:
        c.puff(cx, cy, r, rng)
    # drifts burying the floor; the cat sits in the right-hand drift
    for cx, cy, r in [(140, 886, 62), (268, 922, 56), (402, 950, 60),
                      (560, 934, 52), (690, 956, 58), (96, 816, 54),
                      (140, 596, 44), (238, 806, 50), (770, 916, 46)]:
        c.puff(cx, cy, r, rng)


def draw_bubble(c):
    c.poly([(610, 300), (640, 372), (676, 306)], FLUFF, INK, width=5,
           smooth=False)
    c.rrect([596, 168, 842, 312], 48, FLUFF, INK, width=6)
    c.d.rectangle([sc(620), sc(280), sc(700), sc(306)], fill=FLUFF)
    here = os.path.dirname(os.path.abspath(__file__))
    font = ImageFont.truetype(
        os.path.join(here, "fonts", "DejaVuSans-Bold.ttf"), sc(84))
    c.d.text((sc(719), sc(240)), "Him.", font=font, fill=INK, anchor="mm")


def render():
    rng = random.Random(20261218)
    c = Canvas()
    draw_room(c)
    draw_sofa(c)
    draw_crater(c, rng)
    draw_dog(c, rng)
    draw_shreds(c)
    draw_fluff_field(c, rng)
    draw_cat(c, rng)
    draw_owner_hand(c)
    draw_bubble(c)
    return c.img.resize((W, H), Image.LANCZOS)


def main(argv):
    if len(argv) > 2:
        print(f"usage: {argv[0]} [output_dir]", file=sys.stderr)
        return 2
    output_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.png")
    render().save(path, format="PNG", optimize=True)
    print(f"wrote {path} ({os.path.getsize(path)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
