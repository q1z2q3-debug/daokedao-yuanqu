# -*- coding: utf-8 -*-
"""元曲主图 003 天净沙·春（白朴）

照《画法-主图-示例》：素描 → 上色 → 成片，同幅同构。
这一课是「暖」：山在远处发青，日头偏暖，柳丝垂到人肩，
秋千空着还在晃，燕子在半空翻，桥下水上浮着几点飞红。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)

R = random.Random(20260303)

SKY = (190, 216, 210)
SKY_W = (250, 234, 204)
SUN = (246, 198, 136)
MTN = (162, 186, 164)
MTN_B = (192, 210, 188)
GROUND = (216, 214, 172)
GRASS = (192, 210, 160)
WATER = (164, 198, 188)
WALL = (234, 220, 192)
ROOF = (168, 106, 80)
PILLAR = (150, 102, 76)
TREE = (124, 100, 64)
WILLOW = (148, 176, 106)
SWING = (148, 106, 68)
PETAL = (206, 108, 94)
BIRD = (68, 60, 50)

HOR = 1150   # 地平


def sky(im):
    top = [(0, 0), (1328, 0), (1328, HOR + 20), (1000, HOR + 30), (760, HOR + 12),
           (460, HOR + 34), (200, HOR + 6), (0, HOR + 20)]
    fill(im, top, SKY, amp=4, grain=0.13, alpha=242)
    warm = [(0, 880), (400, 866), (820, 884), (1120, 862), (1328, 878),
            (1328, HOR + 22), (1000, HOR + 32), (760, HOR + 14), (0, HOR + 22)]
    fill(im, warm, SKY_W, amp=6, grain=0.13, alpha=168)
    # 春风：几道淡白的斜笔，从右上掠过
    for k in range(4):
        y = 700 + k * 66
        line(im, [(300 + k * 30, y + 26), (620 + k * 30, y - 26),
                  (940 + k * 30, y + 2)], w=7, tone=(252, 246, 228),
             alpha=95, passes=1, jit=6)
    line(im, [(0, HOR + 20), (200, HOR + 6), (460, HOR + 34), (760, HOR + 12),
              (1000, HOR + 30), (1328, HOR + 20)], w=2.0,
         tone=(154, 156, 122), alpha=120)
    return im


def mountains(im):
    for pts, c, tone in [
        ([(0, HOR), (170, HOR - 44), (350, HOR - 8), (540, HOR - 52),
          (740, HOR - 10), (940, HOR - 50), (1140, HOR - 6), (1328, HOR - 34),
          (1328, HOR + 80), (0, HOR + 80)], MTN_B, (146, 170, 138)),
        ([(0, HOR + 46), (250, HOR + 18), (510, HOR + 50), (780, HOR + 12),
          (1040, HOR + 48), (1328, HOR + 16), (1328, HOR + 140), (0, HOR + 140)],
         MTN, (124, 150, 116))]:
        fill(im, pts, c, amp=4, grain=0.15, alpha=250)
        line(im, pts[:8], w=2.6, tone=tone, alpha=170)
    # 山脚一层雾，把远近推开
    line(im, [(0, HOR + 52), (300, HOR + 44), (660, HOR + 58),
              (1000, HOR + 42), (1328, HOR + 54)], w=58,
         tone=(238, 235, 210), alpha=70, passes=1, jit=12, taper=True)
    return im


def far_ridge(im):
    """最远一道山：只露脊线，纸色淡，压住天空的空。"""
    fill(im, [(0, 946), (220, 916), (470, 950), (700, 912), (960, 948),
              (1200, 918), (1328, 940), (1328, HOR), (0, HOR)],
         (206, 218, 202), amp=5, grain=0.10, alpha=190)
    line(im, [(0, 946), (220, 916), (470, 950), (700, 912), (960, 948),
              (1200, 918), (1328, 940)], w=2.0, tone=(176, 192, 168), alpha=120)
    return im


def sun(im):
    cx, cy, r = 1040, 596, 122
    ring(im, cx, cy, r + 10, w=16, tone=(240, 204, 154), alpha=70)
    fill(im, ell(cx, cy, r, r, 48), SUN, amp=3, grain=0.05)
    ring(im, cx, cy, r, w=3.0, tone=(212, 152, 102))
    for _ in range(9):
        x, y = cx + R.uniform(-r * .6, r * .6), cy + R.uniform(-r * .6, r * .6)
        line(im, [(x, y), (x + R.uniform(28, 52), y + R.uniform(-9, 9))],
             w=5.0, tone=(252, 214, 166), alpha=105, passes=1, jit=7, taper=False)
    return im


def ground(im):
    fill(im, [(0, HOR + 10), (420, HOR + 26), (880, HOR + 12), (1328, HOR + 24),
              (1328, 1776), (0, 1776)], GROUND, amp=4, grain=0.14, alpha=246)
    # 院里的草地
    fill(im, [(40, HOR + 40), (520, HOR + 58), (900, HOR + 42), (1260, HOR + 54),
              (1260, 1520), (900, 1512), (520, 1526), (40, 1518)],
         GRASS, amp=3.4, grain=0.15, alpha=238)
    for _ in range(90):
        x = R.uniform(50, 1270); y = R.uniform(HOR + 70, 1500)
        line(im, [(x, y), (x + R.uniform(-6, 9), y - R.uniform(12, 26))],
             w=2.0, tone=(138, 164, 98), alpha=155, passes=1, jit=1.2)
    # 两条浅色小径，把人视线从桥引向院子
    line(im, [(690, 1520), (760, 1440), (820, 1360), (860, 1300)], w=34,
         tone=(226, 214, 176), alpha=150, passes=1, jit=8, taper=True)
    return im


def stream(im):
    body = [(0, 1520), (210, 1506), (430, 1526), (700, 1506), (980, 1528),
            (1220, 1510), (1328, 1520), (1328, 1776), (0, 1776)]
    fill(im, body, WATER, amp=3.4, grain=0.14)
    line(im, body[:7], w=3.2, tone=(100, 134, 124))
    # 楼与桥的倒影：竖着几笔淡影，不画实
    for x0, wcol, n in [(960, (186, 210, 200), 5), (600, (190, 212, 202), 4)]:
        for k in range(n):
            xx = x0 + R.uniform(-46, 46)
            line(im, [(xx, 1546), (xx + R.uniform(-4, 4), 1546 + R.uniform(48, 96))],
                 w=R.uniform(4, 9), tone=wcol, alpha=150, passes=1, jit=2.4, taper=True)
    for x0, y0, L in [(120, 1610, 110), (460, 1650, 90), (800, 1594, 76),
                      (1080, 1700, 100), (300, 1720, 80)]:
        line(im, [(x0, y0), (x0 + L * .45, y0 - 7), (x0 + L, y0)], w=2.6,
             tone=(228, 242, 232), alpha=185)
    return im


def bridge(im):
    """小桥：一拱，斜跨水面，桥面窄，栏杆三档。"""
    x0, x1, base = 545, 815, 1522
    arc = [(x0, base), (x0 + 34, base - 48), (x0 + 104, base - 66),
           (x1 - 34, base - 48), (x1, base)]
    under = [(x0, base + 18), (x0 + 38, base - 18), (x0 + 104, base - 36),
             (x1 - 38, base - 18), (x1, base + 18)]
    fill(im, arc + under[::-1], (228, 198, 158), amp=2.4, grain=0.16)
    line(im, arc, w=3.4)
    line(im, under, w=3.0, tone=(148, 116, 82))
    for t in (.18, .5, .82):
        i = int(t * (len(arc) - 1)); px, py = arc[i]
        line(im, [(px, py), (px, py - 34)], w=2.6)
    line(im, [(p[0], p[1] - 32) for p in arc], w=2.8, tone=(130, 98, 68))
    # 桥头两丛草
    for bx in (x0 - 8, x1 + 6):
        for _ in range(6):
            line(im, [(bx + R.uniform(-6, 6), base), (bx + R.uniform(-10, 10), base - R.uniform(16, 34))],
                 w=2.0, tone=(132, 158, 96), alpha=200, passes=1)
    return im


def pavilion(im):
    """楼阁：两层，下层帘栊与阑干，上层出檐，屋面压瓦线。"""
    cx, base = 1020, 1512
    w, h = 300, 200
    fill(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h)], WALL, amp=2.4, grain=0.14)
    line(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h), (cx - w / 2, base)], w=3.4)
    # 帘栊
    wx, wy, ww, wh = cx - 78, base - h + 34, 156, 104
    fill(im, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)],
         (128, 152, 148), amp=1.6)
    for _ in range(26):
        x = R.uniform(wx + 4, wx + ww - 4); yy = R.uniform(wy + 6, wy + wh - 6)
        fill(im, ell(x, yy, R.uniform(6, 12), R.uniform(4, 8), 10),
             (152, 176, 170), amp=1, alpha=110)
    for k in range(9):
        x = wx + 8 + k * (ww - 16) / 8
        line(im, [(x, wy + 5), (x, wy + wh - 5)], w=1.9, tone=(198, 208, 198),
             alpha=190, passes=1, jit=1.0)
    line(im, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh),
              (wx, wy)], w=2.6)
    line(im, [(wx - 6, wy - 6), (wx + ww + 6, wy - 6)], w=4.2, tone=(126, 96, 70))
    line(im, [(wx, wy + wh * .55), (wx + ww, wy + wh * .55)], w=1.8,
         tone=(196, 206, 198), alpha=150, passes=1)
    # 阑干
    for k in range(5):
        x = cx - 124 + k * 62
        line(im, [(x, base - 34), (x, base + 6)], w=3.2, tone=PILLAR)
        fill(im, ell(x, base - 38, 5, 4, 10), PILLAR, amp=1)
    line(im, [(cx - 132, base - 30), (cx + 132, base - 30)], w=3.6, tone=PILLAR)
    # 屋檐（外挑，有起翘）
    eave = base - h
    roof = [(cx - w / 2 - 46, eave + 10), (cx - w / 2 - 6, eave - 34),
            (cx, eave - 66), (cx + w / 2 + 6, eave - 34),
            (cx + w / 2 + 46, eave + 10), (cx + w / 2 + 30, eave + 16),
            (cx + w / 2 - 4, eave - 22), (cx, eave - 50),
            (cx - w / 2 + 4, eave - 22), (cx - w / 2 - 30, eave + 16)]
    fill(im, roof, ROOF, amp=2, grain=0.14)
    line(im, [(cx - w / 2 - 46, eave + 10), (cx - w / 2 - 6, eave - 34),
              (cx, eave - 66), (cx + w / 2 + 6, eave - 34),
              (cx + w / 2 + 46, eave + 10)], w=3.6)
    line(im, [(cx - w / 2 - 46, eave + 10), (cx - w / 2 - 30, eave + 16),
              (cx + w / 2 + 30, eave + 16), (cx + w / 2 + 46, eave + 10)], w=3.0)
    for k in range(3):
        y = eave - 18 + k * 9
        line(im, [(cx - w / 2 + 2 - k * 6, y), (cx + w / 2 - 2 + k * 6, y)],
             w=1.8, tone=(206, 158, 128), alpha=160, passes=1)
    # 上层
    ub = base - h - 34
    fill(im, [(cx - 84, ub), (cx + 84, ub), (cx + 84, ub - 96), (cx - 84, ub - 96)],
         (238, 224, 196), amp=2, grain=0.14)
    line(im, [(cx - 84, ub), (cx + 84, ub), (cx + 84, ub - 96), (cx - 84, ub - 96),
              (cx - 84, ub)], w=2.8)
    fill(im, [(cx - 122, ub - 92), (cx - 70, ub - 112), (cx, ub - 146),
              (cx + 70, ub - 112), (cx + 122, ub - 92), (cx + 108, ub - 86),
              (cx + 62, ub - 104), (cx, ub - 136), (cx - 62, ub - 104),
              (cx - 108, ub - 86)], ROOF, amp=1.8, grain=0.14)
    line(im, [(cx - 122, ub - 92), (cx - 70, ub - 112), (cx, ub - 146),
              (cx + 70, ub - 112), (cx + 122, ub - 92)], w=3.0)
    line(im, [(cx - 122, ub - 92), (cx - 108, ub - 86), (cx + 108, ub - 86),
              (cx + 122, ub - 92)], w=2.6)
    return im


def wall(im):
    """矮墙：楼阁左右各一段，压瓦，瓦当一点一点。"""
    for x0, x1, base in [(1100, 1320, 1520), (40, 300, 1520)]:
        fill(im, [(x0, base), (x1, base), (x1, base - 52), (x0, base - 52)],
             (236, 226, 200), amp=2.4, grain=0.15)
        line(im, [(x0, base), (x1, base)], w=3.0)
        line(im, [(x0, base - 52), (x1, base - 52)], w=3.0)
        line(im, [(x0 + 6, base - 6), (x1 - 6, base - 6)], w=6,
             tone=(204, 206, 166), alpha=110, passes=1, taper=True)
        n = int((x1 - x0) / 34)
        for k in range(n):
            x = x0 + 12 + k * 34
            line(im, [(x - 16, base - 52), (x, base - 66), (x + 16, base - 52)],
                 w=2.4, tone=(142, 98, 76))
    return im


def willow(im):
    """杨柳：一干五枝，枝头垂丝；丝上结叶，梢子垂到桥头高。"""
    x, y = 340, 1520
    trunk = [(x, y), (x - 10, y - 108), (x + 12, y - 206), (x + 2, y - 296)]
    branch(im, trunk, 15, 7, TREE, alpha=252, steps=24)
    tips = []
    for dx, dy in [(-138, -76), (-82, -104), (-24, -118), (44, -112), (118, -78)]:
        branch(im, [(x + 2, y - 296), (x + dx * .55, y - 296 + dy * .55 - 18),
                    (x + dx, y - 296 + dy)], 7.4, 2.4, TREE, steps=18)
        tips.append((x + dx, y - 296 + dy))
    # 枝头小叶团
    for tx, ty in tips:
        for _ in range(11):
            dab(im, [(tx + R.uniform(-26, 26), ty + R.uniform(-18, 26))],
                (162, 188, 108), r=4, n=3, alpha=232)
    # 垂丝：从枝头与枝身垂下，下梢略带外飘
    for tx, ty in tips:
        for k in range(9):
            sx = tx + R.uniform(-22, 22); sy = ty + R.uniform(0, 18)
            L = R.uniform(200, 340); bend = R.uniform(-18, 22) + (tx - x) * .06
            strand = [(sx, sy), (sx + bend * .3, sy + L * .32),
                      (sx + bend, sy + L * .68), (sx + bend * .5, sy + L)]
            line(im, strand, w=2.4, tone=WILLOW, alpha=232, passes=1, jit=1.8)
            if k % 2 == 0:
                dab(im, [(sx + bend * .8, sy + L * .84)], (158, 184, 104),
                    r=3.4, n=3, alpha=228)
    return im


def swing(im):
    """秋千：挂在柳枝上，坐板空着，绳子还晃。"""
    ax, ay, bx, by = 412, 1252, 528, 1252
    seat_y = 1420
    for sx in (ax, bx):
        line(im, [(sx, ay), (sx + R.uniform(-5, 5), seat_y)], w=3.2,
             tone=(128, 98, 66), jit=1.8)
    fill(im, [(ax - 12, seat_y), (bx + 8, seat_y), (bx + 8, seat_y + 14),
              (ax - 12, seat_y + 14)], SWING, amp=1.4)
    line(im, [(ax - 12, seat_y), (bx + 8, seat_y), (bx + 8, seat_y + 14),
              (ax - 12, seat_y + 14), (ax - 12, seat_y)], w=2.4)
    for d in (-16, 16):
        line(im, [(ax + d, ay + 24), (ax + d, seat_y), (bx + d, seat_y),
                  (bx + d, ay + 24)], w=6, tone=(242, 238, 218), alpha=105,
             passes=1, jit=5)
    return im


def swallows(im):
    """舞燕：三只不同角度，尾分叉，翅膀一上一下。"""
    for gx, gy, s, tilt in [(700, 700, 1.25, -.12), (856, 630, 1.05, .10),
                            (782, 826, .9, -.05)]:
        w1 = [(gx - 34 * s, gy + tilt * 20), (gx - 10 * s, gy - 16 * s + tilt * 10),
              (gx, gy - 4 * s), (gx + 10 * s, gy - 18 * s + tilt * 10),
              (gx + 34 * s, gy + tilt * 20)]
        line(im, w1, w=3.4, tone=BIRD, jit=1.2)
        line(im, [(gx - 34 * s, gy + tilt * 20), (gx - 46 * s, gy + 10 * s + tilt * 20)],
             w=2.4, tone=BIRD, passes=1)
        line(im, [(gx + 34 * s, gy + tilt * 20), (gx + 46 * s, gy + 9 * s + tilt * 20)],
             w=2.4, tone=BIRD, passes=1)
        fill(im, ell(gx, gy + 2 * s, 9 * s, 5 * s, 12), BIRD, amp=1, alpha=228)
    return im


def warbler(im):
    """啼莺：柳枝上一只，张口，三道声线。"""
    bx, by = 268, 1332
    fill(im, ell(bx, by, 16, 11, 16), (208, 178, 96), amp=1.4, alpha=242)
    line(im, ell(bx, by, 16, 11, 16) + [(bx + 16, by)], w=2.4)
    fill(im, ell(bx + 13, by - 8, 7, 7, 12), (216, 190, 110), amp=1)
    line(im, [(bx + 18, by - 10), (bx + 29, by - 7)], w=2.0, tone=(212, 138, 58))
    # 翅尾
    line(im, [(bx - 16, by), (bx - 30, by + 10), (bx - 20, by + 13)], w=2.6, tone=(178, 148, 74))
    for k in range(3):
        r0 = 22 + k * 10
        pts = [(bx + 34 + r0 * math.cos(a), by - 18 + r0 * math.sin(a) * .66)
               for a in [-0.55 + i * 0.14 for i in range(9)]]
        line(im, pts, w=2.2, tone=(190, 148, 88), alpha=150, passes=1, jit=1.2)
    return im


def bank(im):
    """岸草：水口两岸各一丛芦苇，梢子压到水面。"""
    for bx, by, n in [(70, 1524, 7), (1268, 1522, 6)]:
        for k in range(n):
            x = bx + R.uniform(-26, 26)
            line(im, [(x, by), (x + R.uniform(-14, 14), by - R.uniform(58, 118))],
                 w=2.2, tone=(136, 162, 100), alpha=225, passes=1, jit=2.2)
            fill(im, ell(x + R.uniform(-14, 14), by - R.uniform(58, 118), 4, 2.6, 8),
                 (150, 168, 104), amp=1, alpha=200)
    return im


def petals(im):
    """飞红：聚在水口与桥下，另几片还在空中。"""
    for x, y in [(600, 1566), (640, 1600), (700, 1592), (760, 1624),
                 (820, 1590), (880, 1612), (520, 1600), (960, 1638),
                 (660, 1656), (740, 1680), (860, 1664), (1000, 1600)]:
        r = R.uniform(6, 11)
        fill(im, ell(x, y, r, r * .55, 12), PETAL, amp=1.4, alpha=R.randint(200, 240))
    for _ in range(9):
        x, y = R.uniform(280, 1240), R.uniform(1200, 1500)
        line(im, [(x, y), (x + R.uniform(-10, 10), y + R.uniform(10, 20))],
             w=2.0, tone=(206, 148, 108), alpha=165, passes=1)
        fill(im, ell(x, y, 6, 3.5, 10), PETAL, amp=1.2, alpha=225)
    return im


def scene(im, final=False):
    im = sky(im)
    im = far_ridge(im)
    im = mountains(im)
    im = sun(im)
    im = ground(im)
    im = wall(im)
    im = stream(im)
    im = bridge(im)
    im = pavilion(im)
    im = willow(im)
    im = swing(im)
    im = warbler(im)
    im = swallows(im)
    im = bank(im)
    im = petals(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 260], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(190))
    ink = Image.new("RGB", (W, H), (250, 242, 224))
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
    for pts in [[(0, HOR), (1328, HOR)], [(1040, 470), (1040, HOR)],
                [(0, HOR + 20), (460, HOR + 34), (760, HOR + 12), (1328, HOR + 20)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (32,), width=1)
    for _ in range(50):
        x, y = R.uniform(60, 1260), R.uniform(HOR + 60, 1510)
        line(im, [(x, y), (x + 22, y + 4)], w=1.3, tone=(120, 126, 138),
             alpha=70, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "天净沙 · 春", "元 · 白朴", [
            "春山暖日和风，阑干楼阁帘栊，",
            "杨柳秋千院中。啼莺舞燕，",
            "小桥流水飞红。",
        ], title_xy=(88, 128), ink=(64, 54, 44), sub=(112, 96, 74),
           rule=(186, 136, 72))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第003课-素描.png"),
                        ("color", "第003课-上色.png"),
                        ("final", "第003课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
