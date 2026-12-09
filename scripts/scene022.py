# -*- coding: utf-8 -*-
"""元曲主图 022 人月圆·山中书事（张可久）

一图一面目：山中一角静物。上有一枝老松斜垂，针叶成簇；
远处一抹淡山；石台上摞着三卷书，旁边一只陶壶坐在小炉上冒气，
再远一点一只酒瓮封着红布，脚边一只粗茶盏。
全画只添松绿与封红两处颜色。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261222)
SKY = (240, 234, 214)
MT = (198, 204, 194)
PINE = (100, 116, 96)
PINED = (78, 94, 78)
STONE = (182, 180, 172)
STONED = (152, 150, 142)
CLAY = (166, 130, 100)
CLAYD = (136, 102, 78)
BOOK = (202, 190, 166)
BOOKD = (176, 160, 134)
SEALRED = (172, 66, 54)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.12, alpha=248)
    pts = [(0, 700)]
    x = 0
    while x < W:
        x += 70
        pts.append((x, 700 - 70 * abs(math.sin(x * .0047 + .8)) - R.uniform(0, 20)))
    pts += [(W, 700), (W, 790), (0, 790)]
    fill(im, pts, MT, amp=2.6, grain=0.1, alpha=246)
    return im


def pine(im):
    """老松一枝：一段横斜的干，三处分枝，针叶成团，压在纸的右上。"""
    trunk = [(1256, 168), (1150, 214), (1044, 250), (946, 292), (880, 344)]
    branch(im, trunk, 15, 4, (118, 102, 80), steps=18)
    # 三处分枝，往下挂
    nodes = [(1060, 246), (968, 290), (900, 336)]
    for k, (x, y) in enumerate(nodes):
        line(im, [(x, y), (x - 54, y + 56), (x - 78, y + 118)], w=4.0,
             tone=(110, 94, 74), alpha=235, passes=1)
        line(im, [(x - 20, y + 24), (x + 46, y + 52), (x + 80, y + 96)], w=3.0,
             tone=(110, 94, 74), alpha=215, passes=1)
        # 针团：一团底色 + 一圈短针
        for (cx, cy) in ((x - 78, y + 150), (x + 80, y + 120)):
            fill(im, ell(cx, cy, 74, 44, 30), PINE, amp=3.2, alpha=150)
            for a in range(16):
                ang = 2.2 + a * 0.30
                ln = 46 + R.uniform(0, 18)
                line(im, [(cx, cy), (cx + ln * math.cos(ang), cy + ln * math.sin(ang))],
                     w=2.0, tone=PINED, alpha=R.randint(180, 225), passes=1)
                ang2 = -1.1 + a * 0.24
                line(im, [(cx, cy), (cx + ln * math.cos(ang2), cy + ln * math.sin(ang2))],
                     w=1.8, tone=PINE, alpha=R.randint(160, 205), passes=1)
    # 干上一点苔
    for _ in range(8):
        dab(im, [(R.uniform(890, 1240), R.uniform(180, 340))], (132, 140, 112), r=7, n=1,
            alpha=140)
    return im


def stones(im):
    """石台：一大块，边上再压一块小的。"""
    fill(im, [(60, 1176), (W - 60, 1168), (W - 40, 1420), (44, 1430)], STONE,
         amp=3.2, grain=0.12, alpha=250)
    line(im, [(60, 1176), (W - 60, 1168)], w=2.6, tone=STONED, alpha=190)
    fill(im, [(44, 1420), (W - 40, 1414), (W - 24, H), (24, H)], (168, 166, 158),
         amp=3.4, grain=0.12, alpha=246)
    line(im, [(44, 1420), (W - 40, 1414)], w=2.2, tone=(140, 138, 130), alpha=160)
    # 石纹
    for k in range(4):
        y = 1240 + k * 44
        line(im, [(80, y), (W - 90, y - 6)], w=1.8, tone=STONED, alpha=70, passes=1)
    return im


def books(im):
    """三卷书，摞着，压一块小石。"""
    x0, y0 = 168, 1156
    for k in range(3):
        dy = k * 46
        off = k * 8
        fill(im, [(x0 + off, y0 - dy), (x0 + 300 + off, y0 - dy - 8),
                  (x0 + 292 + off, y0 - dy + 34), (x0 + off - 8, y0 - dy + 42)], BOOK,
             amp=2.6, grain=0.1, alpha=250)
        line(im, [(x0 + off, y0 - dy), (x0 + 300 + off, y0 - dy - 8)], w=2.0,
             tone=BOOKD, alpha=190)
        # 书口：几道横线
        for j in range(3):
            line(im, [(x0 + off + 6, y0 - dy + 10 + j * 8), (x0 + 290 + off, y0 - dy + 6 + j * 8)],
                 w=1.4, tone=BOOKD, alpha=120, passes=1)
    # 压书小石
    fill(im, ell(x0 + 150, y0 - 132, 56, 26, 26), (170, 168, 160), amp=2.4, alpha=246)
    return im


def kettle(im):
    """陶壶坐在小炉上，壶嘴一线白汽。"""
    cx, cy = 780, 1104
    # 三块石支着，底下一点炭火
    for dx in (-66, 0, 66):
        fill(im, ell(cx + dx, cy + 52, 26, 20, 22), (156, 152, 144), amp=2.4, alpha=246)
    fill(im, ell(cx, cy + 58, 74, 16, 24), (96, 88, 80), amp=2.4, alpha=240)
    flame = [(cx - 14, cy + 62)]
    for i in range(1, 9):
        t = i / 8.0
        flame.append((cx + 9 * math.sin(t * 3.1), cy + 62 - t * 30))
    fill(im, flame + [(cx + 14, cy + 62)], (234, 148, 84), amp=2.4, alpha=232)
    # 壶身
    body = [(cx - 86, cy - 8), (cx + 86, cy - 8), (cx + 74, cy + 26),
            (cx + 58, cy + 44), (cx - 58, cy + 44), (cx - 74, cy + 26)]
    fill(im, body, CLAY, amp=2.8, grain=0.1, alpha=250)
    fill(im, [(cx - 86, cy - 8), (cx + 86, cy - 8), (cx + 74, cy + 6), (cx - 74, cy + 6)],
         (190, 156, 118), amp=2.2, alpha=200)
    # 盖：一顶小圆盖，中央一颗纽
    fill(im, ell(cx, cy - 16, 56, 22, 26), (180, 146, 110), amp=2.4, alpha=248)
    line(im, ell(cx, cy - 16, 56, 22, 26) + [(cx + 56, cy - 16)], w=2.2,
         tone=(136, 104, 80), alpha=200)
    fill(im, ell(cx, cy - 34, 12, 11, 18), (150, 116, 88), amp=2, alpha=242)
    # 嘴
    line(im, [(cx + 84, cy - 2), (cx + 138, cy - 30)], w=6.0, tone=CLAY, alpha=240, passes=1)
    line(im, [(cx + 138, cy - 30), (cx + 146, cy - 44)], w=4.0, tone=CLAYD, alpha=230,
         passes=1)
    # 提梁
    handle = []
    for i in range(13):
        t = i / 12.0
        handle.append((cx - 60 + 120 * t, cy - 26 - 76 * math.sin(t * math.pi)))
    line(im, handle, w=4.0, tone=(150, 118, 90), alpha=220, passes=1)
    # 白汽：一线，弯着上去
    pts = [(cx + 146, cy - 46)]
    for i in range(1, 16):
        pts.append((cx + 146 + 26 * math.sin(i * .55) * (i / 15.0) + 20 * i / 15.0,
                    cy - 46 - i * 26))
    line(im, pts, w=2.4, tone=(232, 232, 224), alpha=170, passes=1)
    return im


def jar(im):
    """酒瓮：封着红布，瓮身圆。"""
    cx, cy = 1084, 1180
    body = [(cx - 96, cy - 40), (cx + 96, cy - 40), (cx + 120, cy + 60),
            (cx + 84, cy + 150), (cx - 84, cy + 150), (cx - 120, cy + 60)]
    fill(im, body, CLAYD, amp=3, grain=0.12, alpha=250)
    fill(im, [(cx - 96, cy - 40), (cx - 30, cy - 40), (cx - 50, cy + 150), (cx - 84, cy + 150)],
         (158, 122, 94), amp=2.6, alpha=200)
    # 封口的红布
    fill(im, ell(cx, cy - 48, 104, 40, 30), SEALRED, amp=2.6, grain=0.1, alpha=246)
    line(im, ell(cx, cy - 48, 104, 40, 30) + [(cx + 104, cy - 48)], w=2.4,
         tone=(132, 48, 40), alpha=200)
    # 扎绳
    line(im, [(cx - 96, cy - 20), (cx + 96, cy - 20)], w=3.0, tone=(206, 186, 152),
         alpha=210, passes=1)
    for dx in (-40, 10, 56):
        line(im, [(cx + dx, cy - 76), (cx + dx - 6, cy - 44)], w=1.8,
             tone=(150, 60, 50), alpha=150, passes=1)
    # 肩上的纹一道
    line(im, [(cx - 104, cy + 6), (cx + 104, cy + 6)], w=2.0, tone=(120, 88, 68),
         alpha=170, passes=1)
    # 一只粗茶盏，就在瓮脚
    fill(im, ell(cx - 190, cy + 128, 40, 16, 24), (190, 186, 176), amp=2.4, alpha=246)
    fill(im, wedge(0, 0, 0, 0) if False else [(cx - 222, cy + 130), (cx - 158, cy + 130),
              (cx - 166, cy + 164), (cx - 214, cy + 164)], (206, 202, 190), amp=2.2, alpha=240)
    return im


def scene(im, final=False):
    im = bg(im)
    im = pine(im)
    im = stones(im)
    im = books(im)
    im = kettle(im)
    im = jar(im)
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
        sp.caption(ImageDraw.Draw(im), "人月圆 · 山中书事", "元 · 张可久", [
            "兴亡千古繁华梦，诗眼倦天涯。",
            "孔林乔木，吴宫蔓草，楚庙寒鸦。",
            "数间茅舍，藏书万卷，投老村家。",
            "山中何事？",
            "松花酿酒，春水煎茶。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第022课-素描.png"),
                        ("color", "第022课-上色.png"),
                        ("final", "第022课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
