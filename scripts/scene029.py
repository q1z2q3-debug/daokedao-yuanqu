# -*- coding: utf-8 -*-
"""元曲主图 029 水仙子·讥时（张鸣善）

一图一面目：墙上挂三张立轴，像三张「吹牛的画像」——
左一张画五只眼睛的鸡，中一张画两个头的蛇，右一张画三条腿的猫；
每张轴子底下都贴着一个小小的名签，名签上空着，不写一个字。
人不在，满墙都是假货。
全画只添纸的黄、轴木的褐、一点朱砂三色。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261229)
WALL = (222, 214, 196)
WALLD = (192, 182, 164)
PAPER = (238, 230, 206)
PAPERD = (210, 200, 176)
WOOD = (152, 126, 94)
WOODD = (118, 94, 70)
INKL = (74, 66, 56)
RED = (168, 76, 56)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.4, grain=0.12, alpha=248)
    # 墙脚一道
    fill(im, [(0, 1620), (W, 1644), (W, H), (0, H)], (206, 194, 172), amp=3.0,
         grain=0.12, alpha=246)
    line(im, [(0, 1620), (W, 1644)], w=2.6, tone=WALLD, alpha=180)
    return im


def axis(x0, x1, y0, y1):
    """一张立轴的骨架：天杆、地杆、画心、名签。"""
    w = x1 - x0
    # 天杆
    fill_ = [(x0 - 14, y0), (x1 + 14, y0), (x1 + 14, y0 + 26), (x0 - 14, y0 + 26)]
    fill(im_glob, fill_, WOOD, amp=2.0, alpha=248)
    line(im_glob, fill_ + [fill_[0]], w=2.0, tone=WOODD, alpha=200)
    # 画心纸
    fill(im_glob, [(x0, y0 + 26), (x1, y0 + 26), (x1, y1 - 40), (x0, y1 - 40)],
         PAPER, amp=2.6, grain=0.08, alpha=250)
    line(im_glob, [(x0, y0 + 26), (x1, y0 + 26), (x1, y1 - 40), (x0, y1 - 40),
                   (x0, y0 + 26)], w=1.8, tone=PAPERD, alpha=200)
    # 地杆
    fill(im_glob, [(x0 - 18, y1 - 40), (x1 + 18, y1 - 40), (x1 + 18, y1 - 10),
                   (x0 - 18, y1 - 10)], WOOD, amp=2.0, alpha=248)
    line(im_glob, [(x0 - 18, y1 - 40), (x1 + 18, y1 - 40)], w=2.0, tone=WOODD,
         alpha=190)
    # 轴头两只
    for xx in (x0 - 26, x1 + 26):
        fill(im_glob, ell(xx, y1 - 24, 10, 16, 14), WOODD, amp=1.6, alpha=240)
    # 挂绳
    line(im_glob, [(x0 + w * 0.3, y0), (x0 + w * 0.3 - 6, 300)], w=2.0,
         tone=(140, 120, 96), alpha=170, passes=1)
    line(im_glob, [(x0 + w * 0.7, y0), (x0 + w * 0.7 + 6, 300)], w=2.0,
         tone=(140, 120, 96), alpha=170, passes=1)
    # 名签：一小片纸，空着
    fill(im_glob, [(x0 + w * 0.34, y1 - 100), (x0 + w * 0.66, y1 - 100),
                   (x0 + w * 0.66, y1 - 56), (x0 + w * 0.34, y1 - 56)],
         (226, 214, 186), amp=1.8, alpha=246)
    line(im_glob, [(x0 + w * 0.34, y1 - 100), (x0 + w * 0.66, y1 - 100),
                   (x0 + w * 0.66, y1 - 56), (x0 + w * 0.34, y1 - 56),
                   (x0 + w * 0.34, y1 - 100)], w=1.4, tone=PAPERD, alpha=190)
    # 签上一道朱点（不写字）
    fill(im_glob, ell(x0 + w * 0.5, y1 - 78, 7, 7, 12), RED, amp=1.0, alpha=215)


def chicken(im, cx, cy, s=1.0):
    """五眼鸡：鸡的身子，细颈，头上一排五只眼。"""
    # 尾：三根长翎，往上翘
    for k in range(3):
        pts = [(cx + 84 * s, cy + 24 * s)]
        for i in range(5):
            pts.append((cx + (104 + i * 20) * s,
                        cy + (16 - i * 30 - k * 10) * s + i * i * 3 * s))
        line(im, pts, w=3.6 * s, tone=INKL, alpha=205, passes=1)
    # 身
    fill(im, ell(cx, cy + 44 * s, 110 * s, 84 * s, 26), (198, 180, 148), amp=2.4,
         alpha=250)
    line(im, ell(cx, cy + 44 * s, 110 * s, 84 * s, 26) + [(cx + 110 * s, cy + 44 * s)],
         w=2.2, tone=INKL, alpha=160)
    # 颈：两条斜线，收细
    fill(im, [(cx - 30 * s, cy + 8 * s), (cx - 52 * s, cy - 96 * s),
              (cx - 20 * s, cy - 96 * s), (cx - 2 * s, cy + 6 * s)],
         (204, 186, 152), amp=2.2, alpha=250)
    # 头
    fill(im, ell(cx - 38 * s, cy - 130 * s, 50 * s, 44 * s, 20), (214, 196, 162),
         amp=2.0, alpha=252)
    line(im, ell(cx - 38 * s, cy - 130 * s, 50 * s, 44 * s, 20)
         + [(cx + 12 * s, cy - 130 * s)], w=2.0, tone=INKL, alpha=150)
    # 冠：三片，锯齿似的
    for k in range(3):
        fill(im, ell(cx - 62 * s + k * 18 * s, cy - 176 * s, 10 * s, 13 * s, 14),
             (176, 90, 72), amp=1.4, alpha=244)
    # 喙
    fill(im, [(cx - 84 * s, cy - 134 * s), (cx - 112 * s, cy - 122 * s),
              (cx - 84 * s, cy - 112 * s)], (206, 170, 102), amp=1.4, alpha=244)
    # 五只眼：头上一排
    for k in range(5):
        ex = cx - 74 * s + k * 19 * s
        ey = cy - 138 * s + abs(2 - k) * 7 * s
        rr = (10.0 - abs(2 - k) * 1.1) * s
        fill(im, ell(ex, ey, rr, rr, 16), (246, 240, 222), amp=1.0, alpha=246)
        line(im, ell(ex, ey, rr, rr, 16) + [(ex + rr, ey)], w=1.2, tone=INKL,
             alpha=140, passes=1)
        fill(im, ell(ex, ey, rr * 0.46, rr * 0.46, 12), INKL, amp=0.8, alpha=245)
    return im


def snake(im, cx, cy, s=1.0):
    """两头蛇：一条身，两个头，各自朝一边。"""
    body = []
    for k in range(22):
        t = k / 21.0
        a = math.pi * (0.15 + 1.7 * t)
        body.append((cx - 90 * s * math.cos(a) + 0, cy + 70 * s * math.sin(a)))
    # 身：一段弯的带
    pts = []
    for k in range(20):
        t = k / 19.0
        x = cx - 96 * s + 192 * s * t
        y = cy + 56 * s - math.sin(math.pi * t) * 96 * s
        pts.append((x, y))
    for k in range(len(pts) - 1):
        line(im, [pts[k], pts[k + 1]], w=18 * s, tone=(186, 176, 148), alpha=246,
             passes=1)
    for k in range(len(pts) - 1):
        line(im, [pts[k], pts[k + 1]], w=2.2 * s, tone=INKL, alpha=150, passes=1)
    # 身上几道横纹
    for k in range(5, 16, 3):
        x, y = pts[k]
        line(im, [(x - 6 * s, y - 9 * s), (x + 6 * s, y + 9 * s)], w=2.0 * s,
             tone=INKL, alpha=130, passes=1)
    # 两个头
    for hx, sgn in ((cx - 108 * s, -1), (cx + 108 * s, 1)):
        hy = cy + 34 * s
        fill(im, ell(hx, hy, 42 * s, 32 * s, 18), (198, 188, 158), amp=2.0, alpha=250)
        line(im, ell(hx, hy, 42 * s, 32 * s, 18) + [(hx + 42 * s, hy)], w=1.6,
             tone=INKL, alpha=150, passes=1)
        fill(im, ell(hx + sgn * 14 * s, hy - 5 * s, 9 * s, 9 * s, 14),
             (246, 240, 222), amp=1.0, alpha=244)
        fill(im, ell(hx + sgn * 14 * s, hy - 5 * s, 4.6 * s, 4.6 * s, 12), INKL,
             amp=0.8, alpha=245)
        # 信子
        line(im, [(hx + sgn * 30 * s, hy), (hx + sgn * 54 * s, hy - 8 * s),
                  (hx + sgn * 66 * s, hy - 2 * s)], w=2.0 * s, tone=RED, alpha=210,
             passes=1)
    return im


def cat(im, cx, cy, s=1.0):
    """三脚猫：猫的身子，只画三条腿，缺一条。"""
    fill(im, ell(cx, cy + 20 * s, 96 * s, 62 * s, 26), (200, 184, 152), amp=2.4,
         alpha=250)
    # 头
    fill(im, ell(cx - 86 * s, cy - 44 * s, 50 * s, 44 * s, 20), (206, 190, 158),
         amp=2.0, alpha=250)
    # 两耳：一立一折
    fill(im, [(cx - 120 * s, cy - 78 * s), (cx - 104 * s, cy - 122 * s),
              (cx - 84 * s, cy - 80 * s)], (206, 190, 158), amp=1.8, alpha=250)
    fill(im, [(cx - 78 * s, cy - 80 * s), (cx - 64 * s, cy - 116 * s),
              (cx - 52 * s, cy - 74 * s)], (206, 190, 158), amp=1.8, alpha=250)
    # 眼与须
    fill(im, ell(cx - 104 * s, cy - 50 * s, 6 * s, 5 * s, 12), INKL, amp=0.8, alpha=240)
    fill(im, ell(cx - 72 * s, cy - 50 * s, 6 * s, 5 * s, 12), INKL, amp=0.8, alpha=240)
    for k in range(3):
        line(im, [(cx - 112 * s, cy - 30 * s + k * 8 * s),
                  (cx - 150 * s, cy - 36 * s + k * 14 * s)], w=1.4 * s, tone=INKL,
             alpha=140, passes=1)
    # 尾：上扬
    line(im, [(cx + 88 * s, cy + 10 * s), (cx + 132 * s, cy - 40 * s),
              (cx + 126 * s, cy - 92 * s)], w=6.0 * s, tone=(196, 180, 148),
         alpha=246, passes=2)
    # 三条腿：前二后一，缺一条后腿
    for lx, ly in ((cx - 48 * s, cy + 76 * s), (cx + 6 * s, cy + 80 * s),
                   (cx + 66 * s, cy + 74 * s)):
        line(im, [(lx, ly), (lx - 2 * s, ly + 56 * s)], w=9.0 * s,
             tone=(198, 182, 150), alpha=246, passes=2)
        line(im, [(lx - 2 * s, ly + 56 * s), (lx + 14 * s, ly + 62 * s)], w=6.0 * s,
             tone=(198, 182, 150), alpha=240, passes=1)
    # 缺的那条：只留一个位置，画一道虚线似的空
    for k in range(3):
        line(im, [(cx + 40 * s, cy + 78 * s + k * 10 * s),
                  (cx + 52 * s, cy + 82 * s + k * 10 * s)], w=1.6 * s,
             tone=(186, 176, 156), alpha=150, passes=1)
    return im


def scene(im, final=False):
    global im_glob
    im_glob = bg(im)
    axis(150, 470, 620, 1520)
    axis(512, 832, 620, 1520)
    axis(874, 1194, 620, 1520)
    chicken(im_glob, 310, 1062, 0.98)
    snake(im_glob, 672, 1092, 0.92)
    cat(im_glob, 1034, 1046, 0.92)
    return im_glob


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
        sp.caption(ImageDraw.Draw(im), "水仙子 · 讥时", "元 · 张鸣善", [
            "铺眉苫眼早三公，裸袖揎拳享万钟。",
            "五眼鸡岐山鸣凤，两头蛇南阳卧龙，",
            "三脚猫渭水飞熊。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第029课-素描.png"),
                        ("color", "第029课-上色.png"),
                        ("final", "第029课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
