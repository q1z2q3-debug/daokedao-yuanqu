# -*- coding: utf-8 -*-
"""元曲主图 004 天净沙·冬（白朴）

照《画法-主图-示例》：素描 → 上色 → 成片。
一图一面目：这一幅走「下重上轻」——雪坡压住下半，主视线由冰面往上推到茅舍窗里那一点暖；
只给两处光：新月与窗火。城楼在远左，一声画角从那里起。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)

R = random.Random(20260504)

SKY = (182, 198, 206)
SKY_L = (232, 226, 214)
MOON = (250, 244, 222)
SNOW = (236, 238, 234)
SNOW_D = (208, 216, 226)
ICE = (200, 212, 216)
ICE_D = (176, 192, 200)
MTN = (188, 202, 210)
MTN_D = (162, 178, 190)
THATCH = (176, 150, 108)
THATCH_D = (146, 122, 84)
WALL_H = (226, 220, 206)
BAMBOO = (150, 160, 118)
WOOD = (120, 100, 74)
TREE = (108, 102, 92)
LAMP = (242, 190, 96)
SMOKE = (222, 224, 220)
GRASS_D = (156, 148, 116)
HOR = 1118


def sky(im):
    fill(im, [(0, 0), (1328, 0), (1328, HOR + 10), (1000, HOR + 16), (700, HOR - 6),
              (380, HOR + 12), (0, HOR - 2)], SKY, amp=4, grain=0.11, alpha=242)
    fill(im, [(0, 820), (400, 806), (820, 828), (1120, 800), (1328, 816),
              (1328, HOR + 12), (1000, HOR + 18), (700, HOR - 4), (0, HOR)], SKY_L,
         amp=6, grain=0.12, alpha=180)
    line(im, [(0, HOR), (380, HOR + 12), (700, HOR - 6), (1000, HOR + 16),
              (1328, HOR + 10)], w=2.0, tone=(158, 168, 172), alpha=130)
    # 雪云：三道很淡的横笔
    for k in range(3):
        y = 700 + k * 62
        line(im, [(240 + k * 40, y), (600 + k * 40, y - 14), (940 + k * 40, y + 4)],
             w=16, tone=(240, 240, 236), alpha=70, passes=1, jit=10, taper=True)
    return im


def moon(im):
    """新月：画圆盘，再用周边纸色倒扣一枚偏心圆，边缘柔两像素。"""
    cx, cy, r = 1082, 432, 96
    ix, iy = cx + 48, cy + 32
    ring(im, cx, cy, r + 16, w=22, tone=(244, 240, 226), alpha=40)
    fill(im, ell(cx, cy, r, r, 56), MOON, amp=2.2, grain=0.03, alpha=252)
    bg = [im.getpixel(p) for p in [(cx - r - 40, cy), (cx, cy - r - 40),
                                   (cx + r + 40, cy - 30), (cx - 20, cy + r + 40)]]
    bgc = tuple(sum(c[i] for c in bg) // len(bg) for i in range(3))
    hole = Image.new("RGB", (W, H), bgc)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([ix - r * .96, iy - r * .96, ix + r * .96, iy + r * .96], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2))
    im.paste(hole, (0, 0), mask)
    line(im, [(cx - 78, cy - 26), (cx - 26, cy - 78), (cx + 26, cy - 66)],
         w=2.4, tone=(250, 246, 234), alpha=110)
    return im


def mountains(im):
    for pts, c, tone in [
        ([(0, HOR - 6), (200, HOR - 62), (420, HOR - 20), (620, HOR - 74),
          (860, HOR - 24), (1080, HOR - 66), (1328, HOR - 30), (1328, HOR + 60), (0, HOR + 60)],
         MTN, (172, 186, 192)),
        ([(0, HOR + 40), (260, HOR + 10), (520, HOR + 44), (800, HOR + 6),
          (1060, HOR + 42), (1328, HOR + 14), (1328, HOR + 120), (0, HOR + 120)],
         MTN_D, (156, 172, 180))]:
        fill(im, pts, c, amp=4, grain=0.12, alpha=250)
        line(im, pts[:7], w=2.8, tone=tone, alpha=180)
    return im


def gate(im):
    """谯门：一座实心城楼，墙身、门洞、两层檐、旗，都接在一条中轴上。"""
    cx, base = 214, HOR + 96
    w, h = 196, 132
    # 城墙
    fill(im, [(cx - w / 2 - 40, base), (cx + w / 2 + 40, base),
              (cx + w / 2 + 40, base - 34), (cx - w / 2 - 40, base - 34)],
         (162, 171, 177), amp=2, alpha=248)
    line(im, [(cx - w / 2 - 40, base), (cx + w / 2 + 40, base)], w=2.8, tone=(112, 122, 128))
    # 楼身
    fill(im, [(cx - w / 2, base - 34), (cx + w / 2, base - 34), (cx + w / 2, base - 34 - h),
              (cx - w / 2, base - 34 - h)], (170, 179, 185), amp=2, grain=0.1, alpha=250)
    line(im, [(cx - w / 2, base - 34), (cx - w / 2, base - 34 - h),
              (cx + w / 2, base - 34 - h), (cx + w / 2, base - 34)], w=3.0,
         tone=(116, 126, 132))
    # 门洞
    fill(im, ell(cx, base - 32, 40, 46, 26) + [(cx + 40, base), (cx - 40, base)],
         (96, 104, 110), amp=1.4, alpha=252)
    line(im, ell(cx, base - 32, 40, 46, 26) + [(cx + 40, base - 26)], w=2.2,
         tone=(140, 148, 154))
    # 两层檐，压在楼身上
    for ww, top in [(w / 2 + 52, base - 34 - h),
                    (w / 2 + 26, base - 34 - h - 62)]:
        e = top
        fill(im, [(cx - ww, e + 10), (cx - ww + 30, e - 18), (cx, e - 40),
                  (cx + ww - 30, e - 18), (cx + ww, e + 10), (cx + ww - 24, e + 16),
                  (cx, e - 22), (cx - ww + 24, e + 16)], (154, 164, 172),
             amp=1.6, alpha=252)
        line(im, [(cx - ww, e + 10), (cx - ww + 30, e - 18), (cx, e - 40),
                  (cx + ww - 30, e - 18), (cx + ww, e + 10)], w=2.8,
             tone=(102, 112, 118))
        line(im, [(cx - ww, e + 10), (cx - ww + 24, e + 16), (cx + ww - 24, e + 16),
                  (cx + ww, e + 10)], w=2.4, tone=(116, 126, 132))
    # 旗
    py = base - 34 - h - 96
    line(im, [(cx + 10, base - 34 - h - 62), (cx + 10, py)], w=2.4, tone=(118, 128, 132))
    fill(im, [(cx + 10, py), (cx + 56, py + 14), (cx + 10, py + 34)],
         (152, 96, 88), amp=1.2, alpha=235)
    # 檐上积雪
    line(im, [(cx - w / 2 - 44, base - 34 - h + 8), (cx, base - 34 - h - 36),
              (cx + w / 2 + 44, base - 34 - h + 8)], w=5, tone=(240, 242, 238),
         alpha=180, passes=1, jit=4, taper=True)
    return im


def horn(im):
    """画角声：从城楼向右上荡开的三道弧，只画声不画角。"""
    cx, cy = 268, HOR - 200
    for k in range(3):
        r0 = 60 + k * 46
        pts = [(cx + r0 * math.cos(a), cy - r0 * math.sin(a) * .52)
               for a in [0.06 + i * 0.09 for i in range(13)]]
        line(im, pts, w=4.4 - k * .8, tone=(248, 246, 236), alpha=120 - k * 24,
             passes=1, jit=3.4)
    return im


def snowfield(im):
    fill(im, [(0, HOR + 24), (420, HOR + 44), (880, HOR + 26), (1328, HOR + 40),
              (1328, 1776), (0, 1776)], SNOW, amp=4, grain=0.10, alpha=250)
    # 雪坡三道：把下半压实
    for pts, y in [([(0, 1272), (420, 1236), (880, 1268), (1328, 1240)], 0),
                   ([(0, 1466), (460, 1432), (940, 1468), (1328, 1444)], 0),
                   ([(0, 1652), (500, 1626), (1000, 1656), (1328, 1634)], 0)]:
        fill(im, pts + [(1328, 1776), (0, 1776)], SNOW_D, amp=4, grain=0.10, alpha=205)
        line(im, pts, w=2.6, tone=(166, 182, 196), alpha=170)
        line(im, [(p[0], p[1] + 12) for p in pts], w=10,
             tone=(224, 230, 238), alpha=120, passes=1, jit=8, taper=False)
    return im


def river(im):
    """冻河：一条横带，冰面有裂纹与雪堆。"""
    body = [(0, 1290), (240, 1272), (520, 1298), (800, 1274), (1080, 1300),
            (1328, 1282), (1328, 1470), (1080, 1462), (800, 1478), (520, 1460),
            (240, 1472), (0, 1466)]
    fill(im, body, ICE, amp=3, grain=0.10, alpha=240)
    line(im, body[:6], w=3.0, tone=(148, 166, 176))
    line(im, body[6:], w=2.4, tone=(158, 176, 184), alpha=170)
    # 裂纹
    for _ in range(16):
        x, y = R.uniform(60, 1260), R.uniform(1310, 1450)
        seg = [(x, y)]
        for k in range(3):
            seg.append((seg[-1][0] + R.uniform(-40, 46), seg[-1][1] + R.uniform(-12, 12)))
        line(im, seg, w=1.8, tone=(148, 168, 178), alpha=150, passes=1, jit=1.6)
    # 冰上薄雪
    for _ in range(30):
        x, y = R.uniform(40, 1290), R.uniform(1300, 1450)
        fill(im, ell(x, y, R.uniform(14, 40), R.uniform(5, 10), 14), (246, 247, 243),
             amp=2, alpha=R.randint(120, 200))
    return im


def fence(im):
    """竹篱：围住茅舍前院，篱条一竖一斜，雪压篱头。"""
    x0, x1, base = 760, 1250, 1424
    for k in range(13):
        x = x0 + k * (x1 - x0) / 12
        lean = R.uniform(-6, 6)
        line(im, [(x, base), (x + lean, base - 128)], w=3.4, tone=BAMBOO, jit=1.6)
        fill(im, ell(x + lean, base - 132, 7, 4, 10), (246, 247, 242), amp=1, alpha=230)
    line(im, [(x0, base - 56), (x1, base - 56)], w=2.8, tone=(136, 146, 106))
    line(im, [(x0, base - 96), (x1, base - 96)], w=2.4, tone=(136, 146, 106))
    return im


def hut(im):
    """茅舍：草顶压雪、土墙、一扇小窗点着灯。"""
    cx, base = 1020, 1408
    w, h = 190, 118
    fill(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h)], WALL_H, amp=2.2, grain=0.13)
    line(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h), (cx - w / 2, base)], w=3.0, tone=(150, 138, 112))
    # 草顶
    roof = [(cx - w / 2 - 34, base - h + 6), (cx - w / 2 + 6, base - h - 64),
            (cx, base - h - 84), (cx + w / 2 - 6, base - h - 64),
            (cx + w / 2 + 34, base - h + 6), (cx + w / 2 - 4, base - h + 12),
            (cx, base - h - 46), (cx - w / 2 + 4, base - h + 12)]
    fill(im, roof, THATCH, amp=2, grain=0.14)
    line(im, [(cx - w / 2 - 34, base - h + 6), (cx - w / 2 + 6, base - h - 64),
              (cx, base - h - 84), (cx + w / 2 - 6, base - h - 64),
              (cx + w / 2 + 34, base - h + 6)], w=3.2, tone=(126, 104, 70))
    for k in range(9):
        x = cx - w / 2 + 2 + k * (w - 4) / 8
        line(im, [(x, base - h + 4), (x + R.uniform(-5, 5), base - h - 62)],
             w=1.7, tone=THATCH_D, alpha=190, passes=1)
    # 屋顶积雪
    fill(im, [(cx - w / 2 - 26, base - h + 2), (cx - w / 2 + 10, base - h - 56),
              (cx, base - h - 74), (cx + w / 2 - 8, base - h - 56),
              (cx + w / 2 + 24, base - h + 2), (cx + w / 2 - 20, base - h - 26),
              (cx, base - h - 50), (cx - w / 2 + 18, base - h - 26)],
         (246, 247, 243), amp=2, alpha=225)
    # 窗：一小方暖光
    wx, wy, ww, wh = cx - 26, base - 82, 62, 50
    fill(im, ell(wx + ww / 2, wy + wh / 2, 128, 108, 48), (250, 214, 140), amp=2,
         alpha=60)
    fill(im, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)],
         LAMP, amp=1.6, grain=0.06, alpha=250)
    line(im, [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh),
              (wx, wy)], w=2.6, tone=(120, 92, 62))
    line(im, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], w=2.0, tone=(140, 106, 68))
    line(im, [(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], w=2.0, tone=(140, 106, 68))
    # 门（暗）
    fill(im, [(cx + w / 2 - 62, base), (cx + w / 2 - 16, base),
              (cx + w / 2 - 16, base - 82), (cx + w / 2 - 62, base - 82)],
         (150, 128, 96), amp=1.6, alpha=240)
    return im


def smoke(im):
    """淡烟：一缕，从草顶后升起，越上越淡。"""
    sx, sy = 1096, 1316
    for k in range(1, 7):
        y = sy - k * 34
        pts = [(sx + k * R.uniform(6, 12) - 8, y), (sx + 30 + k * 10, y - 12),
               (sx + 62 + k * 6, y - 2)]
        line(im, pts, w=11 - k * .9, tone=(236, 236, 230), alpha=int(165 - k * 16),
             passes=1, jit=6, taper=True)
    return im


def lone_village(im):
    """孤村：远处两三间小屋，只留屋脊与雪顶。"""
    for cx, base, w, h in [(300, 1244, 62, 34), (368, 1252, 48, 28), (236, 1252, 44, 26)]:
        fill(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
                  (cx - w / 2, base - h)], (198, 196, 182), amp=1.6, alpha=240)
        fill(im, [(cx - w / 2 - 10, base - h + 2), (cx, base - h - 22),
                  (cx + w / 2 + 10, base - h + 2), (cx + w / 2, base - h + 6),
                  (cx, base - h - 12), (cx - w / 2, base - h + 6)],
             (240, 241, 237), amp=1.4, alpha=235)
        line(im, [(cx - w / 2 - 10, base - h + 2), (cx, base - h - 22),
                  (cx + w / 2 + 10, base - h + 2)], w=2.0, tone=(160, 168, 170))
    return im


def bare_tree(im):
    """一棵枯树，枝上挂雪，替孤村撑住左边。"""
    x, y = 660, 1352
    trunk = [(x, y), (x - 8, y - 96), (x + 10, y - 178), (x + 2, y - 266)]
    branch(im, trunk, 11, 4.2, TREE, steps=22)
    for dx, dy in [(-74, -44), (64, -56), (-20, -78), (26, -74)]:
        branch(im, [(x + 2, y - 258), (x + dx * .6, y - 258 + dy * .6),
                    (x + dx, y - 258 + dy)], 5.4, 1.4, TREE, steps=16)
        for k in range(3):
            ex = x + dx + R.uniform(-12, 12); ey = y - 258 + dy - R.uniform(0, 14)
            line(im, [(ex, ey), (ex + R.uniform(-18, 18), ey + R.uniform(-14, 14))],
                 w=1.6, tone=TREE, alpha=210, passes=1)
            fill(im, ell(ex, ey - 2, 6, 3, 8), (248, 248, 244), amp=1, alpha=210)
    return im


def dead_grass(im):
    """衰草：伏在雪里的枯草茎，梢子压低。"""
    for _ in range(26):
        x, y = R.uniform(70, 1260), R.uniform(1470, 1720)
        pts = [(x, y), (x + R.uniform(-10, 10), y - R.uniform(18, 34)),
               (x + R.uniform(-26, 26), y - R.uniform(34, 56))]
        line(im, pts, w=1.8, tone=GRASS_D, alpha=200, passes=1, jit=1.6)
    return im


def footprints(im):
    """一道脚印，由近及远，最后消失在家门口。"""
    for k in range(9):
        t = k / 8
        x = 700 - t * 470 + (8 if k % 2 else -8)
        y = 1730 - t * 300
        fill(im, ell(x, y, 11 - t * 4, 6 - t * 2, 12), (190, 200, 210), amp=1, alpha=225)
    return im


def scene(im, final=False):
    im = sky(im)
    im = mountains(im)
    im = moon(im)
    im = gate(im)
    im = horn(im)
    im = snowfield(im)
    im = river(im)
    im = lone_village(im)
    im = bare_tree(im)
    im = fence(im)
    im = hut(im)
    im = smoke(im)
    im = dead_grass(im)
    im = footprints(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 260], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(190))
    ink = Image.new("RGB", (W, H), (248, 244, 232))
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
                         mask.point(lambda v: int(v * 0.84)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(0, HOR), (1328, HOR + 10)], [(1082, 340), (1082, 530)],
                [(0, 1282), (520, 1298), (1080, 1300), (1328, 1282)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (30,), width=1)
    for _ in range(30):
        x, y = R.uniform(60, 1260), R.uniform(HOR + 90, 1700)
        line(im, [(x, y), (x + 30, y + 6)], w=1.3, tone=(118, 126, 140),
             alpha=64, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "天净沙 · 冬", "元 · 白朴", [
            "一声画角谯门，半庭新月黄昏，",
            "雪里山前水滨。竹篱茅舍，",
            "淡烟衰草孤村。",
        ], title_xy=(88, 128), ink=(60, 56, 52), sub=(108, 100, 90),
           rule=(176, 132, 80))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第004课-素描.png"),
                        ("color", "第004课-上色.png"),
                        ("final", "第004课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
