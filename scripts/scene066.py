# -*- coding: utf-8 -*-
"""元曲主图 066 朝天子·归隐（汪元亨）

一图一面目：一扇柴门，睡到日高。
院里一角茅草顶、竹篱一道；门是树枝扎成的柴门，虚掩着，门缝里透进一线光。
门槛边并着一双芒鞋（草鞋）；檐下一只粗陶碗，碗里是野菜羹，插着一把木勺。
门板上照着一小块亮，地上的影子很短——日头已经很高了，人还没起（睡不足三竿日）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20260816)
WALL = (226, 220, 202)
GROUND = (198, 184, 156)
THATCH = (210, 190, 144)
THATCH2 = (182, 160, 116)
CLAY = (186, 148, 110)
BAMBOO = (196, 168, 118)
BAMBOO2 = (164, 136, 92)
STRAW = (216, 192, 138)
GREENS = (140, 158, 106)
LIGHT = (250, 246, 224)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 1240), (W, 1230), (W, H), (0, H)], GROUND, amp=2.8, grain=0.12,
         alpha=246)
    return im


def hut(im):
    """茅舍一角：草顶压着一道檐，墙是土色。"""
    fill(im, [(470, 300), (1328, 276), (1328, 1240), (470, 1250)], (214, 198, 168),
         amp=2.8, alpha=248)
    # 草顶
    fill(im, [(440, 310), (1328, 282), (1328, 404), (452, 428)], THATCH,
         amp=2.8, alpha=250)
    for k in range(9):
        y = 318 + k * 11
        line(im, [(452 + k * 4, y), (1328, y - 26)], w=2.2, tone=THATCH2, alpha=150,
             passes=1)
    # 檐下一道暗
    fill(im, [(452, 428), (1328, 404), (1328, 436), (452, 460)], (176, 158, 128),
         amp=2.4, alpha=200)
    return im


def door(im):
    """柴门：树枝横竖扎成，虚掩，缝隙透光。"""
    x0, y0, x1, y1 = 560, 640, 900, 1250
    # 门框
    fill(im, [(x0 - 26, y0 - 30), (x0, y0 - 30), (x0, y1), (x0 - 26, y1)], BAMBOO2,
         amp=2.4, alpha=240)
    fill(im, [(x1, y0 - 30), (x1 + 26, y0 - 30), (x1 + 26, y1), (x1, y1)], BAMBOO2,
         amp=2.4, alpha=240)
    fill(im, [(x0 - 26, y0 - 34), (x1 + 26, y0 - 34), (x1 + 26, y0 - 6), (x0 - 26, y0 - 6)],
         BAMBOO2, amp=2.2, alpha=240)
    # 门扇：柴条，竖三横四，缝里亮
    fill(im, [(x0 + 6, y0 + 6), (x1 - 6, y0 + 4), (x1 - 6, y1 - 10), (x0 + 6, y1 - 8)],
         (232, 226, 208), amp=2.6, alpha=244)
    for k in range(4):
        yy = y0 + 34 + k * 148
        line(im, [(x0 + 6, yy), (x1 - 6, yy - 4)], w=7.0, tone=BAMBOO, alpha=232,
             passes=1)
    for k in range(5):
        xx = x0 + 34 + k * 68
        line(im, [(xx, y0 + 6), (xx - 4, y1 - 10)], w=6.0, tone=BAMBOO, alpha=226,
             passes=1)
    # 缝里的亮：几条细光
    for k in range(4):
        xx = x0 + 68 + k * 68
        line(im, [(xx, y0 + 10), (xx - 4, y1 - 12)], w=2.0, tone=LIGHT, alpha=200,
             passes=1)
    # 门板上一块亮（日光斜照）
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon([(644, 700), (790, 692), (770, 1000), (622, 1010)], fill=LIGHT + (96,))
    lay = lay.filter(ImageFilter.GaussianBlur(14))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    # 门闩
    fill(im, [(780, 1030), (940, 1024), (940, 1054), (780, 1060)], BAMBOO2,
         amp=2.2, alpha=238)
    return im


def fence(im):
    """竹篱：一排细竹，三道横条扎住。"""
    for k in range(14):
        x = 74 + k * 30 + R.uniform(-3, 3)
        h = 286 + (k % 4) * 22 + R.uniform(-10, 10)
        line(im, [(x, 1250), (x + 6, 1250 - h)], w=7.4, tone=(170, 140, 96), alpha=240,
             passes=1)
        # 竹节
        for j in range(3):
            yy = 1250 - h * (0.3 + j * 0.22)
            line(im, [(x + 1, yy), (x + 5, yy)], w=2.0, tone=BAMBOO2, alpha=180,
                 passes=1)
    for k in range(3):
        y = 1010 + k * 76
        line(im, [(68, y), (472, y - 26)], w=4.6, tone=(148, 120, 82), alpha=222, passes=1)
    return im


def shoes(im):
    """芒鞋：一双草鞋并着摆在门槛边，鞋头翘，编绳两道。"""
    for (cx, cy) in ((452, 1322), (566, 1338)):
        # 鞋底
        sole = ell(cx, cy, 68, 22, 22)
        fill(im, sole, (198, 170, 114), amp=2.4, alpha=246)
        line(im, sole + [sole[0]], w=2.4, tone=(150, 122, 78), alpha=198, passes=1)
        # 鞋帮
        fill(im, ell(cx + 6, cy - 18, 46, 18, 16), (214, 186, 130), amp=2.2, alpha=244)
        # 鞋头翘
        fill(im, [(cx + 46, cy - 26), (cx + 66, cy - 48), (cx + 70, cy - 18),
                  (cx + 52, cy - 10)], (210, 182, 126), amp=2.0, alpha=242)
        # 编绳
        for k in range(2):
            line(im, [(cx - 44, cy - 6 + k * 14), (cx + 52, cy - 16 + k * 12)], w=1.8,
                 tone=(160, 132, 86), alpha=180, passes=1)
    return im


def bowl(im):
    """粗陶碗：野菜羹，插着一把木勺。"""
    fill(im, [(960, 1152), (1160, 1146), (1178, 1250), (942, 1258)], CLAY,
         amp=2.6, alpha=246)
    fill(im, ell(1060, 1150, 98, 20, 18), (150, 116, 84), amp=2.2, alpha=244)
    fill(im, ell(1060, 1150, 86, 15, 16), (158, 172, 118), amp=2.0, alpha=240)
    # 菜叶几片
    for (lx, ly, s) in ((1024, 1146, 18), (1080, 1144, 16), (1052, 1156, 14)):
        fill(im, ell(lx, ly, s, s // 2, 16), GREENS, amp=1.6, alpha=228)
    # 木勺
    line(im, [(1104, 1140), (1188, 1062)], w=4.0, tone=(176, 146, 104), alpha=228,
         passes=1)
    fill(im, ell(1120, 1134, 18, 12, 12), (196, 168, 122), amp=1.8, alpha=238)
    # 碗底一圈影
    fill(im, ell(1060, 1264, 96, 12, 14), (176, 162, 136), amp=1.6, alpha=120)
    return im


def sun(im):
    """日高：一小块亮在墙上，影子很短。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([1140, 500, 1300, 660], fill=LIGHT + (110,))
    lay = lay.filter(ImageFilter.GaussianBlur(40))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def scene(im, final=False):
    im = bg(im)
    im = hut(im)
    im = fence(im)
    im = door(im)
    im = sun(im)
    im = shoes(im)
    im = bowl(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "朝天子 · 归隐", "元 · 汪元亨", [
            "住茅舍竹篱，",
            "穿芒鞋布衣，",
            "啖藿食藜羹味。",
            "两轮日月走东西，",
            "搬今古兴和废。",
            "蕙帐低垂，柴门深闭，",
            "大斋时犹未起。",
            "叹苏卿牧羝，",
            "笑刘琨听鸡，",
            "睡不足三竿日。",
        ], title_xy=(74, 112), ink=(48, 44, 36), sub=(104, 96, 82),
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
    for pts in [[(0, 1240), (1328, 1230)], [(470, 300), (1328, 276)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(20):
        x, y = R.uniform(80, 500), R.uniform(1340, 1700)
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
    for stage, name in [("sketch", "第066课-素描.png"),
                        ("color", "第066课-上色.png"),
                        ("final", "第066课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
