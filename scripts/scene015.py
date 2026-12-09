# -*- coding: utf-8 -*-
"""元曲主图 015 四块玉·别情（关汉卿）

一图一面目：只画一道阑干、一只拂花的水袖、三重遮山，外加一条溪。
人不出场——「凭阑袖拂」四个字，画到袖子为止。
色只添袖青一味；其余山绿、纸黄、花白。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261215)

SKY = (230, 232, 216)
M1 = (198, 208, 194)
M2 = (182, 196, 182)
M3 = (166, 182, 170)
WATER = (206, 214, 204)
WOOD = (150, 120, 86)
WOOD_D = (118, 92, 64)
SLEEVE = (104, 120, 128)
SLEEVE_D = (78, 92, 100)
SKIN = (226, 198, 174)
CATKIN = (250, 248, 238)


def sky(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.4, grain=0.12, alpha=248)
    # 三重山：一层压一层，最远一层在（760, ？）留一道缺口
    fill(im, [(0, 620), (300, 566), (620, 606), (760, 596), (900, 616),
              (1200, 572), (W, 600), (W, 1000), (0, 1000)], M1, amp=4, grain=0.1, alpha=240)
    fill(im, [(0, 760), (260, 700), (520, 744), (742, 722), (786, 742),
              (1000, 706), (W, 738), (W, 1100), (0, 1100)], M2, amp=4, grain=0.1, alpha=242)
    fill(im, [(0, 900), (300, 842), (600, 884), (740, 862), (800, 884),
              (1080, 846), (W, 878), (W, 1280), (0, 1280)], M3, amp=4, grain=0.1, alpha=244)
    # 山脊线：各自一道
    line(im, [(0, 620), (300, 566), (620, 606), (900, 616), (1200, 572), (W, 600)],
         w=2.0, tone=(172, 184, 172), alpha=130)
    line(im, [(0, 760), (260, 700), (520, 744), (742, 722), (1000, 706), (W, 738)],
         w=2.0, tone=(160, 174, 162), alpha=130)
    # 缺口里那一线路：人从这儿走远
    fill(im, [(760, 742), (800, 884), (774, 884), (742, 742)],
         (222, 220, 200), amp=2, alpha=220)
    # 溪：斜着从山上下来
    fill(im, [(600, 876), (700, 1000), (760, 1170), (700, 1180), (640, 1004), (556, 884)],
         WATER, amp=2.6, grain=0.12, alpha=230)
    line(im, [(600, 876), (700, 1000), (760, 1170)], w=2.0, tone=(186, 196, 190), alpha=140)
    # 地
    fill(im, [(0, 1260), (W, 1250), (W, H), (0, H)], (216, 212, 188), amp=3.6,
         grain=0.13, alpha=244)
    return im


def rail(im):
    """阑干：前景一道，斜着过来；望柱四根，柱头圆。"""
    p0, p1 = (110, 1570), (1230, 1382)
    line(im, [p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 6), p1],
         w=11, tone=WOOD, alpha=246)
    for k in range(5):
        t = k / 4.0
        x = p0[0] + t * (p1[0] - p0[0]); y = p0[1] + t * (p1[1] - p0[1])
        fill(im, [(x - 7, y), (x + 7, y), (x + 7, y + 150 - t * 20), (x - 7, y + 150 - t * 20)],
             WOOD_D, amp=1.8, alpha=246)
        fill(im, ell(x, y - 12, 15, 9, 14), WOOD, amp=1.6, alpha=250)
        line(im, ell(x, y - 12, 15, 9, 14) + [(x + 15, y - 12)], w=1.8,
             tone=(108, 84, 58), alpha=180)
    # 下枋
    line(im, [(p0[0], p0[1] + 120), (p1[0], p1[1] + 116)], w=6, tone=WOOD, alpha=225)
    return im


def sleeve(im):
    """一只水袖搭在阑干上，手扶着栏，袖摆垂下去被风掀开。"""
    # 袖身：从栏外搭过来，压在栏上
    body = [(320, 1502), (430, 1462), (560, 1470), (650, 1488),
            (676, 1560), (560, 1580), (440, 1576), (352, 1552)]
    fill(im, body, SLEEVE, amp=3, grain=0.13, alpha=250)
    line(im, body + [body[0]], w=2.4, tone=SLEEVE_D, alpha=210)
    # 袖摆：垂在栏外，掀开一角
    hem = [(676, 1560), (742, 1586), (716, 1706), (630, 1726), (596, 1640)]
    fill(im, hem, (118, 134, 142), amp=2.6, grain=0.12, alpha=248)
    line(im, [(676, 1560), (742, 1586), (716, 1706), (630, 1726)], w=2.4,
         tone=SLEEVE_D, alpha=220)
    # 折纹
    for k in range(3):
        line(im, [(370 + k * 40, 1526), (430 + k * 34, 1542)], w=2.0,
             tone=SLEEVE_D, alpha=150, passes=1)
    # 手：五指搭在栏上
    hx, hy = 404, 1506
    fill(im, ell(hx, hy, 26, 16, 16), SKIN, amp=1.6, alpha=250)
    for k in range(4):
        fill(im, ell(hx - 12 + k * 10, hy + 18, 5.4, 9, 10), SKIN, amp=1.2, alpha=246)
    line(im, [(hx - 26, hy - 2), (hx + 22, hy - 2)], w=1.8, tone=(200, 164, 140),
         alpha=190, passes=1)
    return im


def catkin(im):
    """杨花：像雪，一把一把，被袖拂开。"""
    for _ in range(46):
        x, y = R.uniform(120, 1200), R.uniform(900, 1600)
        for _ in range(3):
            fill(im, ell(x + R.uniform(-10, 10), y + R.uniform(-8, 8),
                         R.uniform(3, 6), R.uniform(3, 6), 8), CATKIN, amp=1, alpha=220)
        line(im, [(x, y + 6), (x + R.uniform(-12, 12), y + R.uniform(14, 26))], w=1.4,
             tone=(214, 214, 198), alpha=120, passes=1)
    # 拂开的一条空：袖口右上方花少
    return im


def scene(im, final=False):
    im = sky(im)
    im = rail(im)
    im = sleeve(im)
    im = catkin(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (244, 240, 224))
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
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "四块玉 · 别情", "元 · 关汉卿", [
            "自送别，心难舍，",
            "一点相思几时绝？",
            "凭阑袖拂杨花雪。",
            "溪又斜，山又遮，",
            "人去也！",
        ], title_xy=(86, 146), ink=(44, 48, 50), sub=(92, 98, 100),
           rule=(150, 168, 176))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第015课-素描.png"),
                        ("color", "第015课-上色.png"),
                        ("final", "第015课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
