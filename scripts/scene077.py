# -*- coding: utf-8 -*-
"""元曲主图 077 小桃红·江岸水灯（盍西村）

一图一面目：一条春桥，桥上十几盏灯，水里一条光。
天：暮蓝，压得浅，题记仍可读。
中：一道拱桥横过江面，桥面两侧挂着十几盏小灯，灯下有晕（万家灯火闹春桥）。
水：深蓝，桥与灯的倒影拉成一竖条一竖条的亮痕（十里光相照）。
水心：一座灯山彩船，三层灯、船身托着（波间涌出蓬莱岛）。
桥头：一盏凤灯（长尾三翎）、一盏鸾灯（双翅张开），浮在水面（舞凤翔鸾势绝妙）。
右上：一角玉楼，楼腰被灯照红（飞上玉楼腰）。
灯山上空：三缕香烟模糊上升（香烟乱飘）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261220)
SKY = (198, 202, 208)
SKY2 = (176, 182, 194)
WATER = (86, 104, 124)
WATER2 = (66, 82, 102)
BRIDGE = (150, 148, 140)
BRIDGE2 = (126, 124, 116)
LIGHT = (250, 206, 128)
LIGHT2 = (238, 176, 96)
HALO = (255, 216, 150)
BOAT = (128, 104, 82)
LOU = (156, 132, 108)
LOU2 = (124, 104, 84)
SMOKE = (214, 216, 216)
REFL = (250, 210, 140)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 900), (0, 900)], SKY, amp=3.0, grain=0.08,
         alpha=250)
    fill(im, [(0, 880), (W, 880), (W, 1140), (0, 1140)], SKY2, amp=3.0, grain=0.08,
         alpha=248)
    return im


def glow(im, spots, blur=26, alpha=140):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cx, cy, r) in spots:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=HALO + (alpha,))
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def water(im):
    top = [(0, 1136)]
    for x in range(0, W + 1, 40):
        top.append((x, 1130 + int(8 * math.sin(x / 160.0))))
    fill(im, top + [(W, H), (0, H)], WATER, amp=2.6, alpha=250)
    fill(im, [(0, 1280), (W, 1272), (W, H), (0, H)], WATER2, amp=2.6, alpha=236)
    return im


def reflections(im, xs):
    """十里光相照：灯在水里拉成一竖条一竖条的亮痕，长短不一。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i, x in enumerate(xs):
        w = R.uniform(9, 20)
        L = R.uniform(70, 210) * (1.0 if i % 2 == 0 else 0.7)
        d.rounded_rectangle([x - w / 2, 1148, x + w / 2, 1148 + L], radius=8,
                            fill=REFL + (74,))
    for k in range(6):
        x = 900 + k * 48
        d.rounded_rectangle([x - 8, 1350, x + 8, 1350 + R.uniform(60, 120)], radius=6,
                            fill=REFL + (60,))
    lay = lay.filter(ImageFilter.GaussianBlur(16))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def bridge(im):
    """拱桥：一道弧，桥面两侧挂十几盏小灯。"""
    x0, x1, y0, arc = 96, 706, 1130, 118
    top = []
    for i in range(41):
        t = math.pi - (i / 40.0) * math.pi
        top.append((x0 + (x1 - x0) * (i / 40.0), y0 - arc * math.sin(t) * 0.55))
    fill(im, top + [(x1, y0 + 16), (x0, y0 + 16)], BRIDGE, amp=2.6, alpha=250)
    # 桥面厚度
    fill(im, [(x0, y0 + 16), (x1, y0 + 16), (x1, y0 + 34), (x0, y0 + 34)], BRIDGE2,
         amp=2.2, alpha=240)
    # 拱洞与拱肋
    arch = []
    for i in range(33):
        t = math.pi - (i / 32.0) * math.pi
        arch.append((x0 + 70 + (x1 - x0 - 140) * (i / 32.0),
                     y0 + 10 - (arc - 26) * math.sin(t) * 0.5))
    line(im, arch, w=4.0, tone=(108, 106, 98), alpha=220, passes=2)
    # 栏杆：两道横线
    for dy in (-26, -8):
        pts = [(p[0], p[1] + dy) for p in top]
        line(im, pts, w=3.0, tone=(172, 170, 160), alpha=230, passes=1)
    # 灯笼：桥上十二盏
    spots = []
    for k in range(12):
        i = 2 + k * 3
        if i >= len(top):
            break
        x, y = top[i]
        cy = y - 46
        # 灯身
        fill(im, [(x - 11, cy + 12), (x - 8, cy - 12), (x + 8, cy - 12),
                  (x + 11, cy + 12)], LIGHT2, amp=1.8, alpha=246)
        fill(im, ell(x, cy - 12, 9, 5, 10), LIGHT, amp=1.6, alpha=244)
        fill(im, ell(x, cy + 12, 8, 4, 10), LIGHT, amp=1.6, alpha=230)
        line(im, [(x, cy - 18), (x, cy - 26)], w=2.0, tone=(120, 112, 96), alpha=200)
        spots.append((x, cy, 32))
    return im, spots


