# -*- coding: utf-8 -*-
"""元曲主图 038 寿阳曲·山市晴岚（马致远）

一图一面目：四围的山立成一排折屏，山面青，山尖染金（雨后初霁）；
两峰之间留一道细窄的金光，斜斜落在山脚的草店上（「一竿残照」）；
草店一间，茅檐、木门、一根竹幌；左前景一株花枝（「花村外」）；
地上还有几处浅浅的水洼（雨刚收）。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260110)
SKY = (242, 236, 220)
MT = (170, 190, 178)
MTD = (132, 154, 146)
GOLD = (232, 200, 138)
GROUND = (214, 206, 186)
GROUNGD = (176, 168, 148)
HUT = (204, 178, 138)
HUTD = (162, 136, 100)
WOOD = (150, 124, 94)
FLOWER = (214, 148, 140)
INKL = (70, 64, 56)

GY = 1240


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, GY + 20), (0, GY + 20)], SKY, amp=3.2, grain=0.10,
         alpha=250)
    # 晚霞：两三道横的暖带
    for k, (yy, al) in enumerate(((500, 120), (556, 100), (612, 80))):
        xs = 60
        while xs < W - 60:
            ln = R.uniform(180, 320)
            line(im, [(xs, yy + R.uniform(-6, 6)), (min(xs + ln, W - 40), yy - 8)],
                 w=13, tone=(242, 208, 166), alpha=al, passes=1)
            xs += ln + R.uniform(30, 90)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12,
         alpha=248)
    line(im, [(0, GY), (W, GY + 10)], w=2.6, tone=GROUNGD, alpha=170)
    # 地面水洼三处（雨收）
    for x, y, rx in ((300, 1460, 66), (900, 1400, 52), (1120, 1520, 40)):
        fill(im, ell(x, y, rx, rx * 0.30, 22), (186, 196, 190), amp=1.8, alpha=210)
        line(im, ell(x, y, rx, rx * 0.30, 22) + [(x + rx, y)], w=1.8,
             tone=(160, 174, 168), alpha=170, passes=1)
    return im


def screen_mountain(im):
    """四围山，立成一排折屏：每扇有折面、青面、金色山尖。"""
    panels = [
        (60, 300, 900), (300, 560, 830), (560, 800, 760),
        (800, 1060, 840), (1060, 1270, 900),
    ]
    for x0, x1, peak in panels:
        w = x1 - x0
        left = [(x0, 1080), (x0 + w * 0.18, peak + 40), (x0 + w * 0.5, peak),
                (x0 + w * 0.82, peak + 60), (x1, 1090)]
        fill(im, left + [(x1, 1100), (x0, 1100)], MT, amp=2.8, grain=0.12, alpha=246)
        # 折面：右半深一档
        fill(im, [(x0 + w * 0.5, peak), (x1, 1090), (x1, 1100), (x0 + w * 0.5, 1100)],
             MTD, amp=2.6, alpha=240)
        line(im, left + [left[0]], w=2.4, tone=(112, 132, 124), alpha=170)
        # 山尖染金
        fill(im, [(x0 + w * 0.34, peak + 34), (x0 + w * 0.5, peak),
                  (x0 + w * 0.66, peak + 34)], GOLD, amp=1.8, alpha=210)
        # 山脚一条淡影
        line(im, [(x0 + 8, 1084), (x1 - 8, 1094)], w=3.0, tone=GROUNGD, alpha=140)
    return im


def beam(im):
    """两峰之间一道细窄的金光，落在草店上。"""
    pts = [(604, 700), (700, 700), (738, 1210), (660, 1210)]
    fill(im, pts, (246, 226, 176), amp=2.0, alpha=170)
    line(im, [(604, 700), (660, 1210)], w=1.6, tone=(246, 232, 190), alpha=150,
         passes=1)
    line(im, [(700, 700), (738, 1210)], w=1.6, tone=(246, 232, 190), alpha=150,
         passes=1)
    return im


def shop(im):
    """山脚草店：茅檐、木门、一挂竹幌。"""
    x, y = 690, 1150
    fill(im, [(x - 116, y), (x + 116, y), (x + 104, y + 168), (x - 104, y + 168)],
         HUT, amp=2.6, alpha=250)
    line(im, [(x - 116, y), (x + 116, y), (x + 104, y + 168), (x - 104, y + 168),
              (x - 116, y)], w=2.6, tone=HUTD, alpha=190)
    # 茅檐
    fill(im, [(x - 148, y + 6), (x, y - 92), (x + 148, y + 6), (x + 128, y + 22),
              (x, y - 58), (x - 128, y + 22)], (216, 196, 158), amp=2.4, alpha=248)
    line(im, [(x - 148, y + 6), (x, y - 92), (x + 148, y + 6)], w=2.8, tone=HUTD,
         alpha=190)
    # 门
    fill(im, [(x - 46, y + 46), (x + 22, y + 44), (x + 22, y + 168), (x - 44, y + 168)],
         (100, 86, 68), amp=2.0, alpha=232)
    line(im, [(x - 46, y + 46), (x + 22, y + 44)], w=2.4, tone=HUTD, alpha=180)
    # 窗
    fill(im, [(x + 44, y + 56), (x + 84, y + 56), (x + 84, y + 96), (x + 44, y + 96)],
         (240, 234, 216), amp=1.6, alpha=240)
    line(im, [(x + 44, y + 56), (x + 84, y + 56), (x + 84, y + 96), (x + 44, y + 96),
              (x + 44, y + 56)], w=2.0, tone=HUTD, alpha=170)
    # 竹幌：一根杆，一片布
    line(im, [(x - 140, y + 40), (x - 140, y - 96)], w=4.0, tone=WOOD, alpha=238,
         passes=1)
    fill(im, [(x - 168, y - 88), (x - 112, y - 88), (x - 116, y - 6), (x - 164, y - 2)],
         (226, 214, 186), amp=2.0, alpha=244)
    line(im, [(x - 168, y - 88), (x - 112, y - 88), (x - 116, y - 6), (x - 164, y - 2),
              (x - 168, y - 88)], w=2.0, tone=HUTD, alpha=170)
    return im


def flowers(im):
    """左前景一株花枝（花村外）。"""
    pts = [(180, 1560), (206, 1430), (232, 1310), (250, 1200)]
    line(im, pts, w=6.0, tone=(134, 114, 84), alpha=240, passes=2)
    for k, (bx, by) in enumerate(((214, 1400), (238, 1300))):
        line(im, [(bx, by), (bx + 46, by - 46)], w=3.0, tone=(134, 114, 84), alpha=220,
             passes=1)
        for j in range(5):
            a = math.radians(70 + j * 72)
            fx, fy = bx + 46 + 24 * math.cos(a), by - 50 + 24 * math.sin(a)
            fill(im, ell(fx, fy, 14, 14, 14), FLOWER, amp=1.4, alpha=232)
        fill(im, ell(bx + 46, by - 50, 7, 7, 12), (230, 196, 132), amp=1.0, alpha=230)
    for bx, by, dx in ((206, 1470, 1), (246, 1250, -1)):
        line(im, [(bx, by), (bx + dx * 60, by - 26), (bx + dx * 66, by + 6)], w=3.0,
             tone=(126, 140, 112), alpha=200, passes=1)
    return im


def scene(im, final=False):
    bg(im)
    screen_mountain(im)
    beam(im)
    shop(im)
    flowers(im)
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
        sp.caption(ImageDraw.Draw(im), "寿阳曲 · 山市晴岚", "元 · 马致远", [
            "花村外，草店西，晚霞明雨收天霁。",
            "四围山一竿残照里，锦屏风又添铺翠。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第038课-素描.png"),
                        ("color", "第038课-上色.png"),
                        ("final", "第038课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
