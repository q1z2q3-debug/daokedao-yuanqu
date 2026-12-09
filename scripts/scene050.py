# -*- coding: utf-8 -*-
"""元曲主图 050 殿前欢·观音山眠松（徐再思）

一图一面目：一株老松横卧在山坡上，不竖着长，是「眠」着的——干粗、多节、
皮上一片一片鳞纹，像一条躺着的老龙（老苍龙，避乖高卧此山中）。几条细藤
绕着干上下穿过，松松地搭着（翠蜿蜒俯仰相从）。松身下压着一弯溪水，
水里半轮明月、几道波光（半溪明月）；几道风线从溪面上掠过（一枕清风）。
背后山壁极淡。画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260701)
SKY = (228, 232, 220)
MOON = (246, 240, 214)
MOONL = (250, 246, 226)
CLIFF = (150, 164, 156)
CLIFF2 = (120, 136, 132)
SOIL = (162, 158, 132)
SOIL2 = (128, 124, 100)
PINE = (96, 84, 62)
PINE2 = (68, 60, 46)
PINE3 = (140, 124, 92)
NEEDLE = (92, 112, 84)
NEEDLE2 = (66, 84, 62)
VINE = (104, 116, 76)
WATER = (150, 176, 176)
WATER2 = (120, 148, 152)
GLOW = (240, 240, 214)
GY = 1352


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    # 月：中上一轮
    fill(im, ell(1010, 330, 76, 76, 26), MOON, amp=2.0, alpha=246)
    fill(im, ell(1010, 330, 62, 62, 24), MOONL, amp=1.8, alpha=246)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([1010 - 180, 330 - 180, 1010 + 180, 330 + 180],
              fill=(GLOW[0], GLOW[1], GLOW[2], 46))
    layer = layer.filter(ImageFilter.GaussianBlur(64))
    im = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")
    # 山壁：极淡，两层
    fill(im, [(0, 900), (240, 846), (520, 892), (800, 838), (1080, 886),
              (1328, 842), (1328, 1000), (0, 1000)], CLIFF, amp=2.6, alpha=140)
    fill(im, [(0, 986), (300, 940), (640, 980), (980, 936), (1328, 974),
              (1328, 1050), (0, 1050)], CLIFF2, amp=2.4, alpha=120)
    # 坡
    fill(im, [(0, 1080), (340, 1052), (720, 1082), (1060, 1054), (1328, 1078),
              (1328, GY), (0, GY)], SOIL, amp=3.0, grain=0.14, alpha=246)
    return im


def water(im):
    """溪：坡下一弯水，半轮月的倒影。"""
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], WATER, amp=2.8, grain=0.10,
         alpha=248)
    line(im, [(0, GY), (W, GY + 6)], w=2.6, tone=(126, 152, 154), alpha=176)
    # 倒影：一片竖着的光
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.polygon([(950, GY + 8), (1076, GY + 8), (1030, 1720), (996, 1720)],
              fill=(GLOW[0], GLOW[1], GLOW[2], 120))
    layer = layer.filter(ImageFilter.GaussianBlur(16))
    im = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")
    # 波光：横短痕
    for k in range(9):
        yy = GY + 40 + k * 46
        x = 880 + R.uniform(-40, 40)
        while x < 1120:
            ln = R.uniform(24, 62)
            line(im, [(x, yy), (x + ln, yy - 2)], w=2.4, tone=(236, 236, 214),
                 alpha=170, passes=1)
            x += ln + R.uniform(26, 54)
    # 别处几道水纹
    for k in range(10):
        yy = GY + 56 + k * 44
        x = R.uniform(-40, 200)
        while x < 820:
            ln = R.uniform(60, 170)
            line(im, [(x, yy), (x + ln, yy + 2)], w=2.2, tone=WATER2, alpha=140,
                 passes=1)
            x += ln + R.uniform(50, 130)
    return im


def slope_bits(im):
    for (gx, gy) in ((180, 1150), (470, 1130), (940, 1146), (1230, 1160)):
        for k in range(5):
            dx = R.uniform(-18, 18)
            line(im, [(gx + dx, gy), (gx + dx * 1.6, gy - R.uniform(16, 34))], w=2.0,
                 tone=(140, 146, 104), alpha=180, passes=1)
    for (sx, sy, r) in ((560, 1132, 20), (1104, 1142, 15)):
        fill(im, ell(sx, sy, r, r * 0.66, 14), (150, 148, 126), amp=1.8, alpha=228)
    return im


def pine(im):
    """眠松：横卧，干粗多节，鳞纹一片一片，松针结成数团。"""
    trunk = [(118, 1250), (246, 1200), (426, 1190), (618, 1202), (816, 1186),
             (1006, 1204), (1160, 1230), (1204, 1286), (1000, 1258),
             (800, 1246), (608, 1260), (418, 1250), (238, 1258), (114, 1288)]
    fill(im, trunk, PINE, amp=3.0, grain=0.16, alpha=248)
    line(im, trunk + [trunk[0]], w=3.2, tone=PINE2, alpha=200)
    # 鳞纹：一排小弧
    for k in range(16):
        t = k / 15
        cx = 170 + t * 940
        cy = 1236 - 30 * math.sin(t * 3.1) + t * 22
        fill(im, ell(cx, cy, 26, 14, 12), PINE3, amp=1.6, alpha=170)
        line(im, [(cx - 18, cy + 6), (cx + 16, cy + 2)], w=1.6, tone=PINE2,
             alpha=130, passes=1)
    # 枝：两三根从干上斜出，末端松针
    for (bx, by, ang, L) in ((316, 1200, -64, 244), (640, 1196, -104, 268),
                             (966, 1208, -60, 214)):
        ex = bx + L * math.cos(math.radians(ang))
        ey = by + L * math.sin(math.radians(ang))
        branch(im, [(bx, by), (ex, ey)], w0=15, w1=4, color=PINE, alpha=238,
               steps=16)
        # 松针：几团放射的短线
        for k in range(4):
            nx = ex + (k - 1.5) * 30
            ny = ey + (k * 14) - 6
            for m in range(30):
                a = R.uniform(-172, -8)
                ln = R.uniform(34, 76)
                line(im, [(nx, ny), (nx + ln * math.cos(math.radians(a)),
                                     ny + ln * math.sin(math.radians(a)))],
                     w=2.4, tone=NEEDLE, alpha=200, passes=1)
            fill(im, ell(nx, ny, 26, 15, 12), NEEDLE2, amp=1.8, alpha=190)
    # 根：几道伸进土里
    for dx in (-10, 40, 90):
        line(im, [(dx + 10, 1286), (dx - 10, 1324)], w=3.0, tone=PINE2, alpha=190,
             passes=1)
    return im


def vines(im):
    """细藤：绕着干上下穿过，松松散散。"""
    for k in range(3):
        y0 = 1216 + k * 18
        pts = [(150 + k * 40, y0)]
        x = 150 + k * 40
        while x < 1120:
            x += 90
            pts.append((x, y0 + 26 * math.sin(x / 90.0 + k)))
        line(im, pts, w=3.0, tone=VINE, alpha=200, passes=1)
        # 叶：几片小点
        for (px, py) in pts[1:-1]:
            fill(im, ell(px + R.uniform(-8, 8), py + R.uniform(-8, 8), 7, 5, 8),
                 (126, 138, 96), amp=1.4, alpha=200)
    return im


def wind(im):
    for k in range(4):
        yy = GY + 120 + k * 82
        line(im, [(60 + k * 20, yy), (700 + k * 60, yy - 18)], w=2.6,
             tone=(226, 230, 216), alpha=120, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = water(im)
    im = slope_bits(im)
    im = pine(im)
    im = vines(im)
    im = wind(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "殿前欢 · 观音山眠松", "元 · 徐再思", [
            "老苍龙，避乖高卧此山中。",
            "岁寒心不肯为梁栋，翠蜿蜒俯仰相从。",
            "秦皇旧日封，靖节何年种？丁固当时梦。",
            "半溪明月，一枕清风。",
        ], title_xy=(74, 116), ink=(44, 44, 38), sub=(92, 92, 84),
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
    for pts in [[(0, GY), (1328, GY + 6)], [(120, 1264), (1160, 1250)],
                [(1010, 330), (1010, 420)]]:
        d.line(pts, fill=PENCIL + (30,), width=1)
    for _ in range(34):
        x, y = R.uniform(40, 1280), R.uniform(1330, 1740)
        line(im, [(x, y), (x + 30, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=66, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第050课-素描.png"),
                        ("color", "第050课-上色.png"),
                        ("final", "第050课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
