# -*- coding: utf-8 -*-
"""元曲主图 057 清江引·相思（徐再思）

一图一面目：一副挑担，横在画心。扁担两端各挂一只箩筐，筐里不是货，是一团
一团灰白的云（常挑着一担愁）。右边一张小账桌，桌上摊着账本、一架算盘，
珠子拨到一半（准不了三分利）。地上落着一枚铜钱。人不入画。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20260807)
WALL = (234, 224, 210)
FLOOR = (204, 190, 172)
BAMBOO = (186, 168, 118)
BAMBOO2 = (150, 132, 88)
BASKET = (196, 164, 116)
BASKET2 = (160, 130, 92)
CLOUD = (226, 226, 224)
CLOUD2 = (206, 206, 204)
WOOD = (150, 116, 86)
WOOD2 = (116, 88, 64)
PAPER = (242, 236, 220)
BEAD = (120, 88, 62)
COIN = (206, 176, 112)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 1380), (W, 1396), (W, H), (0, H)], FLOOR, amp=3.0, grain=0.12,
         alpha=246)
    return im


def pole(im):
    """扁担：横在中上，两头略翘，绳与钩垂下。"""
    line(im, [(150, 700), (620, 672), (1090, 692)], w=13, tone=BAMBOO, alpha=238,
         passes=1)
    line(im, [(150, 712), (620, 684), (1090, 704)], w=4, tone=BAMBOO2, alpha=170,
         passes=1)
    # 房梁：扁担挂在梁下
    fill(im, [(90, 560), (1160, 552), (1160, 582), (90, 590)], WOOD, amp=2.4,
         alpha=236)
    for x in (300, 940):
        line(im, [(x, 586), (x, 686)], w=3.4, tone=(120, 104, 82), alpha=210,
             passes=1)
    for x in (300, 940):
        # 绳
        line(im, [(x, 690), (x - 8, 830), (x, 940)], w=3.0, tone=(132, 116, 92),
             alpha=200, passes=1)
        # 钩
        line(im, [(x, 940), (x + 16, 962), (x + 20, 986)], w=3.0,
             tone=(112, 98, 80), alpha=200, passes=1)
    return im


def basket(im, cx, cy, s=1.0):
    """箩筐：上宽下窄，编纹横竖，筐里一团云。"""
    fill(im, [(cx - 96 * s, cy), (cx + 96 * s, cy), (cx + 74 * s, cy + 150 * s),
              (cx - 74 * s, cy + 150 * s)], BASKET, amp=2.6, alpha=244)
    line(im, [(cx - 96 * s, cy), (cx + 96 * s, cy)], w=5.0, tone=BASKET2, alpha=220)
    line(im, [(cx - 74 * s, cy + 150 * s), (cx + 74 * s, cy + 150 * s)], w=4.0,
         tone=BASKET2, alpha=210)
    for k in range(3):
        yy = cy + 36 * s + k * 42 * s
        line(im, [(cx - 92 * s + k * 8 * s, yy), (cx + 92 * s - k * 8 * s, yy)],
             w=2.4, tone=BASKET2, alpha=170, passes=1)
    for k in range(5):
        xx = cx - 60 * s + k * 30 * s
        line(im, [(xx, cy + 6), (xx - 4 * s, cy + 146 * s)], w=2.0, tone=BASKET2,
             alpha=140, passes=1)
    # 筐里的云：一团一团鼓出来
    for k in range(4):
        bx = cx - 54 * s + k * 36 * s
        fill(im, ell(bx, cy - 26 * s, 44 * s, 34 * s, 20), CLOUD, amp=2.2, alpha=238)
    fill(im, ell(cx, cy - 44 * s, 74 * s, 44 * s, 26), CLOUD2, amp=2.0, alpha=200)
    return im


def table(im):
    """小账桌：账本摊着，算盘摆着。"""
    top = [(900, 1180), (1276, 1168), (1282, 1236), (900, 1248)]
    fill(im, top + [top[0]], WOOD, amp=2.6, alpha=246)
    fill(im, [(900, 1248), (1282, 1236), (1282, 1288), (900, 1300)], WOOD2,
         amp=2.4, alpha=240)
    for (lx, ly) in ((940, 1290), (1244, 1280)):
        fill(im, [(lx - 14, ly), (lx + 14, ly), (lx + 14, ly + 108), (lx - 14, ly + 108)],
             WOOD2, amp=2.2, alpha=236)
    # 账本：摊开两页
    fill(im, [(944, 1108), (1080, 1100), (1086, 1176), (948, 1184)], PAPER,
         amp=2.2, alpha=246)
    fill(im, [(1080, 1100), (1196, 1096), (1202, 1172), (1086, 1176)], PAPER,
         amp=2.2, alpha=242)
    line(im, [(1080, 1100), (1086, 1176)], w=2.6, tone=(196, 182, 158), alpha=190)
    for k in range(4):
        line(im, [(958, 1126 + k * 14), (1062, 1122 + k * 14)], w=1.8,
             tone=(178, 166, 146), alpha=140, passes=1)
    for k in range(3):
        line(im, [(1098, 1118 + k * 16), (1182, 1114 + k * 16)], w=1.8,
             tone=(178, 166, 146), alpha=130, passes=1)
    # 算盘：框 + 档 + 珠
    fill(im, [(1190, 1116), (1300, 1110), (1306, 1190), (1196, 1196)], WOOD2,
         amp=2.2, alpha=240)
    for k in range(5):
        x = 1202 + k * 21
        line(im, [(x, 1122), (x + 4, 1188)], w=2.0, tone=(92, 70, 50), alpha=170,
             passes=1)
        for m in range(3):
            fill(im, ell(x + 4, 1132 + m * 19, 10, 6, 10), BEAD, amp=1.4, alpha=232)
    return im


def coin(im):
    cx, cy = 700, 1450
    ring = ell(cx, cy, 54, 22, 20)
    fill(im, ring, COIN, amp=2.2, alpha=242)
    fill(im, ell(cx, cy, 16, 7, 12), (186, 158, 100), amp=1.4, alpha=230)
    line(im, ring + [ring[0]], w=2.6, tone=(170, 144, 92), alpha=200)
    return im


def scene(im, final=False):
    im = bg(im)
    im = table(im)
    im = pole(im)
    im = basket(im, 300, 986, 1.0)
    im = basket(im, 940, 986, 0.94)
    im = coin(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "清江引 · 相思", "元 · 徐再思", [
            "相思有如少债的，",
            "每日相催逼。",
            "常挑着一担愁，",
            "准不了三分利。",
            "这本钱见他时才算得。",
        ], title_xy=(74, 112), ink=(48, 44, 42), sub=(104, 96, 88),
           rule=(188, 156, 96))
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
    for pts in [[(900, 1248), (1282, 1236)], [(0, 1380), (1328, 1396)]]:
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
    for stage, name in [("sketch", "第057课-素描.png"),
                        ("color", "第057课-上色.png"),
                        ("final", "第057课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
