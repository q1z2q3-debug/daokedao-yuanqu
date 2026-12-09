# -*- coding: utf-8 -*-
"""元曲主图 026 醉中天·咏大蝴蝶（王和卿）

一图一面目：一只大得不像话的蝴蝶压满整幅，翅从画面上垂到画脚下；
翅膀底下才是人间：一道园墙、一排屋顶、一座小拱桥，
桥上挑担的卖花人只剩一个背影，担子被风推得斜了；
几只蜜蜂在翅缝里斜斜地飞散。
全画只添翅粉黄、墙灰、桥青三处颜色。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261226)
SKY = (236, 228, 208)
WING = (238, 214, 156)
WINGD = (206, 178, 118)
WINGS = (226, 196, 136)
BODY = (108, 92, 74)
BODYD = (76, 64, 50)
ROOF = (170, 168, 158)
ROOFLD = (136, 134, 124)
WALLG = (208, 198, 178)
BRIDGE = (176, 186, 186)
BRIDGED = (140, 152, 154)
GROUND = (222, 208, 176)
GROUNDD = (194, 178, 144)
CLOTH = (150, 156, 168)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.4, grain=0.12, alpha=248)
    fill(im, [(0, 1180), (W, 1200), (W, H), (0, H)], GROUND, amp=3.6, grain=0.12,
         alpha=248)
    line(im, [(0, 1180), (W, 1200)], w=2.6, tone=GROUNDD, alpha=180)
    return im


def town(im):
    """翅底下的城：一道园墙、一排屋顶。"""
    fill(im, [(0, 1196), (W, 1212), (W, 1300), (0, 1288)], WALLG, amp=3.0, grain=0.1,
         alpha=246)
    line(im, [(0, 1196), (W, 1212)], w=2.2, tone=ROOFLD, alpha=170)
    # 墙上的瓦脊
    line(im, [(0, 1180), (W, 1196)], w=6.0, tone=ROOF, alpha=200, passes=1)
    # 三个屋顶探出墙头
    for x0, wdt, hgt in ((96, 220, 96), (470, 250, 128), (860, 240, 104)):
        fill(im, [(x0, 1200), (x0 + wdt / 2, 1200 - hgt), (x0 + wdt, 1200)],
             ROOF, amp=2.8, grain=0.1, alpha=250)
        line(im, [(x0, 1200), (x0 + wdt / 2, 1200 - hgt), (x0 + wdt, 1200)],
             w=2.4, tone=ROOFLD, alpha=200)
    return im


def bridge(im):
    """左下小拱桥。"""
    arch = [(92, 1612), (148, 1504), (250, 1446), (356, 1492), (402, 1612)]
    fill(im, arch, BRIDGE, amp=2.8, grain=0.1, alpha=250)
    line(im, arch, w=2.4, tone=BRIDGED, alpha=200)
    # 桥洞：挖一块地色
    fill(im, [(180, 1608), (204, 1530), (252, 1502), (306, 1532), (328, 1608)],
         (214, 200, 168), amp=2.2, alpha=250)
    line(im, [(180, 1608), (204, 1530), (252, 1502), (306, 1532), (328, 1608)],
         w=2.0, tone=BRIDGED, alpha=190)
    # 桥栏两道
    line(im, [(118, 1524), (256, 1464), (392, 1516)], w=2.4, tone=BRIDGED, alpha=180)
    line(im, [(124, 1560), (256, 1500), (388, 1552)], w=2.0, tone=BRIDGED, alpha=150)
    return im


def seller(im):
    """桥上挑担的背影：一根扁担，担子被风推斜。"""
    cx, cy = 300, 1346
    # 身：一件短褐，背对
    fill(im, [(cx - 20, cy - 66), (cx + 14, cy - 68), (cx + 26, cy + 26),
              (cx - 30, cy + 28)], CLOTH, amp=2.4, alpha=250)
    # 头：一个圆点
    fill(im, ell(cx - 4, cy - 88, 20, 22, 20), (196, 172, 138), amp=2.0, alpha=250)
    fill(im, ell(cx - 10, cy - 100, 24, 14, 18), (96, 82, 64), amp=2.0, alpha=240)
    # 腿
    line(im, [(cx - 10, cy + 26), (cx - 22, cy + 86)], w=6.0, tone=(92, 78, 62),
         alpha=230)
    line(im, [(cx + 9, cy + 26), (cx + 23, cy + 84)], w=6.0, tone=(92, 78, 62),
         alpha=230)
    # 扁担：左高右低，斜着
    line(im, [(cx - 104, cy - 78), (cx + 106, cy - 16)], w=4.0, tone=(146, 120, 88),
         alpha=240, passes=2)
    # 两头筐
    for bx, by in ((cx - 100, cy - 2), (cx + 102, cy + 58)):
        fill(im, [(bx - 34, by), (bx + 34, by), (bx + 26, by + 62), (bx - 26, by + 62)],
             (198, 176, 136), amp=2.4, grain=0.12, alpha=250)
        line(im, [(bx - 34, by), (bx + 34, by)], w=2.0, tone=(156, 134, 100), alpha=190)
        line(im, [(bx - 4, cy - 76 + (0 if by < cy else 66)), (bx, by - 4)],
             w=1.6, tone=(160, 138, 104), alpha=170, passes=1)
        # 筐里几枝花
        for k in range(4):
            fx = bx - 18 + k * 12
            dab(im, [(fx, by - 8)], (232, 196, 190), r=7, n=3, alpha=210)
    return im


def lobe(cx, cy, rx, ry, rot, n=44):
    """旋转的椭圆轮廓，用来做翅。"""
    out = []
    for k in range(n):
        a = 2 * math.pi * k / n
        x = rx * math.cos(a)
        y = ry * math.sin(a)
        out.append((cx + x * math.cos(rot) - y * math.sin(rot),
                    cy + x * math.sin(rot) + y * math.cos(rot)))
    return out


def butterfly(im):
    """大蝴蝶：上翅两扇大而圆，下翅两扇小而垂，身在中线偏上。"""
    cx, cy = 752, 962
    up_l = lobe(cx - 344, cy - 232, 352, 246, -0.42)
    up_r = lobe(cx + 344, cy - 232, 352, 246, 0.42)
    lo_l = lobe(cx - 206, cy + 292, 238, 180, 0.26)
    lo_r = lobe(cx + 206, cy + 292, 238, 180, -0.26)
    fill(im, up_l, WING, amp=4.4, grain=0.12, alpha=250)
    fill(im, up_r, WING, amp=4.4, grain=0.12, alpha=250)
    fill(im, lo_l, WINGS, amp=3.6, grain=0.12, alpha=248)
    fill(im, lo_r, WINGS, amp=3.6, grain=0.12, alpha=248)
    # 下翅各自的燕尾：一小尖，往外撇
    for sgn in (-1, 1):
        tail = [(cx + sgn * 356, cy + 384), (cx + sgn * 442, cy + 496),
                (cx + sgn * 312, cy + 436)]
        fill(im, tail, WINGS, amp=2.4, alpha=246)
        line(im, tail + [tail[0]], w=2.0, tone=WINGD, alpha=180)
    # 翅脉：自翅根散出去的几道，弯一点
    for sgn, lup, llo in ((-1, up_l, lo_l), (1, up_r, lo_r)):
        for ang in (0.55, 1.05, 1.55, 1.95):
            x1 = cx + sgn * 470 * math.cos(ang * 0.78)
            y1 = cy - 60 - 320 * math.sin(ang * 0.78)
            line(im, [(cx + sgn * 10, cy - 8), (x1, y1)], w=1.8, tone=WINGD,
                 alpha=120, passes=1)
        for ang in (2.35, 2.75, 3.10):
            x1 = cx + sgn * 300 * math.cos(ang * 0.7)
            y1 = cy + 120 + 260 * math.sin(ang * 0.66)
            line(im, [(cx + sgn * 10, cy + 30), (x1, y1)], w=1.6, tone=WINGD,
                 alpha=110, passes=1)
    # 翅上的圆斑：上翅两枚大、一枚小，下翅一枚
    for sgn in (-1, 1):
        for dx, dy, r1, r2 in ((360, -260, 52, 34), (470, -150, 30, 19),
                               (250, -120, 26, 17)):
            bx = cx + sgn * dx
            by = cy + dy
            fill(im, ell(bx, by, r1, r1 * 0.94, 24), (198, 164, 104), amp=2.2,
                 alpha=205)
            fill(im, ell(bx, by, r2, r2 * 0.94, 20), (162, 132, 82), amp=1.6,
                 alpha=195)
        for dx, dy, r1, r2 in ((196, 300, 42, 27), (300, 380, 24, 15)):
            bx = cx + sgn * dx
            by = cy + dy
            fill(im, ell(bx, by, r1, r1 * 0.94, 22), (198, 164, 104), amp=2.0,
                 alpha=195)
            fill(im, ell(bx, by, r2, r2 * 0.94, 18), (162, 132, 82), amp=1.6,
                 alpha=185)
    for lob in (up_l, up_r, lo_l, lo_r):
        line(im, lob + [lob[0]], w=2.6, tone=WINGD, alpha=190)
    # 身：上粗下尖
    body = [(cx - 27, cy - 44), (cx + 27, cy - 44), (cx + 30, cy + 300),
            (cx, cy + 396), (cx - 30, cy + 300)]
    fill(im, body, BODY, amp=2.4, grain=0.08, alpha=250)
    for k in range(6):
        y = cy - 4 + k * 54
        line(im, [(cx - 28, y), (cx + 28, y)], w=1.8, tone=BODYD, alpha=170,
             passes=1)
    line(im, body + [(cx - 27, cy - 44)], w=2.2, tone=BODYD, alpha=200)
    # 头与两根长触角
    fill(im, ell(cx, cy - 66, 30, 26, 20), BODY, amp=2.0, alpha=250)
    for sgn in (-1, 1):
        pts = [(cx + sgn * 12, cy - 84)]
        for i in range(6):
            pts.append((cx + sgn * (14 + i * 40), cy - 84 - i * i * 9 - 6))
        line(im, pts, w=2.6, tone=BODYD, alpha=210, passes=2)
        dab(im, [pts[-1]], BODYD, r=6, n=2, alpha=210)
    return im


def bees(im):
    """几只蜜蜂在翅缝里飞散。"""
    for cx, cy, s in ((1010, 780, 1.0), (1082, 900, 0.8), (952, 662, 0.7)):
        fill(im, ell(cx, cy, 16 * s, 11 * s, 16), (120, 100, 76), amp=1.6, alpha=240)
        line(im, [(cx - 2, cy), (cx + 2, cy)], w=2.0 * s, tone=(226, 206, 150),
             alpha=200, passes=1)
        for sx in (-1, 1):
            fill(im, ell(cx + sx * 8 * s, cy - 14 * s, 10 * s, 6 * s, 14),
                 (246, 240, 224), amp=1.2, alpha=190)
    return im


def scene(im, final=False):
    im = bg(im)
    im = town(im)
    im = bridge(im)
    im = seller(im)
    im = butterfly(im)
    im = bees(im)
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
        sp.caption(ImageDraw.Draw(im), "醉中天 · 咏大蝴蝶", "元 · 王和卿", [
            "弹破庄周梦，两翅驾东风。",
            "三百座名园一采一个空。",
            "把卖花人搧过桥东。",
        ], title_xy=(76, 118), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第026课-素描.png"),
                        ("color", "第026课-上色.png"),
                        ("final", "第026课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
