# -*- coding: utf-8 -*-
"""元曲主图 055 凭阑人·春情（徐再思）

一图一面目：一枝海棠从左探进来，斜斜横过大半幅——有的开着，有的还是花苞，
一朵一朵数过去，正是「海棠开未开」。右下角一张矮几，几上一面小铜镜、
一支玉钗斜倚着，镜面空着（眉淡秋山羞镜台）。人不来，钗先松了。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260805)
WALL = (238, 226, 210)
FLOOR = (206, 190, 172)
WOOD = (146, 112, 84)
WOOD2 = (112, 84, 62)
BARK = (104, 82, 64)
BARK2 = (78, 60, 46)
PETAL = (244, 190, 184)
PETAL2 = (222, 152, 150)
BUD = (206, 132, 132)
BUDG = (146, 160, 108)
LEAF = (150, 168, 118)
MET = (190, 168, 118)
MET2 = (146, 122, 80)
JADE = (216, 228, 214)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 1420), (W, 1434), (W, H), (0, H)], FLOOR, amp=3.0, grain=0.12,
         alpha=246)
    return im


def bough(im):
    """海棠老枝：从左下斜上，折三折，收在右上。"""
    branch(im, [(80, 1500), (240, 1230), (430, 1010), (620, 830), (830, 700)],
           w0=34, w1=9, color=BARK, alpha=238, steps=30)
    branch(im, [(430, 1010), (560, 1120), (640, 1220)],
           w0=12, w1=4, color=BARK2, alpha=226, steps=16)
    branch(im, [(620, 830), (700, 640), (742, 520)],
           w0=10, w1=3, color=BARK2, alpha=224, steps=16)
    branch(im, [(240, 1230), (170, 1080), (140, 960)],
           w0=9, w1=3, color=BARK2, alpha=220, steps=14)
    # 叶：几片嫩的
    for (lx, ly, a, ll) in ((700, 610, 140, 74), (470, 950, 210, 66), (180, 1040, 165, 58),
                            (760, 700, 200, 52)):
        fill(im, ell(lx, ly, ll, ll * 0.42, 20), LEAF, amp=1.8, alpha=230)
        line(im, [(lx - ll, ly), (lx + ll, ly)], w=2.0,
             tone=(114, 132, 92), alpha=180, passes=1)
    return im


def blossoms(im):
    """花：开的三四朵，半开的几朵，未开的苞七八个。"""
    opens = ((700, 640, 62), (546, 930, 56), (612, 1220, 50), (300, 1120, 46))
    for (cx, cy, rr) in opens:
        for k in range(14):
            a = R.uniform(0, 360)
            d = R.uniform(0, rr)
            px, py = cx + d * math.cos(math.radians(a)), cy + d * math.sin(math.radians(a))
            fill(im, ell(px, py, R.uniform(11, 17), R.uniform(9, 14), 12),
                 PETAL if k % 3 else PETAL2, amp=1.8, alpha=238)
        fill(im, ell(cx, cy, 12, 10, 12), (206, 168, 96), amp=1.4, alpha=230)
    # 半开：三瓣外面，里面一点紧
    for (cx, cy, rr) in ((760, 560, 34), (420, 1010, 30), (200, 980, 26)):
        for k in range(5):
            a = R.uniform(0, 360)
            fill(im, ell(cx + rr * 0.6 * math.cos(math.radians(a)),
                         cy + rr * 0.6 * math.sin(math.radians(a)),
                         rr * 0.8, rr * 0.6, 12), PETAL, amp=1.6, alpha=236)
        fill(im, ell(cx, cy, rr * 0.5, rr * 0.42, 12), BUD, amp=1.4, alpha=232)
    # 未开的花苞：带绿萼，尖头朝上
    for (bx, by, s) in ((820, 520, 1.0), (700, 470, 0.86), (640, 560, 0.7),
                        (500, 1080, 0.9), (380, 1060, 0.7), (160, 900, 0.8),
                        (660, 1330, 0.8), (740, 1200, 0.66), (260, 1280, 0.74)):
        fill(im, ell(bx, by, 18 * s, 26 * s, 12), BUD, amp=1.8, alpha=236)
        fill(im, [(bx - 10 * s, by + 16 * s), (bx, by + 40 * s), (bx + 10 * s, by + 14 * s)],
             BUDG, amp=1.6, alpha=224)
    return im


def table(im):
    """矮几：右下，几上一面小铜镜、一支玉钗。"""
    top = [(820, 1486), (1290, 1470), (1296, 1530), (820, 1546)]
    fill(im, top + [top[0]], WOOD, amp=2.6, alpha=246)
    fill(im, [(820, 1546), (1296, 1530), (1296, 1588), (820, 1604)], WOOD2,
         amp=2.4, alpha=240)
    for (lx, ly) in ((866, 1596), (1258, 1578)):
        fill(im, [(lx - 14, ly), (lx + 14, ly), (lx + 14, ly + 84), (lx - 14, ly + 84)],
             WOOD2, amp=2.2, alpha=236)
    # 小铜镜：立着，背面朝人（只有框和一点纹），镜面侧过去一半
    cx, cy, r = 976, 1400, 62
    fill(im, ell(cx, cy, r + 9, r + 9, 34), MET, amp=2.2, alpha=240)
    fill(im, ell(cx, cy, r, r, 34), (222, 224, 214), amp=2.2, alpha=242)
    fill(im, ell(cx + 12, cy + 6, r * 0.7, r * 0.6, 22), (206, 206, 198), amp=1.6,
         alpha=180)
    # 支撑的小架
    line(im, [(cx - 26, cy + r + 6), (cx, cy + r + 46), (cx + 26, cy + r + 6)],
         w=3.0, tone=MET2, alpha=206, passes=1)
    # 玉钗：斜倚在几面上
    line(im, [(1090, 1490), (1210, 1442)], w=4.4, tone=JADE, alpha=240, passes=1)
    fill(im, ell(1080, 1492, 12, 9, 10), JADE, amp=1.6, alpha=238)
    fill(im, ell(1220, 1438, 16, 11, 12), (196, 214, 196), amp=1.6, alpha=240)
    # 钗头一点小坠
    line(im, [(1220, 1448), (1236, 1478)], w=2.2, tone=(176, 190, 172), alpha=190,
         passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = table(im)
    im = bough(im)
    im = blossoms(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "凭阑人 · 春情", "元 · 徐再思", [
            "髻拥春云松玉钗，",
            "眉淡秋山羞镜台。",
            "海棠开未开？",
            "粉郎来未来？",
        ], title_xy=(74, 112), ink=(48, 42, 38), sub=(102, 92, 84),
           rule=(188, 152, 94))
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
    for pts in [[(860, 1500), (1290, 1482)], [(0, 1420), (1328, 1434)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(26):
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
    for stage, name in [("sketch", "第055课-素描.png"),
                        ("color", "第055课-上色.png"),
                        ("final", "第055课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
