# -*- coding: utf-8 -*-
"""元曲主图 064 殿前欢·懒云窝（阿里西瑛）

一图一面目：只画一个「窝」的一角。
下方一张矮榻，被团揉着没叠，枕头斜在一边（抛书卧）。
地上一卷书摊开、扣着（书抛了）。
一块薄薄的琴横在榻前的矮几上，弦松着，一根弦垂下来（瑶琴不理）。
窗外檐口卡着一片云，云不动，就停在那儿——「懒云窝」。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20260814)
WALL = (232, 228, 214)
FLOOR = (198, 184, 162)
MAT = (214, 200, 172)
QUILT = (196, 172, 150)
PILLOW = (226, 210, 178)
WOOD = (150, 116, 86)
WOOD2 = (120, 92, 68)
CLOUD = (238, 236, 228)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 1180), (W, 1170), (W, H), (0, H)], FLOOR, amp=2.8, grain=0.12,
         alpha=246)
    return im


def window(im):
    """窗：只上下两道横框，中间敞着，云的形状露在外。"""
    x0, y0, x1, y1 = 640, 300, 1240, 900
    fill(im, [(x0 - 14, y0 - 14), (x1 + 14, y0 - 14), (x1 + 14, y0 + 22), (x0 - 14, y0 + 22)],
         WOOD, amp=2.2, alpha=240)
    fill(im, [(x0 - 14, y1 - 18), (x1 + 14, y1 - 18), (x1 + 14, y1 + 16), (x0 - 14, y1 + 16)],
         WOOD, amp=2.2, alpha=240)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (228, 230, 226), amp=2.4,
         alpha=246)
    return im


def cloud(im):
    """一片云：几团圆堆着，边缘化开，一动不动停在窗里。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry) in ((930, 726, 210, 62), (806, 700, 96, 52),
                             (1050, 706, 88, 48), (930, 664, 76, 44),
                             (866, 748, 70, 40), (1012, 748, 66, 38)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=CLOUD + (238,))
    lay = lay.filter(ImageFilter.GaussianBlur(16))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(lay2)
    d2.ellipse([740, 790, 1120, 862], fill=(204, 202, 194, 80))
    lay2 = lay2.filter(ImageFilter.GaussianBlur(14))
    return Image.alpha_composite(im.convert("RGBA"), lay2).convert("RGB")


def couch(im):
    """席地一铺：一张大席，被团揉着，枕头斜着。"""
    # 席
    mat = [(250, 1236), (1010, 1216), (1054, 1560), (216, 1584)]
    fill(im, mat, MAT, amp=2.8, alpha=246)
    line(im, mat + [mat[0]], w=2.4, tone=(164, 148, 120), alpha=186, passes=1)
    for k in range(5):
        line(im, [(256 + k * 8, 1262 + k * 62), (1010 + k * 6, 1244 + k * 62),
                  (1046 + k * 4, 1256 + k * 62)], w=1.6, tone=(180, 164, 134),
             alpha=130, passes=1)
    for k in range(4):
        line(im, [(268 + k * 196, 1240), (240 + k * 196, 1580)], w=1.6,
             tone=(180, 164, 134), alpha=120, passes=1)
    # 被：三团叠着，边缘软
    for (cx, cy, rx, ry, col) in ((430, 1330, 190, 86, QUILT),
                                  (520, 1404, 168, 74, (204, 180, 158)),
                                  (388, 1414, 150, 64, (188, 164, 142))):
        body = ell(cx, cy, rx, ry, 26)
        fill(im, body, col, amp=2.8, alpha=246)
    line(im, [(266, 1370), (420, 1340), (560, 1362), (662, 1394)], w=2.6,
         tone=(160, 138, 116), alpha=170, passes=1)
    line(im, [(292, 1428), (430, 1400), (566, 1420)], w=2.4, tone=(160, 138, 116),
         alpha=160, passes=1)
    # 被角翻起，露出里子
    fill(im, [(596, 1320), (676, 1380), (640, 1440), (572, 1392)], (222, 202, 180),
         amp=2.4, alpha=240)
    # 枕头：斜着，一头高
    fill(im, [(740, 1300), (872, 1270), (960, 1286), (976, 1376), (852, 1404),
              (748, 1382)], PILLOW, amp=2.8, alpha=248)
    line(im, [(740, 1300), (872, 1270), (960, 1286)], w=2.2, tone=(198, 178, 146),
         alpha=170, passes=1)
    line(im, [(752, 1330), (872, 1302), (966, 1318)], w=1.8, tone=(204, 184, 152),
         alpha=150, passes=1)
    line(im, [(858, 1276), (852, 1404)], w=1.8, tone=(204, 184, 152), alpha=140,
         passes=1)
    return im


