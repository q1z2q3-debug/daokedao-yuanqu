# -*- coding: utf-8 -*-
"""元曲主图 016 沉醉东风·送别（关汉卿）

一图一面目：整幅只画一只饯行的酒杯——酒面上有倒影：
长亭、一匹马、一株柳；天头一弯缺月，飞花斜过。
人不出场，只有一只手扶着杯。
色只添酒金一味；其余瓷青、桌褐、纸黄。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261216)

BG = (236, 230, 210)
TABLE = (198, 186, 158)
TABLE_D = (172, 160, 132)
PORC = (152, 170, 162)
PORC_D = (118, 136, 130)
WINE = (226, 198, 146)
WINE_D = (196, 168, 118)
GOLD = (198, 164, 96)
MOON = (246, 240, 214)
PETAL = (232, 206, 198)
SLEEVE = (110, 124, 130)
SKIN = (226, 198, 174)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], BG, amp=3.4, grain=0.12, alpha=248)
    fill(im, [(0, 1300), (W, 1294), (W, H), (0, H)], TABLE, amp=3.6, grain=0.13, alpha=246)
    line(im, [(0, 1300), (W, 1294)], w=2.6, tone=TABLE_D, alpha=150)
    # 桌纹：几道横
    for k in range(3):
        y = 1420 + k * 120
        line(im, [(0, y), (W, y + R.uniform(-6, 6))], w=1.8, tone=TABLE_D, alpha=90)
    return im


def moon(im):
    x, y, r = 1042, 356, 86
    for rr, a in ((150, 26), (116, 40)):
        fill(im, ell(x, y, rr, rr, 24), MOON, amp=3, alpha=a)
    fill(im, ell(x, y, r, r, 26), MOON, amp=1.6, grain=0.06, alpha=252)
    fill(im, ell(x - 54, y - 20, r * .98, r * .98, 26), BG, amp=2, alpha=252)
    return im


def petals(im):
    for _ in range(26):
        x, y = R.uniform(60, 1220), R.uniform(200, 900)
        a = R.uniform(0, math.pi)
        pe = []
        for i in range(14):
            t = i / 13.0 * 2 * math.pi
            pe.append((x + 13 * math.cos(t) * math.cos(a) - 8 * math.sin(t) * math.sin(a),
                       y + 13 * math.cos(t) * math.sin(a) + 8 * math.sin(t) * math.cos(a)))
        fill(im, pe, PETAL, amp=1.4, alpha=R.randint(190, 240))
    return im


def reflection(im):
    """酒面里的倒影：长亭一角、一匹马、一株柳，都在杯里。"""
    cx, cy = 640, 1158
    # 倒影整体淡一层
    # 长亭：一个顶、两根柱
    fill(im, [(cx - 96, cy - 12), (cx - 26, cy - 12), (cx - 44, cy - 32),
              (cx - 78, cy - 32)], (128, 146, 138), amp=1.6, alpha=200)
    line(im, [(cx - 44, cy - 12), (cx - 44, cy + 10)], w=2.0, tone=(112, 130, 122), alpha=190)
    line(im, [(cx - 84, cy - 12), (cx - 84, cy + 8)], w=2.0, tone=(112, 130, 122), alpha=190)
    # 马：小小一匹，立在亭边
    mx, my = cx + 46, cy + 8
    fill(im, ell(mx, my, 22, 9, 16), (120, 138, 130), amp=1.4, alpha=200)
    line(im, [(mx + 17, my - 5), (mx + 25, my - 19), (mx + 32, my - 22)], w=2.6,
         tone=(112, 130, 122), alpha=195, passes=1)
    for dx in (-14, -6, 6, 14):
        line(im, [(mx + dx, my + 7), (mx + dx, my + 18)], w=2.0, tone=(112, 130, 122),
             alpha=190, passes=1)
    # 柳：亭左一株，细枝垂下来
    branch(im, [(cx - 122, cy + 6), (cx - 130, cy - 16), (cx - 120, cy - 34)], 4, 2,
           (120, 138, 130), steps=8)
    for k in range(3):
        line(im, [(cx - 120, cy - 30), (cx - 124 + k * 7, cy - 2)], w=1.4,
             tone=(132, 150, 142), alpha=175, passes=1)
    return im


def cup(im):
    cx = 640
    ry, rx = 1140, 196
    # 杯身：上宽下收，站在桌上
    body = [(cx - rx, ry), (cx + rx, ry), (cx + 142, 1462), (cx + 104, 1530),
            (cx - 104, 1530), (cx - 142, 1462)]
    fill(im, body, PORC, amp=3.2, grain=0.13, alpha=250)
    # 明暗：左侧受光，右侧压深
    fill(im, [(cx - rx + 14, ry), (cx - 44, ry), (cx - 66, 1470), (cx - 110, 1470)],
         (176, 192, 184), amp=2.6, alpha=170)
    fill(im, [(cx + 104, ry), (cx + rx, ry), (cx + 142, 1462), (cx + 104, 1530),
              (cx + 62, 1530), (cx + 92, 1460)], (128, 146, 142), amp=3, alpha=180)
    # 杯沿：一道金线
    rim = ell(cx, ry, rx, 74, 60)
    line(im, rim + [rim[0]], w=3.0, tone=GOLD, alpha=230)
    line(im, [(cx - rx, ry), (cx + rx, ry)], w=2.0, tone=PORC_D, alpha=150)
    # 酒面
    wine = ell(cx, ry + 4, rx - 24, 54, 56)
    fill(im, wine, WINE, amp=2.4, grain=0.1, alpha=250)
    line(im, wine + [wine[0]], w=2.0, tone=WINE_D, alpha=170)
    reflection(im)
    # 酒面高光：一条月牙白
    fill(im, ell(cx - 24, ry - 16, 78, 9, 26), (250, 240, 214), amp=1.4, alpha=150)
    # 杯底一圈影
    fill(im, ell(cx, 1536, 128, 14, 20), (172, 160, 132), amp=2, alpha=175)
    return im


def hand(im):
    """一只手从右下伸来扶杯：袖一条，腕接上，指头搭在沿上。"""
    import math
    p0, p1, hw = (900, 1136), (1190, 1250), 40
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * hw, dx / L * hw
    quad = [(p0[0] + nx, p0[1] + ny), (p1[0] + nx, p1[1] + ny),
            (p1[0] - nx, p1[1] - ny), (p0[0] - nx, p0[1] - ny)]
    fill(im, quad, SLEEVE, amp=3, grain=0.12, alpha=250)
    line(im, [(p1[0] + nx, p1[1] + ny), (p1[0] - nx, p1[1] - ny)], w=2.2,
         tone=(76, 90, 98), alpha=205)
    line(im, [(p0[0] - nx, p0[1] - ny), (p0[0] + nx, p0[1] + ny)], w=2.0,
         tone=(76, 90, 98), alpha=160)
    line(im, [(p0[0] - nx + 14, p0[1] - ny - 6), (p0[0] + nx - 20, p0[1] + ny + 6)],
         w=1.8, tone=(68, 82, 90), alpha=150)
    # 腕、手背
    fill(im, ell(890, 1140, 30, 24, 18), SKIN, amp=1.8, alpha=250)
    fill(im, ell(858, 1128, 34, 22, 18), SKIN, amp=1.8, alpha=250)
    # 四指：搭在杯沿上，一弯
    for k in range(4):
        fx = 878 - k * 15
        fill(im, ell(fx, 1148, 7, 13, 12), SKIN, amp=1.4, alpha=248)
        line(im, [(fx - 8, 1142), (fx + 8, 1146)], w=1.2, tone=(198, 162, 138),
             alpha=160, passes=1)
    # 拇指
    fill(im, ell(898, 1112, 10, 16, 12), SKIN, amp=1.4, alpha=248)
    return im


def scene(im, final=False):
    im = bg(im)
    im = moon(im)
    im = petals(im)
    im = cup(im)
    im = hand(im)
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
    im = Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                         mask.point(lambda v: int(v * 0.82)))
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "沉醉东风 · 送别", "元 · 关汉卿", [
            "咫尺的天南地北，",
            "霎时间月缺花飞。",
            "手执着饯行杯，",
            "眼阁着别离泪。",
            "刚道得声保重将息，",
            "痛煞煞教人舍不得。",
            "好去者，望前程万里！",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第016课-素描.png"),
                        ("color", "第016课-上色.png"),
                        ("final", "第016课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
