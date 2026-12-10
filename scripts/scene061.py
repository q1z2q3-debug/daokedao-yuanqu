# -*- coding: utf-8 -*-
"""元曲主图 061 蟾宫曲·梦中作（郑光祖）

一图一面目：只画「半窗」。
右边一扇疏棂窗，窗扇半开，月光从窗格里斜斜落到地上，铺成一块亮。
左边一幅罗帏（帐子），被夜风吹起一角，帐角向外扬着。
窗前小案上一只香炉，一缕烟往上，往上就散了（兰麝余香）。
案边一只小瓶，插一枝梨花（梨花淡妆）。画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20260811)
WALL = (206, 206, 212)
NIGHT = (226, 224, 210)
FRAME = (128, 108, 92)
CURT = (200, 194, 214)
LIGHT = (250, 244, 220)
PEAR = (246, 246, 240)
PEAR2 = (206, 212, 196)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    return im


def glow(im, cx, cy, rx, ry, col, a=90, blur=60):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(blur))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def window(im):
    """疏棂窗：外框、稀疏窗格，一扇半开。"""
    x0, y0, x1, y1 = 690, 470, 1250, 1270
    fill(im, [(x0 - 18, y0 - 18), (x1 + 18, y0 - 18), (x1 + 18, y1 + 18),
              (x0 - 18, y1 + 18)], FRAME, amp=2.6, alpha=242)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], NIGHT, amp=2.4, alpha=248)
    # 疏棂：三横两竖，格眼大
    for k in range(3):
        yy = y0 + (y1 - y0) * (k + 1) / 4
        line(im, [(x0, yy), (x1, yy)], w=5.0, tone=FRAME, alpha=210, passes=1)
    for k in range(2):
        xx = x0 + (x1 - x0) * (k + 1) / 3
        line(im, [(xx, y0), (xx, y1)], w=5.0, tone=FRAME, alpha=210, passes=1)
    # 半开的窗扇：立在右外侧，斜着
    fill(im, [(1250, 500), (1322, 540), (1322, 1010), (1250, 968)], (168, 148, 128),
         amp=2.4, alpha=236)
    for k in range(2):
        yy = 540 + k * 220
        line(im, [(1252, yy), (1318, yy + 34)], w=3.4, tone=(112, 92, 78), alpha=190,
             passes=1)
    return im


def curtain(im):
    """罗帏：两幅帐子在左边，右幅被夜风吹起一角，露出月白里子。"""
    top, bot = 470, 1400
    line(im, [(56, 462), (420, 450)], w=7.0, tone=(150, 128, 104), alpha=226, passes=1)
    # 左幅：直垂
    p1 = [(60, top), (196, top), (190, bot), (58, bot - 8)]
    fill(im, p1, CURT, amp=2.6, alpha=246)
    line(im, p1 + [p1[0]], w=2.6, tone=(176, 170, 196), alpha=200, passes=1)
    # 右幅：上直下扬，露出里子
    p2 = [(200, top), (356, top), (346, 900), (398, 1080), (300, 1330), (196, bot - 10)]
    fill(im, p2, CURT, amp=2.8, alpha=246)
    # 里子（扬起的一块，月白）
    p3 = [(346, 900), (452, 990), (470, 1120), (398, 1080)]
    fill(im, p3, (240, 237, 247), amp=2.4, alpha=240)
    line(im, p3 + [p3[0]], w=2.4, tone=(186, 182, 202), alpha=190, passes=1)
    line(im, p2 + [p2[0]], w=2.6, tone=(170, 164, 192), alpha=198, passes=1)
    # 褶
    for k in range(3):
        x = 104 + k * 62
        line(im, [(x, top + 18), (x - 10, 800), (x - 6, 1300)], w=2.4,
             tone=(174, 168, 192), alpha=168, passes=1)
    for k in range(2):
        x = 250 + k * 58
        line(im, [(x, top + 18), (x + 6, 860), (x + 22, 1200)], w=2.4,
             tone=(174, 168, 192), alpha=168, passes=1)
    line(im, [(346, 900), (398, 1080), (300, 1330)], w=3.0, tone=(160, 154, 182),
         alpha=190, passes=1)
    # 帐钩
    line(im, [(356, top + 24), (410, 560), (424, 646)], w=4.0, tone=(178, 158, 120),
         alpha=214, passes=1)
    return im


def floorlight(im):
    """月光落在身上：一块斜的亮。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon([(690, 1270), (1250, 1270), (1250, 1560), (430, 1700)], fill=LIGHT + (110,))
    lay = lay.filter(ImageFilter.GaussianBlur(18))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    d2 = ImageDraw.Draw(im, "RGBA")
    d2.line([(690, 1270), (1250, 1270)], fill=(168, 154, 128, 90), width=2)
    return im


