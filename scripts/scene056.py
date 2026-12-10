# -*- coding: utf-8 -*-
"""元曲主图 056 红绣鞋·春情（任昱）

一图一面目：夜里，左边一幅朱帘半垂，被风掀起一角（暗朱箔雨寒风峭）。
榻上摊着一件罗衣，衣带散了（试罗衣玉减香销）。枕上两圈湿痕，压着压着
交在一处（绣枕泪痕交）。右边银台上一支灯，光已经淡了（银台灯影淡）。
窗外雨斜，落花一片一片贴到窗上（落花时节）。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20260806)
NIGHT = (196, 186, 182)
WALL = (214, 204, 196)
FLOOR = (178, 166, 156)
CURT = (176, 88, 84)
CURT2 = (146, 66, 64)
BED = (140, 106, 82)
BED2 = (108, 78, 58)
SHEET = (228, 218, 204)
SHEET2 = (198, 186, 170)
PILLOW = (238, 230, 214)
ROBE = (216, 196, 172)
ROBE2 = (184, 162, 138)
MET = (186, 168, 126)
FLAME = (246, 220, 150)
RAIN = (226, 228, 232)
PETAL = (232, 176, 172)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.12, alpha=252)
    fill(im, [(0, 1370), (W, 1386), (W, H), (0, H)], FLOOR, amp=3.0, grain=0.14,
         alpha=246)
    # 夜里的一点冷光
    fill(im, [(700, 0), (1328, 0), (1328, 1300), (760, 1300)], (206, 202, 206),
         amp=2.2, alpha=40)
    return im


def window(im):
    """右窗：方格窗，雨斜着下，落花贴在玻璃上。"""
    x0, y0, x1, y1 = 940, 470, 1276, 1060
    fill(im, [(x0 - 14, y0 - 14), (x1 + 14, y0 - 14), (x1 + 14, y1 + 14),
              (x0 - 14, y1 + 14)], (150, 126, 104), amp=2.4, alpha=240)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], NIGHT, amp=2.4, alpha=250)
    for k in range(3):
        yy = y0 + (y1 - y0) * (k + 1) / 4
        line(im, [(x0, yy), (x1, yy)], w=4.4, tone=(150, 126, 104), alpha=210, passes=1)
    for k in range(2):
        xx = x0 + (x1 - x0) * (k + 1) / 3
        line(im, [(xx, y0), (xx, y1)], w=4.4, tone=(150, 126, 104), alpha=210, passes=1)
    for k in range(46):
        x = R.uniform(x0 + 6, x1 - 6)
        y = R.uniform(y0 + 6, y1 - 6)
        L = R.uniform(22, 46)
        line(im, [(x, y), (x - L * 0.3, y + L)], w=1.6, tone=RAIN, alpha=140,
             passes=1)
    for k in range(9):
        px, py = R.uniform(x0 + 20, x1 - 20), R.uniform(y0 + 30, y1 - 30)
        fill(im, ell(px, py, R.uniform(7, 11), R.uniform(5, 8), 8), PETAL, amp=1.4,
             alpha=200)
    return im


def curtain(im):
    """朱帘：只露下半段，被风掀起一角。"""
    fill(im, [(40, 640), (268, 634), (260, 1220), (196, 1250), (150, 1140),
              (166, 900), (100, 760)], CURT, amp=2.8, alpha=246)
    fill(im, [(268, 634), (330, 644), (322, 1170), (260, 1220)], CURT2, amp=2.6,
         alpha=230)
    for off in (36, 78, 120, 164):
        line(im, [(40 + off, 656), (40 + off + 6, 940), (40 + off, 1190)],
             w=2.2, tone=CURT2, alpha=180, passes=1)
    fill(im, [(30, 620), (340, 620), (340, 644), (30, 644)], (150, 118, 92),
         amp=2.0, alpha=232)
    fill(im, [(196, 1210), (268, 1234), (292, 1330), (222, 1322), (204, 1276)],
         CURT, amp=2.4, alpha=240)
    return im


def bed(im):
    """榻：榻沿、席、绣枕、搭着的罗衣。"""
    fill(im, [(360, 1160), (944, 1150), (952, 1300), (360, 1316)], BED,
         amp=2.6, alpha=246)
    fill(im, [(360, 1120), (944, 1110), (944, 1170), (360, 1180)], SHEET,
         amp=2.4, alpha=244)
    line(im, [(360, 1180), (944, 1170)], w=2.8, tone=SHEET2, alpha=190)
    for (lx, ly) in ((442, 1300), (900, 1286)):
        fill(im, [(lx - 16, ly), (lx + 16, ly), (lx + 16, ly + 150), (lx - 16, ly + 150)],
             BED2, amp=2.2, alpha=238)
    # 绣枕：横放，枕面两圈泪痕
    fill(im, [(400, 1040), (648, 1032), (660, 1132), (412, 1140)], PILLOW,
         amp=2.4, alpha=248)
    line(im, [(400, 1040), (648, 1032)], w=3.0, tone=SHEET2, alpha=190)
    for (cx, cy, rx, ry) in ((486, 1086, 40, 16), (540, 1102, 34, 13)):
        ring = ell(cx, cy, rx, ry, 18)
        line(im, ring + [ring[0]], w=2.6, tone=(200, 190, 176), alpha=190)
        fill(im, ell(cx, cy, rx - 8, ry - 5, 14), (214, 206, 192), amp=1.4, alpha=150)
    # 罗衣：搭在榻尾，襟口敞开，衣带散了
    fill(im, [(706, 1128), (900, 1120), (930, 1190), (770, 1200)], ROBE,
         amp=2.6, alpha=244)
    fill(im, [(770, 1196), (930, 1188), (1002, 1400), (870, 1424), (836, 1290)],
         ROBE, amp=2.6, alpha=240)
    line(im, [(770, 1196), (836, 1290), (870, 1424)], w=2.6, tone=ROBE2, alpha=180)
    line(im, [(762, 1140), (796, 1200), (824, 1132)], w=3.0, tone=ROBE2, alpha=190)
    for k in range(3):
        line(im, [(744 + k * 46, 1170), (752 + k * 46, 1284)], w=2.2, tone=ROBE2,
             alpha=160, passes=1)
    # 散开的衣带
    line(im, [(796, 1284), (742, 1352), (700, 1388)], w=3.2, tone=ROBE2, alpha=200)
    line(im, [(812, 1288), (866, 1352), (890, 1392)], w=3.0, tone=ROBE2, alpha=190)
    return im


def lamp(im):
    """银台灯：一根高脚烛台，光已经淡了，晕成一团。"""
    cx = 880
    fill(im, [(cx - 46, 1176), (cx + 46, 1176), (cx + 34, 1204), (cx - 34, 1204)],
         MET, amp=2.2, alpha=238)
    fill(im, [(cx - 10, 1020), (cx + 10, 1020), (cx + 14, 1180), (cx - 14, 1180)],
         MET, amp=2.2, alpha=236)
    fill(im, ell(cx, 1004, 16, 20, 12), (244, 238, 222), amp=1.8, alpha=240)
    fill(im, ell(cx, 986, 9, 16, 10), FLAME, amp=1.6, alpha=236)
    # 光晕
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - 120, 880, cx + 120, 1120], fill=(250, 226, 168, 60))
    lay = lay.filter(ImageFilter.GaussianBlur(40))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    return im


def petals(im):
    for (px, py) in ((520, 1360), (300, 1290), (200, 1420), (620, 1440)):
        fill(im, ell(px, py, 12, 8, 8), PETAL, amp=1.4, alpha=200)
    return im


def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = curtain(im)
    im = bed(im)
    im = lamp(im)
    im = petals(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "红绣鞋 · 春情", "元 · 任昱", [
            "暗朱箔雨寒风峭，",
            "试罗衣玉减香销。",
            "落花时节怨良宵。",
            "银台灯影淡，绣枕泪痕交。",
            "团圆春梦少。",
        ], title_xy=(74, 112), ink=(44, 40, 40), sub=(98, 88, 86),
           rule=(180, 140, 92))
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
    for pts in [[(400, 1206), (930, 1196)], [(0, 1370), (1328, 1386)],
                [(940, 470), (1276, 1060)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(24):
        x, y = R.uniform(80, 1260), R.uniform(1420, 1740)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=56, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第056课-素描.png"),
                        ("color", "第056课-上色.png"),
                        ("final", "第056课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
