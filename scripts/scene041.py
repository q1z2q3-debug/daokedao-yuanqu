# -*- coding: utf-8 -*-
"""元曲主图 041 山坡羊·潼关怀古（张养浩）

一图一面目：山是「聚」的——七座峰挤成一排，彼此贴着、比肩而立，没有缝；
左下一道河，「怒」在水纹上：密而陡的折线一层压一层；一条浅色的路从画面
底下拐上来，穿过两山之间的关（一座小关门，两座方堡，匾上不写字）；
右边前景是一处遗址：三级台基还整整齐齐，柱只剩半截两根，周围一片瓦砾
（宫阙万间都做了土）。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260113)
SKY = (240, 232, 214)
PEAK = (168, 176, 168)
PEAK2 = (136, 148, 142)
PEAK3 = (110, 124, 120)
GROUND = (212, 202, 182)
GRND = (172, 162, 142)
RIVER = (176, 190, 186)
WAVE = (140, 158, 156)
ROAD = (232, 222, 198)
GATE = (190, 168, 138)
GATED = (150, 128, 100)
PLAT = (200, 186, 160)
RUBB = (186, 176, 158)
GY = 1210


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12, alpha=246)
    line(im, [(0, GY), (W, GY + 10)], w=2.6, tone=GRND, alpha=170)
    return im


def peaks(im):
    """七峰挤成一排：彼此贴着，肩并肩，不落缝。"""
    spec = [(0, 250, 700), (180, 420, 620), (330, 560, 560), (470, 660, 520),
            (620, 800, 480), (740, 960, 540), (900, 1130, 600), (1080, 1330, 700)]
    for i, (x0, x1, peak) in enumerate(spec):
        w = x1 - x0
        g = [(x0, 1080), (x0 + w * 0.22, peak + 46), (x0 + w * 0.50, peak),
             (x0 + w * 0.78, peak + 56), (x1, 1082)]
        fill(im, g + [(x1, 1100), (x0, 1100)], PEAK, amp=2.6, grain=0.12, alpha=244)
        # 右坡深一档（光从左来）
        fill(im, [(x0 + w * 0.50, peak), (x1, 1082), (x1, 1100), (x0 + w * 0.50, 1100)],
             PEAK2, amp=2.4, alpha=236)
        # 峰顶一线更暗的描
        line(im, g + [g[0]], w=2.4, tone=PEAK3, alpha=170)
        # 山脚的两道折（山石的褶）
        for t in (0.30, 0.62):
            px = x0 + w * t
            line(im, [(px, peak + 90), (px - 26, peak + 190), (px + 14, peak + 280)],
                 w=2.0, tone=PEAK3, alpha=130, passes=1)
    return im


def river(im):
    """左下一道河：密而陡的波折。"""
    pts = [(0, 1420), (180, 1370), (400, 1400), (560, 1470), (620, 1560)]
    fill(im, pts + [(0, 1776), (0, 1776)], RIVER, amp=2.4, grain=0.14, alpha=240)
    fill(im, [(0, 1420), (180, 1370), (400, 1400), (560, 1470), (620, 1560),
              (700, 1776), (0, 1776)], RIVER, amp=2.4, grain=0.14, alpha=238)
    line(im, pts, w=3.4, tone=WAVE, alpha=190)
    # 波浪：五道不规则折线，峰处一点白浪尖
    for k, yy in enumerate((1462, 1504, 1548, 1600, 1656)):
        pts = []
        x = -20
        amp = 16 + k * 4
        while x < 780:
            pts.append((x, yy + (amp if (len(pts) % 2) else -amp * 0.5)))
            x += R.uniform(70, 130)
        line(im, pts, w=2.8, tone=WAVE, alpha=180 + k * 6, passes=1)
        for i, (px, py) in enumerate(pts):
            if i % 2 and py < yy:
                line(im, [(px - 8, py + 10), (px, py - 2), (px + 10, py + 12)], w=2.2,
                     tone=(242, 246, 238), alpha=200, passes=1)
    return im


def road(im):
    """一条浅路从底下拐上来，穿山而过。"""
    line(im, [(770, 1776), (706, 1560), (664, 1400), (642, 1280), (656, 1160),
              (676, 1080)], w=44, tone=ROAD, alpha=232, passes=2)
    line(im, [(748, 1776), (692, 1560), (652, 1400), (632, 1280), (646, 1160),
              (668, 1080)], w=2.4, tone=(196, 184, 160), alpha=170)
    line(im, [(760, 1776), (700, 1560), (660, 1400), (640, 1280), (654, 1160),
              (676, 1080)], w=3.0, tone=GRND, alpha=170)
    return im


def gate(im):
    """两山之间的关门：一座门洞、两座方堡，匾上不写字。"""
    cx, cy = 650, 1010
    # 两侧方堡
    for dx in (-138, 138):
        fill(im, [(cx + dx - 44, cy), (cx + dx + 44, cy), (cx + dx + 40, cy + 176),
                  (cx + dx - 40, cy + 176)], GATE, amp=2.4, alpha=246)
        line(im, [(cx + dx - 44, cy), (cx + dx + 44, cy), (cx + dx + 40, cy + 176),
                  (cx + dx - 40, cy + 176), (cx + dx - 44, cy)], w=2.4, tone=GATED,
             alpha=190)
        for k in range(2):
            fill(im, [(cx + dx - 26, cy + 26 + k * 46), (cx + dx + 26, cy + 26 + k * 46),
                      (cx + dx + 26, cy + 56 + k * 46), (cx + dx - 26, cy + 56 + k * 46)],
                 (120, 104, 84), amp=1.4, alpha=200)
    # 门洞（拱）
    fill(im, [(cx - 62, cy + 22), (cx - 62, cy + 126), (cx - 46, cy + 152),
              (cx, cy + 160), (cx + 46, cy + 152), (cx + 62, cy + 126),
              (cx + 62, cy + 22)], (92, 84, 70), amp=2.0, alpha=242)
    line(im, [(cx - 62, cy + 126), (cx - 46, cy + 152), (cx, cy + 160),
              (cx + 46, cy + 152), (cx + 62, cy + 126)], w=2.2, tone=(146, 124, 96),
         alpha=180)
    # 门额：一块空匾
    fill(im, [(cx - 74, cy - 16), (cx + 74, cy - 16), (cx + 74, cy + 14),
              (cx - 74, cy + 14)], (226, 214, 186), amp=1.6, alpha=238)
    line(im, [(cx - 74, cy - 16), (cx + 74, cy - 16), (cx + 74, cy + 14),
              (cx - 74, cy + 14), (cx - 74, cy - 16)], w=2.0, tone=GATED, alpha=180)
    return im


def ruins(im):
    """右前景：三级台基还齐，柱剩半截两根，一片瓦砾。"""
    x0, y0 = 980, 1300
    for k in range(3):
        w = 210 - k * 26
        fill(im, [(x0 - w / 2, y0 - k * 30), (x0 + w / 2, y0 - k * 30),
                  (x0 + w / 2 - 6, y0 - k * 30 + 24), (x0 - w / 2 + 6, y0 - k * 30 + 24)],
             PLAT, amp=2.2, alpha=244)
        line(im, [(x0 - w / 2, y0 - k * 30), (x0 + w / 2, y0 - k * 30)], w=2.2,
             tone=(150, 138, 112), alpha=170, passes=1)
    # 半截柱两根
    for dx, h in ((-62, 132), (52, 84)):
        fill(im, [(x0 + dx - 21, y0 - 90 - h), (x0 + dx + 21, y0 - 90 - h),
                  (x0 + dx + 19, y0 - 90), (x0 + dx - 19, y0 - 90)],
             (206, 194, 168), amp=2.0, alpha=244)
        line(im, [(x0 + dx - 18, y0 - 90 - h), (x0 + dx + 18, y0 - 90 - h)], w=2.4,
             tone=(148, 136, 110), alpha=180)
        # 断口：一高低
        line(im, [(x0 + dx - 16, y0 - 90 - h), (x0 + dx + 2, y0 - 96 - h),
                  (x0 + dx + 16, y0 - 90 - h)], w=2.0, tone=(148, 136, 110), alpha=170)
    # 瓦砾堆：十几片瓦
    wl = [(860, 1330), (900, 1352), (940, 1340), (1010, 1360), (1060, 1344),
          (1108, 1358), (884, 1372), (948, 1378), (1000, 1380), (1052, 1376),
          (1110, 1384)]
    for i, (cx, cy) in enumerate(wl):
        a = R.uniform(-0.6, 0.6)
        wd, ht = R.uniform(16, 34), R.uniform(6, 12)
        dx, dy = math.cos(a) * wd / 2, math.sin(a) * wd / 2
        pts = [(cx - dx, cy - dy), (cx + dx * 0.2, cy + dy - ht * 0.5),
               (cx + dx, cy + dy), (cx - dx * 0.2, cy - dy + ht * 0.5)]
        fill(im, pts, RUBB, amp=1.6, alpha=232)
            # 一点杂草
    for cx, cy in ((920, 1360), (1046, 1362), (1088, 1374)):
        line(im, [(cx, cy), (cx - 8, cy - 24)], w=2.0, tone=(140, 152, 128), alpha=190,
             passes=1)
    return im


def scene(im, final=False):
    bg(im)
    peaks(im)
    river(im)
    road(im)
    gate(im)
    ruins(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 250], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(170))
    ink = Image.new("RGB", (W, H), (242, 234, 216))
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
        sp.caption(ImageDraw.Draw(im), "山坡羊 · 潼关怀古", "元 · 张养浩", [
            "峰峦如聚，波涛如怒，山河表里潼关路。",
            "望西都，意踌躇。",
            "伤心秦汉经行处，宫阙万间都做了土。",
            "兴，百姓苦；亡，百姓苦。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第041课-素描.png"),
                        ("color", "第041课-上色.png"),
                        ("final", "第041课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
