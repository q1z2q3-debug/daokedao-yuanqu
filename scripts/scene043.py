# -*- coding: utf-8 -*-
"""元曲主图 043 山坡羊·北邙山怀古（张养浩）

一图一面目：北邙是一片低缓的坟丘——不画山尖，只画五个土包，一个挨着一个，
土色浅浅的。丘间立三块石碑：一块断顶、一块歪斜、一块只剩半截；碑面全是
空白，一个字也不留（「碑铭残缺应难认」）。半空里六道风线成排地斜过去
（「悲风成阵」）；贴地的荒烟低低伏着、几缕往上爬（「荒烟埋恨」）。远山
只留一线极淡的脊，几乎要化进天色里。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260115)
SKY = (236, 230, 214)
FAR = (196, 194, 178)
SOIL = (188, 170, 140)
SOIL2 = (162, 144, 118)
SOIL3 = (120, 106, 88)
GRASS = (152, 160, 128)
STONE = (224, 218, 200)
STONE2 = (136, 128, 110)
SMOKE = (212, 206, 192)
GROUND = (208, 196, 172)
GRND = (168, 156, 134)
GY = 1246


def add_smoke(im, blobs, blur=24):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for cx, cy, rx, ry, al in blobs:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                  fill=(SMOKE[0], SMOKE[1], SMOKE[2], al))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    # 远山一线，极淡
    fill(im, [(0, 880), (220, 838), (430, 872), (660, 826), (900, 866),
              (1140, 830), (1328, 862), (1328, 900), (0, 900)], FAR, amp=2.4,
         alpha=170)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12,
         alpha=246)
    line(im, [(0, GY), (W, GY + 8)], w=2.6, tone=GRND, alpha=170)
    return im


def mound(im, cx, r, h, tone=SOIL):
    pts = [(cx + r * math.cos(math.radians(a)), GY - h * math.sin(math.radians(a)))
           for a in range(0, 181, 6)]
    pts = [(x, min(y, GY - 2)) for x, y in pts]
    fill(im, pts, tone, amp=2.4, grain=0.12, alpha=244)
    line(im, pts, w=2.4, tone=SOIL3, alpha=170)
    # 阳面亮一档（左坡）
    fill(im, [(cx + r * 0.9, GY - 4), (cx + r * 0.4, GY - h * 0.9),
              (cx + r * 0.1, GY - h), (cx + r * 0.1, GY - 4)], (212, 198, 172),
         amp=2.0, alpha=200)
    return im


def mounds(im):
    for cx, r, h in ((150, 210, 118), (392, 172, 84), (700, 230, 132),
                     (1010, 178, 92), (1230, 150, 66)):
        mound(im, cx, r, h)
    # 丘上一两丛短草
    for cx, cy in ((300, 1186), (640, 1160), (960, 1188), (1150, 1206)):
        for k in range(4):
            dx = R.uniform(-12, 12)
            line(im, [(cx + dx, cy), (cx + dx * 1.5, cy - R.uniform(14, 30))], w=2.0,
                 tone=GRASS, alpha=190, passes=1)
    return im


def steles(im):
    """三块碑：断顶、歪斜、半截。碑面全空。"""
    # 一：高碑，顶上断了一角
    x, y = 470, GY - 20
    pts = [(x - 42, y), (x - 42, y - 232), (x - 10, y - 258), (x + 20, y - 244),
           (x + 42, y - 256), (x + 42, y)]
    fill(im, pts, STONE, amp=2.2, alpha=246)
    line(im, pts, w=3.0, tone=STONE2, alpha=200)
    # 碑座
    fill(im, [(x - 62, y - 10), (x + 62, y - 10), (x + 56, y + 30), (x - 56, y + 30)],
         (186, 178, 156), amp=2.0, alpha=244)
    line(im, [(x - 62, y - 10), (x + 62, y - 10)], w=2.2, tone=STONE2, alpha=170)
    # 二：歪的矮碑（整体斜 8 度）
    x2, y2 = 812, GY - 14
    sk = 0.14
    pts2 = [(x2 - 34 - 40 * sk, y2), (x2 - 34 + 60 * sk, y2 - 156),
            (x2 + 34 + 60 * sk, y2 - 156), (x2 + 34 - 40 * sk, y2)]
    fill(im, pts2, (200, 192, 172), amp=2.2, alpha=244)
    line(im, pts2, w=3.0, tone=STONE2, alpha=196)
    fill(im, [(x2 - 44 - 40 * sk, y2 - 4), (x2 + 44 - 40 * sk, y2 - 4),
              (x2 + 40 - 40 * sk, y2 + 22), (x2 - 40 - 40 * sk, y2 + 22)],
         (186, 178, 156), amp=2.0, alpha=240)
    # 三：半截碑，只剩腰以下
    x3, y3 = 1120, GY - 16
    fill(im, [(x3 - 36, y3), (x3 - 36, y3 - 92), (x3 - 18, y3 - 82),
              (x3 + 6, y3 - 96), (x3 + 36, y3 - 84), (x3 + 36, y3)], STONE,
         amp=2.2, alpha=244)
    line(im, [(x3 - 36, y3 - 92), (x3 - 18, y3 - 82), (x3 + 6, y3 - 96),
              (x3 + 36, y3 - 84)], w=2.2, tone=STONE3 if False else STONE2, alpha=180)
    # 倒在地上的一块断碑片
    fill(im, [(x3 + 62, GY + 18), (x3 + 134, GY + 6), (x3 + 140, GY + 34),
              (x3 + 68, GY + 44)], (196, 188, 168), amp=2.0, alpha=238)
    line(im, [(x3 + 62, GY + 18), (x3 + 134, GY + 6), (x3 + 140, GY + 34),
              (x3 + 68, GY + 44), (x3 + 62, GY + 18)], w=2.0, tone=STONE2, alpha=160)
    return im


def wind(im):
    """六道成排的风线，斜斜往上收。"""
    for k, (yy, x0, ln, al) in enumerate(((700, 120, 420, 130), (752, 210, 360, 150),
                                          (806, 140, 300, 120), (860, 600, 380, 140),
                                          (912, 700, 330, 120), (970, 520, 260, 100))):
        pts = [(x0, yy), (x0 + ln * 0.55, yy - 14), (x0 + ln, yy - 4)]
        line(im, pts, w=4.2, tone=(248, 242, 226), alpha=al + 40, passes=1)
    return im


def smoke(im):
    """荒烟：贴地低伏的一道，三四缕往上爬。"""
    blobs = []
    for k in range(18):
        cx = 20 + k * 76
        blobs.append((cx, 1206 + math.sin(k * 1.1) * 10, 54, 22, 74))
    for cx, h, al in ((320, 130, 52), (720, 160, 48), (1060, 120, 44)):
        for t in range(4):
            yy = 1214 - h * t / 4
            rx = 14 + t * 7
            blobs.append((cx + math.sin(t * 1.2) * 14, yy, rx, rx * 1.2, al))
    return add_smoke(im, blobs, blur=30)


def foreground(im):
    """前景：枯草七八簇、碎石几块，把空着的下半幅填住。"""
    for cx, cy, sc in ((180, 1560, 1.0), (420, 1640, 1.15), (660, 1520, 0.9),
                       (900, 1660, 1.2), (1130, 1540, 1.0), (300, 1440, 0.8),
                       (1240, 1700, 1.05)):
        for k in range(6):
            dx = R.uniform(-20, 20) * sc
            line(im, [(cx + dx, cy), (cx + dx * 1.8, cy - R.uniform(30, 70) * sc)],
                 w=2.4, tone=(150, 156, 120), alpha=195, passes=1)
    for cx, cy, r in ((560, 1700, 22), (1040, 1610, 16), (240, 1650, 14),
                      (820, 1580, 12)):
        fill(im, ell(cx, cy, r, r * 0.62, 14), (176, 162, 138), amp=1.6, alpha=232)
        line(im, ell(cx, cy, r, r * 0.62, 14) + [(cx + r, cy)], w=1.8,
             tone=(134, 122, 102), alpha=170, passes=1)
    # 地上几道淡痕（风过）
    for yy, x0, ln in ((1380, 120, 300), (1470, 760, 340)):
        line(im, [(x0, yy), (x0 + ln * 0.5, yy - 6), (x0 + ln, yy)], w=2.6,
             tone=(224, 210, 186), alpha=120, passes=1)
    return im


def scene(im, final=False):
    bg(im)
    mounds(im)
    steles(im)
    wind(im)
    im = smoke(im)
    foreground(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 250], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(170))
    ink = Image.new("RGB", (W, H), (240, 234, 216))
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
        sp.caption(ImageDraw.Draw(im), "山坡羊 · 北邙山怀古", "元 · 张养浩", [
            "悲风成阵，荒烟埋恨，碑铭残缺应难认。",
            "知他是汉朝君，晋朝臣？",
            "把风云庆会消磨尽，都做北邙山下尘。",
            "便是君，也唤不应；便是臣，也唤不应。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第043课-素描.png"),
                        ("color", "第043课-上色.png"),
                        ("final", "第043课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
