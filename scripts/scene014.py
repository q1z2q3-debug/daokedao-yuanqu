# -*- coding: utf-8 -*-
"""元曲主图 014 喜春来·春晚（周德清）

一图一面目：暮色里一匹马停在门前，鞍上金光；低月斜挂，像挑在马镫上；
门帘半卷，帘缝里露出一双纤手。人不露面，只见手。
色只添鞍金一味；其余暮黄、马褐、帘青。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261214)

DUSK = (232, 222, 194)
DUSK_D = (216, 204, 174)
GROUND = (208, 198, 170)
HORSE = (104, 84, 68)
HORSE_D = (74, 58, 46)
MANE = (66, 52, 42)
GOLD = (206, 164, 92)
GOLD_D = (170, 128, 62)
WOOD = (136, 108, 76)
WOOD_D = (104, 82, 58)
CURTAIN = (216, 204, 166)
SKIN = (228, 200, 176)
MOON = (246, 240, 216)
LAMP = (238, 190, 118)


def dusk(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], DUSK, amp=3.4, grain=0.12, alpha=248)
    fill(im, [(0, 980), (W, 966), (W, H), (0, H)], DUSK_D, amp=3.6, grain=0.12, alpha=235)
    # 晚霞一线：只在天脚一道淡痕
    line(im, [(0, 1000), (340, 986), (700, 1000), (1040, 984), (W, 996)], w=6,
         tone=(214, 178, 140), alpha=90)
    # 地面
    fill(im, [(0, 1400), (W, 1392), (W, H), (0, H)], GROUND, amp=3.6, grain=0.13, alpha=246)
    line(im, [(0, 1400), (W, 1392)], w=2.4, tone=(186, 176, 148), alpha=150)
    for _ in range(40):
        x, y = R.uniform(0, W), R.uniform(1420, 1740)
        line(im, [(x, y), (x + R.uniform(-10, 14), y - R.uniform(8, 22))], w=1.8,
             tone=(178, 170, 138), alpha=120, passes=1)
    return im


def moon(im):
    """斜月：低低地挂，圆而不满；晕一层一层淡出去。"""
    x, y, r = 1046, 452, 96
    for rr, a in ((180, 30), (140, 44), (112, 58)):
        fill(im, ell(x, y, rr, rr, 26), MOON, amp=3, alpha=a)
    fill(im, ell(x, y, r, r, 30), MOON, amp=1.6, grain=0.06, alpha=252)
    # 倒扣一块纸色，把圆削成斜月（不透明，才咬得干净）
    fill(im, ell(x + 62, y - 26, r * .96, r * .96, 30), (236, 228, 202), amp=2, alpha=252)
    line(im, [(x - 76, y + 40), (x - 60, y - 46), (x + 4, y - 96)], w=2.4,
         tone=(226, 214, 182), alpha=120, passes=1)
    return im


def horse(im):
    """马：侧面站着，四条腿、一副鞍、一只镫。"""
    cx, cy = 560, 1300
    # 尾
    for k in range(5):
        line(im, [(cx - 128, cy - 26), (cx - 186, cy - 10 + k * 8),
                  (cx - 224, cy + 16 + k * 12)], w=3.0, tone=MANE, alpha=220, passes=1)
    # 身
    body = [(cx - 130, cy - 40), (cx - 96, cy - 92), (cx + 30, cy - 104),
            (cx + 92, cy - 78), (cx + 106, cy - 20), (cx + 76, cy + 26),
            (cx - 30, cy + 34), (cx - 118, cy + 12)]
    fill(im, body, HORSE, amp=3, grain=0.13, alpha=250)
    line(im, body + [body[0]], w=2.6, tone=HORSE_D, alpha=220)
    # 腿：前二后二
    for dx, bend in ((-96, -30), (-74, -6), (58, 8), (88, 26)):
        x0 = cx + dx
        line(im, [(x0, cy + 20), (x0 + bend * .5, cy + 88), (x0 + bend, cy + 130)],
             w=11, tone=HORSE, alpha=245)
        fill(im, [(x0 + bend - 13, cy + 124), (x0 + bend + 13, cy + 124),
                  (x0 + bend + 15, cy + 140), (x0 + bend - 15, cy + 140)],
             (62, 48, 38), amp=1.6, alpha=246)
    # 颈与头
    neck = [(cx + 58, cy - 80), (cx + 104, cy - 132), (cx + 130, cy - 150),
            (cx + 152, cy - 130), (cx + 118, cy - 100), (cx + 92, cy - 54)]
    fill(im, neck, HORSE, amp=2.6, alpha=250)
    line(im, [neck[0], neck[1], neck[2]], w=2.4, tone=HORSE_D, alpha=220)
    head = [(cx + 126, cy - 162), (cx + 178, cy - 164), (cx + 196, cy - 142),
            (cx + 188, cy - 120), (cx + 146, cy - 122), (cx + 126, cy - 140)]
    fill(im, head, HORSE, amp=2.4, alpha=250)
    line(im, head + [head[0]], w=2.4, tone=HORSE_D, alpha=225)
    # 耳
    for dx in (0, 20):
        line(im, [(cx + 128 + dx, cy - 164), (cx + 130 + dx, cy - 186),
                  (cx + 142 + dx, cy - 166)], w=3.4, tone=HORSE_D, passes=1)
    # 眼与鼻
    fill(im, ell(cx + 168, cy - 148, 4, 4, 8), (46, 38, 32), amp=1, alpha=244)
    fill(im, ell(cx + 194, cy - 132, 5, 4, 8), (52, 42, 34), amp=1, alpha=240)
    # 鬃
    for k in range(9):
        t = k / 8.0
        x = cx + 64 + t * 66; y = cy - 80 - t * 72
        line(im, [(x, y), (x - 16, y + 18), (x - 24, y + 34)], w=3.2, tone=MANE,
             alpha=200, passes=1)
    # 鞍：金的一副，镫挂在侧
    fill(im, [(cx - 34, cy - 108), (cx + 34, cy - 112), (cx + 44, cy - 62),
              (cx + 26, cy - 34), (cx - 22, cy - 36), (cx - 44, cy - 66)],
         GOLD, amp=2.4, grain=0.13, alpha=250)
    line(im, [(cx - 34, cy - 108), (cx - 22, cy - 36)], w=2.4, tone=GOLD_D, alpha=210)
    line(im, [(cx + 34, cy - 112), (cx + 26, cy - 34)], w=2.4, tone=GOLD_D, alpha=210)
    # 镫：一条带、一个环
    line(im, [(cx + 10, cy - 40), (cx + 14, cy + 6)], w=3.0, tone=(150, 112, 58), alpha=220)
    ring(im, cx + 14, cy + 20, 17, w=3.4, tone=(180, 140, 72), alpha=230)
    # 缰：牵到门前
    line(im, [(cx + 196, cy - 130), (cx + 300, cy - 96), (cx + 372, cy - 40)],
         w=2.6, tone=(198, 178, 140), alpha=220, passes=1)
    return im


def gate(im):
    """门楼：门帘半卷，帘后一盏灯，帘缝里一双手。"""
    x0, x1, base = 900, 1290, 1400
    for x in (x0, x1 - 26):
        fill(im, [(x, base), (x + 26, base), (x + 26, base - 320), (x, base - 320)],
             WOOD, amp=2, grain=0.12, alpha=250)
    # 门内暗，一盏灯
    fill(im, [(x0 + 26, base - 20), (x1 - 26, base - 20), (x1 - 26, base - 300),
              (x0 + 26, base - 300)], (142, 130, 112), amp=2.2, grain=0.1, alpha=246)
    for rr, a in ((120, 46), (84, 66)):
        fill(im, ell(x0 + 200, base - 150, rr, rr * .9, 24), LAMP, amp=3, alpha=a)
    fill(im, ell(x0 + 200, base - 150, 28, 34, 18), (246, 208, 140), amp=2, alpha=250)
    # 帘：半卷，上宽下窄，条纹一道一道
    for k in range(18):
        y = base - 296 + k * 15
        line(im, [(x0 + 30, y), (x1 - 30, y - 4)], w=3.0, tone=CURTAIN,
             alpha=210, passes=1)
    # 帘卷起的一段（右下角收）
    fill(im, [(x1 - 150, base - 300), (x1 - 26, base - 300),
              (x1 - 26, base - 190), (x1 - 170, base - 210)], CURTAIN, amp=2.4, alpha=248)
    line(im, [(x1 - 170, base - 210), (x1 - 26, base - 190)], w=3.0,
         tone=(160, 148, 112), alpha=200)
    # 帘缝里：一双纤手（只画手）
    for hx, hy in ((x0 + 146, base - 146), (x0 + 226, base - 134)):
        # 四指搭在帘上
        for k in range(4):
            fx = hx - 14 + k * 9
            line(im, [(fx, hy - 6), (fx + 2, hy + 30), (fx + 4, hy + 52)], w=6.0,
                 tone=SKIN, alpha=246, passes=1)
        fill(im, ell(hx, hy, 20, 16, 16), SKIN, amp=1.6, alpha=250)
        line(im, [(hx - 20, hy + 6), (hx + 20, hy + 4)], w=1.8, tone=(202, 166, 142),
             alpha=190, passes=1)
    # 檐与雪不存在：暮春，只一条檐影
    fill(im, [(x0 - 40, base - 320), (x1 + 40, base - 320), (x1 + 60, base - 348),
              (x0 - 60, base - 348)], WOOD_D, amp=2, alpha=240)
    return im


def branchfront(im):
    """近景一枝花：从左边压低，正应「花压春风」。"""
    branch(im, [(-20, 1180), (120, 1220), (280, 1180), (420, 1104)], 10, 4,
           (110, 96, 74), steps=16)
    for k in range(5):
        t = 0.2 + k * 0.16
        x = -20 + t * 440; y = 1180 - t * 60
        line(im, [(x, y), (x + R.uniform(-10, 20), y - R.uniform(60, 96))],
             w=3.0, tone=(110, 96, 74), passes=1)
    for x, y in [(120, 1220), (196, 1150), (300, 1120), (392, 1112)]:
        for k in range(5):
            a = k * 2 * math.pi / 5 + .3
            fill(im, ell(x + 18 * math.cos(a), y + 14 * math.sin(a), 14, 10, 12),
                 (238, 226, 210), amp=1.4, alpha=246)
        fill(im, ell(x, y, 6, 5, 8), (198, 160, 96), amp=1, alpha=240)
    return im


def scene(im, final=False):
    im = dusk(im)
    im = moon(im)
    im = gate(im)
    im = horse(im)
    im = branchfront(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (238, 230, 206))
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
        sp.caption(ImageDraw.Draw(im), "喜春来 · 春晚", "元 · 周德清", [
            "镫挑斜月明金鞯，",
            "花压春风短帽檐。",
            "谁家帘影玉纤纤？",
            "粘翠靥，消息露眉尖。",
        ], title_xy=(86, 146), ink=(44, 44, 42), sub=(94, 90, 80),
           rule=(198, 158, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第014课-素描.png"),
                        ("color", "第014课-上色.png"),
                        ("final", "第014课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
