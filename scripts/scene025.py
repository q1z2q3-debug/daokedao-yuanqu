# -*- coding: utf-8 -*-
"""元曲主图 025 水仙子·田家（贯云石）

一图一面目：三间茅屋一字排开，屋脊后一道溪水露出头来；
中间那间的门开着，门洞里只看得见一痕远山，山在门外；
门前左一株山桃、右一株野杏，开得满满；
石头桌上倒扣一只喝干的瓦盆，旁边两只粗碗，碗还斜着，像刚传过。
全画只添桃粉、杏白、瓦赭三处颜色。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261225)
SKY = (234, 226, 206)
HILL = (190, 196, 188)
HILLD = (158, 164, 156)
WATER = (186, 200, 194)
WATERD = (148, 164, 158)
STRAW = (206, 186, 142)
STRAWD = (172, 152, 112)
WALL = (226, 214, 186)
WALLD = (194, 180, 150)
GROUND = (220, 206, 174)
GROUNDD = (190, 174, 142)
WOOD = (132, 108, 84)
WOADD = (104, 84, 64)
PEACH = (232, 176, 168)
PEACHD = (204, 146, 140)
APRICOT = (240, 230, 214)
APRICOTD = (212, 200, 180)
TILE = (196, 178, 138)
TILED = (166, 148, 110)
POT = (180, 148, 116)
POTD = (148, 118, 90)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.4, grain=0.12, alpha=248)
    # 远山：只在上半，后面被屋脊挡住
    fill(im, [(0, 560), (250, 478), (560, 512), (860, 452), (1120, 520),
              (W, 486), (W, 700), (0, 700)], HILL, amp=4.4, grain=0.1, alpha=244)
    line(im, [(0, 560), (250, 478), (560, 512), (860, 452), (1120, 520), (W, 486)],
         w=2.4, tone=HILLD, alpha=190)
    # 院后溪流：屋脊后一条横带
    fill(im, [(0, 690), (W, 702), (W, 820), (0, 806)], WATER, amp=3.2, grain=0.1,
         alpha=246)
    line(im, [(0, 690), (W, 702)], w=2.2, tone=WATERD, alpha=180)
    line(im, [(0, 806), (W, 820)], w=2.2, tone=WATERD, alpha=170)
    for k in range(5):
        x = 120 + k * 260
        line(im, [(x, 742 + R.uniform(-6, 6)), (x + 150, 748 + R.uniform(-6, 6))],
             w=1.6, tone=WATERD, alpha=110, passes=1)
    # 地
    fill(im, [(0, 1180), (W, 1200), (W, H), (0, H)], GROUND, amp=3.6, grain=0.12,
         alpha=248)
    line(im, [(0, 1180), (W, 1200)], w=2.6, tone=GROUNDD, alpha=180)
    return im


def house(im):
    """三间茅屋：中间一间开门，门洞里见山。"""
    # 三间的墙
    for k, (x0, x1) in enumerate(((104, 528), (508, 872), (852, 1232))):
        top = (932, 920, 936)[k]
        fill(im, [(x0, top), (x1, top), (x1, 1212), (x0, 1216)], WALL, amp=3.0,
             grain=0.12, alpha=250)
        line(im, [(x0, top), (x1, top)], w=2.4, tone=WALLD, alpha=190)
    # 屋顶：三块人字茅草，中间最高
    roofs = (((96, 936), (320, 762), (552, 936)), ((496, 926), (690, 746), (890, 926)),
             ((832, 942), (1040, 772), (1236, 942)))
    for (a, b, c) in roofs:
        fill(im, [a, b, c], TILE, amp=3.2, grain=0.14, alpha=250)
        line(im, [a, b, c, a], w=2.8, tone=TILED, alpha=210)
        # 茅草束：自脊向檐的短道
        for k in range(9):
            t = k / 8.0
            px = b[0] + (a[0] - b[0]) * t * 0.94
            py = b[1] + (a[1] - b[1]) * t * 0.94
            px2 = b[0] + (c[0] - b[0]) * t * 0.94
            py2 = b[1] + (c[1] - b[1]) * t * 0.94
            line(im, [(b[0], b[1] + 6), ((px + px2) / 2, (py + py2) / 2)], w=1.5,
                 tone=TILED, alpha=95, passes=1)
        # 檐口一排茅草头
        for k in range(14):
            t = k / 13.0
            x = a[0] + (c[0] - a[0]) * t
            line(im, [(x, a[1] + (b[1] - a[1]) * 0.02), (x + R.uniform(-6, 6), a[1] - 16)],
                 w=1.6, tone=TILED, alpha=120, passes=1)
    for x in (520, 862):
        line(im, [(x, 942), (x + 2, 1212)], w=2.0, tone=WALLD, alpha=170, passes=1)
    # 中间开门：门洞里先铺远山，再画门框
    door = [(628, 1210), (628, 1004), (694, 980), (760, 1004), (760, 1210)]
    fill(im, door, (198, 186, 158), amp=2.4, alpha=252)
    # 门洞里的山：两道小脊，淡
    fill(im, [(628, 1118), (660, 1074), (700, 1098), (732, 1066), (760, 1090),
              (760, 1136), (628, 1136)], (206, 212, 204), amp=2.6, alpha=246)
    # 门里的地：屋外看进去的一线亮
    fill(im, [(636, 1150), (754, 1150), (748, 1206), (642, 1206)], (214, 202, 174),
         amp=2.2, alpha=240)
    line(im, [(628, 1118), (660, 1074), (700, 1098), (732, 1066), (760, 1090)],
         w=2.0, tone=(166, 174, 166), alpha=180)
    line(im, [(628, 1096), (628, 1004), (694, 980), (760, 1004), (760, 1096)],
         w=2.6, tone=WOADD, alpha=210)
    # 两侧的小窗
    for x in (300, 990):
        fill(im, [(x, 1050), (x + 116, 1042), (x + 116, 1122), (x, 1130)],
             (176, 156, 120), amp=2.2, alpha=246)
        for k in range(3):
            line(im, [(x, 1074 + k * 20), (x + 116, 1066 + k * 20)], w=1.4,
                 tone=WOADD, alpha=150, passes=1)
        line(im, [(x, 1050), (x + 116, 1042)], w=1.8, tone=WOADD, alpha=170)
    # 台阶一块
    fill(im, [(606, 1214), (782, 1212), (796, 1264), (592, 1266)], (198, 186, 156),
         amp=2.6, alpha=246)
    line(im, [(606, 1214), (782, 1212)], w=2.0, tone=GROUNDD, alpha=170)
    return im


def peach(im):
    """左前一株山桃：粉花满枝。"""
    trunk = [(214, 1256), (190, 1120), (206, 1020)]
    branch(im, trunk, 12, 5, WOADD, alpha=240)
    arms = [((204, 1030), (120, 940), (58, 900)),
            ((206, 1050), (250, 950), (330, 916)),
            ((202, 1096), (140, 1046), (96, 1040))]
    for pts in arms:
        branch(im, pts, 7, 3, WOADD, alpha=230)
        for k in range(5):
            t = (k + 1) / 6.0
            x = pts[0][0] + (pts[-1][0] - pts[0][0]) * t
            y = pts[0][1] + (pts[-1][1] - pts[0][1]) * t + math.sin(t * 3) * 8
            for dx, dy in ((0, 0), (14, 8), (-10, 10), (6, -12)):
                dab(im, [(x + dx, y + dy)], PEACH, r=13, n=6, alpha=232)
                dab(im, [(x + dx + 3, y + dy + 2)], (246, 206, 200), r=6, n=3,
                    alpha=190)
            dab(im, [(x, y)], PEACHD, r=4, n=2, alpha=150)
    return im


def apricot(im):
    """右前一株野杏：白花疏疏。"""
    trunk = [(1128, 1262), (1142, 1128), (1128, 1034)]
    branch(im, trunk, 11, 5, WOADD, alpha=240)
    arms = [((1130, 1046), (1216, 966), (1270, 920)),
            ((1128, 1070), (1046, 986), (1000, 952)),
            ((1136, 1104), (1210, 1064), (1248, 1090))]
    for pts in arms:
        branch(im, pts, 6, 3, WOADD, alpha=225)
        for k in range(6):
            t = (k + 1) / 7.0
            x = pts[0][0] + (pts[-1][0] - pts[0][0]) * t
            y = pts[0][1] + (pts[-1][1] - pts[0][1]) * t + math.sin(t * 3.4) * 6
            for dx, dy in ((0, 0), (-13, 8), (12, 9)):
                dab(im, [(x + dx, y + dy)], APRICOT, r=11, n=5, alpha=238)
                dab(im, [(x + dx, y + dy)], (236, 226, 196), r=5, n=3, alpha=150)
    return im


def table(im):
    """石头桌：倒扣一只喝干的瓦盆，旁边两只粗碗斜着。"""
    body = [(556, 1424), (778, 1412), (806, 1520), (534, 1534)]
    fill(im, body, (190, 188, 176), amp=2.6, grain=0.1, alpha=250)
    fill(im, [(560, 1426), (774, 1414), (782, 1444), (550, 1456)], (206, 204, 192),
         amp=2.2, alpha=246)
    line(im, body + [(556, 1424)], w=2.2, tone=(154, 152, 142), alpha=190)
    # 倒扣的瓦盆：盖在桌上
    pot = [(596, 1434), (612, 1376), (664, 1358), (716, 1376), (728, 1434)]
    fill(im, pot, POT, amp=2.6, grain=0.12, alpha=250)
    line(im, pot + [(600, 1432)], w=2.2, tone=POTD, alpha=200)
    line(im, [(608, 1424), (718, 1424)], w=2.0, tone=POTD, alpha=170, passes=1)
    line(im, [(642, 1360), (664, 1350)], w=2.4, tone=POTD, alpha=190, passes=1)
    # 两只粗碗：一只立着、一只侧倒
    bowl = [(740, 1432), (800, 1428), (790, 1456), (748, 1458)]
    fill(im, bowl, (196, 168, 134), amp=2.0, alpha=250)
    line(im, bowl + [(740, 1432)], w=1.8, tone=POTD, alpha=190)
    lay = [(620, 1474), (686, 1470), (690, 1490), (622, 1494)]
    fill(im, lay, (188, 160, 128), amp=2.0, alpha=250)
    line(im, [(640, 1480), (668, 1478)], w=1.6, tone=POTD, alpha=170, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = house(im)
    im = peach(im)
    im = apricot(im)
    im = table(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (246, 240, 222))
    return Image.composite(im, ink, mask)


def paper_tooth(im):
    n = Image.effect_noise((W, H), 10)
    return ImageChops.add(im, Image.merge("RGB", [n.point(lambda v: int(v * 0.022))] * 3))


def sketch_from(im):
    mask = edge_mask(scene(paper()))
    md = ImageDraw.Draw(mask)
    for box in ((0, 0, W - 1, 2), (0, H - 3, W - 1, H - 1),
                (0, 0, 2, H - 1), (W - 3, 0, W - 1, H - 1)):
        md.rectangle(list(box), fill=0)
    return Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                           mask.point(lambda v: int(v * 0.82)))


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "水仙子 · 田家", "元 · 贯云石", [
            "绿阴茅屋两三间，院后溪流门外山。",
            "山桃野杏开无限，怕春光虚过眼，",
            "得浮生半日清闲。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第025课-素描.png"),
                        ("color", "第025课-上色.png"),
                        ("final", "第025课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
