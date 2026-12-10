# -*- coding: utf-8 -*-
"""元曲主图 063 四块玉·叹世（马致远）

一图一面目：田。
下半幅两顷田，田垄一道道斜过去；田边一头小牛站着，旁边一具犁插在土里。
犁柄上扣着一顶斗笠，斗笠边插一束野花（带野花）。
田埂上搁一只陶壶，壶口塞着布塞（携村酒）。
「饱后休」——牛、犁、壶、花，四件摆齐，人不入画。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260813)
SKY = (228, 226, 208)
SOIL = (186, 158, 120)
SOIL2 = (158, 130, 98)
SOIL3 = (200, 176, 140)
OX = (228, 216, 194)
OX2 = (178, 160, 134)
HORN = (226, 214, 186)
STRAW = (214, 190, 134)
CLAY = (188, 148, 112)
FLOWER = (214, 120, 108)
FLOWER2 = (236, 208, 108)
LEAF = (146, 168, 128)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def fields(im):
    """两顷田：田垄一道道斜过去，越远越淡。"""
    fill(im, [(0, 780), (W, 760), (W, H), (0, H)], SOIL3, amp=2.8, alpha=248)
    # 远埂
    line(im, [(0, 800), (W, 776)], w=4.0, tone=(176, 152, 118), alpha=190, passes=1)
    # 田垄：从远到近，间距渐宽
    k = 0
    y = 856
    while y < 1740:
        gap = 34 + k * 9
        line(im, [(0, y), (W, y - 16)], w=3.2 - k * 0.1, tone=SOIL2,
             alpha=int(120 + k * 4) if k < 8 else 168, passes=1)
        y += gap
        k += 1
    # 两道田埂把田分两块（二顷田）
    fill(im, [(0, 1090), (W, 1066), (W, 1112), (0, 1136)], SOIL, amp=2.6, alpha=236)
    line(im, [(0, 1090), (W, 1066)], w=3.4, tone=SOIL2, alpha=180, passes=1)
    return im


def ox(im):
    """远处一头小牛：低头吃草，整身一块色，只当一个剪影。"""
    cx, cy = 980, 906
    C = (156, 138, 112)
    # 腿
    for (lx, h) in ((cx - 62, 78), (cx - 26, 74), (cx + 44, 76), (cx + 72, 72)):
        fill(im, [(lx - 10, cy + 26), (lx + 10, cy + 26), (lx + 9, cy + 26 + h),
                  (lx - 9, cy + 26 + h)], C, amp=2.0, alpha=236)
    # 身
    fill(im, ell(cx, cy, 88, 48, 22), C, amp=2.4, alpha=240)
    # 短颈与头
    fill(im, [(cx - 72, cy - 30), (cx - 104, cy - 22), (cx - 104, cy + 20),
              (cx - 66, cy + 22)], C, amp=2.2, alpha=238)
    fill(im, ell(cx - 118, cy - 14, 30, 22, 16), C, amp=2.0, alpha=238)
    fill(im, ell(cx - 142, cy - 8, 16, 12, 12), C, amp=1.8, alpha=236)
    # 角：两只向上弯
    line(im, [(cx - 128, cy - 30), (cx - 138, cy - 52), (cx - 120, cy - 62)], w=3.2,
         tone=C, alpha=222, passes=1)
    line(im, [(cx - 108, cy - 32), (cx - 102, cy - 54), (cx - 84, cy - 60)], w=3.2,
         tone=C, alpha=222, passes=1)
    # 眼
    fill(im, ell(cx - 132, cy - 20, 3, 3, 6), (92, 80, 66), amp=1.2, alpha=220)
    # 尾
    line(im, [(cx + 86, cy - 6), (cx + 106, cy + 20), (cx + 108, cy + 58)], w=3.0,
         tone=C, alpha=220, passes=1)
    return im


def hat(im):
    """斗笠斜靠在陶壶右边，笠檐插一束野花。"""
    fill(im, [(884, 1446), (1120, 1370), (1006, 1292)], STRAW, amp=2.6, alpha=246)
    line(im, [(884, 1446), (1120, 1370)], w=3.6, tone=(168, 144, 96), alpha=200,
         passes=1)
    for k in range(4):
        line(im, [(912 + k * 58, 1428 - k * 12), (996, 1292)], w=1.8,
             tone=(190, 166, 114), alpha=140, passes=1)
    return im


def flowers(im):
    """野花一束：插在笠檐，茎往下收。"""
    for (fx, fy, c, r) in ((900, 1300, FLOWER, 20), (872, 1268, FLOWER2, 18),
                           (944, 1266, FLOWER, 16), (910, 1240, FLOWER2, 14)):
        for k in range(5):
            a = k * 72 + R.uniform(-8, 8)
            fill(im, ell(fx + int(r * math.cos(math.radians(a))),
                         fy + int(r * math.sin(math.radians(a))), r // 2 + 2, r // 2, 12),
                 c, amp=1.5, alpha=226)
        fill(im, ell(fx, fy, 5, 5, 8), (150, 96, 64), amp=1.3, alpha=214)
    for (x0, x1) in ((896, 786), (868, 794), (940, 806), (906, 790)):
        line(im, [(x0, 1310), (x0 - 14, 1326), (x1, 1338)], w=3.2, tone=(126, 150, 110),
             alpha=214, passes=1)
    for (lx, ly) in ((870, 1300), (916, 1302)):
        fill(im, ell(lx, ly, 20, 9, 18), LEAF, amp=1.5, alpha=212)
    return im


def pot(im):
    """陶壶（村酒）：圆肚、小口、布塞，野花就插在壶口里。"""
    body = ell(790, 1400, 96, 82, 30)
    fill(im, body, CLAY, amp=2.8, alpha=246)
    line(im, body + [body[0]], w=2.4, tone=(158, 120, 88), alpha=190, passes=1)
    fill(im, [(756, 1330), (826, 1328), (828, 1360), (754, 1362)], (170, 132, 98),
         amp=2.2, alpha=240)
    fill(im, [(742, 1318), (842, 1314), (840, 1336), (744, 1340)], (196, 158, 120),
         amp=2.0, alpha=242)
    for k in range(2):
        line(im, [(706, 1408 + k * 34), (876, 1406 + k * 34)], w=2.4,
             tone=(214, 186, 148), alpha=160, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = fields(im)
    im = ox(im)
    im = hat(im)
    im = flowers(im)
    im = pot(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "四块玉 · 叹世", "元 · 马致远", [
            "带野花，携村酒，",
            "烦恼如何到心头。",
            "谁能跃马常食肉？",
            "二顷田，一具牛，",
            "饱后休。",
        ], title_xy=(74, 112), ink=(48, 44, 36), sub=(104, 96, 82),
           rule=(186, 152, 92))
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
    for pts in [[(0, 800), (1328, 776)], [(0, 1090), (1328, 1066)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(20):
        x, y = R.uniform(80, 1260), R.uniform(1300, 1700)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=50, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第063课-素描.png"),
                        ("color", "第063课-上色.png"),
                        ("final", "第063课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
