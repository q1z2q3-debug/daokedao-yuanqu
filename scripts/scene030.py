# -*- coding: utf-8 -*-
"""元曲主图 030 拨不断·大鱼（王和卿）

一图一面目：海平线压得很低，一条大鱼的脊背从左下拱起、横过整个画心，
脊背正中托着一座小小的岛——岛上一块青石、两棵松、一座小亭；
夕阳一半沉在海平线上，一半露着。
鱼身大得占满下半幅，岛小得像一枚扣子。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261230)
SKY = (246, 240, 226)
SKYD = (232, 222, 202)
SEA = (188, 212, 204)
SEAD = (152, 180, 172)
GOLD = (212, 180, 118)
GOLDD = (168, 136, 82)
ROCK = (150, 150, 138)
ROCKD = (114, 114, 104)
PINE = (96, 118, 92)
SUN = (232, 176, 122)
INKL = (74, 66, 56)

HOR = 830          # 海平线
Y0 = 1240          # 鱼背基准
AMP = 340


def back_y(x):
    t = (x - 60.0) / (W - 120.0)
    t = min(max(t, 0.0), 1.0)
    return Y0 - AMP * math.sin(math.pi * t) ** 1.15


def belly_y(x):
    t = (x - 60.0) / (W - 120.0)
    t = min(max(t, 0.0), 1.0)
    return 1440 - 300 * math.sin(math.pi * t) ** 0.85


def bg(im):
    # 天
    fill(im, [(0, 0), (W, 0), (W, HOR + 8), (0, HOR + 8)], SKY, amp=3.2,
         grain=0.10, alpha=250)
    # 夕阳：一半沉在海里
    fill(im, ell(1046, HOR - 6, 214, 214, 40), SUN, amp=2.4, alpha=250)
    for k in range(3):
        rr = 236 + k * 26
        line(im, ell(1046, HOR - 6, rr, rr, 48) + [(1046 + rr, HOR - 6)], w=2.0,
             tone=(236, 198, 152), alpha=150, passes=1)
    # 海
    fill(im, [(0, HOR), (W, HOR), (W, H), (0, H)], SEA, amp=3.2, grain=0.10,
         alpha=250)
    line(im, [(0, HOR), (W, HOR)], w=3.0, tone=SEAD, alpha=190)
    for k in range(9):
        y = HOR + 40 + k * 74
        for m in range(7):
            x = 40 + m * 200 + (R.uniform(-30, 30))
            w = R.uniform(60, 130)
            line(im, [(x, y), (x + w * 0.5, y - 9), (x + w, y)], w=2.2,
                 tone=SEAD, alpha=160, passes=1)
    return im


def fish(im):
    # 尾鳍：右端三片大扇
    for k, dy in enumerate((-96, 0, 96)):
        fill(im, [(1168, 1260), (W - 10, 1060 + dy), (W - 26, 1200 + dy),
                  (1216, 1330)], (206, 172, 112), amp=2.2, alpha=246)
        line(im, [(1168, 1260), (W - 10, 1060 + dy), (W - 26, 1200 + dy),
                  (1216, 1330)], w=2.4, tone=GOLDD, alpha=180)
    pts = [(x, back_y(x)) for x in range(40, W - 30, 26)]
    low = [(x, belly_y(x)) for x in range(W - 30, 40, -26)]
    fill(im, pts + low, GOLD, amp=3.0, grain=0.10, alpha=250)
    line(im, pts + [[x, belly_y(x)] for x in range(W - 30, 40, -26)] + [pts[0]],
         w=3.0, tone=GOLDD, alpha=190)
    # 脊背一道高光
    hi = [(x, back_y(x) + 26) for x in range(60, W - 50, 30)]
    line(im, hi, w=8, tone=(244, 222, 172), alpha=170, passes=2)
    # 鳞：几道竖弧
    for i in range(22):
        x = 90 + i * 56
        yb, yl = back_y(x), belly_y(x)
        h = yl - yb
        if h < 120:
            continue
        line(im, [(x, yb + 22), (x + 14, yb + h * 0.55), (x, yl - 18)], w=1.8,
             tone=GOLDD, alpha=110, passes=1)
    # 头：左端一只大眼、一张大嘴
    hx, hy = 132, back_y(132) + 250
    fill(im, ell(hx, hy, 150, 146, 34), (214, 182, 120), amp=2.8, alpha=250)
    line(im, ell(hx, hy, 150, 146, 34) + [(hx + 150, hy)], w=3.0, tone=GOLDD,
         alpha=180)
    line(im, [(hx - 46, hy + 108), (hx + 40, hy + 132), (hx + 124, hy + 96)],
         w=3.6, tone=INKL, alpha=190, passes=1)
    line(im, [(hx - 46, hy + 108), (hx - 66, hy + 74)], w=3.0, tone=INKL,
         alpha=160, passes=1)
    fill(im, ell(hx + 48, hy - 34, 44, 44, 24), (246, 240, 222), amp=1.6, alpha=248)
    line(im, ell(hx + 48, hy - 34, 44, 44, 24) + [(hx + 92, hy - 34)], w=2.0,
         tone=INKL, alpha=160)
    fill(im, ell(hx + 52, hy - 34, 18, 18, 16), INKL, amp=1.0, alpha=248)
    fill(im, ell(hx + 58, hy - 40, 6, 6, 10), (250, 246, 232), amp=0.6, alpha=230)
    # 腮线一道，把头与身接起来
    line(im, [(hx + 128, hy - 96), (hx + 150, hy + 6), (hx + 118, hy + 100)],
         w=2.6, tone=GOLDD, alpha=170, passes=1)
    # 背鳍
    for k in range(6):
        x = 300 + k * 130
        y = back_y(x)
        line(im, [(x, y + 8), (x - 26, y - 74), (x + 10, y - 40)], w=3.2,
             tone=GOLDD, alpha=180, passes=1)
    return im


def island(im):
    """脊背正中的小岛：青石、两棵松、一座小亭。"""
    cx, cy, sc = 726, back_y(726) - 10, 1.42
    rock = [(cx - 168, cy + 26), (cx - 120, cy - 46), (cx - 40, cy - 72),
            (cx + 64, cy - 66), (cx + 132, cy - 30), (cx + 162, cy + 26)]
    rock = [(cx + (x - cx) * sc, cy + (y - cy) * sc) for x, y in rock]
    fill(im, rock, ROCK, amp=2.6, grain=0.14, alpha=250)
    line(im, rock + [rock[0]], w=2.4, tone=ROCKD, alpha=190)
    for tx, hh in ((cx - 108, 118), (cx + 96, 96)):
        tx = cx + (tx - cx) * sc
        base = cy - 30 * sc
        line(im, [(tx, base), (tx - 4, base - hh * sc)], w=4.4, tone=ROCKD,
             alpha=210, passes=1)
        for k in range(3):
            yy = base - hh * sc + k * 34 * sc
            ww = (34 - k * 7) * sc
            fill(im, [(tx - ww, yy + 26 * sc), (tx, yy - 12 * sc), (tx + ww, yy + 26 * sc)],
                 PINE, amp=2.0, alpha=246)
    bx, by = cx + 6 * sc, cy - 60 * sc
    w1, w2 = 44 * sc, 26 * sc
    fill(im, [(bx - w1, by - 30 * sc), (bx + w1, by - 30 * sc), (bx + w2, by - 62 * sc),
              (bx - w2, by - 62 * sc)], (168, 148, 120), amp=2.0, alpha=248)
    fill(im, [(bx - 56 * sc, by - 28 * sc), (bx + 56 * sc, by - 28 * sc),
              (bx + 40 * sc, by - 16 * sc), (bx - 40 * sc, by - 16 * sc)],
         (150, 126, 100), amp=1.8, alpha=246)
    for dx in (-30, 30):
        line(im, [(bx + dx * sc, by - 18 * sc), (bx + dx * sc, by + 26 * sc)], w=3.0,
             tone=ROCKD, alpha=200, passes=1)
    return im


def scene(im, final=False):
    bg(im)
    fish(im)
    island(im)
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
        sp.caption(ImageDraw.Draw(im), "拨不断 · 大鱼", "元 · 王和卿", [
            "胜神鳌，夯风涛，",
            "脊梁上轻负着蓬莱岛。",
            "万里夕阳锦背高，翻身犹恨东洋小。",
            "太公怎钓？",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第030课-素描.png"),
                        ("color", "第030课-上色.png"),
                        ("final", "第030课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
