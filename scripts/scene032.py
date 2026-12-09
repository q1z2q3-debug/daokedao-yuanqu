# -*- coding: utf-8 -*-
"""元曲主图 032 蟾宫曲·叹世（马致远）

一图一面目：一张矮石桌，桌上一方棋枰，残局五子；
枰角压着一柄断剑，桌右搁着一只酒盏；
桌后两重远山，淡得像影子（咸阳山河）。
人不在，只看这一局下不完的棋。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260104)
SKY = (244, 238, 224)
MT = (208, 206, 190)
MTD = (176, 176, 160)
STONE = (206, 200, 184)
STONED = (168, 162, 146)
LINE_C = (120, 110, 96)
BLACK_P = (74, 70, 62)
WHITE_P = (238, 232, 214)
BRONZE = (168, 140, 96)
INKL = (72, 64, 54)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 1180), (0, 1180)], SKY, amp=3.2, grain=0.10,
         alpha=250)
    # 远山两重，淡影
    for k, (col, dy) in enumerate(((MT, 0), (MTD, 46))):
        pts = [(0, 900 + dy)]
        xs = [0, 180, 420, 640, 880, 1140, W]
        ys = [880, 790, 700, 760, 690, 800, 900]
        pts = [(x, y + dy) for x, y in zip(xs, ys)]
        pts += [(W, 1180), (0, 1180)]
        fill(im, pts, col, amp=2.6, alpha=235 if k == 0 else 200)
    # 山脊上的一道城垛（咸阳百二山河）
    for k in range(9):
        bx = 470 + k * 46
        by = 762 - abs(k - 4) * 12
        fill(im, [(bx, by), (bx + 34, by - 4), (bx + 34, by + 22), (bx, by + 26)],
             (196, 194, 178), amp=1.8, alpha=240)
        fill(im, [(bx + 8, by - 16), (bx + 22, by - 17), (bx + 22, by - 2),
                  (bx + 8, by - 1)], (208, 206, 190), amp=1.4, alpha=240)
    fill(im, [(0, 1140), (W, 1140), (W, H), (0, H)], (214, 202, 182), amp=3.0,
         grain=0.12, alpha=246)
    return im


def table(im):
    # 桌面：梯形
    top = [(212, 1090), (1116, 1064), (1188, 1560), (150, 1600)]
    fill(im, top, STONE, amp=2.8, grain=0.12, alpha=250)
    line(im, top + [top[0]], w=3.0, tone=STONED, alpha=195)
    # 桌沿厚度
    fill(im, [(150, 1600), (1188, 1560), (1188, 1610), (150, 1652)],
         (186, 180, 164), amp=2.4, alpha=248)
    line(im, [(150, 1600), (1188, 1560)], w=2.6, tone=STONED, alpha=190)
    # 两条桌腿
    for x, y in ((300, 1640), (1030, 1606)):
        fill(im, [(x - 40, y), (x + 40, y), (x + 30, H - 20), (x - 30, H - 20)],
             (176, 170, 154), amp=2.4, alpha=246)
        line(im, [(x - 40, y), (x + 40, y)], w=2.2, tone=STONED, alpha=175)
    return im


def board(im):
    """棋枰：一个透视的方框，内画九道。"""
    cx, cy = 662, 1318
    ax, ay = 440, 158      # 半宽、半高（斜视）
    corners = [(cx - ax, cy - ay), (cx + ax, cy - ay - 12),
               (cx + ax - 8, cy + ay), (cx - ax + 8, cy + ay)]
    fill(im, corners, (224, 200, 158), amp=2.6, grain=0.10, alpha=250)
    line(im, corners + [corners[0]], w=3.2, tone=(150, 126, 92), alpha=200)
    # 九道横、九道竖（插值）
    n = 9
    for i in range(1, n):
        t = i / float(n)
        p1 = (corners[0][0] + (corners[3][0] - corners[0][0]) * t,
              corners[0][1] + (corners[3][1] - corners[0][1]) * t)
        p2 = (corners[1][0] + (corners[2][0] - corners[1][0]) * t,
              corners[1][1] + (corners[2][1] - corners[1][1]) * t)
        line(im, [p1, p2], w=2.2, tone=LINE_C, alpha=165, passes=1)
        q1 = (corners[0][0] + (corners[1][0] - corners[0][0]) * t,
              corners[0][1] + (corners[1][1] - corners[0][1]) * t)
        q2 = (corners[3][0] + (corners[2][0] - corners[3][0]) * t,
              corners[3][1] + (corners[2][1] - corners[3][1]) * t)
        line(im, [q1, q2], w=2.2, tone=LINE_C, alpha=165, passes=1)
    return im


def stones(im):
    """残局五子：四枚正着，一枚翻在旁边。"""
    pts = [(412, 1240, BLACK_P), (578, 1300, WHITE_P), (744, 1226, BLACK_P),
           (900, 1310, WHITE_P), (662, 1420, BLACK_P)]
    for x, y, col in pts:
        fill(im, ell(x + 6, y + 10, 40, 18, 18), (196, 190, 172), amp=1.6, alpha=150)
        fill(im, ell(x, y, 40, 37, 20), col, amp=2.2, alpha=252)
        line(im, ell(x, y, 40, 37, 20) + [(x + 40, y)], w=2.2,
             tone=(150, 144, 128), alpha=180)
        fill(im, ell(x - 8, y - 10, 9, 7, 12), (250, 246, 232), amp=0.8, alpha=170)
    return im


def sword(im):
    """枰角一柄断剑：剑身断成两截。"""
    xs, ys = 300, 1460
    line(im, [(xs, ys), (xs + 168, ys - 96)], w=14, tone=(190, 192, 192), alpha=245,
         passes=2)
    line(im, [(xs, ys), (xs + 168, ys - 96)], w=2.4, tone=(120, 122, 122), alpha=170)
    line(im, [(xs + 108, ys - 62), (xs + 186, ys - 168)], w=13,
         tone=(196, 198, 198), alpha=240, passes=1)
    # 剑柄与格
    line(im, [(xs - 6, ys + 6), (xs - 52, ys + 34)], w=13, tone=BRONZE, alpha=245,
         passes=2)
    line(im, [(xs - 22, ys - 22), (xs + 14, ys + 30)], w=7, tone=(146, 118, 78),
         alpha=230, passes=1)
    return im


def cup(im):
    x, y = 1112, 1430
    fill(im, ell(x + 8, y + 40, 44, 16, 18), (192, 186, 168), amp=1.6, alpha=150)
    fill(im, [(x - 40, y), (x + 40, y), (x + 26, y + 42), (x - 26, y + 42)],
         (232, 224, 206), amp=2.0, alpha=250)
    line(im, [(x - 40, y), (x + 40, y), (x + 26, y + 42), (x - 26, y + 42),
              (x - 40, y)], w=2.0, tone=(170, 162, 144), alpha=180)
    fill(im, ell(x, y, 40, 12, 20), (236, 228, 210), amp=1.4, alpha=246)
    return im


def scene(im, final=False):
    bg(im)
    table(im)
    board(im)
    stones(im)
    sword(im)
    cup(im)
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
        sp.caption(ImageDraw.Draw(im), "蟾宫曲 · 叹世", "元 · 马致远", [
            "咸阳百二山河，两字功名，几阵干戈。",
            "项废东吴，刘兴西蜀，梦说南柯。",
            "成也萧何，败也萧何，醉了由他。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第032课-素描.png"),
                        ("color", "第032课-上色.png"),
                        ("final", "第032课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