def book(im):
    """一卷书摊开扣在地上，纸页翻起。"""
    fill(im, [(120, 1618), (404, 1572), (472, 1648), (184, 1702)], (236, 230, 214),
         amp=2.4, alpha=246)
    line(im, [(120, 1618), (404, 1572)], w=2.4, tone=(188, 180, 162), alpha=180,
         passes=1)
    line(im, [(282, 1598), (324, 1670)], w=2.2, tone=(188, 180, 162), alpha=170,
         passes=1)
    # 翻起的页
    fill(im, [(404, 1572), (500, 1548), (514, 1604), (438, 1618)], (244, 240, 226),
         amp=2.2, alpha=240)
    for k in range(3):
        line(im, [(152 + k * 20, 1626 + k * 26), (382 + k * 20, 1596 + k * 22)], w=1.4,
             tone=(206, 200, 186), alpha=120, passes=1)
    return im


def lute(im):
    """瑶琴：摆在席上，弦松着，一根弦垂下来。"""
    # 琴身：一头略宽一头略窄
    fill(im, [(300, 1494), (700, 1476), (716, 1544), (310, 1562)], (126, 98, 72),
         amp=2.4, alpha=244)
    fill(im, ell(310, 1526, 16, 28, 18), (126, 98, 72), amp=2.0, alpha=242)
    fill(im, ell(704, 1510, 18, 28, 18), (126, 98, 72), amp=2.0, alpha=242)
    # 岳山：左端一道深木
    fill(im, [(318, 1496), (352, 1492), (356, 1558), (322, 1562)], (86, 64, 46),
         amp=2.0, alpha=240)
    for k in range(7):
        y0 = 1504 + k * 7
        line(im, [(322, y0), (702, y0 - 14)], w=1.6, tone=(234, 228, 212), alpha=214,
             passes=1)
    # 琴面一道亮
    line(im, [(366, 1500), (700, 1484)], w=2.6, tone=(168, 136, 102), alpha=170,
         passes=1)
    for (dx, dy) in ((560, 1528), (600, 1532)):
        fill(im, ell(dx, dy, 4, 4, 6), (224, 214, 190), amp=1.2, alpha=210)
    # 一根松弦垂到席上
    line(im, [(470, 1524), (486, 1580), (452, 1616)], w=1.6, tone=(228, 224, 210),
         alpha=180, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = cloud(im)
    im = couch(im)
    im = book(im)
    im = lute(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "殿前欢 · 懒云窝", "元 · 阿里西瑛", [
            "懒云窝，",
            "醒时诗酒醉时歌。",
            "瑶琴不理抛书卧，",
            "无梦南柯。",
            "得清闲尽快活，",
            "日月似撺梭过，",
            "富贵比花开落。",
            "青春去也，",
            "不乐如何！",
        ], title_xy=(74, 112), ink=(46, 44, 38), sub=(104, 96, 82),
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
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.86)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(0, 1180), (1328, 1170)], [(140, 1216), (930, 1198)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(20):
        x, y = R.uniform(80, 600), R.uniform(1350, 1700)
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
    for stage, name in [("sketch", "第064课-素描.png"),
                        ("color", "第064课-上色.png"),
                        ("final", "第064课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
