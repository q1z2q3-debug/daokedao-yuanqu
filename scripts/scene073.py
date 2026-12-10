# -*- coding: utf-8 -*-
"""元曲主图 073 雁儿落带过得胜令·闲适（邓玉宾子）

一图一面目：天上一个转丸，滩上一根钓竿。
右上：一枚大圆（乾坤一转丸），两支细箭斜穿（日月双飞箭）。
中：三团形状不同的云（世事云千变）；一座关城只余门楼与门洞，
    城左一轮低日（万里玉门关 / 晓日长安近）。
右：陡山两片，山间一道折成之字的窄道（秋风蜀道难）。
下：一片滩与一道水，滩上斜插钓竿、一只鱼篓（七里钓鱼滩）。
关城右下沙里斜插一柄剑（休干，误杀英雄汉）；
右下角一面铜镜，镜缘两侧各一小簇霜白（看看，星星两鬓斑）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261216)
SKY = (235, 231, 216)
HILL = (172, 170, 156)
HILL2 = (152, 152, 142)
CLOUD = (246, 245, 238)
CIRC = (206, 176, 128)
CIRC2 = (180, 150, 104)
ARROW = (150, 128, 96)
GATE = (188, 176, 150)
GATE2 = (150, 138, 114)
DARK = (108, 98, 80)
SUN = (222, 186, 122)
WATER = (186, 198, 196)
WATER2 = (160, 176, 178)
SAND = (206, 192, 158)
ROD = (146, 120, 84)
BASK = (176, 156, 112)
SWORD = (168, 172, 176)
SWORD2 = (128, 132, 138)
MIRROR = (198, 186, 148)
MIRROR2 = (164, 148, 112)
FROST = (244, 246, 246)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def hills(im):
    pts = [(0, 1160)]
    for x in range(0, W + 1, 60):
        y = 1080 + 34 * math.sin(x / 320.0 + 0.5)
        pts.append((x, y))
    pts += [(W, 1170), (0, 1170)]
    fill(im, pts, HILL, amp=3.0, alpha=172)
    return im


def circle_and_arrows(im):
    """一枚大圆（乾坤转丸），两支细箭斜穿（日月双飞箭）。"""
    cx, cy, r = 1002, 470, 138
    ring = ell(cx, cy, r, r * 0.98, 44)
    line(im, ring + [ring[0]], w=5.0, tone=CIRC2, alpha=236, passes=2)
    ring2 = ell(cx, cy, r - 22, r * 0.98 - 24, 38)
    line(im, ring2 + [ring2[0]], w=2.4, tone=CIRC, alpha=190, passes=1)
    # 圆心一点
    fill(im, ell(cx, cy, 16, 16, 14), CIRC, amp=2.0, alpha=200)
    # 两支箭：一支左下往右上，一支左上往右下
    for (a, b, c) in (((832, 622), (1190, 348), 1), ((848, 352), (1168, 626), -1)):
        shaft = [a, ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2), b]
        line(im, shaft, w=4.4, tone=ARROW, alpha=238, passes=2)
        # 箭头
        d = (b[0] - a[0], b[1] - a[1])
        L = math.hypot(*d)
        ux, uy = d[0] / L, d[1] / L
        px, py = -uy, ux
        tip = (b[0] + ux * 26, b[1] + uy * 26)
        line(im, [(b[0] + px * 20, b[1] + py * 20), tip,
                  (b[0] - px * 20, b[1] - py * 20)], w=4.0, tone=ARROW,
             alpha=238, passes=2)
        # 尾羽两道
        t = (a[0] + ux * 30, a[1] + uy * 30)
        line(im, [(a[0] + px * 14, a[1] + py * 14), t, (a[0] - px * 14, a[1] - py * 14)],
             w=3.0, tone=CIRC, alpha=200, passes=1)
    return im


def clouds(im):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry) in ((470, 706, 104, 46), (560, 690, 78, 54),
                             (636, 716, 60, 32)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=CLOUD + (236,))
    # 第三团拉得更长（云千变）
    for (cx, cy, rx, ry) in ((760, 840, 96, 26), (884, 850, 70, 20)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=CLOUD + (150,))
    lay = lay.filter(ImageFilter.GaussianBlur(18))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def gate(im):
    """关城：只剩门楼与门洞，城左一轮低日。"""
    x0, x1, top, base = 662, 886, 828, 986
    fill(im, [(x0, base), (x0 + 6, top), (x1 - 6, top), (x1, base)], GATE,
         amp=2.6, alpha=246)
    # 城垛
    for k in range(5):
        x = x0 + 10 + k * 44
        fill(im, [(x, top), (x, top - 26), (x + 26, top - 26), (x + 26, top)],
             GATE, amp=2.0, alpha=240)
    # 门洞
    fill(im, [(742, base), (742, 906), (806, 906), (806, base)], DARK,
         amp=2.0, alpha=244)
    line(im, [(742, base), (742, 906), (806, 906), (806, base)], w=3.0,
         tone=GATE2, alpha=210)
    # 砖缝
    for k in range(3):
        line(im, [(x0 + 8, top + 32 + k * 34), (x1 - 8, top + 28 + k * 34)], w=1.8,
             tone=GATE2, alpha=150, passes=1)
    # 低日（晓日）
    fill(im, ell(566, 906, 64, 64, 34), SUN, amp=2.6, alpha=232)
    fill(im, ell(566, 906, 46, 46, 30), (230, 198, 136), amp=2.2, alpha=180)
    # 城下影子
    fill(im, [(x0 - 120, base), (x1 + 120, base), (x1 + 160, 1208), (x0 - 150, 1208)],
         (200, 188, 158), amp=2.6, alpha=220)
    line(im, [(x0 - 96, 1004), (x1 + 92, 998)], w=2.0, tone=(170, 158, 132),
         alpha=170, passes=1)
    return im


def steep(im):
    """右：陡山两片，山间一道折成之字的窄道。"""
    fill(im, [(962, 1256), (974, 986), (1064, 848), (1120, 862), (1128, 1250)],
         HILL2, amp=3.0, alpha=238)
    fill(im, [(1128, 1250), (1140, 876), (1246, 812), (1320, 830), (1328, 1248)],
         (140, 142, 134), amp=3.0, alpha=242)
    # 折道：之字三道
    pts = [(1030, 1236)]
    for k in range(5):
        x = 1030 + (54 if k % 2 == 0 else 0)
        pts.append((x, 1196 - k * 62))
    line(im, pts, w=4.0, tone=(224, 218, 200), alpha=196, passes=2)
    # 山纹
    for k in range(5):
        line(im, [(1000 + k * 6, 1120 - k * 40), (1110, 1108 - k * 40)], w=1.8,
             tone=(116, 118, 112), alpha=130, passes=1)
    return im


def bank(im):
    """滩与一道水，滩上钓竿与鱼篓。"""
    top = [(0, 1168)]
    for x in range(0, W + 1, 40):
        top.append((x, 1162 + int(10 * math.sin(x / 150.0 + 0.7))))
    fill(im, top + [(W, 1300), (0, 1302)], WATER, amp=2.4, alpha=238)
    fill(im, [(0, 1206), (W, 1200), (W, 1296), (0, 1298)], WATER2, amp=2.2,
         alpha=214)
    for k in range(3):
        line(im, [(8, 1230 + k * 24), (1300, 1224 + k * 24)], w=2.2,
             tone=(214, 222, 218), alpha=150, passes=1)
    # 滩
    fill(im, [(0, 1296), (W, 1292), (W, 1400), (0, 1412)], SAND, amp=2.6,
         alpha=242)
    # 钓竿：细长斜挑，一线垂进水里
    line(im, [(112, 1396), (196, 1252), (352, 1128)], w=4.6, tone=ROD, alpha=236,
         passes=2)
    line(im, [(352, 1128), (362, 1146)], w=2.6, tone=ROD, alpha=200, passes=1)
    line(im, [(362, 1146), (384, 1250)], w=1.6, tone=(120, 124, 116), alpha=170,
         passes=1)
    # 鱼篓：圆肚、口开、两道绳纹
    cx, cy = 468, 1330
    fill(im, ell(cx, cy, 62, 70, 24), BASK, amp=2.6, alpha=244)
    fill(im, ell(cx, cy - 62, 48, 18, 20), (150, 132, 96), amp=2.0, alpha=220)
    for k in range(3):
        line(im, [(cx - 58, cy - 18 + k * 30), (cx + 58, cy - 20 + k * 30)], w=2.4,
             tone=(146, 128, 92), alpha=200, passes=1)
    for k in range(6):
        line(im, [(cx - 50 + k * 20, cy - 58), (cx - 44 + k * 20, cy + 56)], w=1.6,
             tone=(156, 138, 100), alpha=150, passes=1)
    line(im, [(cx - 40, cy - 56), (cx + 40, cy - 58)], w=3.0, tone=(168, 148, 110),
         alpha=210)
    return im


def sword(im):
    """关城右下沙里斜插一柄剑。"""
    # 剑身：自沙中斜上，刃渐变窄
    a = (766, 1608)
    b = (806, 1440)
    ux, uy = (b[0] - a[0]), (b[1] - a[1])
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    px, py = -uy, ux
    fill(im, [(a[0] + px * 15, a[1] + py * 15), (b[0] + px * 5, b[1] + py * 5),
              (b[0] + ux * 16, b[1] + uy * 16),
              (b[0] - px * 5, b[1] - py * 5), (a[0] - px * 15, a[1] - py * 15)],
         SWORD, amp=1.8, alpha=246)
    line(im, [(a[0] + px * 6, a[1] + py * 6), (b[0] + ux * 14, b[1] + uy * 14)], w=2.4,
         tone=(236, 238, 240), alpha=210, passes=1)
    line(im, [(a[0] - px * 13, a[1] - py * 13), (b[0] - px * 4, b[1] - py * 4)], w=2.2,
         tone=SWORD2, alpha=200, passes=1)
    # 剑格：横过一剑
    g = (b[0] + ux * 18, b[1] + uy * 18)
    line(im, [(g[0] + px * 30, g[1] + py * 30), (g[0] - px * 30, g[1] - py * 30)],
         w=7.0, tone=SWORD2, alpha=236, passes=2)
    # 柄
    h0 = (g[0] + ux * 6, g[1] + uy * 6)
    h1 = (g[0] + ux * 54, g[1] + uy * 54)
    line(im, [h0, h1], w=8.0, tone=(146, 122, 90), alpha=238, passes=2)
    for k in range(3):
        t = 0.28 + k * 0.22
        cx2, cy2 = h0[0] + ux * 54 * t, h0[1] + uy * 54 * t
        line(im, [(cx2 + px * 12, cy2 + py * 12), (cx2 - px * 12, cy2 - py * 12)],
             w=2.2, tone=(120, 100, 74), alpha=200, passes=1)
    # 柄首
    fill(im, ell(h1[0] + ux * 8, h1[1] + uy * 8, 13, 13, 12), SWORD2, amp=2.0,
         alpha=230)
    # 沙上投影
    line(im, [(a[0] - 30, a[1] + 8), (a[0] + 46, a[1] - 4)], w=3.2,
         tone=(174, 162, 134), alpha=160, passes=1)
    return im


def mirror(im):
    """右下角一面铜镜，镜缘两侧各一小簇霜白。"""
    cx, cy, r = 1128, 1478, 92
    fill(im, [(cx - 60, 1570), (cx - 46, 1520), (cx + 46, 1520), (cx + 60, 1570)],
         (168, 152, 118), amp=2.2, alpha=224)
    ring = ell(cx, cy, r, r * 0.98, 32)
    fill(im, ring, MIRROR, amp=2.6, alpha=246)
    line(im, ring + [ring[0]], w=4.0, tone=MIRROR2, alpha=226, passes=2)
    inner = ell(cx, cy, r - 26, r * 0.98 - 26, 28)
    fill(im, inner, (214, 206, 180), amp=2.2, alpha=236)
    line(im, inner + [inner[0]], w=2.0, tone=MIRROR2, alpha=180, passes=1)
    # 镜中两点白：两小簇霜
    for dx in (-70, 70):
        for k in range(6):
            x = cx + dx + R.uniform(-8, 8)
            y = cy + R.uniform(-36, 36)
            line(im, [(x, y), (x + R.uniform(-14, 14), y + R.uniform(-20, 20))],
                 w=5.0, tone=FROST, alpha=250, passes=1)
    # 镜边两道霜痕
    line(im, [(cx - 84, cy - 26), (cx - 60, cy + 22)], w=6.0, tone=FROST, alpha=244)
    line(im, [(cx + 84, cy - 30), (cx + 62, cy + 26)], w=6.0, tone=FROST, alpha=244)
    # 铜锈两点
    dab(im, [(cx + 62, cy - 30), (cx - 58, cy + 34)], (140, 150, 120), r=7, n=10,
        alpha=180)
    return im


def fore(im):
    fill(im, [(0, 1400), (W, 1384), (W, H), (0, H)], (204, 190, 160), amp=2.8,
         alpha=240)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = clouds(im)
    im = circle_and_arrows(im)
    im = fore(im)
    im = gate(im)
    im = steep(im)
    im = bank(im)
    im = sword(im)
    im = mirror(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "雁儿落带过得胜令 · 闲适", "元 · 邓玉宾子", [
            "乾坤一转丸，日月双飞箭。",
            "浮生梦一场，世事云千变。",
            "万里玉门关，七里钓鱼滩。",
            "晓日长安近，秋风蜀道难。",
            "休干，误杀英雄汉。",
            "看看，星星两鬓斑。",
        ], title_xy=(70, 110), ink=(46, 44, 40), sub=(104, 96, 84),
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
    # 转丸
    d.ellipse([1002 - 138, 470 - 138, 1002 + 138, 470 + 138], outline=PENCIL + (150,),
              width=2)
    d.line([(832, 622), (1190, 348)], fill=PENCIL + (120,), width=2)
    d.line([(848, 352), (1168, 626)], fill=PENCIL + (120,), width=2)
    # 关城
    d.line([(662, 986), (668, 828), (880, 828), (886, 986)], fill=PENCIL + (150,),
           width=2)
    d.line([(742, 986), (742, 906), (806, 906), (806, 986)], fill=PENCIL + (120,),
           width=2)
    # 陡山与折道
    d.line([(962, 1256), (974, 986), (1064, 848)], fill=PENCIL + (140,), width=2)
    d.line([(1128, 1250), (1140, 876), (1246, 812)], fill=PENCIL + (140,), width=2)
    # 钓竿与篓
    d.line([(112, 1396), (196, 1252), (352, 1128)], fill=PENCIL + (120,), width=2)
    d.ellipse([406, 1260, 530, 1400], outline=PENCIL + (110,), width=2)
    # 剑
    d.line([(890, 1352), (944, 1180)], fill=PENCIL + (130,), width=2)
    # 镜
    d.ellipse([1036, 1386, 1220, 1570], outline=PENCIL + (130,), width=2)
    for _ in range(16):
        x, y = R.uniform(20, 900), R.uniform(1210, 1290)
        line(im, [(x, y), (x + 30, y + 3)], w=1.4, tone=(118, 124, 138),
             alpha=50, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第073课-素描.png"),
                        ("color", "第073课-上色.png"),
                        ("final", "第073课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
