# -*- coding: utf-8 -*-
"""元曲主图 036 寿阳曲·潇湘夜雨（马致远）

一图一面目：夜，水面上一只孤舟，舟中一顶竹篷、一盏将暗的渔灯；
雨斜斜落下来，水面上密密一圈圈涟漪；
左岸几丛芦苇压得很低，远处一抹山影，看不见岸上人家。
人不在舟外，只有灯在篷下亮着。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260108)
NIGHT = (214, 220, 226)
NIGHTD = (186, 194, 204)
WATER = (190, 202, 208)
WATD = (162, 176, 184)
BOAT = (152, 128, 96)
BOATD = (116, 96, 72)
LAMP = (238, 190, 120)
REED = (154, 154, 132)
INKL = (74, 70, 62)

HOR = 880


def bg(im):
    # 夜天：上深下淡
    fill(im, [(0, 0), (W, 0), (W, HOR), (0, HOR)], NIGHT, amp=3.2, grain=0.10,
         alpha=250)
    # 远岸一抹
    pts = [(0, 860), (180, 828), (380, 846), (560, 812), (760, 840), (960, 820),
           (W, 850), (W, HOR + 10), (0, HOR + 10)]
    fill(im, pts, NIGHTD, amp=2.6, alpha=246)
    # 水
    fill(im, [(0, HOR), (W, HOR), (W, H), (0, H)], WATER, amp=3.2, grain=0.10,
         alpha=250)
    line(im, [(0, HOR), (W, HOR)], w=2.6, tone=WATD, alpha=170)
    return im


def rain(im):
    for i in range(150):
        x = R.uniform(0, W)
        y = R.uniform(120, H - 40)
        ln = R.uniform(30, 62)
        line(im, [(x, y), (x - 16, y + ln)], w=1.8, tone=(240, 244, 246),
             alpha=R.randint(90, 160), passes=1)
    return im


def ripples(im):
    for i in range(46):
        x = R.uniform(40, W - 40)
        y = R.uniform(HOR + 40, H - 40)
        rx = R.uniform(24, 66)
        ry = rx * 0.32
        line(im, ell(x, y, rx, ry, 22) + [(x + rx, y)], w=2.0, tone=WATD,
             alpha=R.randint(90, 150), passes=1)
    return im


def boat(im):
    x, y = 588, 1128
    # 船身：两头翘
    hull = [(x - 190, y + 10), (x - 120, y + 62), (x + 100, y + 66), (x + 186, y + 6),
            (x + 130, y + 34), (x - 110, y + 32)]
    fill(im, hull, BOAT, amp=2.8, grain=0.12, alpha=250)
    line(im, hull + [hull[0]], w=3.0, tone=BOATD, alpha=190)
    # 船板两道
    for k in range(2):
        line(im, [(x - 150, y + 30 + k * 14), (x + 150, y + 32 + k * 14)], w=2.0,
             tone=BOATD, alpha=140, passes=1)
    # 竹篷：半圆
    arch = []
    for i in range(15):
        a = math.pi * i / 14.0
        arch.append((x - 96 * math.cos(a) - 10, y - 6 - 84 * math.sin(a)))
    fill(im, arch + [(x + 96 - 10, y - 6), (x - 96 - 10, y - 6)], BOATD,
         amp=2.6, grain=0.10, alpha=248)
    line(im, arch, w=3.0, tone=(96, 78, 58), alpha=190)
    # 篷上竹骨
    for i in range(1, 6):
        a = math.pi * i / 6.0
        px, py = x - 96 * math.cos(a) - 10, y - 6 - 84 * math.sin(a)
        line(im, [(px, py), (px, y - 6)], w=1.8, tone=(104, 84, 62), alpha=140,
             passes=1)
    # 篷下一盏灯
    fill(im, ell(x - 10, y - 46, 20, 24, 18), LAMP, amp=1.6, alpha=250)
    for k in range(3):
        r = 34 + k * 26
        line(im, ell(x - 10, y - 46, r, r, 34) + [(x - 10 + r, y - 46)], w=1.6,
             tone=(246, 218, 168), alpha=110, passes=1)
    # 灯影落水
    fill(im, ell(x - 6, y + 118, 26, 12, 16), (238, 208, 160), amp=1.4, alpha=180)
    # 船头一支短桨
    line(im, [(x + 168, y + 40), (x + 236, y - 46)], w=5.0, tone=(170, 146, 110),
         alpha=230, passes=2)
    return im


def reeds(im):
    base_y = 1220
    for k, x in enumerate((150, 196, 240, 278, 318)):
        h = 220 - abs(k - 2) * 26
        line(im, [(x, base_y + 26), (x - 6, base_y + 26 - h)], w=3.4, tone=REED,
             alpha=235, passes=1)
        # 穗
        for j in range(3):
            line(im, [(x - 6, base_y + 40 - h + j * 16),
                      (x - 18 + j * 8, base_y + 10 - h + j * 18)], w=2.2, tone=REED,
                 alpha=200, passes=1)
        # 叶
        line(im, [(x, base_y + 40 - h * 0.45), (x + 34, base_y + 20 - h * 0.7)],
             w=3.0, tone=REED, alpha=190, passes=1)
    # 岸：一段低低的沙洲，边不齐
    bank = [(0, 1192), (70, 1174), (170, 1170), (270, 1180), (352, 1202),
            (380, 1246), (336, 1276), (220, 1284), (90, 1276), (0, 1262)]
    fill(im, bank, (186, 180, 158), amp=2.6, grain=0.12, alpha=248)
    line(im, bank + [bank[0]], w=2.6, tone=(152, 146, 126), alpha=180)
    return im


def scene(im, final=False):
    bg(im)
    rain(im)
    ripples(im)
    reeds(im)
    boat(im)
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
        sp.caption(ImageDraw.Draw(im), "寿阳曲 · 潇湘夜雨", "元 · 马致远", [
            "渔灯暗，客梦回，",
            "一声声滴人心碎。",
            "孤舟五更家万里，是离人几行清泪。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第036课-素描.png"),
                        ("color", "第036课-上色.png"),
                        ("final", "第036课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