def lantern_boat(im):
    """波间涌出蓬莱岛：水上三层灯山，船身托着。"""
    cx, cy = 986, 1300
    # 船身
    fill(im, [(cx - 156, cy + 22), (cx - 128, cy - 6), (cx + 128, cy - 6),
              (cx + 158, cy + 22), (cx + 120, cy + 56), (cx - 118, cy + 56)],
         BOAT, amp=2.4, alpha=250)
    line(im, [(cx - 156, cy + 22), (cx + 158, cy + 22)], w=3.0,
         tone=(96, 78, 60), alpha=210)
    # 三层灯：塔形
    tiers = ((cy - 26, 116, 5), (cy - 108, 92, 4), (cy - 178, 64, 3))
    spots = []
    for (ty, half, n) in tiers:
        fill(im, [(cx - half, ty), (cx - half - 10, ty + 16), (cx + half + 10, ty + 16),
                  (cx + half, ty)], (146, 120, 96), amp=2.0, alpha=236)
        for j in range(n):
            x = cx - half + 18 + j * ((2 * half - 36) / max(1, n - 1))
            fill(im, [(x - 9, ty - 4), (x - 7, ty - 22), (x + 7, ty - 22),
                      (x + 9, ty - 4)], LIGHT2, amp=1.6, alpha=248)
            fill(im, ell(x, ty - 22, 7, 4, 10), LIGHT, amp=1.4, alpha=244)
            spots.append((x, ty - 12, 24))
    # 顶上一盏大灯
    fill(im, [(cx - 20, cy - 200), (cx - 15, cy - 236), (cx + 15, cy - 236),
              (cx + 20, cy - 200)], LIGHT, amp=1.8, alpha=250)
    fill(im, ell(cx, cy - 242, 18, 7, 12), (250, 226, 168), amp=1.4, alpha=246)
    spots.append((cx, cy - 220, 60))
    return im, spots


def bird_lanterns(im):
    """桥头两盏灯：一凤一鸾，浮在水面（舞凤翔鸾）。"""
    spots = []
    # 凤：长身、长颈、三根长尾翎
    fx, fy = 792, 1262
    fill(im, ell(fx, fy, 40, 22, 20), (250, 208, 138), amp=2.0, alpha=250)
    line(im, [(fx + 30, fy - 6), (fx + 52, fy - 26), (fx + 62, fy - 44)], w=7.0,
         tone=(252, 224, 160), alpha=244, passes=2)
    fill(im, ell(fx + 64, fy - 50, 13, 11, 12), (252, 232, 174), amp=1.6, alpha=250)
    line(im, [(fx + 74, fy - 50), (fx + 98, fy - 44)], w=3.0, tone=(206, 128, 80),
         alpha=226)
    for j in range(3):
        pts = [(fx - 32, fy + 2)]
        for t in range(1, 9):
            pts.append((fx - 32 - t * 12, fy + 2 - t * 7 + j * (10 + t * 4)))
        line(im, pts, w=6.5 - j * 0.6, tone=(248, 178, 116), alpha=238, passes=2)
    # 翅
    fill(im, ell(fx + 4, fy - 12, 26, 12, 14), (252, 226, 168), amp=1.8, alpha=232)
    spots.append((fx, fy, 54))
    # 鸾：身小、双翅大张、短尾
    lx, ly = 1156, 1268
    fill(im, ell(lx, ly, 26, 18, 18), (248, 196, 128), amp=2.0, alpha=250)
    for s2 in (-1, 1):
        fill(im, [(lx + s2 * 14, ly - 8), (lx + s2 * 70, ly - 52),
                  (lx + s2 * 84, ly - 26), (lx + s2 * 40, ly + 6)], (250, 212, 150),
             amp=2.2, alpha=236)
        for j in range(3):
            line(im, [(lx + s2 * 20, ly - 6), (lx + s2 * (60 + j * 8), ly - 44 + j * 12)],
                 w=2.4, tone=(246, 190, 124), alpha=210, passes=1)
    fill(im, ell(lx, ly - 24, 11, 9, 10), (252, 230, 172), amp=1.6, alpha=248)
    for j in range(2):
        line(im, [(lx - 4, ly + 12), (lx - 22, ly + 44 + j * 8)], w=3.0,
             tone=(246, 190, 124), alpha=220)
    spots.append((lx, ly, 50))
    return im, spots


