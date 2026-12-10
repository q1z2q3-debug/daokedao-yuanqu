# -*- coding: utf-8 -*-
"""元曲主图 060 醉中天·佳人脸上黑痣（白朴）

一图一面目：一张摊开的白纸，纸上只有一点圆墨（旁边一圈淡淡洇开）。
这就是那颗痣的全部由来——不是脸上长的，是笔一歪洒上去的。
案右一方砚，墨池浓黑；案上一支笔横搁着，笔尖还湿；
案左一只小瓶，插一枝桃花（桃腮）。画里没有人。
"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260810)
WALL = (232, 226, 214)
DESK = (186, 148, 112)
DESK2 = (146, 112, 82)
PAPER = (246, 242, 232)
INK = (34, 32, 30)
VASE = (146, 158, 148)
PEACH = (232, 168, 168)
PEACH2 = (208, 136, 140)
BAMBOO = (206, 172, 122)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    return im


def desk(im):
    fill(im, [(70, 1120), (1260, 1104), (1272, 1210), (58, 1226)], DESK,
         amp=2.8, alpha=246)
    line(im, [(70, 1120), (1260, 1104)], w=3.4, tone=DESK2, alpha=200, passes=1)
    for (lx, ly) in ((120, 1216), (1180, 1196)):
        fill(im, [(lx - 22, ly), (lx + 22, ly), (lx + 18, ly + 300), (lx - 18, ly + 300)],
             DESK2, amp=2.4, alpha=240)
    return im


def sheet(im):
    """白纸：略斜，摊在案上。"""
    pts = [(250, 930), (900, 906), (930, 1128), (240, 1150)]
    fill(im, pts, PAPER, amp=2.2, alpha=250)
    line(im, pts + [pts[0]], w=2.6, tone=(198, 190, 176), alpha=200, passes=1)
    # 纸上一道折痕
    line(im, [(566, 916), (556, 1140)], w=1.8, tone=(210, 202, 186), alpha=150, passes=1)
    return im


def inkdot(im):
    """那一点墨：外圈淡淡洇，中间一点实。"""
    cx, cy = 636, 1012
    for r, a in ((74, 30), (56, 40), (44, 54)):
        fill(im, ell(cx, cy, r, r - 6, 30), (150, 146, 140), amp=1.8, alpha=a)
    fill(im, ell(cx, cy, 34, 30, 26), INK, amp=1.8, alpha=232)
    fill(im, ell(cx - 8, cy - 8, 12, 9, 12), (78, 76, 72), amp=1.4, alpha=150)
    return im


def vase(im):
    """案左小瓶 + 一枝桃花。"""
    fill(im, [(138, 1082), (234, 1078), (256, 972), (172, 940), (112, 972)],
         VASE, amp=2.4, alpha=242)
    fill(im, [(150, 950), (212, 946), (216, 930), (152, 934)], VASE, amp=2.0,
         alpha=238)
    # 枝
    line(im, [(180, 942), (196, 810), (240, 692), (318, 604)], w=6.4, tone=(120, 96, 76),
         alpha=224, passes=1)
    line(im, [(202, 806), (150, 700), (118, 620)], w=4.4, tone=(120, 96, 76), alpha=214,
         passes=1)
    # 花：三朵开，两朵半开
    for (fx, fy, s) in ((318, 588, 34), (250, 640, 30), (128, 606, 26),
                        (372, 660, 22), (196, 726, 20)):
        for k in range(5):
            a = k * 72 + R.uniform(-8, 8)
            fill(im, ell(fx + int(s * .78 * __import__("math").cos(a * 3.14159 / 180)),
                         fy + int(s * .78 * __import__("math").sin(a * 3.14159 / 180)),
                         s // 2, s // 2 - 2, 16), PEACH, amp=1.6, alpha=228)
        fill(im, ell(fx, fy, 7, 7, 12), PEACH2, amp=1.4, alpha=220)
    # 叶
    for (lx, ly, s) in ((214, 862, 26), (160, 764, 22), (270, 754, 20)):
        fill(im, ell(lx, ly, s, s // 2, 22), (150, 172, 132), amp=1.8, alpha=220)
    return im


def inkstone(im):
    """砚：一方圆角石，墨池浓黑。"""
    fill(im, [(960, 1004), (1178, 992), (1204, 1092), (984, 1106)], (116, 116, 112),
         amp=2.6, alpha=244)
    fill(im, [(994, 1024), (1152, 1014), (1178, 1074), (1014, 1086)], (72, 72, 70),
         amp=2.4, alpha=240)
    fill(im, [(1034, 1036), (1130, 1028), (1146, 1062), (1046, 1068)], (26, 26, 26),
         amp=2.0, alpha=242)
    line(im, [(962, 1050), (1180, 1040)], w=2.0, tone=(158, 156, 150), alpha=150,
         passes=1)
    return im


def brushstand(im):
    """一支笔横搁在砚上：笔头朝左，正对着纸上的墨点。"""
    line(im, [(1214, 1084), (1024, 1066)], w=9.0, tone=(178, 146, 96), alpha=228,
         passes=1)
    for k in range(4):
        x = 1200 - k * 46
        line(im, [(x, 1082 - k * 4), (x - 6, 1063 - k * 4)], w=2.4,
             tone=(150, 120, 78), alpha=180, passes=1)
    fill(im, [(1026, 1068), (1010, 1064), (1004, 1054), (1010, 1044)], (206, 178, 132),
         amp=1.6, alpha=236)
    fill(im, [(1006, 1060), (938, 1032), (930, 1054), (1002, 1074)], (56, 54, 50),
         amp=2.0, alpha=236)
    fill(im, ell(934, 1043, 8, 6, 10), (26, 26, 26), amp=1.4, alpha=222)
    return im


def scene(im, final=False):
    im = bg(im)
    im = desk(im)
    im = vase(im)
    im = sheet(im)
    im = inkdot(im)
    im = inkstone(im)
    im = brushstand(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "醉中天 · 佳人脸上黑痣", "元 · 白朴", [
            "疑是杨妃在，怎脱马嵬灾？",
            "曾与明皇捧砚来，",
            "美脸风流杀。",
            "叵奈挥毫李白，",
            "觑着娇态，",
            "洒松烟点破桃腮。",
        ], title_xy=(74, 112), ink=(42, 40, 38), sub=(104, 96, 88),
           rule=(188, 154, 94))
        return paper_tooth(im)
    return im


def sketch_from(im):
    col = scene(paper())
    mask = edge_mask(col)
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    ink = Image.new("RGB", (W, H), PENCIL)
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.86)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(70, 1120), (1260, 1104)], [(250, 930), (900, 906)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(20):
        x, y = R.uniform(80, 1260), R.uniform(1240, 1420)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=52, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第060课-素描.png"),
                        ("color", "第060课-上色.png"),
                        ("final", "第060课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
