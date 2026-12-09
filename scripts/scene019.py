# -*- coding: utf-8 -*-
"""元曲主图 019 水仙子·夜雨（徐再思）

一图一面目：客舍半夜。左上一扇方窗，窗外两张芭蕉、一枝梧叶、雨线斜；
窗前一张矮桌：一盘未收的棋，右首一盏残灯，灯花垂落；
最前景半张空床，一枕、被折一角。
全画只以雨声为题：叶子是深灰绿，灯是唯一暖处。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261219)
ROOM = (206, 190, 166)
NIGHT = (194, 202, 210)
LEAF = (104, 118, 102)
LEAFD = (84, 98, 84)
WOOD = (132, 108, 84)
LAMP = (246, 212, 140)
BLACK = (74, 78, 74)
WHITE = (240, 236, 222)
WX0, WY0, WX1, WY1 = 576, 250, 1182, 886


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], ROOM, amp=3.4, grain=0.12, alpha=248)
    return im


def glo(im, cx, cy, r, color, a=90, blur=90):
    lay = Image.new("RGB", (W, H), (0, 0, 0))
    ImageDraw.Draw(lay).ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    im.paste(Image.blend(im, ImageChops.lighter(im, lay), a / 255.0))
    return im


def win(im):
    # 窗外夜
    fill(im, [(WX0, WY0), (WX1, WY0), (WX1, WY1), (WX0, WY1)], NIGHT, amp=2.6,
         grain=0.1, alpha=250)
    # 芭蕉：两张阔叶，自窗右下斜长上来
    for k, (sx, sy, sc) in enumerate(((694, 852, 1.0), (886, 884, .86))):
        ax, ay = sx + 10, sy
        pts = [(ax, ay)]
        for i in range(1, 16):
            t = i / 15.0
            pts.append((ax + math.sin(t * 1.2 + k) * 40 * t - 30 * t,
                        ay - t * 430 * sc))
        # 叶面：沿中轴两侧鼓起的弧
        left, right = [], []
        for i, (x, y) in enumerate(pts):
            t = i / 15.0
            wgt = math.sin(t * math.pi) * 92 * sc
            left.append((x - wgt, y + t * 16))
            right.append((x + wgt * .72, y + t * 10))
        leaf = left + right[::-1]
        fill(im, leaf, LEAF if k == 0 else LEAFD, amp=3, grain=0.12, alpha=250)
        # 叶脉
        line(im, pts, w=2.4, tone=(78, 92, 78), alpha=210)
        for i in range(3, 15, 3):
            x, y = pts[i]
            tw = math.sin(i / 15.0 * math.pi) * 78 * sc
            line(im, [(x, y), (x - tw, y + 22)], w=1.6, tone=(90, 104, 90), alpha=170, passes=1)
        line(im, [(x, y), (x + tw * .7, y + 16)], w=1.6, tone=(90, 104, 90), alpha=170, passes=1)
    # 梧叶：窗左上一小枝，几片叶
    branch(im, [(596, 316), (676, 286), (744, 268)], 5, 2, (110, 116, 100), steps=10)
    for k in range(4):
        x, y = 660 + k * 34, 304 - k * 8
        for a in range(5):
            t = -0.9 + a * 0.45
            dab(im, [(x + 26 * math.cos(t), y + 18 * math.sin(t))], (118, 128, 108),
                r=13, n=1, alpha=235)
        line(im, [(x, y + 22), (x, y - 4)], w=1.4, tone=(92, 100, 86), alpha=180, passes=1)
    # 雨：斜线，只下在窗外
    for _ in range(60):
        x, y = R.uniform(WX0, WX1), R.uniform(WY0, WY1)
        line(im, [(x, y), (x - 11, y + 38)], w=1.6, tone=(152, 162, 172), alpha=185, passes=1)
    # 窗框与一横一竖棂
    for a, b in (((WX0, WY0), (WX1, WY0)), ((WX1, WY0), (WX1, WY1)),
                 ((WX1, WY1), (WX0, WY1)), ((WX0, WY1), (WX0, WY0))):
        line(im, [a, b], w=7.0, tone=WOOD, alpha=240, passes=1)
    line(im, [(WX0, (WY0 + WY1) / 2), (WX1, (WY0 + WY1) / 2)], w=4.0, tone=WOOD, alpha=225)
    line(im, [((WX0 + WX1) / 2, WY0), ((WX0 + WX1) / 2, WY1)], w=4.0, tone=WOOD, alpha=225)
    return im


def table(im):
    fill(im, [(96, 1010), (W - 96, 1004), (W - 116, 1148), (116, 1154)], (186, 166, 140),
         amp=3.2, grain=0.13, alpha=250)
    line(im, [(96, 1010), (W - 96, 1004)], w=2.6, tone=(158, 138, 112), alpha=190)
    fill(im, [(76, 1148), (W - 76, 1142), (W - 60, 1290), (60, 1296)], (172, 152, 128),
         amp=3.2, grain=0.12, alpha=246)
    line(im, [(76, 1148), (W - 76, 1142)], w=2.0, tone=(144, 126, 104), alpha=150)
    return im


def board(im):
    """一盘未收的棋：棋盘斜放，三四枚子。"""
    cx, cy = 386, 1078
    q = [(cx - 168, cy - 56), (cx + 150, cy - 66), (cx + 168, cy + 54), (cx - 148, cy + 64)]
    fill(im, q, (204, 178, 142), amp=2.6, grain=0.1, alpha=250)
    line(im, q + [q[0]], w=2.4, tone=(150, 124, 96), alpha=200)
    for k in range(1, 7):
        t = k / 7.0
        line(im, [(q[0][0] + (q[1][0] - q[0][0]) * t, q[0][1] + (q[1][1] - q[0][1]) * t),
                  (q[3][0] + (q[2][0] - q[3][0]) * t, q[3][1] + (q[2][1] - q[3][1]) * t)],
             w=1.5, tone=(166, 140, 110), alpha=160, passes=1)
        line(im, [(q[0][0] + (q[3][0] - q[0][0]) * t, q[0][1] + (q[3][1] - q[0][1]) * t),
                  (q[1][0] + (q[2][0] - q[1][0]) * t, q[1][1] + (q[2][1] - q[1][1]) * t)],
             w=1.5, tone=(166, 140, 110), alpha=160, passes=1)
    for (dx, dy, col) in ((-88, -20, BLACK), (-46, 8, WHITE), (16, -24, BLACK), (62, 14, BLACK)):
        fill(im, ell(cx + dx, cy + dy, 15, 11, 20), col, amp=1.6, alpha=248)
        line(im, ell(cx + dx, cy + dy, 15, 11, 20) + [(cx + dx + 15, cy + dy)], w=1.2,
             tone=(60, 62, 58) if col == BLACK else (206, 200, 184), alpha=180, passes=1)
    return im


def lamp(im):
    """残灯：灯花垂下来，光只剩一圈。"""
    cx, cy = 940, 1074
    glo(im, cx, cy - 30, 200, LAMP, a=110, blur=96)
    # 灯台
    fill(im, [(cx - 44, cy + 30), (cx + 44, cy + 30), (cx + 32, cy + 6), (cx - 32, cy + 6)],
         (150, 128, 102), amp=2.4, alpha=250)
    line(im, [(cx, cy + 6), (cx, cy - 18)], w=6, tone=(158, 136, 108), alpha=230, passes=1)
    # 焰：小，且歪
    tip = [(cx - 4, cy - 18)]
    for k in range(1, 9):
        t = k / 8.0
        tip.append((cx + 7 * math.sin(t * 2.2), cy - 18 - k * 6))
    fill(im, tip + [(cx + 6, cy - 16), (cx - 6, cy - 16)], (252, 226, 156), amp=2, alpha=250)
    line(im, [(cx, cy - 18)] + tip[1:6], w=4.0, tone=(255, 246, 214), alpha=220, passes=1)
    # 灯花：一点余烬垂落
    dab(im, [(cx + 8, cy + 2)], (176, 92, 60), r=7, n=4, alpha=210)
    return im


def bed(im):
    """最前景：半张空床，一枕，被折了一角没展开。"""
    fill(im, [(0, 1408), (W, 1400), (W, H), (0, H)], (214, 198, 176), amp=3.4,
         grain=0.12, alpha=250)
    line(im, [(0, 1408), (W, 1400)], w=2.8, tone=(182, 164, 140), alpha=190)
    # 被：只铺开半床
    fill(im, [(572, 1448), (W - 20, 1440), (W - 6, H), (556, H)], (232, 222, 204),
         amp=3.0, grain=0.1, alpha=250)
    line(im, [(572, 1448), (556, H)], w=2.4, tone=(204, 190, 168), alpha=195)
    line(im, [(572, 1448), (W - 20, 1440)], w=2.4, tone=(204, 190, 168), alpha=195)
    # 折角：一只三角掀起来
    fill(im, [(572, 1448), (728, 1452), (580, 1550)], (244, 236, 220), amp=2.4, alpha=250)
    line(im, [(572, 1448), (728, 1452), (580, 1550)], w=2.0, tone=(206, 192, 170),
         alpha=190, passes=1)
    # 枕
    fill(im, [(92, 1490), (312, 1478), (330, 1576), (110, 1590)], (238, 230, 212),
         amp=2.8, grain=0.1, alpha=250)
    line(im, [(92, 1490), (312, 1478)], w=2.2, tone=(204, 190, 166), alpha=190)
    line(im, [(92, 1490), (110, 1590)], w=2.0, tone=(206, 192, 168), alpha=170)
    line(im, [(312, 1478), (330, 1576)], w=2.0, tone=(206, 192, 168), alpha=170)
    return im


def scene(im, final=False):
    im = bg(im)
    im = win(im)
    im = table(im)
    im = board(im)
    im = lamp(im)
    im = bed(im)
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
        sp.caption(ImageDraw.Draw(im), "水仙子 · 夜雨", "元 · 徐再思", [
            "一声梧叶一声秋，",
            "一点芭蕉一点愁，",
            "三更归梦三更后。",
            "落灯花，棋未收，",
            "叹新丰逆旅淹留。",
            "枕上十年事，",
            "江南二老忧，",
            "都到心头。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第019课-素描.png"),
                        ("color", "第019课-上色.png"),
                        ("final", "第019课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
