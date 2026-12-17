#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

Draws one caption-free 1024x1024 PNG: a frantic little alarm clock
blowing a trumpet, clashing a cymbal and sweating buckets, while an
enormous orange cat sleeps blissfully through all of it -- one paw
lazily squashing the clock's bell. No text, letters or digits anywhere.
"""
import math
import os

from PIL import Image, ImageDraw

S = 2  # supersample factor, downscaled at the end for smooth edges
W = H = 1024


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ellipse(d, xy, **kw):
    d.ellipse(box(*xy), **kw)


def line(d, pts, fill, width):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(width), joint="curve")


def arc(d, xy, start, end, fill, width):
    d.arc(box(*xy), start, end, fill=fill, width=sc(width))


def poly(d, pts, **kw):
    d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)


def rrect(d, xy, radius, **kw):
    d.rounded_rectangle(box(*xy), radius=sc(radius), **kw)


# palette
WALL_TOP = (38, 44, 92)
WALL_BOT = (84, 76, 140)
FLOOR = (92, 60, 92)
RUG = (150, 70, 110)
RUG2 = (180, 96, 130)
MOON = (250, 232, 160)
BLANKET = (64, 150, 170)
BLANKET_D = (46, 116, 136)
PILLOW = (245, 240, 228)
CAT = (245, 150, 52)
CAT_D = (214, 110, 30)
CAT_L = (255, 196, 120)
CREAM = (255, 240, 214)
PINK = (250, 150, 160)
INK = (42, 32, 54)
CLOCK = (232, 72, 72)
CLOCK_D = (184, 44, 54)
FACE = (255, 246, 224)
GOLD = (250, 190, 60)
GOLD_D = (214, 146, 32)
STEEL = (170, 180, 200)


def background(d, img):
    for y in range(H):
        t = y / H
        c = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t) for i in range(3))
        d.line([(0, sc(y)), (sc(W), sc(y))], fill=c, width=S)
    # stars
    stars = [(70, 90), (170, 60), (300, 110), (880, 70), (960, 150), (790, 120),
             (120, 210), (940, 260), (60, 330), (700, 60), (420, 70), (560, 130)]
    for x, y in stars:
        r = 7
        poly(d, [(x, y - r), (x + 3, y - 3), (x + r, y), (x + 3, y + 3),
                 (x, y + r), (x - 3, y + 3), (x - r, y), (x - 3, y - 3)], fill=(255, 244, 190))
    # window with moon, top right
    rrect(d, (742, 52, 972, 300), 26, fill=(26, 30, 70), outline=(120, 100, 160), width=sc(10))
    ellipse(d, (828, 92, 922, 186), fill=MOON)
    ellipse(d, (800, 78, 884, 172), fill=(26, 30, 70))
    line(d, [(857, 52), (857, 300)], (120, 100, 160), 8)
    line(d, [(742, 176), (972, 176)], (120, 100, 160), 8)
    # floor + rug
    d.rectangle(box(0, 800, W, H), fill=FLOOR)
    ellipse(d, (60, 822, 980, 1006), fill=RUG)
    ellipse(d, (130, 848, 910, 982), fill=RUG2)
    ellipse(d, (210, 872, 830, 958), fill=RUG)


def bed(d):
    # headboard + mattress + blanket lump the cat sprawls on
    rrect(d, (470, 470, 1010, 830), 40, fill=(120, 76, 96))
    rrect(d, (440, 700, 1010, 850), 36, fill=PILLOW)
    rrect(d, (440, 742, 1010, 868), 36, fill=BLANKET)
    for x in range(500, 1000, 90):
        arc(d, (x, 770, x + 90, 850), 0, 180, BLANKET_D, 7)
    # pillow under cat head
    ellipse(d, (560, 560, 880, 720), fill=PILLOW)
    ellipse(d, (560, 560, 880, 720), outline=(214, 200, 180), width=sc(6))


def cat(d):
    # tail curling off the bed, tip twitching (the only sign of life)
    line(d, [(905, 760), (965, 800), (950, 875), (880, 895)], CAT, 46)
    line(d, [(905, 760), (965, 800), (950, 875), (880, 895)], CAT_D, 46)
    line(d, [(905, 755), (960, 795), (945, 868), (885, 888)], CAT, 38)
    for x, y in [(952, 822), (928, 872)]:
        line(d, [(x - 16, y - 8), (x + 16, y + 10)], CAT_D, 12)
    # huge sprawled body
    ellipse(d, (520, 560, 1000, 830), fill=CAT)
    ellipse(d, (600, 660, 930, 830), fill=CAT_L)  # belly
    # back stripes
    for x, y, a in [(620, 585, 30), (710, 568, 10), (800, 570, -12), (885, 592, -32)]:
        line(d, [(x, y), (x + a, y + 58)], CAT_D, 17)
    # hind paw dangling, toes up
    rrect(d, (838, 782, 972, 892), 52, fill=CAT)
    for i, dx in enumerate((-38, 0, 38)):
        ellipse(d, (892 + dx, 788, 928 + dx, 828), fill=CAT_L)
        ellipse(d, (900 + dx, 798, 920 + dx, 820), fill=PINK)
    # head: big, round, utterly asleep, tilted toward viewer
    ellipse(d, (520, 400, 830, 680), fill=CAT)
    # ears (one flopped over from the noise, one upright)
    poly(d, [(548, 452), (528, 322), (648, 398)], fill=CAT)
    poly(d, [(562, 428), (552, 352), (620, 400)], fill=PINK)
    poly(d, [(742, 398), (852, 330), (818, 468)], fill=CAT)
    poly(d, [(756, 404), (824, 362), (800, 440)], fill=PINK)
    # forehead stripes
    for dx in (-46, 0, 46):
        line(d, [(675 + dx, 412), (675 + dx, 462)], CAT_D, 14)
    # muzzle
    ellipse(d, (585, 540, 770, 665), fill=CREAM)
    # closed blissful eyes: happy downward arcs
    arc(d, (562, 478, 648, 548), 15, 165, INK, 13)
    arc(d, (706, 478, 792, 548), 15, 165, INK, 13)
    # nose + tiny contented mouth, tongue poking out
    poly(d, [(652, 560), (702, 560), (677, 590)], fill=(232, 92, 116))
    arc(d, (622, 578, 677, 632), 0, 120, INK, 9)
    arc(d, (677, 578, 732, 632), 60, 180, INK, 9)
    rrect(d, (660, 606, 696, 652), 16, fill=PINK, outline=(220, 110, 130), width=sc(4))
    line(d, [(678, 612), (678, 644)], (220, 110, 130), 5)
    # rosy cheeks
    ellipse(d, (545, 548, 615, 592), fill=(250, 170, 130))
    ellipse(d, (740, 548, 810, 592), fill=(250, 170, 130))
    # whiskers, drooping with sleep
    for pts in [[(600, 580), (500, 566)], [(600, 600), (505, 606)], [(600, 618), (522, 642)],
                [(755, 580), (855, 566)], [(755, 600), (850, 606)], [(755, 618), (833, 642)]]:
        line(d, pts, (255, 250, 240), 6)
    # dream bubble: the cat dreams of a fish, unbothered
    for x, y, r in [(540, 380, 16), (505, 335, 24), (462, 272, 34)]:
        ellipse(d, (x - r, y - r, x + r, y + r), fill=(235, 242, 255), outline=(180, 200, 235), width=sc(5))
    ellipse(d, (330, 150, 560, 300), fill=(240, 246, 255), outline=(180, 200, 235), width=sc(6))
    # fish inside the dream
    ellipse(d, (378, 190, 500, 262), fill=(96, 180, 230))
    poly(d, [(492, 226), (545, 190), (545, 262)], fill=(64, 140, 200))
    ellipse(d, (398, 212, 420, 234), fill=(255, 255, 255))
    ellipse(d, (404, 218, 416, 230), fill=INK)
    arc(d, (440, 196, 478, 256), 270, 90, (64, 140, 200), 7)


def clock(d):
    cx, cy, r = 300, 640, 168
    # motion arcs: whole body vibrating with effort
    for rr, a0, a1 in [(205, 120, 205), (238, 130, 195), (205, -25, 60), (238, -15, 50)]:
        arc(d, (cx - rr, cy - rr, cx + rr, cy + rr), a0, a1, (255, 220, 130), 11)
    # legs: one braced, one kicking the air in frustration
    line(d, [(cx - 70, cy + 140), (cx - 105, cy + 225)], INK, 22)
    ellipse(d, (cx - 150, cy + 212, cx - 62, cy + 248), fill=INK)
    line(d, [(cx + 75, cy + 138), (cx + 150, cy + 190), (cx + 205, cy + 150)], INK, 22)
    ellipse(d, (cx + 168, cy + 118, cx + 252, cy + 162), fill=INK)
    # bells on top, hammer between them
    line(d, [(cx - 95, cy - 128), (cx - 140, cy - 185)], STEEL, 16)
    line(d, [(cx + 95, cy - 128), (cx + 140, cy - 185)], STEEL, 16)
    ellipse(d, (cx - 218, cy - 262, cx - 62, cy - 150), fill=GOLD, outline=GOLD_D, width=sc(7))
    ellipse(d, (cx + 62, cy - 262, cx + 218, cy - 150), fill=GOLD, outline=GOLD_D, width=sc(7))
    line(d, [(cx, cy - 150), (cx + 34, cy - 212)], STEEL, 13)
    ellipse(d, (cx + 18, cy - 238, cx + 62, cy - 194), fill=CLOCK_D)
    # body + face
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), fill=CLOCK, outline=CLOCK_D, width=sc(10))
    ellipse(d, (cx - r + 34, cy - r + 34, cx + r - 34, cy + r - 34), fill=FACE)
    # tick marks only -- no numerals, ever
    for i in range(12):
        a = math.radians(i * 30)
        r0, r1 = r - 62, r - 44
        line(d, [(cx + r0 * math.sin(a), cy - r0 * math.cos(a)),
                 (cx + r1 * math.sin(a), cy - r1 * math.cos(a))], (190, 160, 140), 8)
    # hands spinning uselessly (motion-blur ghosts)
    for ang, alpha_w in [(200, 10), (235, 10), (270, 16)]:
        a = math.radians(ang)
        line(d, [(cx, cy), (cx + 92 * math.sin(a), cy - 92 * math.cos(a))], INK, alpha_w)
    a = math.radians(38)
    line(d, [(cx, cy), (cx + 62 * math.sin(a), cy - 62 * math.cos(a))], CLOCK_D, 16)
    ellipse(d, (cx - 15, cy - 15, cx + 15, cy + 15), fill=INK)
    # panicked eyes above the hands, looking up at the cat
    for ex in (cx - 58, cx + 58):
        ellipse(d, (ex - 34, cy - 118, ex + 34, cy - 44), fill=(255, 255, 255), outline=INK, width=sc(6))
        ellipse(d, (ex + 2, cy - 104, ex + 30, cy - 76), fill=INK)
        ellipse(d, (ex + 8, cy - 100, ex + 18, cy - 90), fill=(255, 255, 255))
    # raised worried brows
    line(d, [(cx - 92, cy - 140), (cx - 30, cy - 122)], INK, 11)
    line(d, [(cx + 30, cy - 140), (cx + 92, cy - 122)], INK, 11)
    # screaming open mouth
    ellipse(d, (cx - 42, cy + 62, cx + 42, cy + 138), fill=(120, 30, 44), outline=INK, width=sc(6))
    ellipse(d, (cx - 26, cy + 104, cx + 26, cy + 134), fill=PINK)
    # sweat flying everywhere
    for x, y, sgn in [(cx - 238, cy - 30, -1), (cx - 222, cy + 62, -1),
                      (cx - 196, cy - 252, -1), (cx + 196, cy + 44, 1)]:
        poly(d, [(x, y - 30), (x - 17, y + 14), (x + 17, y + 14)], fill=(120, 205, 250))
        ellipse(d, (x - 17, y - 2, x + 17, y + 30), fill=(120, 205, 250))
    return cx, cy, r


def clock_arms(d, cx, cy):
    # left arm clashing a cymbal, kept fully inside the frame
    line(d, [(cx - 148, cy + 16), (cx - 212, cy - 66)], INK, 20)
    ellipse(d, (cx - 284, cy - 168, cx - 168, cy - 62), fill=GOLD, outline=GOLD_D, width=sc(7))
    ellipse(d, (cx - 252, cy - 140, cx - 200, cy - 90), fill=GOLD_D)
    for rr in (68, 88):
        arc(d, (cx - 208 - rr, cy - 115 - rr, cx - 208 + rr, cy - 115 + rr), 152, 214,
            (255, 220, 130), 9)
    # right arm yanking the blanket off the cat with all its might --
    # the cat does not so much as twitch an eyelid
    poly(d, [(cx + 196, cy + 96), (cx + 330, cy + 62), (cx + 356, cy + 150),
             (cx + 300, cy + 196), (cx + 214, cy + 168)], fill=BLANKET, outline=BLANKET_D)
    for dx in (238, 276, 314):
        arc(d, (cx + dx - 34, cy + 108, cx + dx + 34, cy + 172), 0, 180, BLANKET_D, 6)
    line(d, [(cx + 146, cy + 66), (cx + 216, cy + 112)], INK, 20)
    ellipse(d, (cx + 196, cy + 88, cx + 244, cy + 136), fill=INK)  # gripping fist
    # strain lines along the yank
    for dy in (58, 92, 126):
        line(d, [(cx + 168, cy + dy), (cx + 206, cy + dy - 8)], (255, 220, 130), 8)


def cat_paw_on_bell(d, cx, cy):
    # the cat's front leg flops across and its paw drapes over the clock's
    # right bell, toes hanging down the front, muffling it completely
    line(d, [(580, 660), (512, 552), (cx + 172, cy - 232)], CAT_D, 54)
    line(d, [(580, 654), (514, 548), (cx + 172, cy - 238)], CAT, 46)
    for x, y in [(534, 592), (504, 540)]:
        line(d, [(x - 21, y - 11), (x + 16, y + 16)], CAT_D, 11)
    # paw cap hugging the bell's curve, three short toes over its rim
    ellipse(d, (cx + 82, cy - 278, cx + 236, cy - 182), fill=CAT)
    for dx in (-48, 0, 48):
        rrect(d, (cx + 159 + dx - 21, cy - 224, cx + 159 + dx + 21, cy - 166), 20, fill=CAT)
        line(d, [(cx + 159 + dx, cy - 188), (cx + 159 + dx, cy - 172)], CAT_D, 7)
    ellipse(d, (cx + 138, cy - 252, cx + 180, cy - 222), fill=PINK)


def props(d):
    # the splash of water already failed: puddle with a rubber duck in it
    ellipse(d, (52, 940, 316, 1004), fill=(120, 205, 250))
    ellipse(d, (104, 954, 264, 990), fill=(170, 226, 252))
    ellipse(d, (128, 902, 224, 962), fill=(255, 214, 64))          # duck body
    ellipse(d, (188, 862, 248, 922), fill=(255, 214, 64))          # duck head
    poly(d, [(238, 884), (276, 896), (238, 910)], fill=(245, 140, 40))  # beak
    ellipse(d, (216, 882, 232, 898), fill=INK)
    arc(d, (140, 912, 206, 954), 200, 340, (230, 180, 40), 7)      # wing
    # fallen feather duster / broken spring on the floor
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((330 + 150 * t, 946 + 20 * math.sin(t * math.pi * 6) * (1 - t * 0.4)))
    line(d, pts, STEEL, 8)


def main():
    img = Image.new("RGB", (sc(W), sc(H)), WALL_TOP)
    d = ImageDraw.Draw(img)
    background(d, img)
    bed(d)
    cat(d)
    cx, cy, _ = clock(d)
    clock_arms(d, cx, cy)
    cat_paw_on_bell(d, cx, cy)
    props(d)
    img = img.resize((W, H), Image.LANCZOS)
    out = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(out, img.size, os.path.getsize(out))


if __name__ == "__main__":
    main()