def table(im):
    fill(im, [(400, 1210), (824, 1196), (832, 1252), (392, 1264)], (166, 134, 104),
         amp=2.4, alpha=242)
    for (lx, ly) in ((444, 1256), (784, 1242)):
        fill(im, [(lx - 12, ly), (lx + 12, ly), (lx + 12, ly + 150), (lx - 12, ly + 150)],
             (134, 106, 80), amp=2.2, alpha=238)
    return im


def censer(im):
    """小香炉：三足、带盖，一缕烟曲着往上。"""
    fill(im, [(548, 1146), (704, 1142), (712, 1196), (540, 1200)], (146, 134, 124),
         amp=2.4, alpha=242)
    # 盖
    fill(im, ell(626, 1132, 82, 22, 16), (96, 88, 82), amp=2.0, alpha=236)
    fill(im, [(546, 1130), (706, 1126), (700, 1148), (552, 1152)], (172, 158, 144),
         amp=2.2, alpha=240)
    fill(im, ell(626, 1112, 16, 14, 10), (184, 170, 156), amp=1.8, alpha=236)
    # 三足
    for dx in (-56, 0, 56):
        fill(im, [(626 + dx - 9, 1196), (626 + dx + 9, 1196), (626 + dx + 7, 1236),
                  (626 + dx - 7, 1236)], (118, 106, 98), amp=2.0, alpha=234)
    # 炉身一道弦纹
    line(im, [(556, 1170), (700, 1166)], w=2.2, tone=(198, 184, 168), alpha=170,
         passes=1)
    # 烟：一层薄雾往上，越高越淡（模糊层，不用硬线）
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    pts = [(630, 1104), (652, 1030), (610, 958), (660, 888), (622, 820), (664, 758)]
    d.line(pts, fill=(242, 240, 242, 196), width=22, joint="curve")
    lay = lay.filter(ImageFilter.GaussianBlur(9))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def pear(im):
    """小瓶 + 一枝梨花。"""
    fill(im, [(462, 1206), (534, 1202), (546, 1130), (476, 1104), (448, 1130)],
         (176, 182, 174), amp=2.2, alpha=240)
    line(im, [(480, 1108), (502, 996), (554, 896), (622, 816)], w=5.2,
         tone=(122, 104, 84), alpha=222, passes=1)
    line(im, [(500, 1000), (460, 920), (436, 846)], w=3.6, tone=(122, 104, 84),
         alpha=210, passes=1)
    # 花：五瓣小团，两处成簇
    for (fx, fy, s) in ((622, 810, 26), (582, 856, 22), (652, 874, 20),
                        (436, 840, 22), (468, 896, 18)):
        for k in range(5):
            a = k * 72 + R.uniform(-6, 6)
            fill(im, ell(fx + int(s * .76 * math.cos(math.radians(a))),
                         fy + int(s * .76 * math.sin(math.radians(a))),
                         s // 2, s // 2 - 2, 14), PEAR, amp=1.5, alpha=230)
        fill(im, ell(fx, fy, 5, 5, 10), PEAR2, amp=1.3, alpha=210)
    for (lx, ly) in ((540, 940), (490, 950)):
        fill(im, ell(lx, ly, 20, 9, 20), (150, 168, 140), amp=1.6, alpha=212)
    return im


def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = floorlight(im)
    im = curtain(im)
    im = table(im)
    im = pear(im)
    im = censer(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "蟾宫曲 · 梦中作", "元 · 郑光祖", [
            "半窗幽梦微茫，",
            "歌罢钱塘，赋罢高唐。",
            "风入罗帏，爽入疏棂，",
            "月照纱窗。",
            "缥缈见梨花淡妆，",
            "依稀闻兰麝余香。",
            "唤起思量，",
            "待不思量，",
            "怎不思量！",
        ], title_xy=(74, 112), ink=(46, 44, 46), sub=(104, 98, 92),
           rule=(188, 154, 94))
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
    for pts in [[(690, 1270), (1250, 1270)], [(470, 1226), (742, 1214)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(20):
        x, y = R.uniform(80, 620), R.uniform(1300, 1440)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=50, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第061课-素描.png"),
                        ("color", "第061课-上色.png"),
                        ("final", "第061课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
