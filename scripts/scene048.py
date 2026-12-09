# -*- coding: utf-8 -*-
"""元曲主图 048 鹦鹉曲·山亭逸兴（冯子振）

一图一面目：一座高高的峰顶，峰上一座小茅亭，亭前一方石桌，桌上摆着
一局没下完的棋（烂柯：看棋看到斧柄烂掉）。左侧一株老树，枝条光秃、一朵
花也没有（树老无花）。树下树桩上斜插一柄斧，斧柄已经朽了、断了一截。
亭外往远处看，是层层叠叠的云山，一直叠到天边（万叠云山）。画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260501)
SKY = (232, 232, 214)
MIST = (244, 242, 228)
RIDGE1 = (194, 204, 190)
RIDGE2 = (172, 184, 172)
RIDGE3 = (150, 164, 158)
RIDGE4 = (96, 116, 116)
ROCK = (170, 162, 140)
ROCK2 = (132, 124, 104)
ROCK3 = (198, 192, 170)
PAVE = (204, 198, 178)
THATCH = (176, 152, 108)
THATCH2 = (140, 118, 80)
POST = (116, 96, 72)
TREE = (88, 78, 62)
TREE2 = (62, 55, 45)
STUMP = (122, 104, 80)
AXE = (146, 146, 138)
AXE2 = (108, 108, 102)
BOARD = (198, 180, 146)
STONE_B = (56, 54, 48)
STONE_W = (238, 234, 218)
PZ = 1200     # 峰顶台面


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=252)
    return im


def ridges(im):
    """万叠云山：四层山脊，层间压一条云。"""
    layers = [
        (880, 60, RIDGE1, 180, [(0, 900), (180, 856), (380, 890), (600, 848),
                                (840, 888), (1080, 850), (1328, 884), (1328, 980), (0, 980)]),
        (962, 44, RIDGE2, 200, [(0, 986), (220, 940), (480, 978), (720, 936),
                                (980, 976), (1240, 940), (1328, 966), (1328, 1044), (0, 1044)]),
        (1046, 36, RIDGE3, 216, [(0, 1070), (260, 1028), (520, 1064), (800, 1026),
                                 (1080, 1062), (1328, 1030), (1328, 1112), (0, 1112)]),
    ]
    for top, amp, tone, alpha, pts in layers:
        fill(im, pts, tone, amp=2.6, alpha=alpha)
    # 层与层之间那道白气
    for yy, al in ((912, 130), (968, 118), (1032, 106)):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        d.ellipse([-200, yy - 30, W + 200, yy + 30],
                  fill=(MIST[0], MIST[1], MIST[2], al))
        layer = layer.filter(ImageFilter.GaussianBlur(18))
        im = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")
    # 最远一层：极淡
    fill(im, [(0, 828), (300, 796), (680, 830), (1020, 792), (1328, 820),
              (1328, 868), (0, 868)], (206, 214, 202), amp=2.2, alpha=110)
    return im


def peak(im):
    """峰顶：一块高台，台下石壁收窄，再往下是云海。"""
    pts = [(0, PZ + 26), (120, PZ + 20), (300, PZ + 8), (520, PZ - 2),
           (700, PZ + 10), (900, PZ - 4), (1120, PZ + 12), (1328, PZ - 6),
           (1328, PZ + 30), (1180, PZ + 90), (1060, 1424), (940, 1480),
           (700, 1502), (460, 1476), (330, 1430), (240, PZ + 96), (0, PZ + 60)]
    fill(im, pts, ROCK, amp=3.0, grain=0.14, alpha=248)
    # 台面
    fill(im, [(120, PZ - 6), (520, PZ - 14), (900, PZ - 8), (1328, PZ - 16),
              (1328, PZ + 22), (120, PZ + 24)], PAVE, amp=2.4, alpha=246)
    # 崖面：竖的层理，越下越暗
    for k in range(9):
        xx = 250 + k * 96
        line(im, [(xx, PZ + 40), (xx + R.uniform(-10, 10), PZ + 150)], w=2.2,
             tone=(146, 138, 118), alpha=150, passes=1)
    fill(im, [(240, PZ + 96), (330, 1430), (460, 1476), (700, 1502),
              (330, 1502), (270, 1440)], (152, 144, 124), amp=2.6, alpha=200)
    line(im, [(0, PZ + 30), (120, PZ + 22), (300, PZ + 8), (520, PZ - 6),
              (700, PZ + 6), (900, PZ - 8), (1120, PZ + 8), (1328, PZ - 10)],
         w=3.2, tone=ROCK2, alpha=190)
    # 台下云海：一整片，顶缘起波，把石壁下半截压住
    top = [(x, 1424 + 22 * math.sin(x / 170.0 + 1.2)) for x in range(-20, W + 40, 30)]
    fill(im, top + [(W + 40, H + 10), (-20, H + 10)], MIST, amp=3.0, grain=0.05,
         alpha=252)
    line(im, top, w=2.6, tone=(232, 232, 216), alpha=150)
    # 云里几道卷边
    for (yy, al) in ((1506, 120), (1596, 110), (1690, 100)):
        pts = [(x, yy + 12 * math.sin(x / 210.0 + yy)) for x in range(40, W, 60)]
        line(im, pts, w=3.0, tone=(236, 236, 220), alpha=al, passes=1)
    # 台边几块石头
    for (sx, sy, r) in ((640, PZ + 40, 22), (1000, PZ + 46, 18), (250, PZ + 58, 16)):
        fill(im, ell(sx, sy, r, r * 0.66, 14), ROCK3, amp=1.8, alpha=232)
    return im


def pavilion(im):
    """小茅亭：四柱、茅顶、瓦脊压顶，亭空着。"""
    cx, by = 986, PZ + 2
    top = 906
    # 柱
    for dx in (-104, -34, 34, 104):
        line(im, [(cx + dx, by), (cx + dx + dx * 0.05, top + 62)], w=6.0,
             tone=POST, alpha=234)
    # 顶：茅草
    roof = [(cx - 150, top + 74), (cx - 102, top + 28), (cx - 32, top - 2),
            (cx + 36, top + 5), (cx + 110, top + 38), (cx + 154, top + 78)]
    fill(im, roof + [(cx + 154, top + 100), (cx - 150, top + 96)], THATCH,
         amp=2.8, grain=0.16, alpha=246)
    line(im, roof, w=3.2, tone=THATCH2, alpha=206)
    # 草纹：几道短竖
    for k in range(8):
        xx = cx - 128 + k * 36
        line(im, [(xx, top + 86), (xx + R.uniform(-8, 8), top + 48)], w=2.2,
             tone=THATCH2, alpha=160, passes=1)
    # 亭栏一道
    line(im, [(cx - 104, by - 48), (cx + 104, by - 48)], w=3.6, tone=POST, alpha=210)
    return im


def stone_table(im):
    """亭前石桌：一局没下完的棋。"""
    cx, cy = 686, PZ + 6
    # 桌：一块厚石板压两墩
    fill(im, [(cx - 128, cy - 14), (cx + 128, cy - 14), (cx + 118, cy + 14),
              (cx - 118, cy + 14)], (186, 178, 158), amp=2.2, alpha=246)
    fill(im, [(cx - 78, cy + 10), (cx - 52, cy + 10), (cx - 56, cy + 92),
              (cx - 76, cy + 92)], ROCK2, amp=2.0, alpha=240)
    fill(im, [(cx + 52, cy + 10), (cx + 78, cy + 10), (cx + 76, cy + 92),
              (cx + 56, cy + 92)], ROCK2, amp=2.0, alpha=240)
    # 棋枰
    fill(im, [(cx - 96, cy - 54), (cx + 96, cy - 54), (cx + 92, cy - 10),
              (cx - 92, cy - 10)], BOARD, amp=2.2, alpha=246)
    for k in range(6):
        yy = cy - 50 + k * 8
        line(im, [(cx - 92, yy), (cx + 92, yy)], w=1.4, tone=(150, 132, 100),
             alpha=150, passes=1)
    for k in range(7):
        xx = cx - 88 + k * 30
        line(im, [(xx, cy - 52), (xx, cy - 12)], w=1.4, tone=(150, 132, 100),
             alpha=150, passes=1)
    # 子：黑白各几枚
    for (px, py, dark) in ((cx - 44, cy - 34, 1), (cx - 16, cy - 26, 0),
                           (cx + 12, cy - 36, 1), (cx + 38, cy - 22, 0),
                           (cx - 30, cy - 16, 0), (cx + 24, cy - 42, 1),
                           (cx + 56, cy - 30, 1)):
        fill(im, ell(px, py, 6.2, 5.4, 10), STONE_B if dark else STONE_W, amp=1.4,
             alpha=246)
    return im


def old_tree(im):
    """老树：无花无叶，只剩枝；树下有桩，桩上插一柄朽柄斧。"""
    bx, by = 300, PZ + 8
    branch(im, [(bx, by), (bx + 4, 1128), (bx - 8, 1050), (bx + 2, 986)],
           w0=26, w1=8, color=TREE, alpha=238, steps=22)
    for (ang, sy, L, w) in ((-158, 1122, 132, 7), (-30, 1074, 118, 6),
                            (-146, 1010, 86, 5), (-36, 992, 92, 5),
                            (-124, 962, 56, 4), (-52, 956, 50, 4)):
        branch(im, [(bx, sy), (bx + L * math.cos(math.radians(ang)),
                              sy + L * math.sin(math.radians(ang)))],
               w0=w, w1=2, color=TREE2, alpha=230, steps=14)
    # 树桩
    fill(im, [(bx + 96, by + 6), (bx + 112, by - 40), (bx + 168, by - 40),
              (bx + 180, by + 8)], STUMP, amp=2.2, alpha=242)
    fill(im, ell(bx + 140, by - 40, 30, 11, 14), (146, 124, 96), amp=1.8, alpha=240)
    # 斧：斧刃扎在桩上，柄朝右下，已经朽得断了一截
    fill(im, [(bx + 108, by - 56), (bx + 108, by - 22), (bx + 76, by - 30),
              (bx + 76, by - 48)], AXE, amp=1.8, alpha=246)
    line(im, [(bx + 108, by - 56), (bx + 108, by - 22), (bx + 76, by - 30),
              (bx + 76, by - 48), (bx + 108, by - 56)], w=2.2, tone=AXE2, alpha=200)
    line(im, [(bx + 110, by - 40), (bx + 178, by - 58), (bx + 210, by - 74)],
         w=5.0, tone=(130, 106, 78), alpha=232, passes=1)
    # 朽掉的那一截：两小段接不上
    line(im, [(bx + 226, by - 82), (bx + 250, by - 92)], w=4.2, tone=(136, 112,
                                                                    84), alpha=210,
         passes=1)
    line(im, [(bx + 262, by - 100), (bx + 276, by - 106)], w=3.4, tone=(136, 112,
                                                                      84), alpha=180,
         passes=1)
    return im


def ground_detail(im):
    # 台面上一小片草
    for (gx, gy) in ((90, 1560), (420, 1690), (760, 1720), (1160, 1640)):
        for k in range(5):
            dx = R.uniform(-18, 18)
            line(im, [(gx + dx, gy), (gx + dx * 1.5, gy - R.uniform(18, 40))], w=2.0,
                 tone=(140, 148, 118), alpha=190, passes=1)
    # 崖面上几道竖纹
    for k in range(6):
        xx = 30 + k * 44
        line(im, [(xx, 1180), (xx + R.uniform(-6, 6), 1560)], w=2.0,
             tone=(112, 104, 86), alpha=120, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = ridges(im)
    im = peak(im)
    im = pavilion(im)
    im = stone_table(im)
    im = old_tree(im)
    im = ground_detail(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "鹦鹉曲 · 山亭逸兴", "元 · 冯子振", [
            "嵯峨峰顶移家住，",
            "是个不唧溜樵父。",
            "烂柯时树老无花，叶叶枝枝风雨。",
            "故人曾唤我归来，却道不如休去。",
            "指门前万叠云山，是不费青蚨买处。",
        ], title_xy=(74, 116), ink=(44, 46, 40), sub=(92, 94, 86),
           rule=(190, 158, 92))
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
    for pts in [[(0, PZ), (1328, PZ - 10)], [(946, 830), (946, PZ)],
                [(300, 986), (300, PZ)]]:
        d.line(pts, fill=PENCIL + (30,), width=1)
    for _ in range(38):
        x, y = R.uniform(60, 1270), R.uniform(1260, 1720)
        line(im, [(x, y), (x + 28, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=70, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第048课-素描.png"),
                        ("color", "第048课-上色.png"),
                        ("final", "第048课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
