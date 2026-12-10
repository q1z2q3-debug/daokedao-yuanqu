# -*- coding: utf-8 -*-
"""元曲主图 080 太常引·饯齐参议回山东（刘燕歌）

一图一面目：两道远山细长如画眉，一左一右横着。
天：淡青的夜，右上一轮满月。
中：远山两道（左低右低，中间断开一道口子），山口里一条驿道往远处去，
    道尽头一座关塞只剩轮廓。
右：小楼一角，一盏灯亮着（明月小楼间）。
前：矮案上一尊酒、一只半杯；案右一副雕鞍架在木架上，缰绳垂着（无计锁雕鞍）。
左：一株残花树，只剩几朵，地上落花（寂寞又春残）。
枝上一只杜鹃剪影（一声杜宇）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261223)
SKY = (208, 212, 220)
SKY2 = (190, 196, 208)
HILL = (132, 146, 158)
HILL2 = (110, 124, 138)
GROUND = (206, 198, 186)
WALL = (168, 150, 132)
WALL2 = (140, 122, 106)
WOOD = (152, 118, 88)
WOOD2 = (124, 94, 68)
JAR = (126, 132, 132)
MOON = (248, 244, 226)
PETAL = (226, 176, 178)
BIRD = (70, 68, 70)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 880), (0, 880)], SKY, amp=3.0, grain=0.08,
         alpha=248)
    fill(im, [(0, 860), (W, 860), (W, H), (0, H)], GROUND, amp=3.2, grain=0.08,
         alpha=246)
    return im


def moon(im):
    cx, cy, r = 1082, 292, 78
    fill(im, ell(cx, cy, r, r, 60), MOON, amp=1.8, alpha=250)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - r - 26, cy - r - 26, cx + r + 26, cy + r + 26],
              fill=(252, 246, 220, 70))
    lay = lay.filter(ImageFilter.GaussianBlur(22))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def brows(im):
    """蛾眉远山：两道细长的山，形状像画的眉毛。"""
    # 左眉：细长拱起
    left = []
    for i in range(33):
        t = i / 32.0
        x = 130 + t * 486
        y = 742 - 96 * math.sin(math.pi * t) * (0.8 + 0.2 * t)
        left.append((x, y))
    for i in range(32, -1, -1):
        t = i / 32.0
        x = 130 + t * 486
        left.append((x, 742 - 44 * math.sin(math.pi * t) + 10))
    fill(im, left, HILL, amp=2.6, alpha=228)
    line(im, [(p[0], p[1]) for p in left[:33]], w=2.4, tone=(96, 110, 124), alpha=190)
    # 右眉：略高，尾上挑
    right = []
    for i in range(29):
        t = i / 28.0
        x = 700 + t * 526
        y = 756 - 54 * math.sin(math.pi * t * 0.9) - t * 26
        right.append((x, y))
    for i in range(28, -1, -1):
        t = i / 28.0
        x = 700 + t * 526
        right.append((x, 756 - 20 * math.sin(math.pi * t * 0.9) - t * 14))
    fill(im, right, HILL2, amp=2.6, alpha=222)
    line(im, [(p[0], p[1]) for p in right[:29]], w=2.2, tone=(84, 98, 112), alpha=180)
    return im


def pass_gate(im):
    """道尽头一座关塞：一堵城墙带垛口，中间一个门洞。"""
    cx, cy = 630, 712
    fill(im, [(cx - 62, cy), (cx - 62, cy - 62), (cx + 62, cy - 62), (cx + 62, cy)],
         (146, 150, 156), amp=2.4, alpha=210)
    # 垛口
    for k in range(7):
        x = cx - 60 + k * 18
        fill(im, [(x, cy - 62), (x, cy - 76), (x + 11, cy - 76), (x + 11, cy - 62)],
             (146, 150, 156), amp=2.0, alpha=205)
    # 门洞（拱）
    arch = []
    for i in range(15):
        t = math.pi - (i / 14.0) * math.pi
        arch.append((cx - 20 + 40 * (i / 14.0), cy - 34 - 22 * math.sin(t)))
    arch += [(cx + 20, cy), (cx - 20, cy)]
    fill(im, arch, (96, 102, 110), amp=2.2, alpha=200)
    # 驿道
    road = [(cx - 14, cy), (cx + 10, cy), (cx + 120, 1188), (cx - 132, 1188)]
    fill(im, road, (198, 190, 178), amp=2.6, alpha=222)
    for k in range(3):
        line(im, [(cx - 8 + k * 5, cy + 26), (cx - 46 + k * 30, 1120)], w=1.6,
             tone=(176, 168, 156), alpha=110, passes=1)
    return im


def tower(im):
    """小楼一角，一盏灯亮着。"""
    x0, x1 = 1010, 1328
    top, floor = 600, 900
    fill(im, [(x0, floor), (x0 + 14, top), (x1, top), (x1, floor)], WALL, amp=2.6,
         alpha=248)
    # 檐
    fill(im, [(x0 - 34, top + 12), (x0 + 22, top - 26), (x1, top - 32), (x1, top + 14)],
         WALL2, amp=2.4, alpha=246)
    line(im, [(x0 - 34, top + 12), (x0 + 22, top - 26), (x1, top - 30)], w=3.0,
         tone=(104, 88, 72), alpha=200)
    # 窗：两扇，一扇亮
    for k in range(2):
        wx = x0 + 50 + k * 112
        lit = (k == 0)
        fill(im, [(wx, 748), (wx, 660), (wx + 80, 660), (wx + 80, 748)],
             (244, 218, 160) if lit else (86, 74, 62), amp=2.2, alpha=246)
        line(im, [(wx + 40, 660), (wx + 40, 748)], w=2.0, tone=(120, 100, 82), alpha=200)
        line(im, [(wx, 704), (wx + 80, 704)], w=2.0, tone=(120, 100, 82), alpha=200)
        if lit:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            d.ellipse([wx - 40, 620, wx + 120, 800], fill=(252, 226, 168, 90))
            lay = lay.filter(ImageFilter.GaussianBlur(26))
            im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    return im


def table(im):
    x0, x1, top = 150, 560, 1330
    fill(im, [(x0, top), (x1, top - 6), (x1, top + 22), (x0, top + 28)], WOOD,
         amp=2.4, alpha=250)
    for px in (196, 512):
        fill(im, [(px - 16, top + 26), (px + 16, top + 26), (px + 20, 1500),
                  (px - 20, 1500)], WOOD2, amp=2.4, alpha=246)
    return im


def wine(im):
    """一尊别酒：一只圆腹双耳陶尊、一只半杯。"""
    cx, cy = 268, 1330
    pts = [(cx - 26, cy), (cx - 42, cy - 40), (cx - 38, cy - 82), (cx - 20, cy - 100),
           (cx + 20, cy - 100), (cx + 38, cy - 82), (cx + 42, cy - 40), (cx + 26, cy)]
    fill(im, pts, JAR, amp=2.6, alpha=250)
    # 口沿
    fill(im, ell(cx, cy - 100, 24, 9, 16), (162, 168, 168), amp=1.8, alpha=246)
    fill(im, ell(cx, cy - 102, 17, 6, 14), (86, 88, 88), amp=1.6, alpha=210)
    # 双耳
    for s2 in (-1, 1):
        fill(im, [(cx + s2 * 36, cy - 84), (cx + s2 * 54, cy - 74),
                  (cx + s2 * 52, cy - 48), (cx + s2 * 36, cy - 44)], (108, 114, 114),
             amp=2.0, alpha=240)
    # 身一道亮
    line(im, [(cx - 20, cy - 90), (cx - 24, cy - 14)], w=2.0, tone=(176, 182, 182),
         alpha=150)
    # 半杯
    cx2, cy2 = 402, 1332
    fill(im, [(cx2 - 22, cy2), (cx2 - 16, cy2 - 34), (cx2 + 16, cy2 - 34),
              (cx2 + 22, cy2)], (150, 156, 154), amp=2.0, alpha=248)
    fill(im, ell(cx2, cy2 - 34, 18, 7, 14), (176, 180, 176), amp=1.6, alpha=240)
    fill(im, ell(cx2, cy2 - 27, 13, 5, 12), (120, 92, 62), amp=1.6, alpha=225)
    return im


def saddle(im):
    """雕鞍架在木架上，缰绳垂着（无计锁雕鞍）。"""
    ax, ay = 806, 1400
    # 木架：A 形两根
    line(im, [(ax - 88, ay + 120), (ax - 8, ay - 40)], w=7.0, tone=(120, 94, 70),
         alpha=234)
    line(im, [(ax + 88, ay + 120), (ax + 8, ay - 40)], w=7.0, tone=(120, 94, 70),
         alpha=234)
    for (yy, half) in ((ay + 84, 76), (ay + 24, 40)):
        line(im, [(ax - half, yy), (ax + half, yy)], w=4.0, tone=(136, 106, 78),
             alpha=228)
    # 鞍：两头翘
    pts = [(ax - 80, ay - 10), (ax - 42, ay - 66), (ax + 42, ay - 66),
           (ax + 80, ay - 10), (ax + 54, ay + 22), (ax - 54, ay + 22)]
    fill(im, pts, (148, 106, 74), amp=2.6, alpha=248)
    # 鞍桥：前后两座
    fill(im, [(ax - 76, ay - 10), (ax - 54, ay - 84), (ax - 30, ay - 76),
              (ax - 40, ay - 30)], (128, 90, 62), amp=2.2, alpha=244)
    fill(im, [(ax + 30, ay - 76), (ax + 54, ay - 84), (ax + 76, ay - 10),
              (ax + 40, ay - 30)], (128, 90, 62), amp=2.2, alpha=244)
    # 鞍下革带
    line(im, [(ax - 44, ay + 16), (ax + 44, ay + 16)], w=2.4, tone=(104, 76, 54),
         alpha=210)
    # 缰绳：一条垂下来搭在架脚
    pts = [(ax - 34, ay - 52), (ax - 52, ay + 30), (ax - 46, ay + 128),
           (ax - 24, ay + 168)]
    line(im, pts, w=2.6, tone=(92, 74, 58), alpha=220)
    return im


def wither(im):
    """残春一树：只剩几朵花，地上落花。"""
    trunk = [(112, 1180), (128, 1060), (122, 940), (150, 850)]
    branch(im, trunk, 22, 10, (128, 106, 88), alpha=240, steps=18)
    for (pts, w0, w1) in (
        ([(126, 1000), (60, 940), (24, 902)], 12, 4),
        ([(132, 940), (206, 892), (268, 866)], 12, 4),
        ([(140, 884), (150, 800), (140, 742)], 10, 3),
    ):
        branch(im, pts, w0, w1, (128, 106, 88), alpha=236, steps=16)
    # 花：只七八朵
    for (x, y, s) in ((30, 896, 13), (66, 914, 11), (256, 858, 13), (284, 876, 10),
                      (208, 886, 9), (146, 736, 12), (128, 774, 10), (162, 760, 9)):
        for k in range(5):
            a = (k / 5.0) * 2 * math.pi
            fill(im, ell(x + s * 0.7 * math.cos(a), y + s * 0.7 * math.sin(a), 7, 7, 12),
                 PETAL, amp=1.8, alpha=242)
        fill(im, ell(x, y, 5, 5, 12), (206, 152, 120), amp=1.6, alpha=236)
    # 地上落花
    for (x, y, s) in ((70, 1440, 11), (168, 1496, 10), (250, 1432, 9), (330, 1502, 9),
                      (86, 1560, 10)):
        fill(im, ell(x, y, s, s * 0.6, 14), PETAL, amp=1.8, alpha=228)
    return im


def bird(im):
    """一声杜宇：枝上一只杜鹃剪影，头仰着。"""
    cx, cy = 300, 862
    fill(im, ell(cx, cy, 22, 14, 16), BIRD, amp=2.2, alpha=250)
    fill(im, ell(cx + 22, cy - 12, 11, 9, 12), BIRD, amp=2.0, alpha=248)
    line(im, [(cx + 32, cy - 12), (cx + 46, cy - 16)], w=2.4, tone=(96, 94, 92),
         alpha=230)
    # 尾
    for k in range(2):
        line(im, [(cx - 20, cy + 4), (cx - 48, cy + 14 + k * 8)], w=3.0,
             tone=BIRD, alpha=230)
    # 翅尖一线
    line(im, [(cx - 4, cy - 6), (cx + 12, cy + 2)], w=2.0, tone=(110, 108, 106),
         alpha=200)
    return im


def scene(im, final=False):
    im = bg(im)
    im = moon(im)
    im = brows(im)
    im = pass_gate(im)
    im = tower(im)
    im = table(im)
    im = wine(im)
    im = saddle(im)
    im = wither(im)
    im = bird(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "太常引 · 饯齐参议回山东", "元 · 刘燕歌", [
            "故人别我出阳关，",
            "无计锁雕鞍。",
            "今古别离难，",
            "兀谁画蛾眉远山。",
            "一尊别酒，",
            "一声杜宇，",
            "寂寞又春残。",
            "明月小楼间，",
            "第一夜相思泪弹。",
        ], title_xy=(70, 112), ink=(38, 40, 46), sub=(78, 84, 94),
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
    ink = Image.new("RGB", (W, H), (220, 220, 218))
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.9)))
    d = ImageDraw.Draw(im, "RGBA")
    for (a, b) in (((130, 742), (616, 742)), ((700, 756), (1226, 676))):
        d.line([a, b], fill=(60, 64, 70, 150), width=2)
    d.line([(150, 1330), (560, 1324)], fill=(60, 64, 70, 180), width=2)
    d.line([(196, 1356), (196, 1500)], fill=(60, 64, 70, 160), width=2)
    d.line([(512, 1356), (512, 1500)], fill=(60, 64, 70, 160), width=2)
    d.line([(726, 1484), (734, 1322)], fill=(60, 64, 70, 160), width=2)
    d.line([(874, 1484), (866, 1322)], fill=(60, 64, 70, 160), width=2)
    d.line([(112, 1180), (150, 850)], fill=(60, 64, 70, 160), width=2)
    d.ellipse([1004, 292, 1160, 448], outline=(60, 64, 70, 140), width=2)
    for _ in range(8):
        x, y = R.uniform(60, 1260), R.uniform(1250, 1740)
        line(im, [(x, y), (x + 24, y + 4)], w=1.4, tone=(126, 132, 140), alpha=60,
             passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第080课-素描.png"),
                        ("color", "第080课-上色.png"),
                        ("final", "第080课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
