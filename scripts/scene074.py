# -*- coding: utf-8 -*-
"""元曲主图 074 殿前欢·省悟（李伯瞻，七支取第一支）

一图一面目：一道竹篱，满篱黄花。
远：两重低山，山下一片田垄（田园成趣）。
中：一条岔路从右上弯下来、又折回头，绕过田垄回到屋门（失迷途尚可追，回头易）。
近：一道竹篱横在前，篱上篱下黄花成串（黄花烂漫满东篱）。
右下：屋内一角，窗开着，窗里一盏油灯灯芯结花（团栾灯花）；
      灯旁地上并着一双大鞋、一双小鞋（稚子山妻）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261217)
SKY = (234, 231, 216)
HILL = (170, 172, 158)
HILL2 = (150, 155, 144)
FIELD = (196, 184, 148)
FIELD2 = (178, 164, 126)
BAMBOO = (160, 144, 106)
BAMBOO2 = (124, 110, 82)
FLOWER = (224, 190, 90)
FLOWER2 = (204, 166, 70)
LEAF = (150, 164, 118)
WALLW = (222, 210, 184)
WALLW2 = (192, 180, 152)
DARK = (104, 94, 78)
LAMP = (238, 206, 130)
LAMPC = (250, 232, 178)
SHOE = (128, 106, 78)
SHOE2 = (100, 82, 60)
EARTH = (204, 190, 160)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def hills(im):
    pts = [(0, 796)]
    for x in range(0, W + 1, 50):
        y = 720 + 72 * math.sin(x / 260.0 + 1.1) + 28 * math.sin(x / 104.0)
        pts.append((x, y))
    pts += [(W, 800), (0, 800)]
    fill(im, pts, HILL, amp=3.2, alpha=200)
    pts2 = [(0, 830)]
    for x in range(0, W + 1, 50):
        y = 790 + 40 * math.sin(x / 300.0 + 2.4) + 18 * math.sin(x / 130.0 + 0.8)
        pts2.append((x, y))
    pts2 += [(W, 834), (0, 834)]
    fill(im, pts2, HILL2, amp=2.6, alpha=206)
    return im


def fields(im):
    """田垄两块，斜着往后退。"""
    t1 = [(0, 880)]
    for x in range(0, W + 1, 40):
        t1.append((x, 872 + int(14 * math.sin(x / 190.0 + 1.1))))
    b1 = [(W, 1074)]
    for x in range(W, -1, -40):
        b1.append((x, 1068 + int(16 * math.sin(x / 220.0 + 2.2))))
    fill(im, t1 + b1, FIELD, amp=2.8, alpha=236)
    t2 = [(0, 1070)]
    for x in range(0, W + 1, 40):
        t2.append((x, 1078 + int(16 * math.sin(x / 230.0 + 2.4))))
    b2 = [(W, 1246)]
    for x in range(W, -1, -40):
        b2.append((x, 1240 + int(14 * math.sin(x / 180.0 + 0.6))))
    fill(im, t2 + b2, FIELD2, amp=2.8, alpha=234)
    for k in range(5):
        y = 946 + k * 30
        line(im, [(6, y), (1310, y - 12)], w=2.0, tone=(160, 146, 110),
             alpha=140, passes=1)
    for k in range(3):
        y = 1128 + k * 34
        line(im, [(6, y), (1310, y - 10)], w=2.0, tone=(158, 144, 106),
             alpha=130, passes=1)
    # 田里的苗：短竖成行
    for r in range(4):
        for c in range(30):
            x = 24 + c * 44 + (r % 2) * 14
            y = 962 + r * 30
            line(im, [(x, y), (x - 2, y - 12)], w=2.0, tone=(164, 160, 112),
                 alpha=150, passes=1)
    return im


def path(im):
    """一条岔路：从右上弯下，又折回头绕到屋门。"""
    pts = [(1322, 806), (1248, 900), (1196, 1000), (1182, 1090), (1214, 1160)]
    line(im, pts, w=30, tone=(216, 202, 172), alpha=210, passes=1)
    line(im, pts, w=3.2, tone=(168, 154, 122), alpha=160, passes=1)
    # 岔口折回的一小截（回头易）
    br = [(1196, 1000), (1116, 1044), (1082, 1120)]
    line(im, br, w=26, tone=(212, 198, 168), alpha=200, passes=1)
    line(im, br, w=3.0, tone=(168, 154, 122), alpha=140, passes=1)
    return im


def fence(im):
    """竹篱：一排细竹，两道横条，篱上篱下黄花成串。"""
    # 黄花：成串挂在篱上
    for k in range(15):
        cx = 104 + k * 46 + R.uniform(-10, 10)
        cy = R.uniform(1094, 1216)
        # 一簇五六朵
        for j in range(6):
            a = R.uniform(0, 6.28)
            d = R.uniform(4, 20)
            fill(im, ell(cx + d * math.cos(a), cy + d * math.sin(a),
                         13, 13, 14), FLOWER if j % 2 else FLOWER2, amp=2.0,
                 alpha=240)
            fill(im, ell(cx + d * math.cos(a), cy + d * math.sin(a), 4, 4, 8),
                 (246, 218, 150), amp=1.4, alpha=210)
        # 叶
        for j in range(2):
            line(im, [(cx - 10, cy + 16), (cx - 4 + j * 18, cy + 2)], w=3.4,
                 tone=LEAF, alpha=200, passes=1)
        line(im, [(cx, cy + 18), (cx + 2, cy - 20)], w=1.8, tone=BAMBOO2,
             alpha=170, passes=1)
    for k in range(17):
        x = 96 + k * 39 + R.uniform(-5, 5)
        top = 1116 + R.uniform(-18, 10)
        fill(im, [(x, 1268), (x + 2, top), (x + 9, top - 2), (x + 11, 1266)],
             BAMBOO if k % 3 else BAMBOO2, amp=2.0, alpha=238)
        # 竹节
        for j in range(3):
            yy = top + 46 + j * 40
            line(im, [(x + 1, yy), (x + 10, yy)], w=1.6, tone=BAMBOO2, alpha=180,
                 passes=1)
    for k in range(2):
        y = 1152 + k * 62
        line(im, [(84, y), (742, y - 14)], w=5.0, tone=BAMBOO2, alpha=222,
             passes=2)
    # 篱下草丛
    for k in range(15):
        x = 98 + k * 44
        for j in range(3):
            line(im, [(x, 1272), (x + R.uniform(-12, 12), 1272 - R.uniform(16, 34))],
                 w=2.4, tone=(152, 160, 112), alpha=196, passes=1)
    return im


def room(im):
    """屋内一角：窗开着，窗里一盏灯灯芯结花，灯旁一双大鞋一双小鞋。"""
    x0, x1, y0, y1 = 860, 1290, 1120, 1560
    fill(im, [(x0, y1), (x0, y0), (x1, y0), (x1, y1)], WALLW, amp=2.8, alpha=250)
    fill(im, [(x0 + 60, y1), (x0 + 60, y0 + 40), (x1 - 30, y0 + 40),
              (x1 - 30, y1)], (196, 182, 152), amp=2.4, alpha=190)
    # 墙裙一道
    fill(im, [(x0, y1), (x0, 1452), (x1, 1444), (x1, y1)], (196, 182, 152),
         amp=2.4, alpha=190)
    line(im, [(x0, 1452), (x1, 1444)], w=5.0, tone=(178, 162, 132), alpha=214)
    # 顶上一道梁
    fill(im, [(x0 - 12, y0 - 6), (x1 + 12, y0 - 14), (x1 + 12, y0 + 18),
              (x0 - 12, y0 + 26)], (176, 156, 120), amp=2.4, alpha=238)
    # 窗：方窗，可见屋里暗
    wx0, wy0, wx1, wy1 = 916, 1200, 1236, 1412
    fill(im, [(wx0, wy1), (wx0, wy0), (wx1, wy0), (wx1, wy1)], DARK, amp=2.2,
         alpha=246)
    line(im, [(wx0, wy1), (wx0, wy0), (wx1, wy0), (wx1, wy1)], w=6.0, tone=WALLW2,
         alpha=236)
    line(im, [(wx0, wy1), (wx0, wy0), (wx1, wy0)], w=3.0, tone=(168, 156, 128),
         alpha=200)
    # 窗棂：两横一竖
    line(im, [(wx0, 1290), (wx1, 1290)], w=3.0, tone=WALLW2, alpha=210)
    line(im, [(wx0, 1360), (wx1, 1360)], w=3.0, tone=WALLW2, alpha=210)
    line(im, [(1076, wy0), (1076, wy1)], w=3.0, tone=WALLW2, alpha=210)
    # 灯：一小盏，焰头亮，灯芯结花
    cx, cy = 1076, 1364
    fill(im, ell(cx, cy + 22, 30, 12, 16), (170, 152, 116), amp=2.0, alpha=230)
    fill(im, [(cx - 22, cy + 22), (cx - 34, cy + 56), (cx + 34, cy + 56),
              (cx + 22, cy + 22)], (186, 168, 128), amp=2.0, alpha=230)
    # 光晕
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - 96, cy - 70, cx + 96, cy + 120], fill=LAMP + (150,))
    lay = lay.filter(ImageFilter.GaussianBlur(22))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    # 焰
    fill(im, [(cx, cy - 26), (cx + 12, cy + 4), (cx, cy + 16), (cx - 12, cy + 4)],
         LAMPC, amp=1.8, alpha=250)
    # 灯芯结花：焰头上两朵小星
    for (dx, dy, r) in ((-8, -34, 7), (10, -26, 6), (0, -46, 5)):
        fill(im, ell(cx + dx, cy + dy, r, r, 10), (252, 244, 210), amp=1.6, alpha=248)
    # 大鞋、小鞋：并在地上（灯下窗台上）
    def shoe(x, y, w, h, tilt):
        fill(im, [(x - w, y), (x - w + 6, y - h), (x + w - 10, y - h - 4),
                  (x + w + tilt, y - 2)], SHOE, amp=2.0, alpha=242)
        fill(im, [(x - w, y), (x + w + tilt, y - 2), (x + w + tilt - 6, y + 10),
                  (x - w - 4, y + 12)], SHOE2, amp=2.0, alpha=236)
        # 鞋口
        line(im, [(x - w + 8, y - h + 2), (x + w - 12, y - h - 2)], w=2.4,
             tone=(182, 160, 120), alpha=200, passes=1)
    shoe(974, 1452, 52, 30, 24)
    shoe(1086, 1456, 34, 20, 16)
    # 窗台木条
    line(im, [(880, 1470), (1272, 1462)], w=8.0, tone=(176, 156, 122), alpha=234,
         passes=2)
    return im


def fore(im):
    fill(im, [(0, 1276), (W, 1264), (W, H), (0, H)], EARTH, amp=2.8, alpha=236)
    # 篱边一丛草、一只陶罐、两块石
    for k in range(8):
        x = 96 + k * 16
        line(im, [(x, 1330), (x + R.uniform(-12, 12), 1330 - R.uniform(20, 44))],
             w=2.6, tone=(150, 158, 110), alpha=200, passes=1)
    fill(im, ell(214, 1400, 40, 46, 22), (176, 156, 116), amp=2.4, alpha=242)
    fill(im, ell(214, 1358, 26, 12, 16), (146, 128, 96), amp=2.0, alpha=220)
    line(im, [(214 - 36, 1396), (214 + 36, 1396)], w=2.4, tone=(140, 122, 90),
         alpha=180)
    for (x, y, r) in ((330, 1446, 26), (372, 1462, 18)):
        fill(im, ell(x, y, r, r * 0.66, 16), (194, 184, 160), amp=2.2, alpha=234)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = fields(im)
    im = path(im)
    im = fore(im)
    im = fence(im)
    im = room(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "殿前欢 · 省悟", "元 · 李伯瞻", [
            "去来兮，黄花烂漫满东篱。",
            "田园成趣知闲贵，",
            "今是前非。",
            "失迷途尚可追，回头易，",
            "好整理闲活计。",
            "团栾灯花，稚子山妻。",
        ], title_xy=(70, 112), ink=(46, 44, 40), sub=(104, 96, 84),
           rule=(186, 152, 92))
        return paper_tooth(im)
    return im


def sketch_from(im):
    col = scene(paper())
    mask = edge_mask(col)
    md = ImageDraw.Draw(mask)
    for box in ((0, 0, W - 1, 2), (0, H - 3, W - 1, H - 1), (0, 0, 2, H - 1),
                (W - 3, 0, W - 1, H - 1)):
        md.rectangle(box, fill=0)
    ink = Image.new("RGB", (W, H), PENCIL)
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.88)))
    d = ImageDraw.Draw(im, "RGBA")
    # 篱
    d.line([(84, 1152), (742, 1138)], fill=PENCIL + (140,), width=2)
    d.line([(84, 1214), (742, 1200)], fill=PENCIL + (140,), width=2)
    # 岔路
    d.line([(1318, 848), (1160, 900), (1040, 960), (980, 1044), (1046, 1110),
            (1142, 1136), (1216, 1178)], fill=PENCIL + (110,), width=2)
    # 屋与窗
    d.line([(860, 1560), (860, 1120), (1290, 1120), (1290, 1560)],
           fill=PENCIL + (150,), width=2)
    d.line([(898, 1428), (898, 1176), (1252, 1176), (1252, 1428)],
           fill=PENCIL + (130,), width=2)
    d.ellipse([1046, 1334, 1106, 1400], outline=PENCIL + (120,), width=2)
    for _ in range(18):
        x, y = R.uniform(20, 760), R.uniform(1240, 1320)
        line(im, [(x, y), (x + 28, y + 3)], w=1.4, tone=(118, 124, 138),
             alpha=50, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第074课-素描.png"),
                        ("color", "第074课-上色.png"),
                        ("final", "第074课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
