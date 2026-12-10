# -*- coding: utf-8 -*-
"""元曲主图 067 塞鸿秋·凌歊台怀古（薛昂夫）

一图三远：近处一座三层残台，台上断柱、朱漆残带、几片落红（三千歌舞亡家处）；
台下一段江与一个空渡口（望夫山下乌江渡）；右上一片暮云半沉落日，岸边一座小土坟、一株春树（青山太白坟如故）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261210)
SKY = (234, 224, 204)
HILL = (166, 168, 158)
HILL2 = (150, 154, 146)
CLOUD = (240, 232, 216)
SUN = (226, 178, 116)
STONE = (184, 176, 158)
STONE2 = (156, 148, 132)
RED = (172, 106, 84)
WATER = (192, 202, 196)
WATER2 = (172, 186, 184)
WOOD = (146, 120, 92)
GRAVE = (196, 180, 156)
GRASS = (150, 158, 118)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10,
         alpha=252)
    # 台下的岸：一片浅土色，一直铺到江边
    fill(im, [(0, 1188), (W, 1176), (W, 1446), (0, 1446)], (226, 214, 192),
         amp=3.0, alpha=248)
    top = [(0, 1190)]
    for x in range(0, W + 1, 36):
        top.append((x, 1184 + int(9 * math.sin(x / 240.0))))
    fill(im, top + [(W, 1220), (0, 1220)], (232, 220, 198), amp=2.6, alpha=244)
    return im


def hills(im):
    """望夫山：两重山脊，压在天边右半。"""
    fill(im, [(560, 1188), (600, 760), (700, 620), (820, 660), (900, 570),
              (1000, 650), (1090, 600), (1180, 666), (1328, 620), (1328, 1188)],
         HILL, amp=3.2, alpha=206)
    fill(im, [(760, 1188), (800, 860), (900, 790), (1000, 840), (1092, 772),
              (1200, 832), (1328, 800), (1328, 1188)], HILL2, amp=2.8, alpha=214)
    return im


def clouds(im):
    """日暮云：三团横云 + 半沉落日，模糊层。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry, a) in ((790, 430, 150, 34, 165), (1070, 466, 170, 32, 150),
                                (640, 486, 120, 26, 132), (1250, 520, 110, 24, 130)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=CLOUD + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(11))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    # 落日：大半沉在脊后
    fill(im, ell(1120, 640, 58, 58, 26), SUN, amp=2.2, alpha=238)
    line(im, [(640, 580), (1328, 640)], w=2.4, tone=(206, 190, 164), alpha=140,
         passes=1)
    return im


def terrace(im):
    """三层残台：台面窄、台基宽，右侧一段踏道。"""
    # 底层
    fill(im, [(414, 1440), (438, 1330), (892, 1330), (916, 1440)], STONE,
         amp=3.0, alpha=246)
    # 中层
    fill(im, [(462, 1334), (480, 1222), (854, 1222), (872, 1334)], (196, 188, 170),
         amp=2.8, alpha=246)
    # 上层
    fill(im, [(500, 1226), (516, 1130), (820, 1130), (836, 1226)], STONE,
         amp=2.6, alpha=248)
    # 层线（石缝）
    for y in (1330, 1222):
        line(im, [(418, y), (910, y)], w=2.4, tone=STONE2, alpha=176, passes=1)
    # 台面：一块薄的顶面，略微斜看
    fill(im, [(516, 1130), (820, 1130), (832, 1118), (528, 1118)], (214, 206, 188),
         amp=2.4, alpha=246)
    # 朱漆残带：台沿上还剩两道红
    for (x0, x1, y) in ((532, 690, 1124), (760, 812, 1122)):
        line(im, [(x0, y), (x1, y + 2)], w=5.0, tone=RED, alpha=150, passes=2)
    # 断柱四根
    for (x, top, wdt) in ((556, 956, 34), (648, 990, 32), (730, 928, 36),
                          (798, 1016, 30)):
        fill(im, [(x, 1124), (x + wdt, 1124), (x + wdt - 2, top), (x + 2, top + 6)],
             (196, 188, 170), amp=2.4, alpha=246)
        # 柱头断面：一截碎口
        fill(im, [(x + 2, top + 6), (x + wdt - 2, top), (x + wdt - 6, top - 10),
                  (x + 4, top - 4)], (176, 168, 150), amp=2.0, alpha=236)
    # 台面上的落红与瓦砾
    for (x, y, r) in ((640, 1110, 7), (712, 1102, 6), (776, 1106, 8), (592, 1114, 6)):
        fill(im, ell(x, y, r, r * 0.7, 12), RED, amp=1.6, alpha=180)
    for (x, y) in ((872, 1436), (452, 1440), (900, 1420)):
        fill(im, [(x, y), (x + 26, y - 8), (x + 34, y + 6), (x + 8, y + 10)],
             STONE2, amp=2.0, alpha=210)
    # 踏道：右下三阶
    for k in range(3):
        fill(im, [(838 + k * 26, 1442), (838 + k * 26, 1336 + k * 34),
                  (916 + k * 26, 1336 + k * 34), (916 + k * 26, 1442)],
             (200, 192, 174), amp=2.4, alpha=238)
    return im


