# -*- coding: utf-8 -*-
"""元曲主图 013 青哥儿·十二月（马致远）

一图一面目：这一幅是近景特写——一枝老梅从左下斜到右上，枝背压着雪；
右下只露一角屋檐，檐下垂一盏红灯笼。人不出场，年味在灯上。
色只添灯红一味，其余雪白、枝墨、纸黄。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261213)

SKY = (232, 228, 214)
SNOW = (246, 244, 232)
SNOW_D = (214, 212, 198)
WOOD = (92, 82, 72)
RED = (184, 62, 52)
RED_D = (146, 40, 36)
LAMP_L = (244, 200, 140)
PETAL = (234, 208, 206)


def sky(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.4, grain=0.12, alpha=248)
    # 雪坡：只在下缘一线，托住屋檐
    fill(im, [(0, 1620), (W, 1580), (W, H), (0, H)], SNOW, amp=3.6, grain=0.12, alpha=246)
    line(im, [(0, 1620), (500, 1600), (900, 1608), (W, 1580)], w=2.4,
         tone=(206, 208, 194), alpha=160)
    return im


def trunk(im):
    trunk_pts = [(140, 1660), (300, 1470), (430, 1300), (520, 1120), (650, 990),
                 (800, 880), (930, 800), (1040, 748)]
    branch(im, trunk_pts, 32, 9, (86, 78, 70), steps=30)
    # 侧枝：三条，各有长短
    tips = []
    for (bx, by), (ex, ey), w in [((430, 1300), (230, 1180), 8),
                                  ((560, 1100), (720, 940), 7),
                                  ((800, 880), (620, 760), 7),
                                  ((960, 790), (1130, 640), 6)]:
        line(im, [(bx, by), ((bx + ex) / 2, (by + ey) / 2), (ex, ey)], w=w,
             tone=(86, 78, 70), passes=1)
        tips.append((ex, ey))
    # 枝背压雪：沿枝上侧一条白，宽窄不一
    line(im, [(p[0], p[1] - 16) for p in trunk_pts], w=13, tone=SNOW, alpha=235)
    for k in range(18):
        t = k / 17.0
        x = 140 + t * (1040 - 140); y = 1660 + t * (748 - 1660)
        fill(im, ell(x + R.uniform(-6, 10), y - 26 - R.uniform(0, 10),
                     R.uniform(12, 26), R.uniform(5, 9), 12), SNOW, amp=1.6, alpha=240)
    # 树皮：几道竖纹
    for k in range(12):
        t = 0.1 + k * 0.07
        x = 140 + t * (1040 - 140); y = 1660 + t * (748 - 1660)
        line(im, [(x, y), (x - 6, y - R.uniform(20, 46))], w=2.0, tone=(64, 58, 52),
             alpha=110, passes=1)
    return im, tips


def flowers(im, tips):
    spots = [(230, 1180), (720, 940), (620, 760), (1130, 640), (930, 800), (520, 1120),
             (400, 1290), (860, 940)]
    for x, y in spots:
        r = R.uniform(38, 48)
        for k in range(5):
            a = k * 2 * math.pi / 5 + .4
            pe = ell(x + r * .55 * math.cos(a), y + r * .42 * math.sin(a),
                     r * .64, r * .46, 18)
            fill(im, pe, PETAL, amp=1.8, alpha=250)
            line(im, pe + [pe[0]], w=1.8, tone=(188, 138, 138), alpha=190)
        fill(im, ell(x, y, r * .3, r * .26, 12), (238, 244, 236), amp=1.2, alpha=240)
        # 蕊：一点红，全画唯一的一味
        for k in range(5):
            a = k * 2 * math.pi / 5
            fill(im, ell(x + 7 * math.cos(a), y + 5 * math.sin(a), 3.4, 3.0, 8), RED,
                 amp=1, alpha=246)
        # 花下的雪托
        fill(im, ell(x + 4, y + r * .52, r * .8, r * .22, 14), SNOW, amp=1.6, alpha=235)
    return im


def eave(im):
    """右下角只露一檐：瓦垄、檐口、雪，檐下垂一盏灯。"""
    x0, y0 = 960, 1310
    fill(im, [(x0, y0), (W, y0), (W, y0 + 150), (x0 - 30, y0 + 168)],
         (128, 116, 100), amp=2.2, grain=0.12, alpha=250)
    for k in range(6):
        x = x0 + 6 + k * 62
        line(im, [(x, y0), (x - 26, y0 + 158)], w=5, tone=(158, 144, 122), alpha=150, passes=1)
    # 檐口一条厚边 + 雪
    fill(im, [(x0 - 46, y0 + 150), (W, y0 + 134), (W, y0 + 166), (x0 - 52, y0 + 182)],
         (96, 88, 78), amp=1.8, alpha=250)
    fill(im, [(x0 - 56, y0 + 176), (W, y0 + 160), (W, y0 + 190), (x0 - 60, y0 + 204)],
         SNOW, amp=2.2, grain=0.12, alpha=250)
    # 灯：一根绳，一盏红，光一层
    lx, ly = 1104, y0 + 268
    line(im, [(lx, y0 + 158), (lx, ly - 44)], w=2.4, tone=(120, 100, 74), alpha=220)
    for r, a in ((120, 34), (86, 52), (60, 74)):
        fill(im, ell(lx, ly, r, r * .96, 24), LAMP_L, amp=3, alpha=a)
    fill(im, ell(lx, ly, 42, 48, 22), RED, amp=2.2, grain=0.14, alpha=250)
    line(im, ell(lx, ly, 42, 48, 22) + [(lx + 42, ly)], w=2.4, tone=RED_D, alpha=200)
    # 灯骨：两条竖
    for dx in (-14, 14):
        line(im, [(lx + dx, ly - 44), (lx + dx, ly + 44)], w=2.0, tone=(214, 168, 108),
             alpha=180, passes=1)
    fill(im, [(lx - 16, ly - 50), (lx + 16, ly - 50), (lx + 16, ly - 42), (lx - 16, ly - 42)],
         (110, 90, 66), amp=1.4, alpha=246)
    fill(im, [(lx - 10, ly + 46), (lx + 10, ly + 46), (lx + 4, ly + 58), (lx - 4, ly + 58)],
         (110, 90, 66), amp=1.4, alpha=240)
    # 檐下阴影
    fill(im, [(x0 - 40, y0 + 190), (W, y0 + 176), (W, y0 + 210), (x0 - 60, y0 + 224)],
         (206, 200, 184), amp=2, alpha=150)
    return im


def snow(im):
    for _ in range(110):
        x, y = R.uniform(-20, W + 20), R.uniform(-10, H)
        r = R.uniform(2, 6)
        fill(im, ell(x, y, r, r, 8), (252, 252, 244), amp=1, alpha=R.randint(150, 235))
    return im


def scene(im, final=False):
    im = sky(im)
    im, tips = trunk(im)
    im = flowers(im, tips)
    im = eave(im)
    im = snow(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (246, 242, 228))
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
    im = Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                         mask.point(lambda v: int(v * 0.82)))
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "青哥儿 · 十二月", "元 · 马致远", [
            "隆冬寒严时节，",
            "岁功来待将迁谢。",
            "爱惜梅花积下雪，",
            "分付与东君略添些，",
            "丰年也。",
        ], title_xy=(86, 150), ink=(48, 42, 38), sub=(96, 86, 74),
           rule=(184, 62, 52))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第013课-素描.png"),
                        ("color", "第013课-上色.png"),
                        ("final", "第013课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
