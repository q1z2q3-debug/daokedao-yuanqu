# -*- coding: utf-8 -*-
"""元曲主图 045 蟾宫曲·怀古（阿鲁威）

一图一面目：曲里点名三样东西，就画三样实物，排成一线——
左边一张矮案，案上横搁一柄长槊、一只倾倒的酒器（横槊、酾酒）；
正中一只三足铜鼎，三足分指三方（鼎足三分）；
鼎后一面大旗斜着展开，旗面翻卷、边角被风撕开（紫盖黄旗、赤壁东风）。
右边地上八小堆石子围成一圈，中间一堆作阵心（八阵图）。
旗上、鼎上、案上都不写字，只靠器物说话。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260210)
SKY = (240, 232, 212)
FAR = (198, 192, 170)
GROUND = (216, 202, 176)
GRND = (172, 158, 134)
SAND = (198, 180, 148)
BRONZE = (150, 128, 86)
BRONZE2 = (104, 88, 60)
BRONZE3 = (186, 164, 118)
WOOD = (146, 112, 78)
WOOD2 = (108, 82, 56)
FLAG = (176, 108, 82)
FLAG2 = (146, 84, 62)
POLE = (112, 90, 66)
STONE = (150, 142, 122)
STONE2 = (196, 188, 166)
WATER = (170, 196, 198)
GRASS = (150, 158, 124)
GY = 1246


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    fill(im, [(0, 852), (200, 812), (430, 848), (672, 800), (920, 842),
              (1150, 806), (1328, 836), (1328, 880), (0, 880)], FAR, amp=2.4,
         alpha=168)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12,
         alpha=246)
    line(im, [(0, GY), (W, GY + 10)], w=2.6, tone=GRND, alpha=168)
    # 地上一片薄沙痕
    fill(im, [(120, GY + 40), (520, GY + 26), (900, GY + 52), (1240, GY + 34),
              (1240, GY + 150), (120, GY + 162)], SAND, amp=2.6, alpha=150)
    return im


def flag(im):
    """大旗：杆斜着插地，旗面翻两道折，边角被风撕开。"""
    base = (1088, GY + 40)
    top = (1024, 690)
    line(im, [base, top], w=7.0, tone=POLE, alpha=236)
    line(im, [(top[0] - 4, top[1]), (top[0] + 4, top[1] - 14)], w=4.0, tone=POLE,
         alpha=226)
    # 旗面：右展，上下缘都带风褶
    up = [(1034, 706), (1160, 726), (1272, 748)]
    dn = [(1268, 1108), (1160, 1052), (1080, 1002)]
    body = up + dn
    fill(im, body, FLAG, amp=3.0, grain=0.12, alpha=244)
    line(im, body + [body[0]], w=3.4, tone=FLAG2, alpha=206)
    # 两道折：左边暗、右边亮
    fill(im, [(1034, 706), (1186, 742), (1194, 1062), (1078, 1000)], FLAG2,
         amp=2.6, alpha=170)
    fill(im, [(1186, 742), (1288, 748), (1284, 1064), (1194, 1062)],
         (208, 150, 120), amp=2.4, alpha=150)
    # 撕开的口子
    for (x0, y0, x1, y1) in ((1292, 792, 1216, 818), (1288, 892, 1224, 906),
                             (1284, 998, 1226, 990)):
        line(im, [(x0, y0), (x1, y1)], w=2.6, tone=(244, 236, 216), alpha=170,
             passes=1)
    # 风：三道短线掠过旗面
    for k in range(3):
        yy = 830 + k * 74
        line(im, [(1204, yy), (1306 - k * 8, yy - 26)], w=3.0,
             tone=(246, 240, 224), alpha=140, passes=1)
    return im


def table(im):
    """左边矮案：横槊 + 倒了的酒器。"""
    x0, y0 = 116, GY + 20
    fill(im, [(x0, y0), (x0 + 420, y0), (x0 + 420, y0 - 30), (x0, y0 - 30)], WOOD,
         amp=2.4, alpha=244)
    for lx in (x0 + 34, x0 + 364):
        fill(im, [(lx, y0), (lx + 26, y0), (lx + 22, y0 + 140), (lx + 2, y0 + 140)],
             WOOD2, amp=2.2, alpha=240)
    line(im, [(x0, y0), (x0 + 420, y0)], w=2.8, tone=WOOD2, alpha=190)
    # 长槊：横搁，头在左，杆尾搭出案外
    line(im, [(x0 + 8, y0 - 56), (x0 + 432, y0 - 40)], w=7.0, tone=(126, 100, 72),
         alpha=238)
    # 槊头
    fill(im, [(x0 + 4, y0 - 64), (x0 - 62, y0 - 96), (x0 - 10, y0 - 42)],
         (178, 178, 170), amp=2.0, alpha=244)
    line(im, [(x0 + 4, y0 - 64), (x0 - 62, y0 - 96), (x0 - 10, y0 - 42),
              (x0 + 4, y0 - 64)], w=2.6, tone=(120, 120, 114), alpha=200)
    fill(im, [(x0 + 2, y0 - 70), (x0 + 20, y0 - 64), (x0 + 18, y0 - 34)],
         (150, 130, 96), amp=1.8, alpha=240)
    # 槊红缨一绺
    line(im, [(x0 + 16, y0 - 62), (x0 + 30, y0 - 96), (x0 + 44, y0 - 118)], w=4.0,
         tone=(178, 78, 66), alpha=226, passes=1)
    # 倒了的酒器：口朝案面，酒洒出一小滩
    cx, cy = x0 + 292, y0 - 36
    fill(im, ell(cx, cy, 56, 42, 18, squash_bottom=0.9), (168, 166, 150), amp=2.0,
         alpha=244)
    fill(im, [(cx + 34, cy - 18), (cx + 96, cy - 10), (cx + 60, cy + 18),
              (cx + 32, cy + 14)], (154, 152, 136), amp=2.0, alpha=240)
    fill(im, ell(cx + 86, cy - 2, 16, 12, 12), (88, 80, 64), amp=1.8, alpha=240)
    fill(im, [(cx + 96, cy - 6), (cx + 196, cy + 6), (cx + 186, cy + 30),
              (cx + 92, cy + 20)], (228, 216, 190), amp=2.2, alpha=226)
    line(im, [(cx + 96, cy - 6), (cx + 196, cy + 6)], w=2.2, tone=(180, 168, 142),
         alpha=190)
    return im


def ding(im):
    """三足鼎：腹、口沿、两耳、三足分指三方，腹上一圈云雷纹。"""
    cx, base = 726, GY + 210
    top = 916
    body = [(cx - 176, top + 96), (cx - 190, top + 300), (cx - 146, top + 412),
            (cx + 146, top + 412), (cx + 190, top + 300), (cx + 176, top + 96)]
    fill(im, body + [body[0]], BRONZE, amp=3.0, grain=0.14, alpha=246)
    line(im, body + [body[0]], w=3.4, tone=BRONZE2, alpha=210)
    # 口沿
    fill(im, [(cx - 186, top + 84), (cx + 186, top + 84), (cx + 186, top + 118),
              (cx - 186, top + 118)], BRONZE3, amp=2.4, alpha=246)
    line(im, [(cx - 186, top + 84), (cx + 186, top + 84)], w=3.0, tone=BRONZE2,
         alpha=200)
    line(im, [(cx - 186, top + 118), (cx + 186, top + 118)], w=3.0, tone=BRONZE2,
         alpha=210)
    # 两耳
    for sx in (-1, 1):
        line(im, [(cx + sx * 156, top + 86), (cx + sx * 168, top + 24),
                  (cx + sx * 96, top + 20), (cx + sx * 92, top + 82)], w=6.0,
             tone=BRONZE2, alpha=232)
    # 腹上云雷纹：一圈窄带，回形折线
    for k in range(6):
        xx = cx - 150 + k * 60
        pts = [(xx, top + 320), (xx, top + 366), (xx + 42, top + 366),
               (xx + 42, top + 334), (xx + 18, top + 334), (xx + 18, top + 350)]
        line(im, pts, w=3.0, tone=BRONZE3, alpha=200, passes=1)
    # 三足：中前一足、左右各一足
    hip, fy = top + 404, base
    for (hx, lx) in ((cx, cx - 6), (cx - 138, cx - 214), (cx + 138, cx + 214)):
        fill(im, [(hx - 36, hip), (hx + 36, hip), (lx + 30, fy), (lx - 26, fy)],
             BRONZE2, amp=2.6, alpha=242)
        line(im, [(lx - 26, fy), (hx - 36, hip), (hx + 36, hip), (lx + 30, fy)],
             w=3.0, tone=(74, 62, 42), alpha=190)
        fill(im, [(lx - 34, fy - 10), (lx + 38, fy - 10), (lx + 32, fy + 16),
                  (lx - 28, fy + 16)], (88, 74, 52), amp=2.2, alpha=236)
    return im


def bazhen(im):
    """八阵图：八小堆石子围成一圈，中间一堆作阵心。"""
    cx, cy = 1062, GY + 322
    rx, ry = 170, 66
    for k in range(8):
        a = math.radians(22.5 + k * 45)
        px, py = cx + rx * math.cos(a), cy + ry * math.sin(a)
        for m in range(3):
            fill(im, ell(px + R.uniform(-14, 14), py + R.uniform(-7, 7),
                         R.uniform(20, 28), R.uniform(14, 20), 14), STONE, amp=2.0,
                 alpha=246)
    for m in range(5):
        fill(im, ell(cx + R.uniform(-20, 20), cy + R.uniform(-11, 11),
                     R.uniform(18, 28), R.uniform(13, 19), 14), STONE2, amp=2.0,
             alpha=244)
    # 阵线：八条淡淡的引线，把石子串起来
    for k in range(8):
        a = math.radians(22.5 + k * 45)
        line(im, [(cx, cy), (cx + rx * math.cos(a), cy + ry * math.sin(a))], w=2.0,
             tone=(188, 176, 150), alpha=130, passes=1)
    return im


def ground_detail(im):
    for (gx, gy) in ((96, 1520), (300, 1650), (520, 1560), (880, 1620),
                     (1180, 1540), (1240, 1690)):
        for k in range(4):
            dx = R.uniform(-14, 14)
            line(im, [(gx + dx, gy), (gx + dx * 1.5, gy - R.uniform(16, 34))], w=2.0,
                 tone=GRASS, alpha=186, passes=1)
    for (sx, sy, r) in ((450, 1700, 16), (960, 1710, 20), (150, 1690, 12)):
        fill(im, ell(sx, sy, r, r * 0.7, 14), (176, 168, 148), amp=1.8, alpha=230)
    return im


def scene(im, final=False):
    im = bg(im)
    im = flag(im)
    im = table(im)
    im = ding(im)
    im = bazhen(im)
    im = ground_detail(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "蟾宫曲 · 怀古", "元 · 阿鲁威", [
            "问人间谁是英雄？",
            "有酾酒临江，横槊曹公。",
            "紫盖黄旗，多应借得，赤壁东风。",
            "更惊起南阳卧龙，便成名八阵图中。",
            "鼎足三分，一分西蜀，一分江东。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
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
    for pts in [[(0, GY), (1328, GY + 8)],
                [(812, 700), (742, GY + 60)],
                [(664, 942), (664, 1374)]]:
        d.line(pts, fill=PENCIL + (32,), width=1)
    for _ in range(46):
        x, y = R.uniform(420, 920), R.uniform(1400, 1720)
        line(im, [(x, y), (x + 26, y + 5)], w=1.4, tone=(118, 124, 138),
             alpha=76, passes=1, jit=1)
    for _ in range(26):
        x, y = R.uniform(40, 1290), R.uniform(1258, 1300)
        line(im, [(x, y), (x + 26, y + 4)], w=1.3, tone=(118, 124, 138),
             alpha=52, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第045课-素描.png"),
                        ("color", "第045课-上色.png"),
                        ("final", "第045课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
