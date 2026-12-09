# -*- coding: utf-8 -*-
"""元曲主图 010 大德歌·秋（关汉卿）

一图一面目：整幅是一张放大的芭蕉叶，雨斜着打下来。
右下角一扇小窗漏出灯，窗下人不出场，只有阶上一只蟋蟀。
色只添一味灯黄；其余青灰、蕉绿、纸白。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261010)

NIGHT = (214, 218, 202)
NIGHT_D = (196, 202, 186)
LEAF = (108, 136, 90)
LEAF_D = (84, 108, 70)
LEAF_L = (138, 164, 110)
RAIN = (206, 212, 200)
LAMP = (228, 178, 104)
LAMP_L = (244, 216, 156)
WOOD = (124, 98, 68)
STONE = (206, 202, 178)
BUG = (74, 64, 52)


def night(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], NIGHT_D, amp=3.4, grain=0.12, alpha=248)
    fill(im, [(0, 900), (W, 880), (W, H), (0, H)], NIGHT, amp=3.6, grain=0.12, alpha=240)
    # 一片更暗的云底，压在上半
    fill(im, [(0, 0), (W, 0), (W, 420), (900, 470), (500, 440), (0, 480)],
         (186, 194, 180), amp=4, grain=0.1, alpha=170)
    return im


def leaf(im, base, tip, wmax, color, veins=True, alpha=240):
    """一张芭蕉叶：中肋一条弧，两边各一片，边上有撕口。"""
    mid = crom([base, ((base[0] + tip[0]) / 2 + 40, (base[1] + tip[1]) / 2),
                tip], steps=34)
    n = len(mid)
    left, right = [], []
    for k, (x, y) in enumerate(mid):
        t = k / (n - 1.0)
        w = wmax * math.sin(math.pi * min(1.0, t * 1.02)) * (0.35 + 0.75 * t)
        px, py = mid[min(n - 1, k + 1)]
        dx, dy = px - x, py - y
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        # 边上的小撕口
        bite = 1 + 0.10 * math.sin(t * 26) * (1 if math.sin(t * 9) > 0 else .4)
        left.append((x + nx * w * bite, y + ny * w * bite))
        right.append((x - nx * w * bite, y - ny * w * bite))
    poly = left + right[::-1]
    fill(im, poly, color, amp=2.6, grain=0.14, alpha=alpha)
    # 叶缘线：一条深，一条浅
    line(im, left, w=2.2, tone=LEAF_D, alpha=200) if veins else None
    line(im, right, w=2.0, tone=LEAF_D, alpha=170)
    if veins:
        for k in range(4, n - 4, 3):
            x, y = mid[k]
            t = k / (n - 1.0)
            w = wmax * math.sin(math.pi * min(1.0, t * 1.02)) * (0.35 + 0.75 * t)
            for s in (-1, 1):
                line(im, [(x, y), (x + s * w * .55, y - w * .62),
                          (x + s * w * .82, y - w * 1.15)], w=1.6,
                     tone=LEAF_L, alpha=140, passes=1, jit=1.2)
        line(im, mid, w=3.4, tone=(176, 190, 142), alpha=190)
    return im, mid


def rain(im):
    for _ in range(96):
        x, y = R.uniform(-40, W + 40), R.uniform(-20, H)
        ln = R.uniform(70, 190)
        line(im, [(x, y), (x - ln * 0.22, y + ln)], w=R.uniform(1.4, 2.6),
             tone=RAIN, alpha=R.randint(120, 210), passes=1, jit=0)
    # 大一些的雨点，打在叶上
    for _ in range(24):
        x, y = R.uniform(200, 900), R.uniform(300, 1200)
        fill(im, ell(x, y, R.uniform(4, 9), R.uniform(10, 20), 12),
             (198, 208, 192), amp=1.4, alpha=150)
    return im


def drops(im, mid):
    """叶上水珠：一颗一颗停在叶面，亮的一侧留白。"""
    for k in range(11):
        i = R.randint(6, len(mid) - 8)
        x, y = mid[i]
        x += R.uniform(-110, 110); y += R.uniform(-90, 110)
        r = R.uniform(8, 15)
        fill(im, ell(x, y + 2, r, r * .82, 16), (226, 232, 214), amp=1.2, alpha=190)
        fill(im, ell(x - r * .3, y - r * .25, r * .34, r * .3, 10), (250, 250, 238),
             amp=1, alpha=210)
    return im


def window(im):
    x0, y0, x1, y1 = 1074, 968, W + 10, 1216
    # 灯晕：一层层淡出去
    for r, a in ((150, 40), (110, 60), (76, 86)):
        fill(im, ell((x0 + x1) / 2, (y0 + y1) / 2 + 10, r, r * .82, 26), LAMP_L,
             amp=3, alpha=a)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (238, 214, 160), amp=2.4, alpha=245)
    # 窗棂
    for i in range(1, 3):
        x = x0 + i * (x1 - x0) / 3.0
        fill(im, [(x - 6, y0), (x + 6, y0), (x + 6, y1), (x - 6, y1)],
             WOOD, amp=1.2, alpha=248)
    for j in (1, 2):
        y = y0 + j * (y1 - y0) / 3.0
        fill(im, [(x0, y - 6), (x1, y - 6), (x1, y + 6), (x0, y + 6)],
             WOOD, amp=1.2, alpha=248)
    fill(im, [(x0 - 12, y0 - 12), (x0 - 12, y1 + 12), (x0, y1 + 12), (x0, y0 - 12)],
         WOOD, amp=1.4, alpha=250)
    # 灯：一盏，罩着纸
    fill(im, ell(1200, 1090, 34, 44, 20), (250, 206, 132), amp=2, alpha=250)
    line(im, [(1200, 1046), (1200, 1052)], w=3, tone=WOOD)
    line(im, [(1200, 1134), (1200, 1152)], w=4, tone=WOOD)
    return im


def steps(im):
    # 石阶：三段，横着铺到右下
    for k in range(3):
        y = 1330 + k * 74
        fill(im, [(120 - k * 40, y), (1120 + k * 20, y - 10),
                  (1120 + k * 20, y + 62), (120 - k * 40, y + 66)],
             STONE, amp=3, grain=0.13, alpha=235)
        line(im, [(120 - k * 40, y), (1120 + k * 20, y - 10)], w=2.2,
             tone=(180, 176, 150), alpha=160)
    # 阶上积水：一条亮
    fill(im, [(300, 1470), (820, 1462), (860, 1516), (330, 1524)],
         (198, 206, 194), amp=2.4, alpha=190)
    line(im, [(340, 1490), (790, 1484)], w=2.0, tone=(236, 236, 220), alpha=180)
    return im


def cricket(im):
    """寒蛩：一只蟋蟀站在阶上，两根长须。"""
    x, y = 706, 1470
    fill(im, ell(x, y, 26, 12, 18), BUG, amp=1.4, alpha=250)
    fill(im, ell(x + 22, y - 8, 9, 8, 14), (58, 50, 40), amp=1, alpha=250)
    for dx, ang in ((-16, 2.5), (-6, 2.9), (4, -2.6)):
        line(im, [(x + dx, y + 8), (x + dx + 16 * math.cos(ang), y + 30)], w=1.8,
             tone=BUG, passes=1)
    line(im, [(x + 6, y - 10), (x + 16, y + 6), (x - 4, y + 10)], w=1.8,
         tone=(96, 84, 66), passes=1)
    for s in (-1, 1):
        line(im, [(x + 24, y - 12), (x + 52, y - 40 + s * 8), (x + 78, y - 44 - s * 10)],
             w=1.6, tone=(92, 80, 62), alpha=200, passes=1)
    return im


def stalk(im):
    """蕉身：几段短茎，从画面底边长上来。"""
    for k, (x, w) in enumerate([(250, 46), (232, 40), (266, 34)]):
        y = 1776 - k * 66
        fill(im, [(x - w, y), (x + w, y), (x + w - 6, y - 78), (x - w + 6, y - 78)],
             (150, 160, 118), amp=2.4, grain=0.14, alpha=246)
        line(im, [(x - w + 6, y - 78), (x + w - 6, y - 78)], w=2.2, tone=LEAF_D, alpha=190)
    return im


def scene(im, final=False):
    im = night(im)
    im = stalk(im)
    im, mid = leaf(im, (270, 1580), (790, 460), 320, LEAF, alpha=246)
    im, mid2 = leaf(im, (900, 1620), (1320, 560), 250, LEAF, alpha=240)
    im = rain(im)
    im = drops(im, mid)
    im = window(im)
    im = steps(im)
    im = cricket(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (226, 228, 210))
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
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(3):
        y = 1330 + k * 74
        d.line([(120 - k * 40, y), (1120 + k * 20, y - 10)], fill=PENCIL + (40,), width=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "大德歌 · 秋", "元 · 关汉卿", [
            "风飘飘，雨潇潇，",
            "便做陈抟睡不着。",
            "懊恼伤怀抱，",
            "扑簌簌泪点抛。",
            "秋蝉儿噪罢寒蛩儿叫，",
            "淅零零细雨打芭蕉。",
        ], title_xy=(72, 150), ink=(40, 46, 42), sub=(86, 94, 84),
           rule=(196, 160, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第010课-素描.png"),
                        ("color", "第010课-上色.png"),
                        ("final", "第010课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
