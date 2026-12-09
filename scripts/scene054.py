# -*- coding: utf-8 -*-
"""元曲主图 054 小桃红·春闺怨（乔吉）

一图一面目：一座玉楼，栏杆上搭着一件杏花色的春衫，风把它吹得往外飘，
一只袖子扬起来（玉楼风迕杏花衫）。楼下是江南，一片芳草接到水边，
雨丝斜着下来，天灰着（雨昏烟暗，芳草遍江南）。楼板上搁着一只倒了的酒盏，
酒渍一小片（酒病十朝九朝嵌）。栏杆上还有一面小小的妆镜，镜面空着。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260804)
SKY = (206, 206, 212)
SKY2 = (186, 186, 196)
FAR = (166, 176, 176)
GRASS = (156, 176, 132)
GRASS2 = (126, 148, 106)
WATER = (176, 190, 190)
WOOD = (150, 112, 84)
WOOD2 = (116, 86, 64)
SHIRT = (240, 192, 186)
SHIRT2 = (214, 158, 156)
MIRROR = (214, 214, 206)
WINE = (196, 168, 142)
RAIN = (232, 234, 238)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 900), (W, 906), (W, 1100), (0, 1100)], FAR, amp=2.6, alpha=180)
    fill(im, [(0, 1040), (W, 1030), (W, 1240), (0, 1250)], WATER, amp=2.4, alpha=170)
    fill(im, [(0, 1200), (W, 1188), (W, H), (0, H)], GRASS, amp=3.0, grain=0.12,
         alpha=246)
    # 远树一两团
    for (cx, cy, r) in ((180, 980, 62), (300, 1006, 44), (1180, 1010, 52)):
        fill(im, ell(cx, cy, r, r * 0.7, 30), GRASS2, amp=2.2, alpha=160)
    return im


def tower(im):
    """玉楼：右侧高台、栏杆、楼板。"""
    fill(im, [(900, 240), (1328, 240), (1328, 1420), (900, 1420)], (222, 210, 196),
         amp=2.6, alpha=244)
    # 栏杆：上下两道横木 + 立柱
    for y in (300, 470):
        fill(im, [(880, y), (1328, y), (1328, y + 22), (880, y + 22)], WOOD,
             amp=2.2, alpha=242)
    for k in range(5):
        x = 920 + k * 96
        fill(im, [(x, 300), (x + 16, 300), (x + 16, 470), (x, 470)], WOOD2,
             amp=2.0, alpha=238)
    # 楼板
    fill(im, [(860, 1180), (1328, 1170), (1328, 1420), (860, 1430)], WOOD,
         amp=2.6, alpha=244)
    line(im, [(860, 1180), (1328, 1170)], w=3.0, tone=WOOD2, alpha=200)
    # 台前一道低栏
    fill(im, [(850, 1140), (1328, 1130), (1328, 1152), (850, 1162)], WOOD2,
         amp=2.0, alpha=236)
    # 台基外沿
    fill(im, [(860, 1180), (860, 1430), (838, 1440), (838, 1190)], WOOD2,
         amp=2.2, alpha=240)
    return im


def shirt(im):
    """杏花衫：搭在栏杆上，风把一只袖子扬起来。"""
    body = [(880, 496), (1090, 490), (1116, 790), (1010, 826), (884, 814),
            (870, 706)]
    fill(im, body, SHIRT, amp=2.8, alpha=246)
    # 两只袖子：一只垂着，一只被风扬起
    fill(im, [(884, 540), (806, 700), (838, 728), (900, 604)], SHIRT, amp=2.6,
         alpha=242)
    fill(im, [(1090, 520), (1214, 448), (1268, 546), (1170, 592), (1106, 570)],
         SHIRT, amp=2.6, alpha=244)
    fill(im, [(1030, 560), (1158, 592), (1160, 640), (1036, 622)], SHIRT2,
         amp=2.2, alpha=120)
    # 褶与领
    for k in range(3):
        x = 928 + k * 54
        line(im, [(x, 540), (x - 10, 720), (x + 8, 810)], w=2.4, tone=SHIRT2,
             alpha=178, passes=1)
    line(im, [(950, 500), (1000, 548), (1058, 496)], w=3.4, tone=SHIRT2, alpha=200)
    # 衣带：被风吹成一道弧
    line(im, [(1076, 720), (1160, 700), (1216, 742)], w=3.2, tone=SHIRT2, alpha=190)
    # 杏花：几点小花缀在衫上
    for k in range(7):
        px, py = R.uniform(896, 1100), R.uniform(560, 790)
        fill(im, ell(px, py, 10, 8, 10), (250, 226, 220), amp=1.4, alpha=220)
    return im


def rain(im):
    for k in range(90):
        x = R.uniform(-40, 1400)
        y = R.uniform(120, 1500)
        L = R.uniform(26, 58)
        line(im, [(x, y), (x - L * 0.28, y + L)], w=1.8, tone=RAIN, alpha=150,
             passes=1)
    return im


def grass(im):
    for k in range(34):
        x = R.uniform(20, 880)
        y = R.uniform(1290, 1720)
        h = R.uniform(30, 74)
        line(im, [(x, y), (x + R.uniform(-8, 8), y - h)], w=2.2, tone=GRASS2,
             alpha=190, passes=1)
    return im


def winecup(im):
    """楼板上倒着的一只酒盏，配一小片酒渍。"""
    cx, cy = 1000, 1250
    fill(im, [(cx - 70, cy + 12), (cx + 76, cy + 18), (cx + 58, cy + 62),
              (cx - 52, cy + 58)], WINE, amp=2.2, alpha=120)
    ring = ell(cx, cy, 46, 16, 20)
    fill(im, ring, (238, 232, 220), amp=2.2, alpha=246)
    fill(im, ell(cx, cy + 4, 30, 9, 14), (206, 196, 180), amp=1.8, alpha=200)
    line(im, ring + [ring[0]], w=2.6, tone=(176, 164, 146), alpha=200)
    return im


def mirror(im):
    """栏杆上挂着一面小圆镜，镜面空着。"""
    cx, cy, r = 1206, 400, 54
    fill(im, ell(cx, cy, r + 12, r + 12, 30), WOOD2, amp=2.0, alpha=230)
    fill(im, ell(cx, cy, r, r, 30), MIRROR, amp=2.0, alpha=240)
    fill(im, ell(cx - 18, cy - 18, 20, 12, 12), (240, 240, 234), amp=1.4, alpha=120)
    return im


def scene(im, final=False):
    im = bg(im)
    im = tower(im)
    im = shirt(im)
    im = mirror(im)
    im = winecup(im)
    im = rain(im)
    im = grass(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "小桃红 · 春闺怨", "元 · 乔吉", [
            "玉楼风迕杏花衫，",
            "娇怯春寒赚。",
            "酒病十朝九朝嵌。",
            "瘦岩岩，愁浓难补眉儿淡。",
            "香消翠减，雨昏烟暗，",
            "芳草遍江南。",
        ], title_xy=(74, 112), ink=(44, 44, 46), sub=(96, 96, 100),
           rule=(178, 150, 96))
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
    for pts in [[(860, 1180), (1328, 1170)], [(0, 1200), (860, 1190)],
                [(0, 900), (1328, 906)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(26):
        x, y = R.uniform(80, 820), R.uniform(1340, 1740)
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
    for stage, name in [("sketch", "第054课-素描.png"),
                        ("color", "第054课-上色.png"),
                        ("final", "第054课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
