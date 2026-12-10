# -*- coding: utf-8 -*-
"""元曲主图 058 山坡羊·寓兴（乔吉）

一图一面目：一只白鹤立在山石上，背上驮着一只鼓鼓的钱袋，袋口露出几枚钱
（腰缠十万，扬州鹤背）。天上云里有一片极大的翅影横过（鹏抟九万）。
山下一条空江，江边搁着一柄短剑和一只空盏，旁边散着几枚钱
（黄金不富英雄汉）。画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20260808)
SKY = (236, 226, 208)
FAR = (190, 184, 172)
FAR2 = (160, 154, 144)
HILL = (200, 186, 162)
ROCK = (168, 160, 148)
ROCK2 = (134, 126, 116)
WATER = (188, 196, 190)
CRANE = (248, 246, 236)
CRANE2 = (208, 204, 190)
BAG = (206, 160, 118)
BAG2 = (170, 124, 88)
COIN = (208, 178, 112)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    # 远山两重
    fill(im, [(0, 900), (300, 820), (620, 900), (980, 830), (1328, 900),
              (1328, 1000), (0, 1000)], FAR, amp=2.6, alpha=190)
    fill(im, [(500, 940), (760, 860), (1000, 950), (1328, 930), (1328, 1010),
              (500, 1010)], FAR2, amp=2.4, alpha=170)
    # 江
    fill(im, [(0, 1180), (W, 1190), (W, 1420), (0, 1430)], WATER, amp=2.4, alpha=180)
    # 岸
    fill(im, [(0, 1400), (W, 1410), (W, H), (0, H)], HILL, amp=3.0, grain=0.12,
         alpha=246)
    return im


def wing_shadow(im):
    """云里的鹏翅：一大片淡影，横过上半幅。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = [(80, 420), (300, 336), (560, 392), (760, 470), (980, 430),
           (1250, 372), (1328, 400), (1328, 500), (980, 560), (620, 540),
           (300, 500), (80, 500)]
    d.polygon(pts, fill=(214, 208, 196, 150))
    lay = lay.filter(ImageFilter.GaussianBlur(16))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    # 几道羽痕
    for k in range(6):
        x0 = 180 + k * 190
        line(im, [(x0, 452 + k * 8), (x0 + 150, 470 + k * 14)], w=2.6,
             tone=(198, 192, 180), alpha=120, passes=1)
    return im


def rock(im):
    """山石：鹤立其上。"""
    fill(im, [(760, 1100), (900, 1040), (1080, 1060), (1160, 1140),
              (1140, 1440), (820, 1460), (740, 1240)], ROCK, amp=2.8, alpha=244)
    fill(im, [(900, 1180), (1080, 1160), (1140, 1440), (820, 1460)], ROCK2,
         amp=2.6, alpha=200)
    # 水边一线亮
    line(im, [(800, 1416), (1160, 1400)], w=3.2, tone=(228, 232, 226), alpha=150)
    for k in range(3):
        line(im, [(800 + k * 90, 1120 + k * 30), (1000 + k * 40, 1128 + k * 26)],
             w=2.4, tone=(120, 112, 102), alpha=150, passes=1)
    return im


