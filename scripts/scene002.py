# -*- coding: utf-8 -*-
"""元曲主图 002 天净沙·秋（白朴）

照《画法-主图-示例》出：素描 → 上色 → 成片，同幅同构。
这一课与 001 同调，画法不变，只换天与色：灰里放出青绿白红黄。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)

R = random.Random(20261210)

SKY = (182, 200, 202)
SKY_L = (236, 210, 186)
DUSK = (240, 186, 150)
SUN = (232, 146, 92)
MTN_F = (122, 152, 138)
MTN_B = (152, 178, 164)
WATER = (150, 184, 168)
WATER_D = (124, 160, 146)
GROUND = (222, 206, 172)
HOUSE = (236, 220, 194)
ROOF = (170, 108, 82)
TREE = (100, 78, 56)
CROW = (50, 45, 40)
WHITE_GRASS = (244, 240, 224)
RED_LEAF = (184, 90, 68)
YELLOW = (226, 192, 92)


def sky(im):
    top = [(0, 0), (1328, 0), (1328, 1012), (1100, 1024), (820, 996),
           (520, 1020), (240, 988), (0, 1008)]
    fill(im, top, SKY, amp=4, grain=0.14, alpha=240)
    # 霞：三道横着的暖带，越近地平越浓
    for y, c, a, h in [(786, SKY_L, 150, 54), (862, DUSK, 170, 40),
                      (936, DUSK, 200, 30)]:
        fill(im, [(0, y), (300, y - 12), (640, y + 6), (980, y - 10), (1328, y - 2),
                  (1328, y + h), (980, y + h + 6), (640, y + h - 4), (300, y + h + 8),
                  (0, y + h)], c, amp=6, grain=0.14, alpha=a)
    # 霞边的两道细纹
    for y in (812, 900):
        line(im, [(80, y), (300, y - 6), (520, y + 4), (720, y - 4)],
             w=5.0, tone=(238, 176, 146), alpha=120, passes=1, jit=3)
    line(im, [(0, 1008), (240, 988), (520, 1020), (820, 996), (1100, 1024),
              (1328, 1012)], w=2.2, tone=(146, 138, 112), alpha=140)
    return im


def sun(im):
    cx, cy, r = 930, 922, 96
    ring(im, cx, cy, r + 4, w=6, tone=(206, 106, 60), alpha=120)
    fill(im, ell(cx, cy, r, r, 44), SUN, amp=4, grain=0.16)
    ring(im, cx, cy, r, w=3.0, tone=(196, 104, 56))
    scribble_few(im, cx, cy, r)
    return im


def scribble_few(im, cx, cy, r):
    for _ in range(6):
        x, y = cx + R.uniform(-r * .5, r * .5), cy + R.uniform(-r * .5, r * .5)
        line(im, [(x, y), (x + R.uniform(22, 40), y + R.uniform(-8, 8))],
             w=4.6, tone=(242, 172, 108), alpha=110, passes=1, jit=6, taper=False)
    return im


def mountains(im):
    """青山：两重，青里带灰绿，不抢地平。"""
    far = [(0, 1010), (160, 946), (330, 984), (470, 928), (620, 986), (760, 960),
           (900, 1002), (1040, 952), (1190, 996), (1328, 980), (1328, 1130), (0, 1130)]
    fill(im, far, MTN_B, amp=4, grain=0.16)
    line(im, far[:10], w=2.4, tone=(104, 132, 118), alpha=190)
    near = [(0, 1092), (220, 1058), (430, 1096), (640, 1060), (860, 1100),
            (1080, 1066), (1328, 1094), (1328, 1200), (0, 1200)]
    fill(im, near, MTN_F, amp=4, grain=0.16)
    line(im, near[:7], w=2.8, tone=(92, 120, 108))
    for _ in range(24):
        x = R.uniform(20, 1300); y = R.uniform(1085, 1170)
        line(im, [(x, y), (x + R.uniform(16, 34), y + 4)], w=2.0,
             tone=(86, 112, 100), alpha=70, passes=1, jit=1.6)
    return im


def river(im):
    """绿水：一道从左侧进、绕村后出。"""
    body = [(0, 1180), (180, 1166), (360, 1190), (540, 1172), (700, 1198),
            (760, 1220), (700, 1250), (540, 1262), (360, 1248), (180, 1266),
            (0, 1252)]
    fill(im, body, WATER, amp=3.2, grain=0.14)
    line(im, body[:6], w=2.8, tone=(96, 128, 118))
    line(im, body[6:][::-1], w=2.8, tone=(96, 128, 118))
    for x0, y0, L in [(90, 1210, 70), (300, 1224, 56), (480, 1206, 44), (640, 1234, 36)]:
        line(im, [(x0, y0), (x0 + L * .4, y0 - 5), (x0 + L, y0)], w=2.2,
             tone=(228, 240, 232), alpha=180)
    return im


def village(im):
    """孤村：一座正屋、一间小厢，烟囱一缕细烟。"""
    cx, base, w, h = 348, 1210, 146, 104
    fill(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h)], HOUSE, amp=2, grain=0.14)
    line(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h), (cx - w / 2, base)], w=3.2)
    roof = [(cx - w / 2 - 22, base - h), (cx, base - h - 52),
            (cx + w / 2 + 22, base - h), (cx + w / 2 - 8, base - h + 10),
            (cx, base - h - 30), (cx - w / 2 + 8, base - h + 10)]
    fill(im, roof, ROOF, amp=2, grain=0.16)
    line(im, [(cx - w / 2 - 22, base - h), (cx, base - h - 52),
              (cx + w / 2 + 22, base - h)], w=3.4)
    fill(im, [(cx - 22, base - 64), (cx + 4, base - 64), (cx + 4, base - 34),
              (cx - 22, base - 34)], (146, 170, 176), amp=1.6)
    line(im, [(cx - 22, base - 64), (cx + 4, base - 64), (cx + 4, base - 34),
              (cx - 22, base - 34), (cx - 22, base - 64)], w=2.2)
    fill(im, [(cx + 34, base - 52), (cx + 62, base - 52), (cx + 62, base),
              (cx + 34, base)], (120, 90, 70), amp=1.6)
    line(im, [(cx + 34, base - 52), (cx + 62, base - 52), (cx + 62, base)], w=2.2)
    # 厢房
    sx, sb, sw, sh = 500, 1218, 78, 66
    fill(im, [(sx - sw / 2, sb), (sx + sw / 2, sb), (sx + sw / 2, sb - sh),
              (sx - sw / 2, sb - sh)], (230, 214, 188), amp=1.8, grain=0.14)
    line(im, [(sx - sw / 2, sb), (sx + sw / 2, sb), (sx + sw / 2, sb - sh),
              (sx - sw / 2, sb - sh), (sx - sw / 2, sb)], w=2.6)
    line(im, [(sx - sw / 2 - 12, sb - sh), (sx, sb - sh - 30),
              (sx + sw / 2 + 12, sb - sh)], w=2.8)
    fill(im, [(sx - sw / 2 - 12, sb - sh), (sx, sb - sh - 30), (sx + sw / 2 + 12, sb - sh)],
         ROOF, amp=1.6, grain=0.16)
    # 轻烟：一缕，慢慢卷
    smoke = [(cx + 6, base - h - 56), (cx - 6, base - h - 104),
             (cx + 22, base - h - 150), (cx + 4, base - h - 200)]
    for _ in range(3):
        line(im, [(p[0] + R.uniform(-10, 10), p[1] + R.uniform(-6, 6)) for p in smoke],
             w=2.6, tone=(236, 234, 226), alpha=160, passes=1, jit=4)
    return im


def tree(im):
    """老树：一棵，枝头三只寒鸦。"""
    x, y = 700, 1222
    trunk = [(x, y), (x - 4, y - 92), (x + 10, y - 176), (x, y - 250)]
    branch(im, trunk, 10, 4.5, TREE, alpha=252, steps=22)
    for dx, dy in [(-34, 6), (36, 4)]:
        branch(im, [(x + dx * .4, y - 6), (x + dx, y + dy)], 5, 1, (92, 70, 50))
    br = [[(x + 6, y - 244), (x + 58, y - 268), (x + 104, y - 292)],
          [(x + 2, y - 196), (x - 46, y - 216), (x - 82, y - 244)],
          [(x, y - 150), (x + 48, y - 136), (x + 86, y - 158)]]
    for b in br:
        branch(im, b, 6, 1.2, (96, 72, 50), steps=18)
    # 叶已落尽，只留梢头几点赭
    for tx, ty in [(x + 104, y - 292), (x - 82, y - 244), (x + 86, y - 158)]:
        for _ in range(3):
            dab(im, [(tx + R.uniform(-8, 8), ty + R.uniform(-8, 8))], (150, 106, 66),
                r=5, n=5, alpha=230)
    # 寒鸦：三只，停在梢上
    for cx, cy, s in [(x + 96, y - 300, .9), (x - 74, y - 252, .8), (x + 80, y - 166, .7)]:
        pts = [(cx - 20 * s, cy - 4 * s), (cx - 4 * s, cy - 15 * s), (cx, cy - 5 * s),
               (cx + 5 * s, cy - 16 * s), (cx + 22 * s, cy - 2 * s)]
        line(im, pts, w=3.0, tone=CROW, jit=1.1)
        fill(im, ell(cx, cy + 2 * s, 6 * s, 4 * s, 12), CROW, amp=1.2, alpha=230)
    return im


def goose(im):
    """一点飞鸿：一只大雁，一道影落在草地上。"""
    gx, gy, s = 812, 660, 1.0
    line(im, [(gx - 30 * s, gy), (gx - 10 * s, gy - 14 * s), (gx, gy - 4 * s),
              (gx + 10 * s, gy - 15 * s), (gx + 32 * s, gy - 1 * s)],
         w=3.6, tone=(60, 58, 54), jit=1.2)
    fill(im, ell(gx, gy + 2 * s, 8 * s, 4 * s, 12), (60, 58, 54), amp=1.2, alpha=220)
    # 影：一条细长的暗，落在地上——孩子的想象
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([gx - 96, 1296, gx + 66, 1326], fill=(96, 84, 62, 30))
    im = Image.alpha_composite(im.convert("RGBA"),
                               lay.filter(ImageFilter.GaussianBlur(9))).convert("RGB")
    line(im, [(gx - 84, 1312), (gx + 54, 1308)], w=8, tone=(198, 180, 142),
         alpha=60, passes=1, jit=4)
    return im


def ground(im):
    fill(im, [(0, 1188), (420, 1204), (880, 1194), (1328, 1202),
              (1328, 1776), (0, 1776)], GROUND, amp=4, grain=0.14, alpha=246)
    line(im, [(0, 1188), (420, 1204), (880, 1194), (1328, 1202)],
         w=2.0, tone=(170, 148, 106), alpha=140)
    for _ in range(26):
        x = R.uniform(0, 1328); y = R.uniform(1330, 1760)
        line(im, [(x, y), (x + R.uniform(34, 86), y + R.uniform(-4, 4))],
             w=2.4, tone=(204, 184, 138), alpha=85, passes=1, jit=1.6)
    return im


def white_grass(im):
    """白草：一丛数茎，茎白梢白，细得像霜。"""
    for cx, cy in [(250, 1470), (420, 1540), (620, 1440), (760, 1620),
                   (180, 1650), (520, 1700), (900, 1690), (1080, 1640)]:
        for _ in range(6):
            ang = R.uniform(-2.0, -1.1)
            L = R.uniform(24, 44)
            ex, ey = cx + L * math.cos(ang), cy + L * math.sin(ang)
            line(im, [(cx + R.uniform(-7, 7), cy), (ex, ey)],
                 w=2.2, tone=(178, 168, 138), alpha=175, passes=1, jit=1.0)
            line(im, [(ex, ey), (ex + R.uniform(-5, 5), ey - R.uniform(6, 12))],
                 w=2.6, tone=WHITE_GRASS, alpha=240, passes=1, jit=0.8)
    return im


def red_leaves(im):
    """红叶：一丛矮树，红得上头。"""
    cx, cy = 1120, 1470
    for _ in range(4):
        branch(im, [(cx + R.uniform(-16, 16), cy), (cx + R.uniform(-30, 30), cy - 56),
                    (cx + R.uniform(-46, 46), cy - 92)], 3.4, 1, (110, 80, 56), steps=12)
    for _ in range(46):
        x, y = cx + R.uniform(-62, 62), cy - R.uniform(70, 120)
        dab(im, [(x, y)], RED_LEAF, r=8, n=5, alpha=240)
    for _ in range(8):
        x, y = cx + R.uniform(-50, 50), cy - R.uniform(60, 110)
        dab(im, [(x, y)], (150, 76, 58), r=5, n=4, alpha=210)
    return im


def yellow_flowers(im):
    for cx, cy, n in [(940, 1640, 26), (620, 1610, 18), (1150, 1600, 14)]:
        for _ in range(n):
            x, y = cx + R.uniform(-46, 46), cy + R.uniform(-26, 26)
            line(im, [(x, y), (x + R.uniform(-3, 3), y + R.uniform(10, 18))],
                 w=1.8, tone=(150, 128, 78), alpha=170, passes=1)
            dab(im, [(x, y)], YELLOW, r=4, n=3, alpha=240)
    return im


def scene(im, final=False):
    im = sky(im)
    im = mountains(im)
    im = sun(im)
    im = ground(im)
    im = river(im)
    im = village(im)
    im = tree(im)
    im = goose(im)
    im = white_grass(im)
    im = red_leaves(im)
    im = yellow_flowers(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 260], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(190))
    ink = Image.new("RGB", (W, H), (246, 236, 216))
    return Image.composite(im, ink, mask)


def paper_tooth(im):
    n = Image.effect_noise((W, H), 10)
    return ImageChops.add(im, Image.merge("RGB", [n.point(lambda v: int(v * 0.022))] * 3))


def sketch_from(im):
    mask = edge_mask(scene(paper()))
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    im = Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                         mask.point(lambda v: int(v * 0.86)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(0, 1004), (1328, 1004)], [(930, 400), (930, 980)],
                [(0, 1188), (420, 1204), (880, 1194), (1328, 1202)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (32,), width=1)
    for _ in range(48):
        x, y = R.uniform(160, 700), R.uniform(1400, 1740)
        line(im, [(x, y), (x + 26, y + 5)], w=1.3, tone=(120, 126, 138),
             alpha=75, passes=1, jit=1)
    for _ in range(22):
        x, y = R.uniform(40, 1290), R.uniform(1080, 1150)
        line(im, [(x, y), (x + 26, y + 4)], w=1.2, tone=(118, 124, 138),
             alpha=55, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "天净沙 · 秋", "元 · 白朴", [
            "孤村落日残霞，轻烟老树寒鸦，",
            "一点飞鸿影下。青山绿水，",
            "白草红叶黄花。",
        ], title_xy=(88, 128), ink=(64, 54, 44), sub=(112, 96, 74),
           rule=(186, 136, 72))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第002课-素描.png"),
                        ("color", "第002课-上色.png"),
                        ("final", "第002课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
