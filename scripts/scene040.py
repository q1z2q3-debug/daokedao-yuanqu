# -*- coding: utf-8 -*-
"""元曲主图 040 醉高歌·感怀（姚燧）

一图一面目：日头卡在老桑榆的枝杈间（桑榆暮景）；枝上叶子是霜色，稀稀几片，
风把两片吹落；树下一道浅河，河面浮着几片莼叶，一尾鲈鱼正打着弧跳起来
（西风吹起鲈鱼兴）；左边一根竹杆斜挑两只灯笼，灯面已灰、只剩一点暖
（十年前的燕月歌声，远了）。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260112)
SKY = (238, 226, 206)
SUN = (216, 138, 96)
SUN2 = (232, 176, 122)
GROUND = (212, 200, 176)
GRND = (174, 162, 140)
TRUNK = (104, 84, 66)
LEAF = (196, 184, 158)
LEAF2 = (216, 206, 182)
WATER = (188, 200, 192)
WTRD = (158, 174, 168)
FISH = (138, 150, 140)
LANT = (206, 176, 134)
GY = 1290


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    # 落日：卡在枝间，一圈晕
    for r, al in ((212, 60), (182, 80), (152, 230)):
        fill(im, ell(872, 812, r, r, 30), SUN2, amp=2.0, alpha=al)
    fill(im, ell(872, 812, 132, 132, 34), SUN, amp=2.4, alpha=246)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12,
         alpha=248)
    line(im, [(0, GY), (W, GY + 10)], w=2.6, tone=GRND, alpha=170)
    return im


def river(im):
    """树下一道浅河：水波、莼叶、跃起的鲈鱼。"""
    fill(im, [(0, 1428), (W, 1428), (W, 1648), (0, 1648)], WATER, amp=2.6, grain=0.14,
         alpha=244)
    fill(im, [(0, 1648), (W, 1648), (W, H), (0, H)], (198, 190, 168), amp=2.4,
         grain=0.10, alpha=240)
    line(im, [(0, 1428), (W, 1432)], w=3.2, tone=WTRD, alpha=190)
    line(im, [(0, 1646), (W, 1642)], w=2.4, tone=WTRD, alpha=150)
    for yy, x0, ln in ((1488, 40, 200), (1556, 420, 240), (1524, 760, 200),
                       (1600, 900, 280)):
        line(im, [(x0, yy), (x0 + ln * 0.5, yy - 6), (x0 + ln, yy)], w=3.2,
             tone=WTRD, alpha=160, passes=1)
    # 莼叶三片：圆叶带一个缺口
    for cx, cy, r in ((520, 1540, 32), (700, 1600, 26), (400, 1600, 24)):
        pts = [(cx + r * math.cos(a), cy + r * 0.40 * math.sin(a))
               for a in [math.radians(200 + t * 28) for t in range(11)]]
        fill(im, pts + [(cx, cy)], (148, 166, 144), amp=1.6, alpha=232)
        line(im, pts + [pts[0]], w=2.0, tone=(124, 140, 122), alpha=180, passes=1)
    # 鲈鱼：整尾横身跃出水面，尾开叉
    cx, cy = 860, 1488
    body = [(cx - 100, cy + 8), (cx - 68, cy - 32), (cx - 8, cy - 40), (cx + 44, cy - 18),
            (cx + 60, cy + 8), (cx + 24, cy + 34), (cx - 44, cy + 34), (cx - 90, cy + 24)]
    fill(im, body, FISH, amp=2.0, alpha=242)
    line(im, body + [body[0]], w=2.6, tone=(112, 120, 112), alpha=180)
    fill(im, [(cx + 58, cy + 4), (cx + 124, cy - 30), (cx + 106, cy + 8),
              (cx + 124, cy + 40), (cx + 58, cy + 10)], (160, 170, 158), amp=1.6, alpha=236)
    fill(im, ell(cx - 62, cy - 6, 8, 8, 12), (48, 46, 42), amp=1.0, alpha=242)
    line(im, [(cx - 40, cy - 18), (cx + 10, cy - 16)], w=2.0, tone=(118, 128, 118),
         alpha=170, passes=1)
    # 背鳍
    line(im, [(cx - 26, cy - 38), (cx - 6, cy - 58), (cx + 14, cy - 36)], w=2.2,
         tone=(120, 132, 120), alpha=190, passes=1)
    # 入水的水花与涟漪
    line(im, [(cx - 110, cy + 40), (cx - 78, cy + 26), (cx - 46, cy + 44)], w=2.2,
         tone=(238, 240, 232), alpha=200, passes=1)
    line(im, [(cx + 60, cy + 46), (cx + 96, cy + 30), (cx + 128, cy + 52)], w=2.2,
         tone=(238, 240, 232), alpha=200, passes=1)
    for c2x, c2y, rw in ((cx, cy + 52, 58), (cx, cy + 52, 34)):
        line(im, ell(c2x, c2y, rw, 12, 18) + [(c2x + rw, c2y)], w=1.8,
             tone=(238, 242, 234), alpha=180, passes=1)
    return im


def tree(im):
    """老桑榆：干在右，三层分枝横过上，霜色叶稀疏，两片在落。"""
    base = (1016, 1430)
    pts = [base, (1008, 1290), (996, 1150), (984, 1030), (968, 926)]
    line(im, pts, w=17, tone=TRUNK, alpha=240, passes=2)
    branches = [
        ([(984, 1030), (912, 984)], 8.0),
        ([(968, 926), (860, 906)], 8.0),
        ([(984, 1030), (1056, 1062)], 7.0),
        ([(968, 926), (1046, 880)], 7.0),
        ([(1008, 1290), (940, 1272)], 6.0),
    ]
    for lm, w0 in branches:
        line(im, lm, w=w0, tone=TRUNK, alpha=236, passes=2)
    twigs = [
        [(860, 906), (770, 918), (692, 906)],
        [(860, 906), (804, 872)],
        [(912, 984), (846, 1002)],
        [(1046, 880), (1120, 866), (1188, 878)],
        [(1046, 880), (1092, 838)],
        [(1056, 1062), (1134, 1070)],
        [(940, 1272), (866, 1266)],
    ]
    for lm in twigs:
        line(im, lm, w=4.6, tone=TRUNK, alpha=232, passes=2)
    # 叶：稀稀的霜色小簇，落在枝梢
    leaves = [(692, 906, 30), (770, 918, 26), (804, 870, 24), (846, 1004, 26),
              (1188, 876, 28), (1120, 864, 24), (1092, 836, 22), (1134, 1068, 26),
              (866, 1264, 24), (932, 946, 28), (1010, 918, 26)]
    for cx, cy, r in leaves:
        for dx, dy, k in ((-r * 0.30, r * 0.10, 0.72), (r * 0.28, r * 0.06, 0.66)):
            fill(im, ell(cx + dx, cy + dy, r * k, r * k * 0.60, 16), LEAF, amp=1.8,
                 alpha=226)
        fill(im, ell(cx, cy - r * 0.18, r * 0.92, r * 0.58, 18), LEAF2, amp=1.6, alpha=222)
    # 两片正落
    for cx, cy, wd in ((664, 980, 22), (726, 1064, 18)):
        pts = [(cx - wd, cy), (cx - 3, cy - 10), (cx + wd, cy + 3), (cx - 1, cy + 11)]
        fill(im, pts, (226, 200, 162), amp=1.6, alpha=224)
    # 风线两道
    for k in range(2):
        yy = 1010 + k * 56
        line(im, [(500, yy), (618, yy - 10)], w=3.0, tone=(246, 236, 214), alpha=140,
             passes=1)
    return im


def lanterns(im):
    """左边一根竹杆斜挑一横担，挂两只灰了的灯。"""
    line(im, [(126, 1430), (168, 1150), (206, 900)], w=5.4, tone=(150, 128, 100),
         alpha=236, passes=2)
    # 横担
    line(im, [(150, 916), (330, 848)], w=4.2, tone=(150, 128, 100), alpha=232,
         passes=2)
    for cx, cy, h, rw in ((206, 1000, 60, 42), (298, 918, 54, 36)):
        # 灯绳
        line(im, [(cx, cy - h - 34), (cx, cy - h)], w=2.6, tone=(126, 104, 80),
             alpha=222, passes=1)
        # 灯身：扁圆，中腰一道深色箍
        fill(im, ell(cx, cy, rw, h, 28), LANT, amp=2.0, alpha=242)
        fill(im, ell(cx, cy - h * 0.42, rw * 0.72, h * 0.16, 16), (232, 200, 142),
             amp=1.4, alpha=210)
        fill(im, ell(cx, cy + h * 0.40, rw * 0.74, h * 0.16, 16), (232, 200, 142),
             amp=1.4, alpha=210)
        line(im, [(cx, cy - h + 4), (cx + rw - 2, cy), (cx, cy + h - 4),
                  (cx - rw + 2, cy), (cx, cy - h + 4)], w=2.0, tone=(156, 130, 96),
             alpha=170, passes=1)
        for t in (-0.34, 0.34):
            line(im, [(cx + rw * t, cy - h * 0.92), (cx + rw * t, cy + h * 0.92)], w=1.6,
                 tone=(166, 140, 104), alpha=140, passes=1)
        # 灯穗
        line(im, [(cx, cy + h - 2), (cx, cy + h + 24)], w=2.8, tone=(176, 132, 96),
             alpha=200, passes=1)
        for t in (-6, 0, 6):
            line(im, [(cx + t, cy + h + 18), (cx + t, cy + h + 40)], w=1.8,
                 tone=(186, 146, 104), alpha=180, passes=1)
    return im


def scene(im, final=False):
    bg(im)
    river(im)
    tree(im)
    lanterns(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 250], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(170))
    ink = Image.new("RGB", (W, H), (244, 236, 218))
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
        sp.caption(ImageDraw.Draw(im), "醉高歌 · 感怀", "元 · 姚燧", [
            "十年燕月歌声，几点吴霜鬓影。",
            "西风吹起鲈鱼兴，已在桑榆暮景。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第040课-素描.png"),
                        ("color", "第040课-上色.png"),
                        ("final", "第040课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
