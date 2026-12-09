# -*- coding: utf-8 -*-
"""元曲主图 039 沉醉东风·秋夜旅思（张可久）

一图一面目：一间旅舍的剖面。屋里一盏小灯、案上摊着「半纸」文书（半张，
一角翘起）；墙上开一扇窗，窗格里斜投着日影与一枝梅影——这是夜里想的
「午睡足梅窗日影」。屋外红树一枝、几道风线；远处山路绕着山走远（千三百里）。
屋角搁一只更鼓（二十五点）。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260111)
NIGHT = (214, 216, 206)
FAR = (168, 182, 176)
FAR2 = (140, 158, 152)
WALL = (206, 190, 162)
WALL2 = (176, 158, 130)
ROOF = (150, 132, 108)
WOOD = (146, 120, 92)
REDT = (186, 122, 96)
LAMP = (246, 220, 150)
SHADOW = (200, 196, 172)
GY = 1280


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], NIGHT, amp=3.2, grain=0.10, alpha=250)
    # 远山两层
    fill(im, [(0, 640), (180, 560), (360, 620), (560, 540), (760, 610),
              (980, 550), (1200, 620), (1328, 590), (1328, 700), (0, 700)],
         FAR, amp=2.6, grain=0.10, alpha=240)
    fill(im, [(0, 700), (220, 650), (460, 700), (700, 640), (960, 700),
              (1328, 660), (1328, 740), (0, 740)], FAR2, amp=2.4, alpha=230)
    # 千三百里的路：一条浅带绕过山脚
    line(im, [(40, 742), (300, 726), (560, 748), (760, 730), (980, 750)],
         w=9, tone=(226, 220, 198), alpha=200, passes=2)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], (196, 188, 166), amp=2.8, grain=0.12,
         alpha=246)
    return im


def house(im):
    """剖面小屋：屋顶、左墙、墙窗（带日影与梅影）、案、半纸、灯、更鼓。"""
    # 屋顶
    fill(im, [(392, 838), (700, 690), (1014, 838), (988, 866), (700, 728), (418, 866)],
         ROOF, amp=2.4, alpha=250)
    line(im, [(392, 838), (700, 690), (1014, 838)], w=3.0, tone=(112, 96, 76), alpha=190)
    # 屋身
    fill(im, [(420, 838), (984, 838), (984, 1290), (420, 1290)], WALL, amp=2.8,
         grain=0.10, alpha=248)
    line(im, [(420, 838), (984, 838), (984, 1290)], w=2.8, tone=WALL2, alpha=190)
    # 立面左上一扇窗：窗格 + 日影 + 梅影
    wx, wy, ww, wh = 470, 880, 168, 176
    fill(im, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)],
         (236, 232, 210), amp=1.8, alpha=246)
    fill(im, [(wx, wy), (wx + ww * 0.62, wy), (wx + ww, wy + wh * 0.42),
              (wx, wy + wh * 0.58)], (252, 234, 180), amp=1.6, alpha=232)
    for i in (1, 2):
        line(im, [(wx + ww * i / 3, wy), (wx + ww * i / 3, wy + wh)], w=2.6, tone=WOOD,
             alpha=210, passes=1)
        line(im, [(wx, wy + wh * i / 3), (wx + ww, wy + wh * i / 3)], w=2.6, tone=WOOD,
             alpha=210, passes=1)
    line(im, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh), (wx, wy)],
         w=3.2, tone=(126, 104, 78), alpha=200)
    # 窗里的梅影：一枝斜的，影随窗
    line(im, [(wx + ww, wy + wh * 0.80), (wx + ww * 0.62, wy + wh * 0.58),
              (wx + ww * 0.38, wy + wh * 0.70)], w=3.4, tone=SHADOW, alpha=240, passes=1)
    for t in (0.52, 0.62, 0.70):
        line(im, [(wx + ww * t, wy + wh * (0.96 - t * 0.5)),
                  (wx + ww * (t + 0.06), wy + wh * (0.96 - t * 0.5) - 22)],
             w=2.2, tone=SHADOW, alpha=230, passes=1)
    # 屋内地面一条深带，让屋里有个落脚
    fill(im, [(424, 1244), (980, 1244), (980, 1288), (424, 1288)],
         (176, 160, 134), amp=2.2, alpha=240)
    # 案：面 + 两条腿
    fill(im, [(556, 1138), (838, 1130), (846, 1168), (548, 1176)], (176, 146, 112),
         amp=2.2, alpha=246)
    line(im, [(556, 1138), (838, 1130)], w=2.6, tone=(126, 100, 74), alpha=190)
    for lx in (576, 806):
        line(im, [(lx, 1172), (lx + 4, 1252)], w=4.4, tone=(150, 124, 96), alpha=230,
             passes=1)
    # 半纸：一张文书只摊开一半，另一半折着翘起
    fill(im, [(600, 1106), (762, 1102), (760, 1140), (602, 1144)], (250, 246, 228),
         amp=1.6, alpha=248)
    fill(im, [(762, 1102), (804, 1080), (798, 1116), (760, 1140)], (234, 226, 202),
         amp=1.6, alpha=242)
    line(im, [(600, 1106), (762, 1102), (804, 1080)], w=2.0, tone=(186, 172, 142),
         alpha=190)
    for k in range(2):
        line(im, [(616, 1118 + k * 13), (730, 1115 + k * 13)], w=2.0,
             tone=(198, 186, 158), alpha=170, passes=1)
    # 灯：立杆 + 灯罩 + 光晕
    fill(im, ell(500, 1104, 56, 52, 22), (252, 236, 186), amp=1.2, alpha=90)
    line(im, [(500, 1112), (500, 1252)], w=3.6, tone=WOOD, alpha=232, passes=1)
    fill(im, [(474, 1046), (526, 1046), (524, 1114), (476, 1114)], (240, 208, 142),
         amp=1.6, alpha=242)
    fill(im, ell(500, 1038, 20, 22, 16), (252, 226, 156), amp=1.2, alpha=236)
    # 更鼓：廊下一只立鼓，木架落地
    fill(im, [(846, 1128), (930, 1128), (938, 1236), (838, 1236)], (178, 106, 86),
         amp=2.0, alpha=244)
    fill(im, ell(888, 1128, 47, 17, 18), (226, 200, 176), amp=1.4, alpha=238)
    line(im, ell(888, 1128, 47, 17, 18) + [(935, 1128)], w=2.4, tone=(126, 84, 70),
         alpha=180)
    line(im, [(838, 1236), (852, 1252)], w=3.6, tone=(150, 124, 96), alpha=226, passes=1)
    line(im, [(938, 1236), (924, 1252)], w=3.6, tone=(150, 124, 96), alpha=226, passes=1)
    return im


def redtree(im):
    """门外红树，几道西风线。"""
    base = (1090, 1250)
    line(im, [base, (1086, 1120), (1078, 1010)], w=5.4, tone=(126, 96, 72), alpha=238,
         passes=2)
    clusters = ((-64, -74, 38), (46, -92, 34), (-4, -142, 32), (-56, -14, 30),
                (62, -20, 28), (18, -60, 30), (-30, -108, 26))
    for dx, dy, r in clusters:
        cx, cy = 1078 + dx, 1010 + dy
        line(im, [(1078, 1010 + dy * 0.4), (cx, cy)], w=2.4, tone=(126, 96, 72),
             alpha=220, passes=1)
    for dx, dy, r in clusters:
        cx, cy = 1078 + dx, 1010 + dy
        fill(im, ell(cx, cy, r, r * 0.84, 22), REDT, amp=2.0, alpha=236)
    # 风线三道
    for k in range(3):
        y = 930 + k * 46
        line(im, [(1090, y), (1196, y - 12), (1268, y - 6)], w=3.0,
             tone=(240, 232, 208), alpha=150, passes=1)
    return im


def scene(im, final=False):
    bg(im)
    house(im)
    redtree(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 250], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(170))
    ink = Image.new("RGB", (W, H), (238, 234, 218))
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
        sp.caption(ImageDraw.Draw(im), "沉醉东风 · 秋夜旅思", "元 · 张可久", [
            "二十五点秋更鼓声，千三百里水馆邮程。",
            "青山去路长，红树西风冷。",
            "百年人半纸虚名，得似璩源阁上僧，",
            "午睡足梅窗日影。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第039课-素描.png"),
                        ("color", "第039课-上色.png"),
                        ("final", "第039课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
