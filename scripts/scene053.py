# -*- coding: utf-8 -*-
"""元曲主图 053 梧叶儿·春思（徐再思）

一图一面目：晨光斜进窗里，落在一张妆台上。镜台立着一面圆镜，镜面还照着
半片窗影（晓妆迟，人还没坐过来）。台上一只打开的妆盒，红水犀的里子看得见；
一支象牙梳、一支紫晶钗、一块青螺黛，都摆在那儿，谁也没动。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260803)
WALL = (231, 216, 200)
FLOOR = (206, 188, 168)
TABLE = (146, 110, 82)
TABLE2 = (112, 84, 62)
MET = (196, 172, 120)
MET2 = (152, 126, 82)
GLASS = (228, 232, 226)
IVORY = (240, 232, 210)
IVORY2 = (206, 194, 166)
RED = (172, 96, 88)
PURPLE = (150, 122, 176)
INKBLK = (70, 66, 70)
LIGHT = (246, 238, 214)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 1290), (W, 1306), (W, H), (0, H)], FLOOR, amp=3.0, grain=0.12,
         alpha=246)
    # 窗光斜进来的一片亮
    fill(im, [(0, 0), (250, 0), (620, 1290), (250, 1290)], LIGHT, amp=2.0, alpha=70)
    return im


def lamp_shadow(im):
    """窗格影：斜斜地落在地上与墙上。"""
    for k in range(5):
        x = 60 + k * 120
        line(im, [(x, 300), (x + 300, 1290)], w=3.0, tone=(196, 180, 158), alpha=90,
             passes=1)
    for k in range(4):
        y = 520 + k * 210
        line(im, [(0, y), (330 + k * 60, y + 120)], w=3.0, tone=(196, 180, 158),
             alpha=80, passes=1)
    return im


def table(im):
    """妆台：一台两腿，台面斜看。"""
    top = [(470, 1150), (1290, 1110), (1300, 1200), (470, 1240)]
    fill(im, top + [top[0]], TABLE, amp=2.8, alpha=246)
    fill(im, [(470, 1240), (1300, 1200), (1300, 1272), (470, 1312)], TABLE2,
         amp=2.6, alpha=240)
    for (lx, ly) in ((520, 1300), (1256, 1262)):
        fill(im, [(lx - 18, ly), (lx + 18, ly), (lx + 18, ly + 210), (lx - 18, ly + 210)],
             TABLE2, amp=2.4, alpha=238)
    return im


def mirror(im):
    """镜台：立柱 + 圆镜，镜面照出半片窗格与一角屋梁。"""
    cx, cy, r = 880, 840, 168
    # 立柱与底座
    fill(im, [(860, 1000), (900, 1000), (900, 1156), (860, 1156)], TABLE2,
         amp=2.2, alpha=240)
    fill(im, [(796, 1146), (964, 1146), (980, 1176), (780, 1176)], TABLE2,
         amp=2.2, alpha=238)
    # 镜框
    fill(im, ell(cx, cy, r + 14, r + 14, 50), MET, amp=2.4, alpha=244)
    fill(im, ell(cx, cy, r, r, 50), GLASS, amp=2.6, alpha=250)
    # 镜中影：两三道窗格线，斜的
    for k in range(3):
        x = cx - 96 + k * 84
        line(im, [(x, cy - 120), (x + 46, cy + 118)], w=3.0, tone=(196, 200, 194),
             alpha=150, passes=1)
    line(im, [(cx - 120, cy + 10), (cx + 118, cy - 16)], w=3.0, tone=(196, 200, 194),
         alpha=140, passes=1)
    # 一片高光
    fill(im, ell(cx - 62, cy - 66, 62, 40, 20), (250, 250, 244), amp=1.6, alpha=110)
    return im


def tabletop(im):
    """台上的东西：打开的妆盒、象梳、紫晶钗、青螺黛。"""
    # 妆盒：盖打开，靠后立着
    fill(im, [(600, 1112), (800, 1104), (804, 1140), (604, 1148)], RED, amp=2.2,
         alpha=244)
    fill(im, [(604, 1092), (798, 1084), (800, 1108), (606, 1116)], (150, 84, 78),
         amp=2.2, alpha=240)
    fill(im, [(604, 1146), (804, 1138), (804, 1170), (604, 1178)], (232, 206, 186),
         amp=2.2, alpha=238)
    # 立起来的盒盖：斜靠在镜座前
    fill(im, [(812, 1080), (906, 1046), (936, 1106), (846, 1146)], (150, 84, 78),
         amp=2.2, alpha=242)
    line(im, [(812, 1080), (906, 1046)], w=2.6, tone=(120, 66, 60), alpha=200)
    # 一缕香，从盒里起来，绕个弯
    for k in range(2):
        off = k * 18
        line(im, [(660 + off, 1116), (668 + off + 16, 1020), (700 + off, 940),
                  (682 + off, 860), (706 + off, 800)], w=2.2,
             tone=(206, 196, 184), alpha=110, passes=1)
    # 盒里三格：红、白、紫
    for k, col in enumerate(((196, 122, 112), (240, 232, 216), (150, 122, 176))):
        fill(im, ell(636 + k * 58, 1130, 24, 10, 14), col, amp=1.6, alpha=240)
    # 象梳：一把，齿朝下
    fill(im, [(1002, 1108), (1112, 1100), (1120, 1132), (1008, 1140)], IVORY,
         amp=2.2, alpha=246)
    for k in range(9):
        x = 1014 + k * 11
        line(im, [(x, 1134), (x + 1, 1160)], w=2.4, tone=IVORY2, alpha=200, passes=1)
    # 紫晶钗：一支横放
    line(im, [(600, 1200), (760, 1190)], w=4.0, tone=PURPLE, alpha=234, passes=1)
    fill(im, ell(612, 1201, 14, 10, 12), PURPLE, amp=1.6, alpha=236)
    fill(im, ell(770, 1188, 18, 12, 12), PURPLE, amp=1.8, alpha=238)
    # 青螺黛：一小块，一小碟
    fill(im, ell(1160, 1170, 40, 18, 20), (208, 196, 176), amp=2.0, alpha=242)
    fill(im, ell(1160, 1164, 26, 11, 16), INKBLK, amp=1.8, alpha=238)
    return im


def scene(im, final=False):
    im = bg(im)
    im = lamp_shadow(im)
    im = table(im)
    im = mirror(im)
    im = tabletop(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "梧叶儿 · 春思", "元 · 徐再思", [
            "鸦鬓春云亸，象梳秋月欹，",
            "鸾镜晓妆迟。",
            "香渍青螺黛，盒开红水犀，",
            "钗点紫玻璃：",
            "只等待风流画眉。",
        ], title_xy=(74, 112), ink=(46, 42, 40), sub=(100, 92, 84),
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
    for pts in [[(470, 1240), (1300, 1200)], [(60, 300), (360, 1290)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(26):
        x, y = R.uniform(80, 1260), R.uniform(1330, 1740)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=58, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第053课-素描.png"),
                        ("color", "第053课-上色.png"),
                        ("final", "第053课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
