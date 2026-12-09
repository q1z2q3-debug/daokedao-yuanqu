# -*- coding: utf-8 -*-
"""元曲主图 012 得胜乐·夏（白朴）

一图一面目：这一幅是俯看——岸在上，水占大半，荷叶铺开像一把把伞；
兰舟斜斜地拴在柳下，亭子在岸角，只摆一领席。
色只添荷红一味，其余水绿、纸黄。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261212)

BANK = (214, 200, 166)
WATER = (176, 198, 172)
WATER_D = (158, 182, 158)
LEAF = (110, 140, 92)
LEAF_L = (140, 168, 112)
VEIN = (186, 204, 158)
PINK = (222, 148, 156)
PINK_D = (196, 112, 124)
BOAT = (150, 118, 78)
BOAT_D = (118, 90, 60)
MAT = (234, 226, 202)
ROOF = (118, 112, 100)


def bank(im):
    fill(im, [(0, 0), (W, 0), (W, 430), (0, 430)], BANK, amp=3.2, grain=0.13, alpha=248)
    # 岸沿：一条草线与水咬合
    pts = [(0, 426), (200, 418), (430, 432), (700, 420), (980, 434), (1328, 422)]
    line(im, pts, w=4.0, tone=(150, 158, 110), alpha=190)
    for x in range(0, W, 34):
        line(im, [(x, 424 + R.uniform(-4, 6)), (x + R.uniform(-8, 8), 396 + R.uniform(-16, 8))],
             w=2.0, tone=(140, 152, 100), alpha=140, passes=1)
    fill(im, [(0, 430), (W, 430), (W, H), (0, H)], WATER, amp=3.6, grain=0.12, alpha=246)
    # 波纹：短弧，一层层
    for k in range(120):
        x, y = R.uniform(0, W), R.uniform(450, H)
        ln = R.uniform(18, 60)
        line(im, [(x, y), (x + ln, y + R.uniform(-3, 3))], w=R.uniform(1.4, 2.6),
             tone=WATER_D, alpha=R.randint(90, 160), passes=1, jit=0)
    return im


def pavilion(im):
    """岸角一座凉亭：俯看只见顶、四柱，廊下一领席。"""
    x0, y0, x1, y1 = 960, 34, 1330, 372
    # 席：先铺在地上
    fill(im, [(x0 + 34, y0 + 96), (x1 - 34, y0 + 96), (x1 - 20, y1 - 40), (x0 + 20, y1 - 40)],
         MAT, amp=2.6, grain=0.13, alpha=246)
    for k in range(8):
        y = y0 + 110 + k * 34
        line(im, [(x0 + 30, y), (x1 - 30, y)], w=1.6, tone=(206, 194, 164), alpha=150)
    # 顶：俯看是个梯形，瓦脊一道
    fill(im, [(x0, y0), (x1, y0), (x1 - 46, y0 + 104), (x0 + 40, y0 + 104)],
         ROOF, amp=2.2, grain=0.1, alpha=250)
    fill(im, [(x0 + 6, y0 + 4), (x1 - 6, y0 + 4), (x1 - 52, y0 + 96), (x0 + 46, y0 + 96)],
         (146, 138, 122), amp=2.6, alpha=240)
    line(im, [(x0 + 40, y0 + 52), (x1 - 40, y0 + 52)], w=4.0, tone=(96, 90, 80), alpha=220)
    for k in range(6):
        x = x0 + 60 + k * 44
        line(im, [(x + 10, y0 + 8), (x, y0 + 100)], w=2.0, tone=(98, 92, 82), alpha=140)
    # 四柱：顶下的四个点
    for x, y in [(x0 + 26, y0 + 112), (x1 - 30, y0 + 112), (x0 + 20, y1 - 46), (x1 - 26, y1 - 46)]:
        fill(im, ell(x, y, 11, 9, 12), (128, 100, 70), amp=1.6, alpha=246)
        fill(im, ell(x, y + 2, 7, 4, 10), (96, 74, 52), amp=1.2, alpha=210)
    # 亭影投在岸上
    fill(im, [(x0 + 30, y1 - 30), (x1 - 20, y1 - 34), (x1 - 44, y1 + 26), (x0 + 6, y1 + 30)],
         (196, 184, 154), amp=2.4, alpha=150)
    return im


def willow(im):
    """柳：干在岸沿，枝垂进水里。"""
    x, y = 150, 430
    fill(im, [(x - 24, y), (x + 24, y), (x + 16, y - 86), (x - 16, y - 86)],
         (132, 112, 78), amp=2.2, grain=0.13, alpha=248)
    line(im, [(x - 16, y - 86), (x + 16, y - 86)], w=2.2, tone=(104, 88, 62))
    for k in range(16):
        sx = x + R.uniform(-26, 30); sy = y - R.uniform(40, 84)
        L = R.uniform(120, 520)
        bend = R.uniform(-40, 44)
        line(im, [(sx, sy), (sx + bend * .5, sy + L * .38),
                  (sx + bend, sy + L * .74), (sx + bend * .7, sy + L)],
             w=2.2, tone=(136, 156, 96), alpha=225, passes=1, jit=2)
    for _ in range(40):
        x2, y2 = x + R.uniform(-40, 60), y + R.uniform(0, 360)
        dab(im, [(x2, y2)], (122, 146, 88), r=3.6, n=3, alpha=220)
    # 倒影
    for k in range(5):
        yy = y + 30 + k * 40
        line(im, [(x - 40, yy), (x + 40, yy)], w=6, tone=(140, 160, 132), alpha=90, passes=1)
    return im


def boat(im):
    """兰舟：斜斜地拴在柳下，船身一条，舱里空着，橹横着。"""
    cx, cy = 690, 664
    ang = math.radians(-15)
    def rot(dx, dy):
        return (cx + dx * math.cos(ang) - dy * math.sin(ang),
                cy + dx * math.sin(ang) + dy * math.cos(ang))
    # 船身：两头收尖，中间鼓起
    hull = [rot(-190, 0), rot(-150, -40), rot(60, -48), rot(150, -30), rot(196, 0),
            rot(150, 34), rot(60, 50), rot(-150, 42)]
    fill(im, hull, BOAT, amp=2.8, grain=0.13, alpha=248)
    line(im, hull + [hull[0]], w=2.6, tone=BOAT_D, alpha=235)
    # 舷：内壁一道深色，船才有「里面」
    fill(im, [rot(-140, -34), rot(56, -40), rot(140, -26), rot(140, -14),
              rot(56, -26), rot(-140, -20)], (122, 94, 62), amp=1.8, alpha=246)
    # 舱板与两只小凳
    for dx, w in ((-56, 34), (6, 40), (72, 32)):
        fill(im, [rot(dx, -14), rot(dx + w, -14), rot(dx + w, 16), rot(dx, 16)],
             (182, 152, 108), amp=1.6, alpha=244)
        line(im, [rot(dx, -14), rot(dx + w, -14)], w=1.8, tone=(140, 110, 74), alpha=180)
    # 橹：斜插在船尾
    line(im, [rot(-176, 6), rot(-236, -34)], w=5.0, tone=(168, 136, 94), alpha=230)
    line(im, [rot(-236, -34), rot(-262, -22)], w=4.0, tone=(146, 116, 80), alpha=210)
    # 缆：从船头牵到柳根
    line(im, [rot(-196, 0), (250, 470), (206, 500)], w=2.4, tone=(206, 186, 148),
         alpha=230, passes=1)
    # 船边涟漪
    for k in range(4):
        r = 60 + k * 26
        pts = [(cx + r * math.cos(a) * 1.35, cy + 12 + r * .32 * math.sin(a))
               for a in [i * 2 * math.pi / 44 for i in range(45)]]
        line(im, pts, w=1.8, tone=(228, 234, 210), alpha=110, passes=1, jit=1.5)
    return im


def lotus(im, cx, cy, r):
    """俯看的荷叶：圆，缺一个口，叶脉从心散出去。"""
    n = 30
    gap0 = R.uniform(0, 2 * math.pi)
    pts = []
    for i in range(n + 1):
        a = gap0 + 0.10 + (2 * math.pi - 0.20) * i / n
        rr = r * (1 + 0.04 * math.sin(a * 5 + gap0))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.88))
    pts.append((cx, cy))
    pts.append(pts[0])
    fill(im, pts, LEAF, amp=3.0, grain=0.14, alpha=R.randint(215, 246))
    line(im, pts, w=2.4, tone=(92, 118, 76), alpha=200)
    for k in range(7):
        a = gap0 + 0.34 + k * 0.38
        line(im, [(cx, cy), (cx + r * .96 * math.cos(a), cy + r * .86 * math.sin(a))],
             w=1.6, tone=VEIN, alpha=150, passes=1, jit=1.6)
    # 叶上一两点水光
    for _ in range(2):
        x, y = cx + R.uniform(-r * .5, r * .5), cy + R.uniform(-r * .4, r * .4)
        fill(im, ell(x, y, R.uniform(6, 13), R.uniform(5, 10), 12), (206, 218, 186),
             amp=1.2, alpha=140)
    return im


def flower(im, cx, cy, r):
    """俯看的荷花：五瓣张开，心一点黄。"""
    for k in range(6):
        a = k * 2 * math.pi / 6 + R.uniform(-.06, .06)
        fill(im, ell(cx + r * .52 * math.cos(a), cy + r * .44 * math.sin(a), r * .58, r * .40, 16),
             PINK, amp=2.0, alpha=246)
        line(im, ell(cx + r * .52 * math.cos(a), cy + r * .44 * math.sin(a),
                     r * .58, r * .40, 16) + [(cx + r * 1.1 * math.cos(a), cy + r * .44 * math.sin(a))],
             w=1.8, tone=PINK_D, alpha=170)
    fill(im, ell(cx, cy, r * .34, r * .3, 14), PINK_D, amp=1.6, alpha=246)
    fill(im, ell(cx, cy, r * .18, r * .16, 12), (234, 208, 132), amp=1, alpha=240)
    return im


def scene(im, final=False):
    im = bank(im)
    im = pavilion(im)
    im = willow(im)
    for cx, cy, r in [(380, 900, 116), (620, 1120, 96), (930, 980, 132),
                      (1180, 1240, 104), (300, 1330, 86), (760, 1450, 118),
                      (1120, 1560, 92), (520, 1660, 104), (980, 1720, 80)]:
        im = lotus(im, cx, cy, r)
    for cx, cy, r in [(660, 940, 26), (1010, 1130, 24), (430, 1240, 20), (880, 1560, 22)]:
        im = flower(im, cx, cy, r)
    im = boat(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (244, 240, 222))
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
                         mask.point(lambda v: int(v * 0.82)))
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(0, 430), (W, 430)], fill=PENCIL + (40,), width=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "得胜乐 · 夏", "元 · 白朴", [
            "酷暑天，葵榴发，",
            "喷鼻香十里荷花。",
            "兰舟斜缆垂杨下，",
            "只宜辅枕簟向凉亭披襟散发。",
        ], title_xy=(80, 86), ink=(48, 44, 36), sub=(96, 86, 70),
           rule=(196, 122, 128))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第012课-素描.png"),
                        ("color", "第012课-上色.png"),
                        ("final", "第012课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