def river(im):
    """望夫山下一段江：横向水带，一个空渡口。"""
    top = [(0, 1450)]
    for x in range(0, W + 1, 40):
        top.append((x, 1444 + int(14 * math.sin(x / 190.0 + 1.2))))
    fill(im, top + [(W, 1620), (0, 1620)], WATER, amp=2.6, alpha=242)
    fill(im, [(0, 1530), (W, 1518), (W, 1620), (0, 1620)], WATER2, amp=2.4,
         alpha=228)
    # 水纹：几道横线
    for k in range(6):
        y = 1476 + k * 22
        line(im, [(120 + k * 40, y), (1180 - k * 30, y + 4)], w=2.0,
             tone=(220, 226, 220), alpha=132, passes=1)
    # 渡口两根木桩
    for (x, hgt) in ((148, 140), (246, 158)):
        fill(im, [(x, 1570), (x + 18, 1566), (x + 18, 1570 - hgt),
                  (x + 4, 1574 - hgt)], WOOD, amp=2.2, alpha=242)
        fill(im, ell(x + 10, 1574 - hgt, 12, 8, 12), WOOD, amp=1.6, alpha=236)
    # 空舟：斜泊在桩边
    fill(im, [(278, 1548), (432, 1538), (462, 1560), (444, 1594), (300, 1598),
              (272, 1572)], (182, 154, 120), amp=2.4, alpha=244)
    line(im, [(288, 1554), (418, 1546)], w=3.4, tone=(132, 108, 82), alpha=200,
         passes=1)
    line(im, [(326, 1588), (322, 1524)], w=3.0, tone=(132, 108, 82), alpha=196,
         passes=1)
    return im


def grave(im):
    """青山太白坟如故：一座小土坟、一株春树、一级旧台。"""
    fill(im, [(1108, 1436), (1132, 1392), (1180, 1362), (1226, 1390), (1246, 1436)], GRAVE, amp=2.6, alpha=242)
    for k in range(5):
        line(im, [(1124 + k * 24, 1420), (1130 + k * 26, 1436)], w=2.0,
             tone=(176, 160, 138), alpha=150, passes=1)
    # 坟前一块矮石
    fill(im, [(1160, 1432), (1164, 1402), (1198, 1400), (1202, 1434)],
         (206, 198, 184), amp=2.0, alpha=236)
    # 春树：主干两折，团状树冠
    branch(im, [(1242, 1432), (1232, 1340), (1254, 1270)], 14, 4, (112, 96, 74))
    for (cx, cy, r) in ((1258, 1232, 56), (1210, 1252, 42), (1292, 1268, 38)):
        fill(im, ell(cx, cy, r, r * 0.86, 20), (156, 168, 126), amp=2.6, alpha=238)
    for _ in range(7):
        x = R.uniform(1188, 1306); y = R.uniform(1206, 1300)
        fill(im, ell(x, y, R.uniform(12, 22), R.uniform(10, 18), 12),
             (134, 148, 108), amp=1.8, alpha=210)
    # 地上几丛草
    for x in range(60, 400, 46):
        for k in range(3):
            line(im, [(x + k * 5, 1440), (x + k * 5 + R.uniform(-6, 8), 1440 -
                 R.uniform(14, 26))], w=1.8, tone=GRASS, alpha=170, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = clouds(im)
    im = terrace(im)
    im = river(im)
    im = grave(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "塞鸿秋 · 凌歊台怀古", "元 · 薛昂夫", [
            "凌歊台畔黄山铺，",
            "是三千歌舞亡家处。",
            "望夫山下乌江渡，",
            "是八千子弟思乡去。",
            "江东日暮云，渭北春天树，",
            "青山太白坟如故。",
        ], title_xy=(70, 112), ink=(46, 44, 40), sub=(104, 96, 84),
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
    for pts in [[(0, 1188), (1328, 1176)], [(0, 1450), (1328, 1444)],
                [(414, 1124), (916, 1124)]]:
        d.line(pts, fill=PENCIL + (28,), width=1)
    for _ in range(22):
        x, y = R.uniform(420, 940), R.uniform(1350, 1440)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=54, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第067课-素描.png"),
                        ("color", "第067课-上色.png"),
                        ("final", "第067课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
