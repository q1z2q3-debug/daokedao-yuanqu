# -*- coding: utf-8 -*-
"""元曲主图 018 折桂令·春情（徐再思）

一图一面目：夜。一边半明，一边半昏——
窗外半边月，桌上半明半昏的一盏灯；灯旁一只香炉，一缕余香细线一样升到月边。
全画只以「光」为色：灯黄一半、月白一半。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261218)
NIGHT = (214, 219, 222)
ROOM = (222, 212, 192)
TABLE = (176, 158, 134)
LAMP = (245, 214, 148)
LAMPD = (198, 168, 108)
MOON = (250, 248, 232)
PORC = (150, 164, 158)


WARM = (224, 208, 180)
COOL = (210, 216, 220)
TABLE = (172, 154, 130)
TABLED = (146, 128, 106)
LAMP = (246, 212, 140)
MOON = (250, 248, 232)
PORC = (148, 162, 156)


def glow(im, cx, cy, r, color, a=64, blur=90):
    lay = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    im.paste(Image.blend(im, ImageChops.lighter(im, lay), a / 255.0))
    return im


def bg(im):
    fill(im, [(0, 0), (640, 0), (640, H), (0, H)], WARM, amp=3.2, grain=0.12, alpha=248)
    fill(im, [(640, 0), (W, 0), (W, H), (640, H)], COOL, amp=3.2, grain=0.12, alpha=248)
    # 一道极淡的接缝，不画线
    fill(im, [(636, 0), (648, 0), (648, H), (636, H)], (188, 182, 172), amp=2, alpha=90)
    return im


def moon(im):
    x, y, r = 986, 396, 98
    glow(im, x, y, 250, MOON, a=46, blur=110)
    disc = ell(x, y, r, r, 48)
    fill(im, disc, MOON, amp=1.6, grain=0.06, alpha=252)
    fill(im, ell(x - 52, y - 10, r * .99, r * .99, 48), COOL, amp=2, alpha=252)
    line(im, [(x + 4, y - r + 6), (x + r - 4, y)], w=1.4, tone=(236, 234, 214), alpha=110)
    return im


def table(im):
    fill(im, [(70, 1206), (W - 70, 1200), (W - 88, 1332), (88, 1338)], TABLE,
         amp=3.2, grain=0.13, alpha=250)
    line(im, [(70, 1206), (W - 70, 1200)], w=2.4, tone=TABLED, alpha=190)
    fill(im, [(48, 1332), (W - 48, 1326), (W - 34, H), (34, H)], (160, 144, 122),
         amp=3.4, grain=0.12, alpha=244)
    line(im, [(48, 1332), (W - 48, 1326)], w=2.0, tone=(132, 118, 98), alpha=150)
    return im


def lamp(im):
    """油灯一盏：碟、焰、光只往左边铺。"""
    cx, cy = 402, 1190
    glow(im, cx - 40, cy - 60, 210, LAMP, a=96, blur=86)
    # 碟
    bowl = [(cx - 66, cy - 12), (cx + 66, cy - 12), (cx + 44, cy + 18), (cx - 44, cy + 18)]
    fill(im, bowl, (176, 152, 122), amp=2.6, grain=0.1, alpha=250)
    fill(im, [(cx - 66, cy - 12), (cx + 66, cy - 12), (cx + 58, cy - 4), (cx - 58, cy - 4)],
         (196, 172, 140), amp=2, alpha=190)
    # 灯柱与焰
    line(im, [(cx, cy - 12), (cx, cy - 30)], w=5.0, tone=(150, 128, 100), alpha=220)
    tip = [(cx, cy - 30)]
    for k in range(1, 13):
        t = k / 12.0
        tip.append((cx + 16 * math.sin(t * 2.6) * t, cy - 30 - k * 7))
    fill(im, tip + [(cx + 7, cy - 28), (cx - 7, cy - 28)], (252, 226, 156), amp=2.2, alpha=250)
    fill(im, [(cx, cy - 30)] + tip[1:6] + [(cx - 5, cy - 30)], (255, 246, 214), amp=1.4, alpha=250)
    return im


def censer(im):
    cx, cy = 636, 1184
    body = [(cx - 54, cy - 22), (cx + 54, cy - 22), (cx + 40, cy + 22), (cx - 40, cy + 22)]
    fill(im, body, PORC, amp=2.6, grain=0.1, alpha=250)
    fill(im, [(cx - 54, cy - 22), (cx + 54, cy - 22), (cx + 48, cy - 12), (cx - 48, cy - 12)],
         (170, 182, 176), amp=2, alpha=190)
    for dx in (-30, 0, 30):
        line(im, [(cx + dx, cy + 22), (cx + dx * .9, cy + 34)], w=3.6,
             tone=(110, 122, 116), alpha=220, passes=1)
    line(im, [(cx, cy - 22), (cx, cy - 40)], w=2.0, tone=(150, 128, 100), alpha=210)
    # 一缕余香：一线，绕过灯，升到月
    pts = [(cx, cy - 40)]
    for k in range(1, 34):
        t = k / 33.0
        pts.append((cx + 40 * math.sin(t * 5.2) * t + 150 * t,
                    cy - 40 - k * 24))
    line(im, pts, w=3.0, tone=(168, 168, 158), alpha=200, passes=1)
    line(im, [(cx, cy - 40)] + pts[1:], w=1.4, tone=(226, 226, 216), alpha=150, passes=1)
    return im


def chair(im):
    """前景：一只木架，一件旧衣搭在上头 —— 人不在。"""
    # 架：两立柱、一横杆
    line(im, [(138, 1436), (150, 1776)], w=12, tone=(126, 108, 86), alpha=250, passes=1)
    line(im, [(352, 1440), (344, 1776)], w=12, tone=(126, 108, 86), alpha=250, passes=1)
    line(im, [(126, 1436), (364, 1440)], w=10, tone=(138, 118, 94), alpha=250, passes=1)
    # 衣：搭过横杆，两袖垂下来
    fill(im, [(150, 1446), (346, 1450), (330, 1560), (300, 1648), (196, 1660),
              (166, 1560)], (128, 136, 146), amp=3, grain=0.12, alpha=250)
    fill(im, [(150, 1446), (346, 1450), (338, 1496), (158, 1492)], (152, 160, 168),
         amp=2.6, alpha=200)
    line(im, [(150, 1560), (196, 1660), (300, 1648), (330, 1560)], w=2.2,
         tone=(104, 112, 122), alpha=200)
    line(im, [(238, 1500), (246, 1640)], w=2.0, tone=(112, 120, 130), alpha=190)
    return im


def scene(im, final=False):
    im = bg(im)
    im = moon(im)
    im = table(im)
    im = lamp(im)
    im = censer(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (244, 238, 220))
    return Image.composite(im, ink, mask)


def paper_tooth(im):
    n = Image.effect_noise((W, H), 10)
    return ImageChops.add(im, Image.merge("RGB", [n.point(lambda v: int(v * 0.022))] * 3))


def sketch_from(im):
    mask = edge_mask(scene(paper()))
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    return Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                           mask.point(lambda v: int(v * 0.82)))


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "折桂令 · 春情", "元 · 徐再思", [
            "平生不会相思，才会相思，便害相思。",
            "身似浮云，心如飞絮，气若游丝。",
            "空一缕余香在此，盼千金游子何之。",
            "证候来时，正是何时？",
            "灯半昏时，月半明时。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第018课-素描.png"),
                        ("color", "第018课-上色.png"),
                        ("final", "第018课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
