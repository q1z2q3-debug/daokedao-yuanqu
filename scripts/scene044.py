# -*- coding: utf-8 -*-
"""元曲主图 044 卖花声·怀古（张可久，组曲第二支）

一图一面目：一幅里并置三处史迹，各占一隅、共一条地平。
远右：沙丘上孤零零一座关门（玉门关），只剩关墙与门洞，无人；
中左：一道赭红的石壁（赤壁），壁下横着三只只剩桅杆的船影；
近前：一条江斜斜横过（乌江），岸上插着一柄剑，剑身入土半截，剑穗垂着。
三处都不画人——人都在史书里，地上只剩这些东西。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260116)
SKY = (238, 232, 216)
SAND = (214, 198, 170)
SAND2 = (184, 166, 138)
CLIFF = (176, 118, 96)
CLIFF2 = (146, 92, 74)
CLIFF3 = (112, 70, 58)
WATER = (176, 190, 188)
WAVE = (142, 158, 156)
STEEL = (196, 200, 198)
STEEL2 = (140, 146, 146)
HILT = (150, 126, 92)
TASSEL = (188, 122, 100)
BOAT = (140, 128, 108)
GRASS = (150, 158, 124)
GROUND = (208, 194, 168)
GY = 1268


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    # 远沙带
    fill(im, [(0, 900), (280, 862), (560, 892), (820, 856), (1100, 890),
              (1328, 860), (1328, 940), (0, 940)], SAND, amp=2.4, grain=0.12, alpha=200)
    for yy in (700, 758):
        x = 60
        while x < W - 120:
            ln = R.uniform(150, 300)
            line(im, [(x, yy + R.uniform(-4, 4)), (x + ln, yy - 8)], w=11,
                 tone=(248, 242, 226), alpha=100, passes=1)
            x += ln + R.uniform(40, 90)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12,
         alpha=246)
    line(im, [(0, GY), (W, GY + 8)], w=2.6, tone=SAND2, alpha=170)
    return im


def pass_gate(im):
    """远右：沙丘上一座孤关（玉门关），无人。"""
    # 沙丘
    for cx, r, h in ((1160, 230, 74), (1300, 190, 58)):
        pts = [(cx + r * math.cos(math.radians(a)), GY - h * math.sin(math.radians(a)))
               for a in range(0, 181, 8)]
        fill(im, pts, SAND, amp=2.4, alpha=232)
        line(im, pts, w=2.2, tone=SAND2, alpha=150)
    # 关墙：一段夯土台，中间开一道门洞
    x, y = 1156, GY - 66
    fill(im, [(x - 108, y), (x - 108, y - 96), (x - 44, y - 104), (x - 40, y),
              (x + 40, y), (x + 44, y - 104), (x + 108, y - 96), (x + 108, y)],
         (196, 174, 146), amp=2.2, alpha=244)
    line(im, [(x - 108, y - 96), (x - 44, y - 104), (x - 40, y)], w=2.2, tone=SAND2,
         alpha=170)
    line(im, [(x + 108, y - 96), (x + 44, y - 104), (x + 40, y)], w=2.2, tone=SAND2,
         alpha=170)
    # 门洞（窄拱，里面深）
    fill(im, [(x - 34, y), (x - 34, y - 56), (x - 18, y - 78), (x, y - 84),
              (x + 18, y - 78), (x + 34, y - 56), (x + 34, y)], (108, 92, 76),
         amp=1.8, alpha=238)
    # 墙顶一线压檐
    line(im, [(x - 112, y - 96), (x + 112, y - 96)], w=4.0, tone=(168, 146, 118),
         alpha=200)
    return im


def cliff(im):
    """中左：一道赭红石壁（赤壁），壁下三只只剩桅与船脊的残船。"""
    pts = [(90, GY + 6), (104, 1044), (150, 952), (196, 906), (250, 902),
           (300, 862), (352, 868), (400, 848), (446, 872), (496, 906),
           (540, 904), (580, 960), (614, 1024), (620, GY + 6)]
    fill(im, pts, CLIFF, amp=2.6, grain=0.12, alpha=246)
    # 三块折面：深浅互错，面与面之间留折线
    faces = [
        [(196, 906), (250, 902), (300, 862), (296, GY + 4), (206, GY + 4)],
        [(400, 848), (446, 872), (462, GY + 4), (402, GY + 4)],
        [(540, 904), (580, 960), (592, GY + 4), (534, GY + 4)],
    ]
    for f in faces:
        fill(im, f, CLIFF2, amp=2.4, alpha=226)
    line(im, pts, w=3.0, tone=CLIFF3, alpha=180)
    for xx, y0 in ((250, 902), (400, 856), (540, 918)):
        line(im, [(xx, y0), (xx - 6, 1040), (xx + 10, GY + 2)], w=2.2, tone=CLIFF3,
             alpha=140, passes=1)
    # 崖顶不齐：三块小石凸起
    for cx, r in ((250, 26), (400, 22), (496, 18)):
        fill(im, ell(cx, 900 - (cx % 20), r, r * 0.7, 14), CLIFF, amp=2.0, alpha=230)
    # 崖脚碎石
    for cx, r in ((120, 18), (196, 14), (330, 16), (470, 14), (600, 18)):
        fill(im, ell(cx, GY + 16, r, r * 0.5, 14), (170, 150, 128), amp=1.6, alpha=226)
    # 壁下一带水：顺着崖脚，不方正
    wpts = [(96, GY + 26), (300, GY + 18), (470, GY + 22), (618, GY + 16)]
    fill(im, wpts + [(620, GY + 96), (470, GY + 106), (300, GY + 104),
                     (94, GY + 92)], (170, 184, 182), amp=2.2, alpha=226)
    line(im, wpts, w=2.4, tone=(146, 162, 160), alpha=170)
    # 三只残船：船身（只剩拱起的脊）+ 桅 + 断帆绳
    for cx, h, wd in ((232, 118, 66), (350, 156, 74), (470, 96, 56)):
        base = GY + 74
        hull = [(cx - wd, base + 4), (cx - wd * 0.55, base - 20),
                (cx, base - 26), (cx + wd * 0.55, base - 18), (cx + wd, base + 6),
                (cx + wd * 0.4, base + 12), (cx - wd * 0.4, base + 12)]
        fill(im, hull, (128, 116, 98), amp=2.0, alpha=236)
        line(im, hull + [hull[0]], w=2.6, tone=(104, 94, 80), alpha=190)
        # 断了的舱板：两道横木
        line(im, [(cx - wd * 0.7, base - 4), (cx + wd * 0.7, base)], w=2.2,
             tone=(158, 144, 120), alpha=200, passes=1)
        # 桅：粗，顶断
        line(im, [(cx, base - 24), (cx + 2, base - h)], w=4.6, tone=(120, 108, 90),
             alpha=234, passes=1)
        line(im, [(cx + 2, base - h), (cx + 10, base - h + 12)], w=2.2,
             tone=(120, 108, 90), alpha=200, passes=1)
        # 断帆绳两段
        line(im, [(cx + 3, base - h + 22), (cx + 34, base - 6)], w=1.8,
             tone=(116, 104, 86), alpha=186, passes=1)
        line(im, [(cx + 3, base - h + 44), (cx + 26, base - h + 60)], w=1.6,
             tone=(116, 104, 86), alpha=166, passes=1)
    return im


def river(im):
    """近前一条江斜横而过（乌江）。"""
    pts = [(0, 1460), (300, 1494), (620, 1530), (940, 1568), (1240, 1600),
           (1328, 1608)]
    fill(im, [(0, 1460), (1328, 1608), (1328, 1776), (0, 1776)], WATER, amp=2.4,
         grain=0.14, alpha=234)
    line(im, pts, w=3.4, tone=WAVE, alpha=190)
    for k in range(5):
        yy = 1508 + k * 54
        x = 40
        while x < W - 60:
            ln = R.uniform(90, 180)
            line(im, [(x, yy + k * 8), (x + ln * 0.5, yy + k * 8 - 6),
                      (x + ln, yy + k * 8)], w=2.6, tone=WAVE, alpha=160, passes=1)
            x += ln + R.uniform(30, 70)
    return im


def sword(im):
    """岸上插着一柄剑：入土半截，剑穗垂着（整体放大 1.4 倍画）。"""
    cx, gy, k = 862, 1452, 1.42

    def X(dx):
        return cx + dx * k

    def Y(dy):
        return gy + dy * k
    # 剑身（下半入土）
    fill(im, [(X(-7), Y(0)), (X(-5), Y(-118)), (X(5), Y(-118)), (X(7), Y(0))],
         STEEL, amp=1.6, alpha=246)
    line(im, [(X(-7), Y(0)), (X(-5), Y(-118)), (X(5), Y(-118)), (X(7), Y(0))],
         w=2.2, tone=STEEL2, alpha=184)
    line(im, [(X(0), Y(-6)), (X(0), Y(-114))], w=1.8, tone=STEEL2, alpha=150, passes=1)
    # 剑格
    fill(im, [(X(-40), Y(-122)), (X(40), Y(-116)), (X(38), Y(-104)), (X(-38), Y(-110))],
         HILT, amp=1.6, alpha=244)
    # 柄与缠绳
    fill(im, [(X(-9), Y(-176)), (X(9), Y(-176)), (X(7), Y(-120)), (X(-7), Y(-120))],
         (128, 104, 74), amp=1.6, alpha=242)
    for m in range(4):
        line(im, [(X(-9), Y(-124 - m * 14)), (X(9), Y(-128 - m * 14))], w=2.2,
             tone=(180, 152, 114), alpha=176, passes=1)
    # 剑首
    fill(im, ell(X(0), Y(-182), 15 * k, 12 * k, 16), (162, 138, 100), amp=1.4,
         alpha=242)
    # 穗两绺
    for dx in (-5, 6):
        line(im, [(X(dx), Y(-176)), (X(dx + 4), Y(-140)), (X(dx - 2), Y(-104))],
             w=3.4, tone=TASSEL, alpha=230, passes=1)
    # 入土痕
    fill(im, [(X(-26), Y(-4)), (X(26), Y(-6)), (X(22), Y(16)), (X(-22), Y(18))],
         (172, 156, 130), amp=1.8, alpha=228)
    for m in range(4):
        line(im, [(X(40 + m * 6), Y(4)), (X(44 + m * 8), Y(-22))], w=2.2,
             tone=GRASS, alpha=192, passes=1)
    return im


def scene(im, final=False):
    bg(im)
    pass_gate(im)
    cliff(im)
    river(im)
    sword(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 250], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(170))
    ink = Image.new("RGB", (W, H), (242, 236, 218))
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
        sp.caption(ImageDraw.Draw(im), "卖花声 · 怀古", "元 · 张可久", [
            "美人自刎乌江岸，战火曾烧赤壁山，",
            "将军空老玉门关。",
            "伤心秦汉，生民涂炭，",
            "读书人一声长叹。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第044课-素描.png"),
                        ("color", "第044课-上色.png"),
                        ("final", "第044课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
