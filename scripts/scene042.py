# -*- coding: utf-8 -*-
"""元曲主图 042 山坡羊·骊山怀古（张养浩）

一图一面目：骊山是一座缓的孤丘（不尖，肩宽），山顶一块平石台——「四顾」
的立足处，只放一块无字石，不画人。山脚一片焦土：半截夯土墙、两根焦柱、
几片黑瓦，几道淡淡的烟气还在起——「阿房一炬」。前景一道S形的曲水，
绕两个弯——「水萦纡」；坡上只五小簇草，稀稀的——「草萧疏」；右侧两株树
半在烟里——「遗恨迷烟树」。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260114)
SKY = (238, 232, 216)
HILL = (172, 178, 160)
HILL2 = (142, 152, 138)
HILL3 = (116, 128, 114)
SOIL = (118, 106, 92)
SOIL2 = (88, 78, 66)
GROUND = (210, 200, 178)
GRND = (170, 160, 138)
WATER = (176, 190, 186)
WAVE = (146, 162, 158)
GRASS = (146, 158, 122)
SMOKE = (206, 202, 190)
GY = 1150


def add_smoke(im, blobs, blur=22):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for cx, cy, rx, ry, al in blobs:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                  fill=(SMOKE[0], SMOKE[1], SMOKE[2], al))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12,
         alpha=246)
    line(im, [(0, GY), (W, GY + 10)], w=2.6, tone=GRND, alpha=170)
    return im


def hill(im):
    """骊山：肩形双脊的孤丘（不尖，两肩一高一低），山顶平石台。"""
    g = [(0, 1060), (120, 940), (250, 830), (370, 740), (470, 686),
         (560, 664), (640, 646), (720, 660), (800, 700), (880, 748),
         (980, 812), (1080, 880), (1200, 960), (1328, 1046)]
    fill(im, g + [(1328, 1130), (0, 1130)], HILL, amp=2.8, grain=0.12, alpha=246)
    # 右坡与背坡深一档
    fill(im, [(640, 646), (720, 660), (800, 700), (880, 748), (980, 812),
              (1080, 880), (1200, 960), (1328, 1046), (1328, 1130), (640, 1130)],
         HILL2, amp=2.4, alpha=236)
    line(im, g, w=2.8, tone=HILL3, alpha=170)
    # 岩褶：四道折面线
    for pts in ([(370, 800), (330, 900), (360, 1000)],
                [(560, 700), (520, 820), (548, 940)],
                [(880, 760), (850, 880), (880, 1000)],
                [(1080, 900), (1050, 1010)]):
        line(im, pts, w=2.2, tone=HILL3, alpha=140, passes=1)
    # 山顶平石台（四顾之处）：两级台阶 + 一块无字石
    tx, ty = 640, 648
    fill(im, [(tx - 84, ty - 12), (tx + 84, ty - 12), (tx + 80, ty + 20),
              (tx - 80, ty + 20)], (208, 200, 178), amp=2.0, alpha=246)
    fill(im, [(tx - 104, ty + 20), (tx + 104, ty + 20), (tx + 98, ty + 48),
              (tx - 98, ty + 48)], (194, 186, 164), amp=2.0, alpha=244)
    line(im, [(tx - 104, ty + 20), (tx + 104, ty + 20)], w=2.2, tone=(150, 140, 116),
         alpha=180, passes=1)
    fill(im, [(tx + 38, ty - 84), (tx + 92, ty - 84), (tx + 92, ty - 12),
              (tx + 38, ty - 12)], (220, 212, 190), amp=1.8, alpha=246)
    line(im, [(tx + 38, ty - 84), (tx + 92, ty - 84), (tx + 92, ty - 12),
              (tx + 38, ty - 12), (tx + 38, ty - 84)], w=2.2, tone=(158, 148, 124),
         alpha=180)
    return im


def burnt(im):
    """山脚焦土：断墙两段、焦柱两根、黑瓦、余烟三道。"""
    face = [(290, 1096), (360, 1102), (450, 1092), (560, 1100), (640, 1094),
            (740, 1102), (830, 1094), (920, 1102), (1010, 1092)]
    fill(im, face + [(1020, 1180), (270, 1182)], SOIL, amp=2.4, grain=0.14,
         alpha=242)
    line(im, face, w=2.4, tone=SOIL2, alpha=180)
    # 断墙一段：宽，顶上参差如破口
    pts = [(372, 1102), (376, 1010), (404, 1002), (420, 1018), (448, 986),
           (474, 1008), (496, 992), (516, 1104)]
    fill(im, pts, (156, 138, 112), amp=2.2, alpha=244)
    line(im, pts, w=2.2, tone=SOIL2, alpha=180)
    for k in (0.34, 0.66):
        line(im, [(378, 1102 - (1102 - 992) * k), (514, 1104 - (1104 - 992) * k)],
             w=1.8, tone=SOIL2, alpha=130, passes=1)
    # 第二段矮墙
    pts2 = [(560, 1104), (562, 1046), (600, 1040), (628, 1052), (652, 1104)]
    fill(im, pts2, (150, 132, 106), amp=2.2, alpha=242)
    line(im, pts2, w=2.2, tone=SOIL2, alpha=180)
    # 焦柱两根：粗，顶断口斜
    for cx, h in ((716, 156), (812, 106)):
        fill(im, [(cx - 17, 1102 - h), (cx + 17, 1102 - h), (cx + 15, 1102),
                  (cx - 15, 1102)], (74, 62, 52), amp=1.8, alpha=242)
        line(im, [(cx - 17, 1102 - h), (cx + 6, 1102 - h - 14), (cx + 17, 1102 - h)],
             w=2.2, tone=(54, 46, 40), alpha=190)
        line(im, [(cx - 9, 1102 - h + 26), (cx + 8, 1102 - h + 40)], w=2.0,
             tone=(108, 92, 74), alpha=150, passes=1)
    # 黑瓦四片
    for cx, cy in ((592, 1146), (634, 1160), (884, 1140), (920, 1156)):
        fill(im, [(cx - 24, cy), (cx - 6, cy - 12), (cx + 24, cy + 2),
                  (cx + 6, cy + 12)], (84, 74, 64), amp=1.6, alpha=234)
    # 余烟：三道宽而淡的烟柱（模糊后叠上）
    blobs = []
    for cx, h, al in ((726, 250, 110), (806, 190, 92), (448, 200, 84)):
        for t in range(6):
            yy = 1104 - h * t / 6
            rx = 20 + t * 7
            blobs.append((cx + math.sin(t * 0.9) * 10, yy, rx, rx * 1.2, al))
    return add_smoke(im, blobs, blur=26)


def curve_water(im):
    """一道S形曲水：左下一弯、右上一弯，水面回环。"""
    pts = [(60, 1776), (250, 1710), (420, 1660), (560, 1620), (680, 1570),
           (770, 1500), (830, 1430), (880, 1380), (960, 1340)]
    line(im, pts, w=66, tone=WATER, alpha=238, passes=2)
    line(im, pts, w=2.8, tone=WAVE, alpha=180)
    for off in (-18, 4, 22):
        p2 = [(x, y + off) for x, y in pts]
        line(im, p2, w=2.2, tone=WAVE, alpha=140, passes=1)
    # 弯处的水花（两弯各一）
    for cx, cy in ((470, 1652), (800, 1470)):
        line(im, [(cx - 34, cy + 18), (cx - 4, cy - 2), (cx + 34, cy + 20)], w=2.2,
             tone=(242, 246, 238), alpha=195, passes=1)
        line(im, [(cx - 10, cy + 6), (cx + 6, cy - 14)], w=2.0,
             tone=(242, 246, 238), alpha=185, passes=1)
    return im


def grass(im):
    """坡上五小簇草，稀稀的。"""
    for cx, cy in ((330, 1620), (520, 1700), (760, 1680), (1000, 1720), (240, 1500)):
        for k in range(5):
            dx = R.uniform(-18, 18)
            line(im, [(cx + dx, cy), (cx + dx * 1.6, cy - R.uniform(22, 46))], w=2.2,
                 tone=GRASS, alpha=200, passes=1)
    return im


def mist_tree(im):
    """右侧三株树，半在烟里。"""
    for bx, h, r in ((1150, 200, 66), (1240, 158, 52), (1300, 120, 40)):
        line(im, [(bx, 1300), (bx - 6, 1300 - h)], w=11.0, tone=(118, 104, 86),
             alpha=234, passes=2)
        for k in range(3):
            bx2 = bx - 4
            by2 = 1300 - h * (0.55 + k * 0.16)
            line(im, [(bx2, by2), (bx2 + (-26 if k % 2 else 28), by2 - 24)], w=4.0,
                 tone=(118, 104, 86), alpha=228, passes=1)
        for dx, dy, rr in ((-34, -30, r), (30, -44, r * 0.82), (0, -80, r * 0.9),
                           (-8, -128, r * 0.62)):
            fill(im, ell(bx + dx, 1300 - h + dy, rr, rr * 0.72, 22), (166, 172, 148),
                 amp=2.0, alpha=214)
    # 烟带：横过树腰两道（模糊）
    blobs = []
    for yy, al in ((1140, 120), (1214, 96)):
        for k in range(6):
            cx = 1040 + k * 56
            blobs.append((cx, yy + math.sin(k) * 8, 42, 22, al))
    return add_smoke(im, blobs, blur=24)


def scene(im, final=False):
    bg(im)
    hill(im)
    im = burnt(im)
    curve_water(im)
    grass(im)
    im = mist_tree(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-300, -340, W + 300, H + 250], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(170))
    ink = Image.new("RGB", (W, H), (242, 236, 218))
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
        sp.caption(ImageDraw.Draw(im), "山坡羊 · 骊山怀古", "元 · 张养浩", [
            "骊山四顾，阿房一炬，当时奢侈今何处？",
            "只见草萧疏，水萦纡。",
            "至今遗恨迷烟树。列国周齐秦汉楚。",
            "赢，都变做了土；输，都变做了土。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第042课-素描.png"),
                        ("color", "第042课-上色.png"),
                        ("final", "第042课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
