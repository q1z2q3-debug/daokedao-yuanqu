# -*- coding: utf-8 -*-
"""元曲主图 051 四块玉·马嵬坡（马致远）

一图一面目：坡上一株海棠，花开得正好、已经落了一地（睡海棠，春将晚）；
一条白绫挂在低枝上，垂下来，末端还搭在地上（马嵬坡那一夜）。
草里躺着一只玉环，环口朝着天，谁也不捡（不因这玉环）。
坡道往上走，坡顶是一线陡山和一道崖壁上的栈道孔（怎知蜀道难）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260801)
SKY = (240, 226, 210)
FAR = (176, 168, 158)
FAR2 = (140, 132, 124)
SLOPE = (206, 186, 160)
SLOPE2 = (172, 152, 126)
ROAD = (218, 202, 178)
ROAD2 = (180, 164, 140)
TRUNK = (104, 84, 64)
TRUNK2 = (76, 62, 46)
BLOSSOM = (240, 176, 168)
BLOSSOM2 = (216, 146, 142)
BUD = (196, 128, 122)
SILK = (248, 246, 238)
SILK2 = (222, 218, 204)
JADE = (176, 206, 190)
JADE2 = (128, 168, 152)
GRASS = (146, 152, 112)
CLIFF = (150, 140, 128)
GY = 1300


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    # 远山：蜀道那一线陡
    fill(im, [(0, 860), (200, 792), (420, 850), (700, 760), (980, 848),
              (1240, 780), (1328, 824), (1328, 980), (0, 980)], FAR, amp=2.6,
         alpha=190)
    fill(im, [(660, 872), (706, 790), (760, 830), (820, 900), (660, 900)],
         FAR2, amp=2.2, alpha=150)
    # 坡
    fill(im, [(0, 1010), (330, 1024), (720, 1036), (1080, 1026), (1328, 1040),
              (1328, H), (0, H)], SLOPE, amp=3.0, grain=0.14, alpha=248)
    # 坡道：从左下往右上走
    fill(im, [(150, H), (420, H), (940, 1046), (860, 1046)], ROAD, amp=2.8,
         alpha=244)
    line(im, [(150, H), (860, 1046)], w=2.8, tone=ROAD2, alpha=180)
    line(im, [(420, H), (940, 1046)], w=2.8, tone=ROAD2, alpha=180)
    return im


def cliff(im):
    """坡顶崖壁：几道横的栈道孔，表示蜀道。"""
    # 远山上的蜀道：一道折线，拐了七拐
    pts = [(330, 946)]
    x, y = 330, 946
    for k in range(7):
        y -= 22
        x += 96 if k % 2 == 0 else 62
        pts.append((x, y))
    line(im, pts, w=3.0, tone=(196, 186, 176), alpha=170, passes=1)
    return im


def tree(im):
    """海棠：主干偏斜，枝头开满花，也有落了的。"""
    bx, by = 420, 1310
    branch(im, [(bx, by), (bx + 6, 1180), (bx - 18, 1070), (bx - 40, 986)],
           w0=30, w1=9, color=TRUNK, alpha=238, steps=24)
    limbs = ((-166, 1180, 190, 9), (-24, 1150, 176, 8), (-150, 1096, 130, 6),
             (-16, 1066, 140, 6), (-96, 1002, 84, 5))
    for (ang, sy, L, w) in limbs:
        branch(im, [(bx, sy), (bx + L * math.cos(math.radians(ang)),
                              sy + L * math.sin(math.radians(ang)))],
               w0=w, w1=2, color=TRUNK2, alpha=230, steps=14)
    # 花：成团，白的粉的
    centers = ((200, 1004, 54), (300, 946, 62), (470, 908, 58), (560, 968, 50),
               (150, 1112, 44), (400, 1042, 46))
    for (cx, cy, rr) in centers:
        for k in range(16):
            a = R.uniform(0, 360)
            d = R.uniform(0, rr)
            px, py = cx + d * math.cos(math.radians(a)), cy + d * math.sin(math.radians(a))
            fill(im, ell(px, py, R.uniform(9, 14), R.uniform(8, 12), 12),
                 BLOSSOM if k % 3 else BLOSSOM2, amp=1.8, alpha=236)
    return im


def silk(im):
    """白绫：挂在低枝上，垂下来，末梢搭在地上。"""
    pts = [(248, 1072), (268, 1180), (256, 1288), (276, 1360)]
    for k in range(2):
        off = 26 if k == 0 else -8
        line(im, [(x + off, y) for x, y in pts], w=9 if k == 0 else 7, tone=SILK,
             alpha=236, passes=1)
    fill(im, [(226, 1060), (286, 1066), (300, 1370), (266, 1378), (242, 1290),
              (252, 1178)], SILK, amp=2.4, alpha=244)
    line(im, [(226, 1060), (252, 1178), (242, 1290), (266, 1370)], w=2.0, tone=SILK2,
         alpha=200)
    # 地上那一段，铺开一点
    fill(im, [(266, 1362), (340, 1384), (328, 1410), (256, 1390)], SILK, amp=2.2,
         alpha=240)
    return im


def jade(im):
    """草里一只玉环，环口朝天。"""
    cx, cy = 668, 1420
    ring_pts = ell(cx, cy, 66, 28, 24)
    fill(im, ell(cx, cy, 66, 28, 24), JADE, amp=2.0, alpha=246)
    fill(im, ell(cx, cy + 2, 40, 14, 20), (206, 216, 198), amp=1.6, alpha=242)
    # 环内的影
    fill(im, ell(cx, cy + 4, 22, 8, 16), (150, 168, 152), amp=1.4, alpha=200)
    line(im, ring_pts + [ring_pts[0]], w=3.0, tone=JADE2, alpha=200)
    # 一点儿高光
    line(im, [(cx - 30, cy - 6), (cx - 8, cy - 12)], w=3.0, tone=(236, 244, 234),
         alpha=200, passes=1)
    # 周边的草，压住它一点
    for k in range(5):
        dx = -34 + k * 18
        line(im, [(cx + dx, cy + 18), (cx + dx * 1.2, cy + 2)], w=2.0, tone=GRASS,
             alpha=190, passes=1)
    return im


def fallen(im):
    """坡上的落花：散着的几片。"""
    for k in range(16):
        px = R.uniform(120, 900)
        py = R.uniform(1180, 1720)
        fill(im, ell(px, py, R.uniform(6, 10), R.uniform(5, 8), 10),
             BLOSSOM if k % 2 else BUD, amp=1.4, alpha=210)
    return im


def scene(im, final=False):
    im = bg(im)
    im = cliff(im)
    im = tree(im)
    im = silk(im)
    im = jade(im)
    im = fallen(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "四块玉 · 马嵬坡", "元 · 马致远", [
            "睡海棠，春将晚，",
            "恨不得明皇掌中看。",
            "霓裳便是中原乱。",
            "不因这玉环，引起那禄山，",
            "怎知蜀道难！",
        ], title_xy=(74, 116), ink=(46, 42, 38), sub=(96, 90, 82),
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
    for pts in [[(150, H), (860, 1046)], [(420, 1010), (420, 1310)],
                [(0, 1012), (1328, 1040)]]:
        d.line(pts, fill=PENCIL + (30,), width=1)
    for _ in range(30):
        x, y = R.uniform(80, 1260), R.uniform(1360, 1740)
        line(im, [(x, y), (x + 28, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=64, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第051课-素描.png"),
                        ("color", "第051课-上色.png"),
                        ("final", "第051课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
