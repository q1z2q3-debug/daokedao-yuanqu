# -*- coding: utf-8 -*-
"""元曲主图 037 寿阳曲·远浦帆归（马致远）

一图一面目：夕阳低低挂在水上，江面三只帆船还没靠岸；
近岸右下一段断桥，桥头搁着一只空鱼篓、一小摊水渍；
岸上一间茅舍，门前一根酒旗杆，旗面松松地垂着（「酒旆闲」）；
水面漂着几片落花。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260109)
SKY = (248, 234, 208)
SKYD = (238, 216, 182)
WATER = (198, 210, 204)
WATD = (166, 184, 180)
SUN = (238, 190, 132)
SAIL = (244, 238, 220)
SAILD = (206, 198, 176)
HULL = (160, 132, 98)
BANK = (204, 194, 170)
BANKD = (168, 158, 136)
HUT = (198, 174, 136)
HUTD = (158, 134, 100)
FLAG = (192, 164, 120)
BASKET = (176, 150, 110)

HOR = 860


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, HOR), (0, HOR)], SKY, amp=3.2, grain=0.10,
         alpha=250)
    # 夕阳压在水线上
    fill(im, ell(1046, HOR - 40, 190, 190, 40), SUN, amp=2.2, alpha=248)
    for k in range(3):
        r = 216 + k * 30
        line(im, ell(1046, HOR - 40, r, r, 50) + [(1046 + r, HOR - 40)], w=2.0,
             tone=(240, 206, 164), alpha=130, passes=1)
    # 水
    fill(im, [(0, HOR), (W, HOR), (W, H), (0, H)], WATER, amp=3.2, grain=0.10,
         alpha=250)
    line(im, [(0, HOR), (W, HOR)], w=2.6, tone=WATD, alpha=170)
    # 水面几道横波
    for k in range(7):
        y = HOR + 60 + k * 96
        line(im, [(40 + k * 20, y), (600, y - 6), (1100, y - 10)], w=2.2,
             tone=WATD, alpha=130, passes=1)
    # 夕阳的倒影
    for k in range(4):
        line(im, [(940, HOR + 30 + k * 40), (1150, HOR + 30 + k * 40)], w=5,
             tone=(240, 204, 158), alpha=110, passes=1)
    return im


def sail(im, x, y, s=1.0):
    """一只小帆船：船身一道，帆一个三角。"""
    hull = [(x - 54 * s, y), (x - 34 * s, y + 26 * s), (x + 40 * s, y + 26 * s),
            (x + 62 * s, y)]
    fill(im, hull, HULL, amp=2.2, alpha=248)
    line(im, hull + [hull[0]], w=2.2, tone=(120, 96, 72), alpha=180)
    line(im, [(x, y), (x - 2, y - 150 * s)], w=4.0, tone=(150, 126, 96), alpha=236,
         passes=1)
    fill(im, [(x - 2, y - 148 * s), (x + 78 * s, y - 26 * s), (x - 2, y - 24 * s)],
         SAIL, amp=2.2, alpha=246)
    line(im, [(x - 2, y - 148 * s), (x + 78 * s, y - 26 * s), (x - 2, y - 24 * s),
              (x - 2, y - 148 * s)], w=2.0, tone=SAILD, alpha=180)
    # 帆上一道折影
    line(im, [(x + 2, y - 130 * s), (x + 44 * s, y - 40 * s)], w=2.0, tone=SAILD,
         alpha=130, passes=1)
    return im


def bank(im):
    pts = [(546, 1216), (660, 1178), (800, 1168), (960, 1176), (1100, 1160),
           (W, 1172), (W, H), (452, H), (486, 1300), (512, 1240)]
    fill(im, pts, BANK, amp=2.8, grain=0.12, alpha=250)
    line(im, pts[:6], w=2.8, tone=BANKD, alpha=180)
    # 岸边草
    for x in (640, 760, 900, 1040, 1180):
        for k in range(3):
            line(im, [(x + k * 7, 1196 + R.uniform(-6, 6)),
                      (x + k * 7 + R.uniform(-14, 14), 1196 - 40 + R.uniform(-16, 8))],
                 w=2.0, tone=BANKD, alpha=140, passes=1)
    return im


def bridge(im):
    """断桥：只留一截桥栏与桥面。"""
    x0, x1, y = 596, 830, 1204
    fill(im, [(x0, y + 16), (x1, y + 8), (x1, y + 44), (x0, y + 54)],
         (196, 188, 168), amp=2.4, alpha=248)
    line(im, [(x0, y + 16), (x1, y + 8), (x1, y + 44), (x0, y + 54), (x0, y + 16)],
         w=2.6, tone=BANKD, alpha=190)
    # 桥洞：水面上的一个半圆（桥是架在水上的）
    arch = []
    for i in range(15):
        a = math.pi * i / 14.0
        arch.append((x0 + 18 + 100 * (1 - math.cos(a)), y + 40 + 62 * math.sin(a)))
    fill(im, arch + [(x0 + 218, y + 6), (x0 + 18, y + 6)], WATER, amp=1.6,
         alpha=240)
    line(im, arch, w=2.6, tone=BANKD, alpha=180)
    # 一截栏板，右端断了
    for i in range(2):
        px = x0 + i * 76
        fill(im, [(px, y - 44), (px + 52, y - 50), (px + 52, y - 6), (px, y)],
             (210, 202, 180), amp=2.2, alpha=246)
        line(im, [(px, y - 44), (px + 52, y - 50), (px + 52, y - 6), (px, y)],
             w=2.2, tone=BANKD, alpha=170)
    # 断口：一处参差的缺口
    fill(im, [(712, y - 52), (760, y - 46), (742, y + 6)], BANK, amp=1.6, alpha=250)
    return im


def basket(im):
    """桥头的空鱼篓，倒扣着；旁边一小摊水。"""
    x, y = 866, 1268
    fill(im, [(x - 62, y), (x + 62, y), (x + 46, y + 84), (x - 46, y + 84)],
         BASKET, amp=2.4, alpha=250)
    line(im, [(x - 62, y), (x + 62, y), (x + 46, y + 84), (x - 46, y + 84),
              (x - 62, y)], w=2.4, tone=(130, 106, 78), alpha=180)
    # 编纹
    for k in range(4):
        yy = y + 16 + k * 18
        line(im, [(x - 58 + k * 3, yy), (x + 58 - k * 3, yy)], w=1.8,
             tone=(140, 116, 86), alpha=130, passes=1)
    # 篓口（朝上，空的）
    fill(im, ell(x, y, 62, 18, 22), (208, 186, 150), amp=1.6, alpha=246)
    line(im, ell(x, y, 62, 18, 22) + [(x + 62, y)], w=2.0, tone=(130, 106, 78),
         alpha=170)
    fill(im, ell(x, y + 2, 44, 12, 18), (150, 132, 106), amp=1.4, alpha=210)
    # 水渍
    fill(im, ell(x + 132, y + 40, 62, 24, 20), (184, 190, 182), amp=1.6, alpha=200)
    line(im, ell(x + 132, y + 40, 62, 24, 20) + [(x + 194, y + 40)], w=1.8,
         tone=WATD, alpha=160, passes=1)
    return im


def hut(im):
    x, y = 1148, 1000
    fill(im, [(x - 76, y), (x + 76, y), (x + 68, y + 106), (x - 68, y + 106)],
         HUT, amp=2.6, alpha=250)
    line(im, [(x - 76, y), (x + 76, y), (x + 68, y + 106), (x - 68, y + 106),
              (x - 76, y)], w=2.6, tone=HUTD, alpha=190)
    fill(im, [(x - 100, y + 6), (x, y - 70), (x + 100, y + 6), (x + 86, y + 20),
              (x, y - 44), (x - 86, y + 20)], (208, 190, 154), amp=2.4, alpha=250)
    line(im, [(x - 100, y + 6), (x, y - 70), (x + 100, y + 6)], w=2.6, tone=HUTD,
         alpha=180)
    # 门与窗
    fill(im, [(x - 30, y + 30), (x + 16, y + 28), (x + 16, y + 106), (x - 28, y + 106)],
         (96, 84, 68), amp=1.8, alpha=220)
    fill(im, [(x + 34, y + 40), (x + 62, y + 40), (x + 62, y + 70), (x + 34, y + 70)],
         (238, 232, 214), amp=1.4, alpha=238)
    return im


def wineflag(im):
    """酒旗杆：高杆，旗面软垂。"""
    x = 996
    line(im, [(x, 780), (x - 4, 1180)], w=6.0, tone=(146, 122, 92), alpha=242,
         passes=2)
    fill(im, ell(x, 772, 11, 11, 12), (136, 112, 84), amp=1.2, alpha=238)
    # 横档
    line(im, [(x, 812), (x + 96, 806)], w=5.0, tone=(146, 122, 92), alpha=236,
         passes=1)
    # 旗面：垂，端头齐
    fill(im, [(x + 4, 820), (x + 92, 812), (x + 88, 992), (x + 10, 1000)],
         FLAG, amp=2.4, alpha=246)
    line(im, [(x + 4, 820), (x + 92, 812), (x + 88, 992), (x + 10, 1000),
              (x + 4, 820)], w=2.4, tone=(150, 122, 88), alpha=180)
    # 旗上一道「酒」字位：只画一个方框（不写字）
    line(im, [(x + 30, 848), (x + 66, 846), (x + 64, 936), (x + 28, 938),
              (x + 30, 848)], w=2.0, tone=(126, 100, 72), alpha=160)
    return im


def petals(im):
    for x, y in ((300, 980), (420, 1040), (520, 1110), (250, 1120), (700, 1010),
                 (180, 950), (860, 1090)):
        fill(im, ell(x, y, 13, 8, 12), (228, 196, 186), amp=1.2, alpha=225)
    return im


def scene(im, final=False):
    bg(im)
    sail(im, 330, 1052, 0.92)
    sail(im, 520, 990, 0.86)
    sail(im, 690, 1064, 0.80)
    petals(im)
    bank(im)
    bridge(im)
    hut(im)
    wineflag(im)
    basket(im)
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
        sp.caption(ImageDraw.Draw(im), "寿阳曲 · 远浦帆归", "元 · 马致远", [
            "夕阳下，酒旆闲，两三航未曾着岸。",
            "落花水香茅舍晚，断桥头卖鱼人散。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第037课-素描.png"),
                        ("color", "第037课-上色.png"),
                        ("final", "第037课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