def crane(im):
    """白鹤：长颈两折，细腿长，背上一只钱袋。"""
    for x in (934, 1006):
        line(im, [(x, 1052), (x - 8, 1086)], w=4.4, tone=CRANE2, alpha=230,
             passes=1)
        line(im, [(x - 22, 1088), (x + 12, 1088)], w=3.2, tone=CRANE2, alpha=200,
             passes=1)
    # 身
    fill(im, ell(968, 1022, 80, 46, 26), CRANE, amp=2.6, alpha=246)
    # 尾
    fill(im, [(1022, 1010), (1110, 972), (1096, 1032), (1028, 1050)], CRANE,
         amp=2.4, alpha=238)
    # 颈：两折，长
    pts = [(932, 1000), (900, 918), (868, 838), (858, 786)]
    line(im, pts, w=17, tone=CRANE, alpha=242, passes=1)
    fill(im, ell(852, 772, 24, 19, 16), CRANE, amp=2.2, alpha=244)
    # 喙
    fill(im, [(830, 772), (792, 788), (830, 794)], (206, 150, 96), amp=1.8, alpha=240)
    # 红顶
    fill(im, ell(856, 754, 9, 7, 10), (206, 106, 98), amp=1.4, alpha=232)
    # 钱袋
    fill(im, ell(954, 972, 58, 40, 24), BAG, amp=2.6, alpha=244)
    fill(im, [(918, 950), (992, 950), (990, 968), (920, 968)], BAG2, amp=2.2,
         alpha=238)
    line(im, [(948, 950), (934, 922), (966, 920)], w=3.4, tone=BAG2, alpha=210,
         passes=1)
    for k in range(2):
        line(im, [(926 + k * 16, 1002), (938 + k * 16, 962)], w=2.2, tone=BAG2,
             alpha=170, passes=1)
    for k in range(3):
        fill(im, ell(932 + k * 22, 938, 10, 8, 10), COIN, amp=1.4, alpha=232)
    return im


def fight(im):
    """岸边：一柄短剑、一只空盏、几枚钱。"""
    # 剑：插在岸上，斜的
    # 剑：剑身入土，剑格一横，柄细，剑首一点
    fill(im, [(552, 1620), (568, 1614), (648, 1440), (632, 1434)], (168, 170, 170),
         amp=2.4, alpha=242)
    line(im, [(560, 1616), (640, 1438)], w=2.0, tone=(210, 212, 210), alpha=150,
         passes=1)
    fill(im, [(628, 1428), (672, 1424), (674, 1440), (630, 1444)], (112, 108, 100),
         amp=2.2, alpha=238)
    fill(im, [(648, 1422), (676, 1370), (692, 1374), (662, 1426)], (140, 114, 88),
         amp=2.2, alpha=238)
    for k in range(3):
        line(im, [(652 + k * 8, 1418 - k * 14), (662 + k * 8, 1408 - k * 14)], w=2.2,
             tone=(104, 84, 62), alpha=180, passes=1)
    fill(im, ell(684, 1368, 10, 7, 10), (140, 114, 88), amp=1.6, alpha=234)
    fill(im, ell(560, 1608, 44, 14, 16), (188, 172, 146), amp=1.6, alpha=170)
    # 空盏：倒着
    cx, cy = 760, 1560
    ring = ell(cx, cy, 44, 16, 18)
    fill(im, ring, (238, 232, 216), amp=2.2, alpha=244)
    line(im, ring + [ring[0]], w=2.6, tone=(198, 188, 168), alpha=200)
    # 几枚钱
    for (px, py) in ((690, 1606), (838, 1596), (884, 1626)):
        fill(im, ell(px, py, 26, 11, 16), COIN, amp=2.0, alpha=240)
        fill(im, ell(px, py, 8, 4, 10), (176, 148, 92), amp=1.4, alpha=228)
    return im


def scene(im, final=False):
    im = bg(im)
    im = wing_shadow(im)
    im = rock(im)
    im = crane(im)
    im = fight(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "山坡羊 · 寓兴", "元 · 乔吉", [
            "鹏抟九万，腰缠十万，",
            "扬州鹤背骑来惯。",
            "事间关，景阑珊，",
            "黄金不富英雄汉，",
            "一片世情天地间。",
            "白，也是眼；青，也是眼。",
        ], title_xy=(74, 112), ink=(46, 44, 40), sub=(100, 94, 86),
           rule=(186, 152, 96))
        return paper_tooth(im)
    return im


def sketch_from(im):
    col = scene(paper())
    mask = edge_mask(col)
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    ink = Image.new("RGB", (W, H), PENCIL)
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.86)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(0, 1180), (1328, 1190)], [(0, 1400), (1328, 1410)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(24):
        x, y = R.uniform(80, 1260), R.uniform(1440, 1740)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=56, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第058课-素描.png"),
                        ("color", "第058课-上色.png"),
                        ("final", "第058课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
