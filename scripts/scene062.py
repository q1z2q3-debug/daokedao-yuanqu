# -*- coding: utf-8 -*-
"""元曲主图 062 沉醉东风·渔夫（白朴）

一图一面目：一个秋日渡口，四样颜色各占一处。
左岸一片黄芦（芦花淡黄），两只渡口木桩；
上堤一株绿杨，斗笠挂在低枝上；
右滩一丛红蓼（红花穗），滩头立一只白鹭；
江面上一只沙鸥点水飞。岸边插一支钓竿，竿下搁一只鱼篓。
「不识字烟波钓叟」——钓叟只留这几件家伙，人不入画。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260812)
SKY = (226, 224, 208)
WATER = (170, 190, 190)
WATER2 = (196, 210, 208)
BANK = (204, 190, 160)
REED = (216, 196, 132)
REED2 = (188, 166, 104)
WILLOW = (150, 170, 120)
WILLOW2 = (122, 146, 96)
POLY = (176, 78, 68)
EGRET = (248, 246, 238)
STRAW = (212, 188, 132)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    # 江：下半
    fill(im, [(0, 1050), (W, 1040), (W, H), (0, H)], WATER, amp=3.0, grain=0.10,
         alpha=246)
    for k in range(6):
        yy = 1110 + k * 110
        line(im, [(80 + k * 30, yy), (1240 - k * 20, yy - 12)], w=2.6, tone=WATER2,
             alpha=150, passes=1)
    return im


def bank(im):
    """左上岸坡 + 渡口木桩。"""
    fill(im, [(0, 760), (470, 800), (560, 1000), (500, 1090), (0, 1110)], BANK,
         amp=2.8, alpha=246)
    for (x, y, h) in ((330, 1030, 130), (430, 1046, 118)):
        fill(im, [(x - 16, y - h), (x + 16, y - h), (x + 14, y + 20), (x - 14, y + 20)],
             (146, 116, 86), amp=2.4, alpha=240)
        fill(im, ell(x, y - h, 20, 12, 10), (166, 136, 102), amp=1.8, alpha=236)
    return im


def reeds(im):
    """黄芦：一丛高芦，芦花淡黄。"""
    for k in range(11):
        x = 60 + k * 34 + R.uniform(-10, 10)
        h = R.uniform(240, 420)
        bend = R.uniform(-40, 40)
        line(im, [(x, 1010), (x + bend * .5, 1010 - h * .6), (x + bend, 1006 - h)],
             w=4.0, tone=REED2, alpha=214, passes=1)
        # 芦穗：一窄条，顶端略弯
        fill(im, [(int(x + bend - 9), int(1006 - h + 46)), (int(x + bend + 9), int(1006 - h + 44)),
                  (int(x + bend + 6), int(1006 - h - 30)), (int(x + bend - 3), int(1006 - h + 12))],
             REED, amp=1.8, alpha=222)
        # 叶
        if k % 2 == 0:
            line(im, [(x, 900), (x + 46, 860)], w=2.0, tone=REED2, alpha=180, passes=1)
    return im


def willow(im):
    """绿杨：一株在上堤，枝条下垂，斗笠挂低枝。"""
    trunk_x = 760
    line(im, [(trunk_x, 980), (trunk_x - 10, 820), (trunk_x + 6, 690)], w=13,
         tone=(120, 100, 76), alpha=228, passes=1)
    branch(im, [(trunk_x + 6, 700), (trunk_x + 40, 660), (trunk_x + 96, 620)], 9, 3,
           (120, 100, 76), alpha=210)
    branch(im, [(trunk_x + 6, 700), (trunk_x - 40, 668), (trunk_x - 96, 634)], 8, 3,
           (120, 100, 76), alpha=210)
    for k in range(5):
        x0 = trunk_x - 60 + k * 44
        line(im, [(trunk_x + 4, 706), (x0 + R.uniform(-14, 14), 640 + R.uniform(-20, 20))],
             w=4.0, tone=(120, 100, 76), alpha=200, passes=1)
    # 团叶
    for k in range(70):
        a = R.uniform(0, 6.283)
        r = R.uniform(20, 150)
        x = trunk_x + 10 + r * math.cos(a)
        y = 640 + r * 0.72 * math.sin(a)
        if y < 520:
            continue
        fill(im, ell(int(x), int(y), R.uniform(10, 16), R.uniform(6, 9), 12),
             WILLOW if k % 3 else WILLOW2, amp=1.4, alpha=196)
    # 下垂枝
    for k in range(3):
        x0 = trunk_x - 70 + k * 62
        line(im, [(x0, 640), (x0 + 8, 760), (x0 + 2, 856)], w=2.4, tone=WILLOW2,
             alpha=170, passes=1)
    # 斗笠挂在低枝
    # 斗笠：锥形，挂在枝上
    fill(im, [(trunk_x - 110, 900), (trunk_x + 26, 896), (trunk_x - 42, 806)], STRAW,
         amp=2.2, alpha=242)
    line(im, [(trunk_x - 110, 900), (trunk_x + 26, 896)], w=3.0, tone=(166, 142, 94),
         alpha=200, passes=1)
    line(im, [(trunk_x - 42, 806), (trunk_x - 48, 760)], w=2.2, tone=(166, 142, 94),
         alpha=190, passes=1)
    return im


def polygonum(im):
    """红蓼：右滩一丛，红花穗。"""
    fill(im, [(860, 1000), (1320, 980), (1328, 1120), (860, 1140)], (208, 196, 166),
         amp=2.8, alpha=244)
    for k in range(7):
        x = 960 + k * 48 + R.uniform(-10, 10)
        h = R.uniform(180, 300)
        line(im, [(x, 1090), (x + R.uniform(-20, 20), 1090 - h)], w=3.0,
             tone=(150, 148, 104), alpha=210, passes=1)
        for j in range(5):
            fill(im, ell(int(x + R.uniform(-10, 10)), int(1090 - h + j * 22 + R.uniform(0, 10)),
                         8, 12, 12), POLY, amp=1.6, alpha=210)
    return im


def egret(im):
    """白鹭：滩头立一只，颈长。"""
    cx, cy = 906, 1148
    fill(im, ell(cx, cy - 54, 44, 30, 16), EGRET, amp=2.2, alpha=244)
    fill(im, ell(cx - 34, cy - 30, 16, 10, 10), EGRET, amp=1.8, alpha=238)
    line(im, [(cx + 26, cy - 76), (cx + 18, cy - 132), (cx + 36, cy - 172)], w=7.0,
         tone=EGRET, alpha=244, passes=1)
    fill(im, ell(cx + 40, cy - 178, 15, 12, 10), EGRET, amp=1.8, alpha=240)
    fill(im, [(cx + 54, cy - 180), (cx + 76, cy - 174), (cx + 54, cy - 168)],
         (218, 176, 96), amp=1.6, alpha=228)
    fill(im, ell(cx + 42, cy - 182, 3, 3, 6), (60, 56, 52), amp=1.2, alpha=220)
    # 腿
    for dx in (-6, 12):
        line(im, [(cx + dx, cy - 26), (cx + dx - 4, cy + 6), (cx + dx - 10, cy + 24)],
             w=3.4, tone=(198, 178, 134), alpha=222, passes=1)
        line(im, [(cx + dx - 10, cy + 24), (cx + dx - 22, cy + 30)], w=2.4,
             tone=(198, 178, 134), alpha=214, passes=1)
    # 一道淡灰勾边，白羽才在水上立得住
    body = ell(cx, cy - 54, 44, 30, 16)
    line(im, body + [body[0]], w=2.0, tone=(190, 188, 178), alpha=170, passes=1)
    line(im, [(cx + 26, cy - 76), (cx + 18, cy - 132), (cx + 36, cy - 172)], w=2.0,
         tone=(190, 188, 178), alpha=160, passes=1)
    # 倒影
    fill(im, ell(cx, cy + 36, 46, 10, 14), (200, 214, 210), amp=1.6, alpha=120)
    return im


def gull(im):
    """沙鸥：江面一只，双翼展开点水。"""
    cx, cy = 470, 1300
    fill(im, [(cx - 96, cy - 26), (cx - 20, cy - 6), (cx - 14, cy + 8), (cx - 84, cy + 4)],
         EGRET, amp=2.0, alpha=236)
    fill(im, [(cx + 96, cy - 30), (cx + 18, cy - 8), (cx + 14, cy + 6), (cx + 84, cy)],
         EGRET, amp=2.0, alpha=236)
    fill(im, ell(cx, cy - 2, 18, 13, 12), EGRET, amp=1.8, alpha=240)
    fill(im, [(cx + 20, cy - 4), (cx + 34, cy + 2), (cx + 20, cy + 6)], (216, 172, 92),
         amp=1.4, alpha=224)
    return im


def gear(im):
    """钓竿插在岸边，竿下搁鱼篓。"""
    line(im, [(232, 1042), (300, 880), (320, 742)], w=4.6, tone=(146, 122, 92),
         alpha=220, passes=1)
    line(im, [(320, 742), (330, 940)], w=1.4, tone=(210, 206, 190), alpha=150, passes=1)
    # 鱼篓
    fill(im, [(154, 986), (226, 978), (236, 1052), (146, 1060)], (196, 168, 112),
         amp=2.4, alpha=240)
    for k in range(4):
        line(im, [(150 + k * 22, 988), (148 + k * 22, 1056)], w=1.8,
             tone=(168, 142, 94), alpha=170, passes=1)
    line(im, [(154, 1016), (232, 1008)], w=1.8, tone=(168, 142, 94), alpha=170, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = bank(im)
    im = reeds(im)
    im = willow(im)
    im = polygonum(im)
    im = egret(im)
    im = gull(im)
    im = gear(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "沉醉东风 · 渔夫", "元 · 白朴", [
            "黄芦岸白蘋渡口，",
            "绿杨堤红蓼滩头。",
            "虽无刎颈交，",
            "却有忘机友，",
            "点秋江白鹭沙鸥。",
            "傲杀人间万户侯，",
            "不识字烟波钓叟。",
        ], title_xy=(74, 112), ink=(48, 44, 34), sub=(104, 96, 82),
           rule=(186, 152, 92))
        return paper_tooth(im)
    return im


def sketch_from(im):
    col = scene(paper())
    mask = edge_mask(col)
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    ink = Image.new("RGB", (W, H), PENCIL)
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.86)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(0, 1050), (1328, 1040)], [(0, 760), (470, 800)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(22):
        x, y = R.uniform(80, 1260), R.uniform(1150, 1700)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=52, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第062课-素描.png"),
                        ("color", "第062课-上色.png"),
                        ("final", "第062课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
