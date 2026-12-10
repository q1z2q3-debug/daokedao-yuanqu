# -*- coding: utf-8 -*-
"""元曲主图 075 殿前欢·闲居（赵显宏，四支取第三支）

一图一面目：一张石台，台上四件。
右：两株老松（林泉疏散）；松顶一只玄鹤立石，长颈伸出去唳（瞻天表玄鹤唳）。
中：一道细泉从左坡斜下（林泉）。
石台（中下偏右）：一瓯茶、一只药罐、一张琴、一副棋枰（茶药琴棋）。
左中：一截横枝探入，枝上一只鸟影（听春深杜宇啼）。
下：一片暖沙，两只鸳鸯并头卧着（看沙暖鸳鸯睡）。
左下：一叠诗稿压着砚，一只酒壶（有诗有酒）；门闩横在门框上，门关着（无是无非）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261218)
SKY = (234, 231, 217)
HILL = (170, 173, 158)
HILL2 = (150, 155, 144)
PINE = (124, 146, 108)
PINE2 = (100, 122, 90)
TRUNK = (110, 92, 70)
ROCK = (176, 172, 156)
CRANE = (238, 238, 230)
CRANE2 = (196, 196, 188)
RED = (198, 92, 66)
STONE = (196, 188, 168)
STONE2 = (172, 162, 140)
TEA = (206, 218, 214)
HERB = (176, 150, 108)
QIN = (128, 100, 70)
QIN2 = (98, 74, 52)
BOARD = (198, 178, 132)
BS = (58, 54, 48)
WS = (238, 234, 222)
SAND = (210, 194, 156)
BIRD = (86, 82, 78)
PAPER2 = (232, 226, 208)
JAR = (178, 160, 126)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def hills(im):
    pts = [(0, 880)]
    for x in range(0, W + 1, 50):
        y = 812 + 64 * math.sin(x / 280.0 + 1.3) + 26 * math.sin(x / 112.0)
        pts.append((x, y))
    pts += [(W, 884), (0, 884)]
    fill(im, pts, HILL, amp=3.2, alpha=196)
    pts2 = [(0, 906)]
    for x in range(0, W + 1, 50):
        y = 872 + 34 * math.sin(x / 320.0 + 2.6)
        pts2.append((x, y))
    pts2 += [(W, 910), (0, 910)]
    fill(im, pts2, HILL2, amp=2.6, alpha=204)
    return im


def pines(im):
    """两株老松：粗干、斜枝、成团松针。"""
    for (x, h) in ((1096, 430), (1246, 350)):
        # 干
        fill(im, [(x - 18, 1210), (x - 10, 1210 - h * 0.55), (x + 10, 1210 - h),
                  (x + 20, 1210 - h * 0.52), (x + 8, 1210)], TRUNK, amp=2.2,
             alpha=248)
        # 斜枝三道
        for k in range(3):
            yy = 1210 - h * (0.5 + k * 0.16)
            branch(im, [(x, yy), (x + 56, yy - 26), (x + 104, yy - 30)], 9, 3,
                   TRUNK)
        # 松针团：每团一簇放射针
        for (cx, cy, r) in ((x - 52, 1210 - h + 22, 62), (x + 46, 1210 - h + 6, 66),
                            (x + 104, 1210 - h + 36, 58), (x - 12, 1210 - h * 0.76, 68),
                            (x + 88, 1210 - h * 0.84, 60), (x - 78, 1210 - h * 0.82, 54)):
            for j in range(40):
                a = R.uniform(-3.05, -0.1)
                L = r * R.uniform(0.7, 1.0)
                line(im, [(cx, cy), (cx + L * math.cos(a), cy + L * math.sin(a))],
                     w=2.0, tone=PINE if j % 3 else PINE2, alpha=222, passes=1)
            fill(im, ell(cx, cy, r * 0.34, r * 0.28, 12), (138, 158, 112), amp=2.0,
                 alpha=180)
    return im


def crane(im):
    """玄鹤：立在松顶石上，长颈伸出唳。"""
    bx, by = 1192, 800
    fill(im, [(bx - 52, 772), (bx - 40, 736), (bx + 46, 732), (bx + 56, 772)],
         ROCK, amp=2.2, alpha=236)
    # 身
    fill(im, ell(bx, by, 42, 26, 22), CRANE, amp=2.2, alpha=246)
    # 尾
    line(im, [(bx + 38, by + 2), (bx + 74, by - 8), (bx + 70, by + 14)], w=5.0,
         tone=CRANE2, alpha=220)
    # 颈：两折向上
    line(im, [(bx - 22, by - 12), (bx - 44, by - 58), (bx - 36, by - 96)], w=6.0,
         tone=CRANE, alpha=246, passes=2)
    # 头与喙
    fill(im, ell(bx - 34, by - 104, 11, 9, 12), CRANE, amp=1.8, alpha=246)
    fill(im, ell(bx - 34, by - 110, 5, 5, 8), RED, amp=1.4, alpha=236)
    line(im, [(bx - 42, by - 106), (bx - 68, by - 116)], w=3.4, tone=(206, 168, 96),
         alpha=224)
    # 腿
    for dx in (-8, 10):
        line(im, [(bx + dx, by + 20), (bx + dx - 4, by + 58)], w=2.6, tone=CRANE2,
             alpha=214)
    return im


def spring(im):
    """一道细泉从左坡斜下。"""
    pts = [(96, 902), (200, 1040), (330, 1130), (470, 1186), (620, 1230)]
    line(im, pts, w=13, tone=(212, 220, 218), alpha=196, passes=1)
    line(im, pts, w=4.0, tone=(236, 242, 240), alpha=210, passes=1)
    for k in range(9):
        t = k / 8.0
        x = 96 + (620 - 96) * t
        y = 902 + (1230 - 902) * t
        line(im, [(x - 14, y + 6), (x + 12, y + 2)], w=2.0, tone=(244, 248, 246),
             alpha=170, passes=1)
    # 泉脚一汪
    fill(im, ell(660, 1252, 92, 30, 22), (200, 214, 212), amp=2.2, alpha=210)
    return im


def table(im):
    """石桌：一台面、两石腿；台上一瓯茶、一只药罐、一张琴、一副棋枰。"""
    x0, x1, top, base = 806, 1236, 1212, 1300
    for lx in (x0 + 40, x1 - 96):
        fill(im, [(lx, 1352), (lx + 6, base - 6), (lx + 52, base - 6), (lx + 56, 1352)],
             STONE2, amp=2.4, alpha=238)
    fill(im, [(x0, base), (x0 + 6, top), (x1 - 6, top), (x1, base)], STONE,
         amp=2.6, alpha=250)
    fill(im, [(x0 + 6, top), (x1 - 6, top), (x1 - 12, top + 18), (x0 + 12, top + 18)],
         STONE2, amp=2.0, alpha=228)
    # 茶瓯
    cx, cy = 866, 1212
    fill(im, [(cx - 26, cy), (cx - 20, cy - 30), (cx + 20, cy - 30), (cx + 26, cy)],
         TEA, amp=2.0, alpha=248)
    fill(im, ell(cx, cy - 30, 22, 10, 14), (172, 194, 190), amp=1.8, alpha=236)
    fill(im, ell(cx - 5, cy - 29, 7, 4, 8), (242, 248, 246), amp=1.2, alpha=214)
    # 药罐 + 一束药草
    jx, jy = 940, 1212
    fill(im, ell(jx, jy - 20, 26, 30, 20), HERB, amp=2.2, alpha=246)
    fill(im, ell(jx, jy - 50, 12, 7, 12), (138, 116, 82), amp=1.8, alpha=232)
    for k in range(3):
        line(im, [(jx - 5 + k * 5, jy - 52), (jx - 16 + k * 13, jy - 88)], w=2.6,
             tone=(146, 158, 106), alpha=204, passes=1)
    # 琴：横搁，岳山、七弦、两雁足
    qx0, qx1, qy = 1006, 1204, 1196
    fill(im, [(qx0, qy), (qx1, qy - 6), (qx1, qy + 26), (qx0, qy + 32)], QIN,
         amp=2.2, alpha=250)
    line(im, [(qx0, qy), (qx1, qy - 6)], w=4.0, tone=QIN2, alpha=232)
    for k in range(7):
        yy = qy + 3 + k * 3.2
        line(im, [(qx0 + 8, yy), (qx1 - 6, yy - 6)], w=1.2, tone=(226, 212, 182),
             alpha=184, passes=1)
    for dx in (26, 84):
        line(im, [(qx0 + dx, qy + 28), (qx0 + dx, qy + 10)], w=3.0, tone=QIN2,
             alpha=204)
    # 棋枰：方盘五子
    bx, by = 1180, 1212
    fill(im, [(bx - 48, by), (bx - 38, by - 30), (bx + 38, by - 34), (bx + 48, by)],
         BOARD, amp=2.2, alpha=248)
    fill(im, [(bx - 42, by - 4), (bx - 36, by - 28), (bx + 34, by - 32),
              (bx + 40, by - 6)], (222, 204, 160), amp=2.0, alpha=240)
    for k in range(4):
        line(im, [(bx - 32 + k * 20, by - 30), (bx - 28 + k * 20, by - 6)], w=1.4,
             tone=(162, 144, 108), alpha=156, passes=1)
    for k in range(3):
        line(im, [(bx - 38, by - 24 + k * 12), (bx + 36, by - 26 + k * 12)], w=1.4,
             tone=(162, 144, 108), alpha=156, passes=1)
    for (dx, dy, dark) in ((-16, -18, 1), (2, -12, 0), (16, -20, 1), (-6, -2, 0)):
        fill(im, ell(bx + dx, by + dy, 6.0, 6.0, 10), BS if dark else WS, amp=1.6,
             alpha=248)
    return im


def bough(im):
    """左中一截横枝，枝上一只鸟影（杜宇）。"""
    pts = [(0, 596), (78, 606), (150, 632), (204, 664)]
    branch(im, pts, 13, 4, (118, 96, 70))
    for k in range(2):
        line(im, [(150, 632), (196, 606)], w=4.0, tone=(118, 96, 70), alpha=210)
    for k in range(6):
        x = 20 + k * 32
        fill(im, ell(x, 596 - R.uniform(6, 16), 14, 9, 12), (156, 166, 118),
             amp=2.0, alpha=214)
    # 鸟：剪影，头偏、尾斜
    bx, by = 176, 620
    fill(im, ell(bx, by, 20, 13, 16), BIRD, amp=1.8, alpha=240)
    fill(im, ell(bx + 18, by - 10, 8, 7, 10), BIRD, amp=1.6, alpha=240)
    line(im, [(bx + 24, by - 11), (bx + 36, by - 14)], w=2.6, tone=(190, 152, 90),
         alpha=210)
    line(im, [(bx - 18, by + 4), (bx - 46, by + 16)], w=3.0, tone=BIRD, alpha=220)
    return im


def swans(im):
    """暖沙上一对鸳鸯并头卧着。"""
    top = [(0, 1356)]
    for x in range(0, 780, 40):
        top.append((x, 1350 + int(10 * math.sin(x / 160.0 + 1.2))))
    fill(im, top + [(780, 1500), (0, 1504)], SAND, amp=2.6, alpha=244)
    for k in range(3):
        line(im, [(8, 1398 + k * 26), (760, 1394 + k * 26)], w=1.8,
             tone=(196, 178, 140), alpha=132, passes=1)

    def duck(cx, cy, s, face, male):
        body = (206, 146, 96) if male else (188, 172, 146)
        # 身：卧姿，加一道外廓线
        ring = ell(cx, cy, 52 * s, 30 * s, 24)
        fill(im, ring, body, amp=2.2, alpha=248)
        line(im, ring + [ring[0]], w=2.4, tone=(130, 96, 68), alpha=210, passes=1)
        fill(im, ell(cx - 16 * s, cy - 6 * s, 26 * s, 17 * s, 14),
             (222, 172, 122) if male else (204, 190, 164), amp=1.8, alpha=230)
        # 翅线
        line(im, [(cx - 30 * s, cy - 4 * s), (cx + 8 * s, cy - 14 * s)], w=2.6,
             tone=(160, 116, 78), alpha=190, passes=1)
        # 颈与头
        hx, hy = cx + face * 44 * s, cy - 26 * s
        line(im, [(cx + face * 30 * s, cy - 8 * s), (hx, hy)], w=9.5 * s,
             tone=body, alpha=244, passes=2)
        fill(im, ell(hx, hy, 18 * s, 17 * s, 14), (176, 124, 90) if male else (176, 164, 140),
             amp=1.8, alpha=246)
        # 白眉（雄）
        if male:
            line(im, [(hx - face * 4 * s, hy - 8 * s), (hx + face * 8 * s, hy - 6 * s)],
                 w=3.4, tone=(246, 244, 232), alpha=240, passes=1)
        # 喙
        line(im, [(hx + face * 10 * s, hy + 1), (hx + face * 24 * s, hy + 3)],
             w=3.0, tone=(208, 96, 62), alpha=236)
        # 尾
        for j in range(3):
            line(im, [(cx - 44 * s, cy + 2 * s), (cx - 82 * s, cy - 4 * s + j * 7)],
                 w=3.4, tone=(160, 120, 84), alpha=220, passes=1)

    duck(286, 1412, 1.06, 1, True)
    duck(414, 1420, 0.98, -1, False)
    return im


def corner(im):
    """左下：一叠诗稿、一只酒壶；门框与门闩。"""
    # 门闩：一截木闩横搁在纸边（无是无非，门关着）
    fill(im, [(96, 1524), (318, 1512), (320, 1544), (98, 1556)], (166, 146, 112),
         amp=2.2, alpha=238)
    line(im, [(104, 1530), (312, 1518)], w=2.0, tone=(136, 116, 90), alpha=190,
         passes=1)
    # 诗稿：一叠纸，上面一张翻起
    for k in range(4):
        x = 300 + k * 5
        y = 1560 + k * 8
        fill(im, [(x, y), (x + 128, y - 10), (x + 134, y + 66), (x + 4, y + 78)],
             PAPER2 if k % 2 else (222, 216, 198), amp=2.0, alpha=240)
    fill(im, [(318, 1500), (430, 1490), (436, 1550), (322, 1562)], PAPER2,
         amp=2.0, alpha=244)
    for k in range(5):
        line(im, [(330, 1508 + k * 9), (424, 1500 + k * 9)], w=1.4,
             tone=(150, 146, 132), alpha=130, passes=1)
    # 酒壶：圆肚、细颈、提梁
    jx, jy = 528, 1600
    fill(im, ell(jx, jy, 46, 50, 22), JAR, amp=2.4, alpha=246)
    fill(im, [(jx - 12, jy - 50), (jx - 10, jy - 72), (jx + 10, jy - 72),
              (jx + 12, jy - 50)], JAR, amp=2.0, alpha=240)
    line(im, [(jx - 26, jy - 62), (jx - 30, jy - 92), (jx, jy - 100), (jx + 30, jy - 92),
              (jx + 26, jy - 62)], w=4.0, tone=(130, 118, 100), alpha=214, passes=1)
    fill(im, ell(jx, jy - 74, 16, 7, 12), (120, 108, 90), amp=1.6, alpha=222)
    return im


def fore(im):
    fill(im, [(0, 1500), (W, 1492), (W, H), (0, H)], (202, 188, 158), amp=2.8,
         alpha=238)
    fill(im, [(0, 1492), (W, 1484), (W, 1512), (0, 1520)], (186, 172, 142),
         amp=2.2, alpha=200)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = fore(im)
    im = pines(im)
    im = crane(im)
    im = spring(im)
    im = swans(im)
    im = table(im)
    im = bough(im)
    im = corner(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "殿前欢 · 闲居", "元 · 赵显宏", [
            "去来兮，生平志不尚轻肥。",
            "林泉疏散无拘系，",
            "茶药琴棋。",
            "听春深杜宇啼，",
            "瞻天表玄鹤唳，",
            "看沙暖鸳鸯睡。",
            "有诗有酒，无是无非。",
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
    d.line([(690, 1370), (696, 1120), (1256, 1120), (1262, 1370)],
           fill=PENCIL + (150,), width=2)
    d.line([(1104, 1206), (1094, 990), (1110, 776)], fill=PENCIL + (140,), width=2)
    d.ellipse([1146, 716, 1230, 772], outline=PENCIL + (120,), width=2)
    d.line([(96, 902), (330, 1130), (620, 1230)], fill=PENCIL + (110,), width=2)
    d.ellipse([256, 1394, 344, 1446], outline=PENCIL + (110,), width=2)
    d.line([(300, 1560), (434, 1546), (438, 1630), (304, 1646)],
           fill=PENCIL + (110,), width=2)
    for _ in range(16):
        x, y = R.uniform(20, 720), R.uniform(1400, 1470)
        line(im, [(x, y), (x + 26, y + 3)], w=1.4, tone=(118, 124, 138),
             alpha=50, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第075课-素描.png"),
                        ("color", "第075课-上色.png"),
                        ("final", "第075课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
