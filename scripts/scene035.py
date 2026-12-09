# -*- coding: utf-8 -*-
"""元曲主图 035 醉太平·警世（汪元亨）

一图一面目：一条急流从右上冲到左下，白浪翻卷；
左下一块大青石，石上搁着一顶乌纱官帽（人已走）；
石边一串脚印，沿坡往上，走到半山一间小茅屋，屋门开着。
人不在，只有帽、脚印、水声。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260107)
SKY = (242, 236, 222)
MT = (200, 202, 186)
MTD = (170, 172, 158)
WATER = (206, 216, 214)
WATD = (168, 184, 186)
FOAM = (244, 244, 236)
STONE = (188, 188, 172)
STONED = (150, 150, 136)
HAT = (58, 56, 52)
HUT = (196, 172, 134)
HUTD = (156, 132, 98)
INKL = (74, 66, 56)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    # 远山两重
    xs = [0, 200, 460, 700, 940, 1140, W]
    for k, (col, dy, alpha) in enumerate(((MT, 20, 232), (MTD, 70, 196))):
        ys = [760, 640, 560, 620, 545, 660, 760]
        pts = [(x, y + dy) for x, y in zip(xs, ys)] + [(W, 1180), (0, 1180)]
        fill(im, pts, col, amp=2.6, alpha=alpha)
    # 坡地
    fill(im, [(0, 900), (420, 880), (760, 960), (1100, 900), (W, 940), (W, H), (0, H)],
         (214, 206, 186), amp=3.0, grain=0.12, alpha=250)
    return im


def water(im):
    """急流：从右上斜冲左下，白浪翻。"""
    band = [(900, 640), (W, 560), (W, H), (760, H), (868, 1180)]
    fill(im, band, WATER, amp=2.8, grain=0.10, alpha=250)
    line(im, band + [band[0]], w=2.8, tone=WATD, alpha=180)
    # 水流线
    for k in range(8):
        y = 700 + k * 120
        line(im, [(910 + k * 16, y), (1080, y + 40), (1290, y + 30)], w=3.0,
             tone=WATD, alpha=150, passes=1)
    # 浪花几处
    for cx, cy in ((980, 760), (1120, 900), (1010, 1080), (1180, 1240), (940, 1300)):
        for j in range(5):
            line(im, [(cx - 40 + j * 18, cy + 10), (cx - 30 + j * 18, cy - 22),
                      (cx - 20 + j * 18, cy + 4)], w=3.0, tone=FOAM, alpha=225,
                 passes=1)
    return im


def stone(im):
    pts = [(120, 1240), (200, 1140), (330, 1108), (470, 1136), (540, 1240),
           (520, 1400), (400, 1460), (250, 1450), (140, 1380)]
    fill(im, pts, STONE, amp=2.8, grain=0.14, alpha=250)
    line(im, pts + [pts[0]], w=3.0, tone=STONED, alpha=190)
    # 石面几道棱
    line(im, [(200, 1180), (320, 1230), (470, 1210)], w=2.0, tone=STONED, alpha=140,
         passes=1)
    line(im, [(250, 1330), (380, 1360)], w=2.0, tone=STONED, alpha=120, passes=1)
    return im


def hat(im):
    """石上一顶乌纱：帽身、两翅。"""
    x, y = 322, 1130
    # 帽身
    fill(im, [(x - 66, y + 34), (x - 44, y - 24), (x + 44, y - 24), (x + 66, y + 34)],
         HAT, amp=2.2, alpha=250)
    line(im, [(x - 66, y + 34), (x - 44, y - 24), (x + 44, y - 24), (x + 66, y + 34),
              (x - 66, y + 34)], w=2.6, tone=(96, 94, 88), alpha=180)
    # 帽顶
    fill(im, [(x - 46, y - 24), (x - 30, y - 56), (x + 30, y - 56), (x + 46, y - 24)],
         (44, 42, 38), amp=2.0, alpha=250)
    line(im, [(x - 46, y - 24), (x - 30, y - 56), (x + 30, y - 56), (x + 46, y - 24)],
         w=2.4, tone=(96, 94, 88), alpha=170)
    # 两翅
    for sgn in (-1, 1):
        fill(im, [(x + sgn * 64, y + 6), (x + sgn * 152, y - 12), (x + sgn * 152, y + 14),
                  (x + sgn * 66, y + 34)], HAT, amp=2.0, alpha=246)
        line(im, [(x + sgn * 64, y + 6), (x + sgn * 152, y - 12), (x + sgn * 152, y + 14),
                  (x + sgn * 66, y + 34)], w=2.2, tone=(96, 94, 88), alpha=170)
    # 帽下一小片影
    fill(im, ell(x, y + 52, 90, 16, 18), STONED, amp=1.6, alpha=170)
    return im


def footprints(im):
    """一串脚印，从石边往上，走到半山的茅屋。"""
    pts = [(548, 1220), (600, 1150), (636, 1074), (622, 998), (596, 930)]
    for i, (x, y) in enumerate(pts):
        sgn = 1 if i % 2 == 0 else -1
        fill(im, ell(x, y, 17, 9, 14), (176, 168, 150), amp=1.4, alpha=205)
        fill(im, ell(x + sgn * 10, y - 12, 12, 10, 12), (176, 168, 150), amp=1.2,
             alpha=200)
        line(im, ell(x, y, 17, 9, 14) + [(x + 17, y)], w=1.6, tone=STONED, alpha=140,
             passes=1)
    return im


def hut(im):
    x, y = 660, 860
    # 屋身
    fill(im, [(x - 84, y), (x + 84, y), (x + 76, y + 116), (x - 76, y + 116)],
         HUT, amp=2.6, alpha=250)
    line(im, [(x - 84, y), (x + 84, y), (x + 76, y + 116), (x - 76, y + 116),
              (x - 84, y)], w=2.6, tone=HUTD, alpha=190)
    # 茅顶
    fill(im, [(x - 108, y + 4), (x, y - 84), (x + 108, y + 4), (x + 92, y + 20),
              (x, y - 54), (x - 92, y + 20)], (206, 186, 148), amp=2.4, alpha=250)
    line(im, [(x - 108, y + 4), (x, y - 84), (x + 108, y + 4)], w=2.8, tone=HUTD,
         alpha=190)
    # 门（开着的黑洞）
    fill(im, [(x - 34, y + 26), (x + 22, y + 22), (x + 22, y + 116), (x - 30, y + 116)],
         (86, 76, 62), amp=2.0, alpha=230)
    line(im, [(x - 34, y + 26), (x + 22, y + 22)], w=2.4, tone=HUTD, alpha=180)
    # 窗一格
    fill(im, [(x + 38, y + 40), (x + 70, y + 40), (x + 70, y + 74), (x + 38, y + 74)],
         (238, 232, 214), amp=1.6, alpha=240)
    line(im, [(x + 38, y + 40), (x + 70, y + 40), (x + 70, y + 74), (x + 38, y + 74),
              (x + 38, y + 40)], w=2.0, tone=HUTD, alpha=170)
    return im


def tree(im):
    """屋边一棵矮松，压住坡。"""
    x, y = 796, 902
    line(im, [(x, y), (x - 6, y + 130)], w=6, tone=(130, 112, 86), alpha=230, passes=1)
    for k in range(3):
        yy = y - 4 + k * 42
        ww = 56 - k * 12
        fill(im, [(x - ww, yy + 34), (x, yy - 14), (x + ww, yy + 34)],
             (110, 130, 104), amp=2.0, alpha=244)
    return im


def scene(im, final=False):
    bg(im)
    water(im)
    stone(im)
    footprints(im)
    hut(im)
    tree(im)
    hat(im)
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
        sp.caption(ImageDraw.Draw(im), "醉太平 · 警世", "元 · 汪元亨", [
            "憎苍蝇竞血，恶黑蚁争穴。",
            "急流中勇退是豪杰，不因循苟且。",
            "厌红尘万丈混龙蛇，老先生去也。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第035课-素描.png"),
                        ("color", "第035课-上色.png"),
                        ("final", "第035课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
