# -*- coding: utf-8 -*-
"""元曲主图 071 柳营曲·金陵故址（查德卿）

一图一面目：一座塌了顶的城门。
中景：一段城墙，中间一个拱门洞，门顶缺口参差；门内一片黍稷，穗子垂着（黍离离）。
近景：门内外成片禾穗，风往左倒；右下一条水池横过（六朝如逝水）。
右：一块斜立的无字残碑（认残碑）、三株高矮不齐的树（几处树高低）。
远：一圈连绵低山，把城围在当中（四围山护绕）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261214)
SKY = (232, 226, 208)
HILL = (168, 170, 158)
HILL2 = (152, 156, 146)
WALL = (186, 174, 150)
WALL2 = (152, 140, 118)
DARK = (116, 108, 92)
MILLET = (202, 184, 122)
MILLET2 = (178, 160, 102)
WATER = (188, 200, 194)
WATER2 = (170, 184, 180)
STELE = (200, 194, 176)
TREE = (138, 150, 116)
TREE2 = (114, 128, 100)
EARTH = (206, 190, 162)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def hills(im):
    """四围山：一圈连绵低山，把城围住。"""
    pts = [(0, 1004)]
    for x in range(0, W + 1, 60):
        y = 700 + 96 * math.sin(x / 260.0 + 0.4) + 40 * math.sin(x / 92.0 + 1.6)
        pts.append((x, y))
    pts += [(W, 1010), (0, 1010)]
    fill(im, pts, HILL, amp=3.2, alpha=210)
    pts2 = [(0, 1010)]
    for x in range(0, W + 1, 60):
        y = 786 + 60 * math.sin(x / 300.0 + 2.2) + 26 * math.sin(x / 120.0)
        pts2.append((x, y))
    pts2 += [(W, 1014), (0, 1014)]
    fill(im, pts2, HILL2, amp=2.8, alpha=216)
    return im


def gate(im):
    """城门：一段城墙，一门洞，门顶塌成缺口。"""
    x0, x1, top, base = 300, 940, 640, 1004
    # 城墙
    fill(im, [(x0, base), (x0 + 6, top + 26), (x1 - 6, top + 10), (x1, base)],
         WALL, amp=3.0, alpha=248)
    # 顶部塌缺：几道上下的缺口
    cut = [(x0 + 6, top + 26)]
    xs = x0 + 40
    while xs < x1 - 40:
        h = R.uniform(16, 54)
        cut.append((xs, top + 26 - h))
        cut.append((xs + 46, top + 22 - h * 0.4))
        xs += R.uniform(96, 150)
    cut.append((x1 - 6, top + 10))
    fill(im, cut + [(x1, base), (x0, base)], WALL, amp=2.4, alpha=244)
    # 砖缝：横线几道、竖线稀
    for k in range(7):
        y = 700 + k * 42
        line(im, [(x0 + 10, y), (x1 - 10, y - 4)], w=1.8, tone=WALL2, alpha=150,
             passes=1)
    for k in range(12):
        x = x0 + 24 + k * 52
        line(im, [(x, 700 + (k % 3) * 40), (x + 2, 700 + (k % 3) * 40 + 40)], w=1.6,
             tone=WALL2, alpha=128, passes=1)
    # 门洞：拱形，深
    cx = 620
    arch = [(cx - 116, base), (cx - 116, 862)]
    for i in range(15):
        t = math.pi - (i / 14.0) * math.pi
        arch.append((cx + 116 * math.cos(t), 862 - 74 * math.sin(t)))
    arch.append((cx + 116, base))
    fill(im, arch, DARK, amp=2.4, alpha=240)
    # 门洞里的黍：一点浅
    fill(im, [(cx - 92, base), (cx - 76, 962), (cx + 78, 960), (cx + 92, base)],
         (150, 138, 94), amp=1.8, alpha=178)
    for k in range(6):
        x = cx - 76 + k * 30
        line(im, [(x, 1000), (x - 8, 964)], w=2.0, tone=(128, 118, 78), alpha=150,
             passes=1)
    # 门洞石券：一圈亮边
    line(im, [(cx - 116, base), (cx - 116, 862)] + arch[1:-2], w=4.0, tone=WALL2,
         alpha=216, passes=2)
    # 墙根土与瓦砾
    fill(im, [(x0 - 14, base), (x0 + 30, 990), (x1 - 40, 984), (x1 + 20, 1002),
              (x1 + 10, 1030), (x0 - 14, 1030)], (190, 176, 148), amp=2.6, alpha=232)
    for (x, y) in ((372, 1012), (884, 1008), (932, 1024)):
        fill(im, [(x, y), (x + 24, y - 8), (x + 32, y + 5), (x + 8, y + 9)],
             WALL2, amp=1.8, alpha=214)
    return im


def millet(im):
    """黍：成片禾穗，穗子垂着，风往左倒。"""
    def stalk(x, y, h, alpha=214):
        lean = R.uniform(-26, -8)
        tip = (x + lean, y - h)
        line(im, [(x, y), (x + lean * 0.5, y - h * 0.6), tip], w=2.4,
             tone=(162, 148, 96), alpha=alpha, passes=1, taper=True)
        # 穗：几粒垂下的短线
        for k in range(4):
            dy = k * 10
            line(im, [(tip[0] + k * 2, tip[1] + dy),
                      (tip[0] - 10 + k * 2, tip[1] + dy + 12)], w=2.0,
                 tone=MILLET2 if k % 2 else MILLET, alpha=alpha - 20, passes=1)
        # 叶
        line(im, [(x + lean * 0.3, y - h * 0.34),
                  (x + lean * 0.3 - 30, y - h * 0.34 - 16)], w=2.6, tone=MILLET2,
             alpha=alpha - 30, passes=1)

    for i in range(58):
        x = 12 + i * 23 + R.uniform(-10, 10)
        stalk(x, R.uniform(990, 1080), R.uniform(120, 178), alpha=196)
    for i in range(54):
        x = 4 + i * 25 + R.uniform(-12, 12)
        stalk(x, R.uniform(1090, 1210), R.uniform(150, 214), alpha=222)
    for i in range(46):
        x = 6 + i * 30 + R.uniform(-14, 14)
        stalk(x, R.uniform(1216, 1330), R.uniform(160, 230), alpha=232)
    return im


def river(im):
    """右下一条水，横着流过去。"""
    top = [(0, 1338)]
    for x in range(0, W + 1, 40):
        top.append((x, 1332 + int(12 * math.sin(x / 200.0 + 0.8))))
    fill(im, top + [(W, 1500), (0, 1500)], WATER, amp=2.6, alpha=242)
    fill(im, [(0, 1420), (W, 1408), (W, 1500), (0, 1500)], WATER2, amp=2.4,
         alpha=226)
    for k in range(6):
        y = 1358 + k * 22
        line(im, [(60 + k * 40, y), (1240 - k * 40, y + 5)], w=2.0,
             tone=(220, 228, 222), alpha=124, passes=1)
    # 岸线上一带土
    fill(im, [(0, 1500), (W, 1500), (W, H), (0, H)], (198, 184, 156), amp=2.6,
         alpha=236)
    return im


def stele_trees(im):
    # 残碑：斜立，面无字
    fill(im, [(1046, 1332), (1064, 1156), (1112, 1146), (1124, 1330)], STELE,
         amp=2.4, alpha=246)
    fill(im, [(1064, 1156), (1112, 1146), (1108, 1170), (1060, 1180)],
         (178, 172, 154), amp=1.8, alpha=222)
    line(im, [(1070, 1218), (1114, 1206)], w=2.0, tone=(172, 166, 148), alpha=168,
         passes=1)
    # 树：三株，高矮不等
    for (x, h, r) in ((1224, 300, 56), (1266, 220, 44), (1196, 170, 36)):
        branch(im, [(x, 1330), (x - 6, 1330 - h * 0.55), (x + 8, 1330 - h)],
               14, 4, (104, 92, 74))
        for k in range(3):
            fill(im, ell(x + R.uniform(-26, 26), 1330 - h + R.uniform(-14, 12),
                         r * R.uniform(0.7, 1.0), r * R.uniform(0.6, 0.86), 18),
                 TREE if k % 2 else TREE2, amp=2.4, alpha=224)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = gate(im)
    im = millet(im)
    im = river(im)
    im = stele_trees(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "柳营曲 · 金陵故址", "元 · 查德卿", [
            "临故国，认残碑，",
            "伤心六朝如逝水。",
            "物换星移，城是人非，",
            "今古一枰棋。",
            "南柯梦一觉初回，",
            "北邙坟三尺荒堆。",
            "四围山护绕，几处树高低。",
            "谁，曾赋黍离离。",
        ], title_xy=(70, 112), ink=(46, 44, 40), sub=(104, 96, 84),
           rule=(186, 152, 92))
        return paper_tooth(im)
    return im


def sketch_from(im):
    col = scene(paper())
    mask = edge_mask(col)
    md = ImageDraw.Draw(mask)
    for box in ((0, 0, W - 1, 2), (0, H - 3, W - 1, H - 1), (0, 0, 2, H - 1),
                (W - 3, 0, W - 1, H - 1)):
        md.rectangle(box, fill=0)
    ink = Image.new("RGB", (W, H), PENCIL)
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.88)))
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(300, 1004), (306, 666), (934, 650), (940, 1004)],
           fill=PENCIL + (150,), width=2)
    d.line([(0, 1338), (1328, 1332)], fill=PENCIL + (110,), width=2)
    d.line([(504, 1004), (504, 862), (736, 862), (736, 1004)],
           fill=PENCIL + (120,), width=2)
    for _ in range(22):
        x, y = R.uniform(40, 1280), R.uniform(1150, 1500)
        line(im, [(x, y), (x + 24, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=52, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第071课-素描.png"),
                        ("color", "第071课-上色.png"),
                        ("final", "第071课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
