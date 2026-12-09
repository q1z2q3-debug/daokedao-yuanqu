# -*- coding: utf-8 -*-
"""元曲主图 033 庆东原·叹世（马致远）

一图一面目：月色下一顶军帐，帐口半垂；
帐左一根旗杆，旗面软软垂到地上（无风）；
帐右一面鼓，鼓边搁着鼓槌；
帐前地上搁一副空马鞍，鞍上没有人。
地上的草叶间有一点湿痕。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260105)
SKY = (238, 234, 222)
NIGHT = (222, 220, 210)
GROUND = (198, 190, 172)
GROUNDD = (166, 158, 142)
TENT = (214, 202, 178)
TENTD = (172, 158, 134)
TENTL = (232, 222, 200)
FLAG = (176, 132, 108)
WOOD = (160, 136, 104)
WOODD = (124, 102, 76)
DRUM = (186, 132, 96)
MOON = (246, 242, 226)
INKL = (74, 66, 56)

GROUND_Y = 1280


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, GROUND_Y + 20), (0, GROUND_Y + 20)], SKY,
         amp=3.2, grain=0.10, alpha=250)
    # 月
    fill(im, ell(1064, 470, 128, 128, 32), MOON, amp=2.0, alpha=250)
    line(im, ell(1064, 470, 128, 128, 32) + [(1064 + 128, 470)], w=2.2,
         tone=(226, 222, 204), alpha=180)
    for k in range(3):
        r = 152 + k * 26
        line(im, ell(1064, 470, r, r, 40) + [(1064 + r, 470)], w=1.8,
             tone=(230, 226, 210), alpha=120, passes=1)
    # 地
    fill(im, [(0, GROUND_Y), (W, GROUND_Y), (W, H), (0, H)], GROUND, amp=3.0,
         grain=0.12, alpha=248)
    line(im, [(0, GROUND_Y), (W, GROUND_Y + 12)], w=2.6, tone=GROUNDD, alpha=170)
    # 草叶几丛
    for x in (170, 420, 700, 940, 1180):
        for k in range(5):
            line(im, [(x + k * 8, GROUND_Y + 40 + R.uniform(-8, 8)),
                      (x + k * 8 + R.uniform(-16, 16), GROUND_Y - 24 + R.uniform(-16, 10))],
                 w=2.0, tone=GROUNDD, alpha=150, passes=1)
    return im


def tent(im):
    # 帐身：下宽上收，顶上一段弧
    body = [(470, GROUND_Y), (500, 900), (560, 792), (700, 742), (836, 786),
            (892, 894), (930, GROUND_Y)]
    fill(im, body, TENT, amp=2.8, grain=0.12, alpha=250)
    line(im, body + [body[0]], w=3.0, tone=TENTD, alpha=190)
    # 帐顶一段亮
    fill(im, [(560, 792), (700, 742), (836, 786), (700, 800)], TENTL, amp=2.0,
         alpha=240)
    # 帐面折纹三道
    for k, (xa, xb) in enumerate(((566, 596), (836, 812), (700, 690))):
        line(im, [(xa, 800), (xb, 1000), (xa + (6 if k < 2 else -8), GROUND_Y - 6)],
             w=2.0, tone=TENTD, alpha=130, passes=1)
    # 帐口：两片帷子往里垂
    fill(im, [(620, GROUND_Y), (644, 900), (700, 862), (756, 900), (780, GROUND_Y)],
         (192, 178, 154), amp=2.4, alpha=248)
    line(im, [(620, GROUND_Y), (644, 900), (700, 862), (756, 900), (780, GROUND_Y)],
         w=2.6, tone=TENTD, alpha=190)
    # 帐内暗
    fill(im, [(700, 862), (756, 900), (742, GROUND_Y - 20), (700, GROUND_Y - 20)],
         (120, 108, 92), amp=2.0, alpha=210)
    # 帐绳两道
    for x1, x2 in ((500, 380), (892, 1010)):
        line(im, [(x1, 900), (x2, GROUND_Y + 40)], w=3.0, tone=WOODD, alpha=190,
             passes=1)
    return im


def flag(im):
    x = 306
    line(im, [(x, 860), (x - 6, GROUND_Y + 24)], w=7.0, tone=WOOD, alpha=246,
         passes=2)
    fill(im, ell(x, 848, 12, 12, 14), WOODD, amp=1.4, alpha=240)
    # 横档
    line(im, [(x, 884), (x + 104, 878)], w=6.0, tone=WOOD, alpha=242, passes=2)
    # 旗面：无风，整幅软垂到地，下摆不齐
    pts = [(x + 2, 892), (x + 100, 886), (x + 96, 1000), (x + 88, 1120),
           (x + 82, GROUND_Y + 4), (x + 64, GROUND_Y + 22), (x + 40, GROUND_Y + 8),
           (x + 16, GROUND_Y + 30), (x + 2, 1180), (x + 2, 1010)]
    fill(im, pts, FLAG, amp=2.8, grain=0.12, alpha=248)
    line(im, pts + [pts[0]], w=2.6, tone=(140, 100, 80), alpha=190)
    for k in range(2):
        line(im, [(x + 34 + k * 34, 900), (x + 36 + k * 34, 1060),
                  (x + 30 + k * 34, 1250)], w=2.0, tone=(140, 100, 80), alpha=120,
             passes=1)
    return im


def drum(im):
    cx, cy = 1030, 1180
    # 三足架
    for dx in (-84, 0, 84):
        line(im, [(cx + dx, cy + 62), (cx + dx * 1.28, GROUND_Y + 26)], w=7,
             tone=WOODD, alpha=222, passes=1)
    line(im, [(cx - 96, cy + 100), (cx + 96, cy + 96)], w=5, tone=WOODD, alpha=200,
         passes=1)
    # 鼓身：立着的木桶
    fill(im, [(cx - 84, cy - 80), (cx + 84, cy - 80), (cx + 92, cy + 60),
              (cx - 92, cy + 60)], DRUM, amp=2.6, alpha=250)
    line(im, [(cx - 84, cy - 80), (cx + 84, cy - 80), (cx + 92, cy + 60),
              (cx - 92, cy + 60), (cx - 84, cy - 80)], w=2.8, tone=(138, 94, 68),
         alpha=190)
    # 鼓面（上）
    fill(im, ell(cx, cy - 80, 84, 30, 26), (214, 176, 138), amp=2.2, alpha=250)
    line(im, ell(cx, cy - 80, 84, 30, 26) + [(cx + 84, cy - 80)], w=2.6,
         tone=(150, 108, 78), alpha=190)
    # 鼓钉两圈
    for k in range(7):
        xx = cx - 72 + k * 24
        fill(im, ell(xx, cy - 44, 4.2, 4.2, 10), (244, 222, 186), amp=0.8, alpha=232)
        fill(im, ell(xx, cy + 20, 4.2, 4.2, 10), (244, 222, 186), amp=0.8, alpha=232)
    # 鼓槌搁在地上
    line(im, [(cx + 128, GROUND_Y + 8), (cx + 214, GROUND_Y - 14)], w=5,
         tone=WOOD, alpha=240, passes=2)
    fill(im, ell(cx + 224, GROUND_Y - 16, 12, 12, 12), (170, 130, 100), amp=1.4,
         alpha=240)
    return im


def saddle(im):
    """帐前一副空鞍，架在 A 形木架上。"""
    x, y = 232, 1348
    for dx in (-62, 62):
        line(im, [(x + dx, y + 70), (x + dx * 0.72, y + 190)], w=7, tone=WOODD,
             alpha=228, passes=1)
        line(im, [(x + dx, y + 70), (x + dx * 1.18, y + 190)], w=7, tone=WOODD,
             alpha=228, passes=1)
    line(im, [(x - 84, y + 76), (x + 84, y + 72)], w=7, tone=WOODD, alpha=232,
         passes=1)
    # 鞍身：一道弧座
    fill(im, [(x - 80, y + 10), (x - 52, y - 34), (x + 40, y - 38),
              (x + 78, y - 4), (x + 64, y + 56), (x - 62, y + 60)],
         (152, 106, 76), amp=2.6, alpha=250)
    line(im, [(x - 80, y + 10), (x - 52, y - 34), (x + 40, y - 38), (x + 78, y - 4),
              (x + 64, y + 56), (x - 62, y + 60), (x - 80, y + 10)], w=2.6,
         tone=(112, 76, 54), alpha=190)
    # 鞍座一道深槽（空着）
    fill(im, [(x - 46, y - 12), (x + 34, y - 14), (x + 30, y + 22), (x - 42, y + 24)],
         (104, 74, 56), amp=2.0, alpha=232)
    # 一点月光落在鞍前
    line(im, [(x - 40, y - 30), (x + 30, y - 32)], w=3, tone=(206, 176, 140),
         alpha=170, passes=1)
    # 地上一滴：一小片湿痕
    fill(im, ell(572, GROUND_Y + 96, 48, 17, 20), (168, 158, 140), amp=1.6, alpha=200)
    fill(im, ell(572, GROUND_Y + 96, 26, 10, 14), (144, 134, 118), amp=1.2, alpha=200)
    return im


def scene(im, final=False):
    bg(im)
    flag(im)
    tent(im)
    drum(im)
    saddle(im)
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
        sp.caption(ImageDraw.Draw(im), "庆东原 · 叹世", "元 · 马致远", [
            "明月闲旌旆，秋风助鼓鼙，",
            "帐前滴尽英雄泪。",
            "楚歌四起，乌骓漫嘶，虞美人兮，",
            "不如醉还醒，醒而醉。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第033课-素描.png"),
                        ("color", "第033课-上色.png"),
                        ("final", "第033课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
