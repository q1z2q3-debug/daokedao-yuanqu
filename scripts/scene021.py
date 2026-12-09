# -*- coding: utf-8 -*-
"""元曲主图 021 沉醉东风·闲居（卢挚）

一图一面目：一幅田园横幅。上方一道远山；中间一株高柳，柳丝垂到地上；
树下一个人侧躺着睡了，一顶斗笠盖在脸上；脚边一只瓦盆，里头还剩半盆浊酒；
前景是几畦瓜田，藤蔓拖着，畦行斜着走。
全画只添田绿一味。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261221)
SKY = (238, 232, 212)
MT = (186, 196, 186)
FIELD = (196, 206, 172)
FIELDD = (168, 182, 148)
TRUNK = (128, 112, 90)
WILLOW = (146, 160, 136)
POT = (168, 130, 100)
WINE = (206, 186, 152)
HAT = (214, 190, 146)
CLOTH = (150, 156, 152)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.12, alpha=248)
    # 远山一道
    pts = [(0, 716)]
    x = 0
    while x < W:
        x += 64
        pts.append((x, 716 - 80 * abs(math.sin(x * .005 + 1.2)) - R.uniform(0, 22)))
    pts += [(W, 716), (W, 800), (0, 800)]
    fill(im, pts, MT, amp=2.6, grain=0.1, alpha=248)
    # 田：几块，由远及近
    for k, col in enumerate(((206, 212, 180), (198, 206, 176), (190, 200, 168))):
        y0 = 790 + k * 250
        fill(im, [(0, y0 + 40), (W, y0 + 20), (W, y0 + 300), (0, y0 + 320)], col,
             amp=3.0, grain=0.12, alpha=248)
        for j in range(7):
            y = y0 + 58 + j * 34
            line(im, [(0, y + j * 5), (W, y - 8 + j * 4)], w=1.8, tone=FIELDD,
                 alpha=80, passes=1)
    # 最近一块：一直铺到纸底
    fill(im, [(0, 1500), (W, 1492), (W, H), (0, H)], (190, 200, 168), amp=3.2,
         grain=0.12, alpha=248)
    return im


def willow(im):
    """一株高柳：枝从顶上垂下，一直垂到人身边。"""
    bx, by = 566, 1500
    branch(im, [(bx, by), (bx - 26, 1250), (bx + 10, 1010), (bx - 14, 830)], 13, 4,
           TRUNK, steps=18)
    # 树冠：一团淡影
    fill(im, ell(bx - 4, 918, 246, 176, 40), WILLOW, amp=3.2, alpha=96)
    # 柳丝：二十来条，长短不一
    for k in range(26):
        t = k / 25.0
        sx = bx - 250 + t * 500
        sy = 860 + 30 * math.sin(t * 3.4)
        pts = [(sx, sy)]
        L = 340 + R.uniform(0, 240)
        for i in range(1, 12):
            u = i / 11.0
            pts.append((sx + 12 * math.sin(u * 4 + k) * u, sy + L * u))
        line(im, pts, w=2.6, tone=(116, 134, 108), alpha=R.randint(180, 225), passes=1)
    return im


def rest(im):
    """人不入画，只留物：斗笠扣在埂上，一把锄头靠在柳树上。"""
    # 斗笠：扣在地上
    hx, hy = 380, 1456
    fill(im, ell(hx, hy, 82, 30, 40), HAT, amp=2.6, grain=0.1, alpha=250)
    fill(im, ell(hx, hy - 18, 40, 20, 30), (222, 200, 158), amp=2.4, alpha=246)
    line(im, ell(hx, hy, 82, 30, 40) + [(hx + 82, hy)], w=2.2, tone=(186, 160, 118),
         alpha=200)
    line(im, [(hx, hy - 36), (hx + 6, hy - 50)], w=3.0, tone=(196, 170, 126), alpha=210)
    # 锄头：长柄斜靠树干，刃在土上
    px0, py0 = 610, 1290
    px1, py1 = 500, 1470
    line(im, [(px0, py0), (px1, py1)], w=8.0, tone=(150, 128, 100), alpha=250, passes=1)
    # 刃：横着，一弯
    blade = [(px1 - 64, py1 + 10), (px1 + 10, py1 + 22), (px1 + 12, py1 - 16),
             (px1 - 56, py1 - 22)]
    fill(im, blade, (128, 132, 132), amp=2.6, alpha=246)
    line(im, blade + [blade[0]], w=2.0, tone=(96, 100, 100), alpha=200)
    return im


def pot(im):
    """脚边一只瓦盆，半盆浊酒。"""
    cx, cy = 820, 1444
    fill(im, ell(cx, cy, 74, 30, 34), POT, amp=2.8, grain=0.1, alpha=250)
    fill(im, [(cx - 22, cy + 12), (cx + 22, cy + 12), (cx + 14, cy + 48), (cx - 14, cy + 48)],
         POT, amp=2.4, alpha=250)
    # 盆口酒面
    fill(im, ell(cx, cy - 2, 54, 18, 30), WINE, amp=2.2, alpha=250)
    line(im, ell(cx, cy, 74, 30, 34) + [(cx + 74, cy)], w=2.0, tone=(140, 106, 80),
         alpha=190)
    # 一只小勺搭在盆沿
    line(im, [(cx + 40, cy - 16), (cx + 96, cy - 56)], w=3.0, tone=(150, 128, 100), alpha=220)
    return im


def vines(im):
    """近畦上几行瓜藤：叶连成一带，两只小瓜。"""
    for k in range(3):
        base = 1600 + k * 80
        pts = [(20, base)]
        for i in range(1, 22):
            u = i / 21.0
            pts.append((20 + u * 1200, base - 18 * math.sin(u * 7 + k * 2)))
        line(im, pts, w=3.0, tone=(126, 146, 116), alpha=190, passes=1)
        for i in range(3, 21, 4):
            px, py = pts[i]
            fill(im, ell(px, py - 16, 30, 18, 22), (146, 166, 132), amp=2.2,
                 alpha=R.randint(205, 238))
            line(im, [(px, py - 2), (px + 14, py - 22)], w=1.6, tone=(120, 140, 112),
                 alpha=160, passes=1)
    for (gx, gy) in ((452, 1746), (960, 1640)):
        fill(im, ell(gx, gy, 34, 28, 26), (178, 190, 148), amp=2.4, alpha=245)
        line(im, [(gx - 14, gy - 8), (gx + 12, gy - 12)], w=1.8, tone=(152, 166, 130),
             alpha=170, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = willow(im)
    im = rest(im)
    im = pot(im)
    im = vines(im)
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
        sp.caption(ImageDraw.Draw(im), "沉醉东风 · 闲居", "元 · 卢挚", [
            "雨过分畦种瓜，",
            "旱时引水浇麻。",
            "共几个田舍翁，",
            "说几句庄家话。",
            "瓦盆边浊酒生涯。",
            "醉里乾坤大，",
            "任他高柳清风睡煞。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第021课-素描.png"),
                        ("color", "第021课-上色.png"),
                        ("final", "第021课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