def tower(im):
    """右上角两层楼角：两重翘檐、六窗、楼腰一盏灯（飞上玉楼腰）。"""
    x0, x1 = 1052, 1328
    top_y, floor_y = 520, 812
    fill(im, [(x0, floor_y), (x0 + 10, top_y), (x1, top_y), (x1, floor_y)], LOU,
         amp=2.6, alpha=248)
    # 两重檐（翘角）
    for (yy, lift, out) in ((666, 26, 52), (top_y + 4, 22, 58)):
        fill(im, [(x0 - out, yy + 26), (x0 - out + 14, yy + 4), (x0 + 34, yy - lift),
                  (x1, yy - lift - 8), (x1, yy + 26)], LOU2, amp=2.4, alpha=248)
        line(im, [(x0 - out, yy + 26), (x0 + 34, yy - lift), (x1, yy - lift - 8)],
             w=3.2, tone=(92, 74, 56), alpha=206)
    # 六窗：上三下三
    for (wy, h) in ((686, 46), (770, 0)):
        if h == 0:
            break
        for k in range(3):
            wx = x0 + 40 + k * 88
            fill(im, [(wx, wy + h), (wx, wy), (wx + 54, wy), (wx + 54, wy + h)],
                 (96, 80, 62), amp=2.0, alpha=236)
            line(im, [(wx + 27, wy), (wx + 27, wy + h)], w=2.0, tone=(152, 130, 102),
                 alpha=196)
    for k in range(3):
        wx = x0 + 40 + k * 88
        fill(im, [(wx, 790), (wx, 750), (wx + 54, 750), (wx + 54, 790)],
             (96, 80, 62), amp=2.0, alpha=230)
    # 廊柱
    for k in range(4):
        px = x0 + 26 + k * 88
        line(im, [(px, 730), (px, 806)], w=3.0, tone=(112, 92, 72), alpha=220)
    # 楼腰灯：挂在檐下
    fill(im, [(x0 + 60, 736), (x0 + 50, 700), (x0 + 82, 700), (x0 + 72, 736)],
         LIGHT2, amp=1.8, alpha=250)
    fill(im, ell(x0 + 66, 700, 15, 6, 10), LIGHT, amp=1.6, alpha=246)
    line(im, [(x0 + 66, 700), (x0 + 62, 688)], w=2.0, tone=(120, 104, 84), alpha=200)
    return im


def smoke(im):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(4):
        x = 906 + k * 50
        for j in range(9):
            yy = 1080 - j * 44
            xx = x + int(18 * math.sin(j * 0.8 + k))
            d.ellipse([xx - 16, yy - 12, xx + 16, yy + 12], fill=SMOKE + (120,))
    lay = lay.filter(ImageFilter.GaussianBlur(18))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def scene(im, final=False):
    im = bg(im)
    im = water(im)
    im, spots1 = bridge(im)
    im = reflections(im, [p[0] for p in spots1])
    im, spots2 = lantern_boat(im)
    im, spots3 = bird_lanterns(im)
    im = tower(im)
    im = smoke(im)
    im = glow(im, spots1, blur=22, alpha=120)
    im = glow(im, spots2, blur=20, alpha=130)
    im = glow(im, spots3, blur=26, alpha=150)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "小桃红 · 江岸水灯", "元 · 盍西村", [
            "万家灯火闹春桥，",
            "十里光相照。",
            "舞凤翔鸾势绝妙。",
            "可怜宵，",
            "波间涌出蓬莱岛。",
            "香烟乱飘，",
            "笙歌喧闹，",
            "飞上玉楼腰。",
        ], title_xy=(70, 112), ink=(38, 40, 44), sub=(78, 84, 92),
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
    ink = Image.new("RGB", (W, H), (222, 222, 218))
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.9)))
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(96, 1130), (401, 1012), (706, 1130)], fill=(60, 64, 70, 190), width=2)
    d.line([(0, 1130), (1328, 1124)], fill=(60, 64, 70, 150), width=2)
    d.line([(830, 1322), (1142, 1322)], fill=(60, 64, 70, 160), width=2)
    d.line([(986, 760), (1002, 556), (1328, 552)], fill=(60, 64, 70, 160), width=2)
    for _ in range(10):
        x, y = R.uniform(60, 1260), R.uniform(1180, 1500)
        line(im, [(x, y), (x + 22, y + 3)], w=1.4, tone=(120, 128, 140), alpha=60,
             passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第077课-素描.png"),
                        ("color", "第077课-上色.png"),
                        ("final", "第077课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
