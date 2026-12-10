# -*- coding: utf-8 -*-
"""元曲主图 072 叨叨令·道情（邓玉宾）

一图一面目：一顶草檐，四季同色。
远：青山两重，山腰一团软云、一缕往右拉长（白云深处青山下）。
中：一间茅庵草舍，草顶一半新绿一半枯黄（无冬夏），门洞空着。
檐左挂一张渔网，门右靠一捆柴——网与柴相对，人不入画（闲来几句渔樵话）。
近：一副葫芦架，三只葫芦垂着，架下一领席斜铺（困来一枕葫芦架）。
左侧远水一道横过，三叠白浪（风波千丈担惊怕）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261215)
SKY = (236, 233, 220)
HILL = (170, 172, 158)
HILL2 = (152, 157, 146)
CLOUD = (247, 247, 242)
THATCH = (204, 190, 148)
THATCH2 = (180, 168, 132)
THATCH3 = (158, 168, 122)
WALLW = (226, 214, 188)
WALLW2 = (204, 192, 166)
DARK = (108, 98, 82)
WOOD = (140, 116, 86)
WOOD2 = (116, 96, 72)
NETC = (150, 140, 114)
GOURD = (206, 188, 122)
GOURD2 = (184, 166, 102)
VINE = (148, 162, 118)
WATER = (194, 204, 198)
WATERC = (226, 232, 226)
MAT = (196, 176, 126)
EARTH = (204, 190, 162)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def hills(im):
    pts = [(0, 1024)]
    for x in range(0, W + 1, 50):
        y = 726 + 84 * math.sin(x / 250.0 + 0.7) + 34 * math.sin(x / 96.0 + 2.1)
        pts.append((x, y))
    pts += [(W, 1030), (0, 1030)]
    fill(im, pts, HILL, amp=3.2, alpha=206)
    pts2 = [(0, 1040)]
    for x in range(0, W + 1, 50):
        y = 838 + 56 * math.sin(x / 292.0 + 2.6) + 22 * math.sin(x / 132.0 + 0.4)
        pts2.append((x, y))
    pts2 += [(W, 1044), (0, 1044)]
    fill(im, pts2, HILL2, amp=2.8, alpha=214)
    return im


def cloud(im):
    """山腰一团软云，右端一缕拉长。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry) in ((210, 706, 118, 62), (300, 686, 96, 74),
                             (386, 712, 112, 58), (272, 742, 88, 40)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=CLOUD + (232,))
    d.ellipse([560, 692, 668, 744], fill=CLOUD + (150,))
    d.ellipse([668, 704, 790, 742], fill=CLOUD + (110,))
    lay = lay.filter(ImageFilter.GaussianBlur(22))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def cottage(im):
    """茅庵草舍：草顶（一半新绿一半枯黄），一壁土墙，门洞空着。"""
    x0, x1 = 852, 1236
    eave, base, ridge = 992, 1216, 878
    # 墙
    fill(im, [(x0, base), (x0 + 4, eave), (x1 - 4, eave), (x1, base)], WALLW,
         amp=2.6, alpha=248)
    fill(im, [(x1 - 96, base), (x1 - 78, eave), (x1, eave), (x1, base)], WALLW2,
         amp=2.2, alpha=232)
    # 门洞
    fill(im, [(1004, base), (1004, 1090), (1088, 1090), (1088, base)], DARK,
         amp=2.0, alpha=244)
    line(im, [(1004, base), (1004, 1090), (1088, 1090), (1088, base)], w=3.0,
         tone=WOOD2, alpha=210)
    # 窗：小方窗一道
    line(im, [(1112, 1080), (1174, 1080), (1174, 1146), (1112, 1146),
              (1112, 1080)], w=2.6, tone=WOOD, alpha=214)
    line(im, [(1143, 1080), (1143, 1146)], w=2.2, tone=WOOD, alpha=190)
    line(im, [(1112, 1113), (1174, 1113)], w=2.2, tone=WOOD, alpha=190)
    # 草顶：厚，前坡宽
    roof = [(x0 - 54, eave + 12), (x0 + 10, ridge + 26), (x1 - 6, ridge + 14),
            (x1 + 52, eave + 10)]
    fill(im, roof, THATCH, amp=3.2, alpha=250)
    # 右半边压成枯黄、左半边留绿：无冬夏
    fill(im, [(1100, eave + 10), (1096, ridge + 20), (x1 - 6, ridge + 14),
              (x1 + 52, eave + 10)], THATCH2, amp=2.6, alpha=226)
    fill(im, [(x0 - 54, eave + 14), (x0 + 10, ridge + 26), (x0 + 176, ridge + 22),
              (x0 + 128, eave + 12)], THATCH3, amp=2.4, alpha=200)
    # 草纹：一排往下的碎线
    for k in range(46):
        x = x0 - 40 + k * 20
        y = eave + 12 - (x - x0 + 40) * 0.0
        yy = eave + 8 - int(12 * abs(math.sin(k))) - R.uniform(0, 14)
        line(im, [(x, yy), (x - 12, yy + 34)], w=2.0,
             tone=THATCH2 if k % 3 else WOOD2, alpha=150, passes=1)
    # 檐口垂草
    for k in range(30):
        x = x0 - 40 + k * 16
        line(im, [(x, eave + 10), (x - 4, eave + R.uniform(22, 42))], w=2.4,
             tone=THATCH2, alpha=206, passes=1)
    return im


def fishnet(im):
    """檐左挂一张渔网：网眼斜织。"""
    pts = [(838, 1012), (968, 1006), (952, 1136), (830, 1150)]
    fill(im, pts, (210, 200, 172), amp=2.0, alpha=118)
    for k in range(8):
        t = k / 7.0
        line(im, [(838 + 130 * t, 1012 - 6 * t), (830 + 122 * t, 1150 - 14 * t)],
             w=1.8, tone=NETC, alpha=168, passes=1)
    for k in range(6):
        t = k / 5.0
        line(im, [(838 - 8 * t, 1012 + 138 * t), (968 - 16 * t, 1006 + 130 * t)],
             w=1.8, tone=NETC, alpha=158, passes=1)
    # 挂网的竹竿与两端绳
    line(im, [(812, 1030), (986, 1022)], w=5.0, tone=WOOD, alpha=224)
    line(im, [(812, 1030), (838, 1012)], w=2.4, tone=WOOD2, alpha=190)
    line(im, [(986, 1022), (968, 1006)], w=2.4, tone=WOOD2, alpha=190)
    return im


def firewood(im):
    """门右靠一捆柴，绳捆两道。"""
    for k in range(4):
        x = 1140 + k * 13
        fill(im, [(x, 1212), (x + 6, 1150 - k * 4), (x + 10, 1146 - k * 4),
              (x + 16, 1210)], WOOD if k % 2 else WOOD2, amp=2.2, alpha=242)
        line(im, [(x + 6, 1150 - k * 4), (x + 10, 1146 - k * 4)], w=2.0,
             tone=(168, 150, 116), alpha=180, passes=1)
    for k in range(2):
        y = 1174 + k * 26
        line(im, [(1136, y), (1198, y - 4)], w=3.2, tone=(178, 160, 118),
             alpha=222, passes=1)
    return im


def gourd_rack(im):
    """葫芦架：两根立柱、一道横杆，三只葫芦垂着，架下一领席。"""
    fill(im, [(268, 1528), (274, 1082), (296, 1080), (302, 1528)], WOOD,
         amp=2.2, alpha=244)
    fill(im, [(604, 1522), (610, 1076), (632, 1074), (638, 1522)], WOOD2,
         amp=2.2, alpha=238)
    fill(im, [(258, 1062), (648, 1050), (648, 1072), (258, 1084)], WOOD,
         amp=2.4, alpha=246)
    # 斜撑
    line(im, [(290, 1200), (420, 1072)], w=4.0, tone=WOOD2, alpha=200)
    line(im, [(618, 1190), (470, 1068)], w=4.0, tone=WOOD2, alpha=190)
    # 藤与叶
    for k in range(9):
        x = 280 + k * 40
        line(im, [(x, 1060), (x + R.uniform(-18, 18), 1060 - R.uniform(20, 46))],
             w=2.4, tone=VINE, alpha=200, passes=1)
    for (x, y, r) in ((322, 1044, 20), (396, 1030, 18), (470, 1046, 21),
                      (546, 1030, 17), (600, 1052, 19)):
        fill(im, ell(x, y, r, r * 0.72, 14), VINE, amp=2.2, alpha=214)
    # 三只葫芦
    for (x, top, h, w, tilt) in ((352, 1090, 128, 46, -3), (468, 1074, 152, 50, 2),
                                 (566, 1098, 106, 40, -2)):
        cx = x
        line(im, [(cx, top), (cx + tilt, top + 26)], w=4.0, tone=WOOD2, alpha=200)
        # 上小肚
        fill(im, ell(cx + tilt, top + 40, w * 0.42, w * 0.46, 16), GOURD2,
             amp=2.2, alpha=224)
        # 下大肚
        fill(im, ell(cx + tilt * 2, top + 40 + h * 0.42, w, h * 0.42, 18),
             GOURD, amp=2.6, alpha=240)
        # 高光
        fill(im, ell(cx + tilt * 2 - w * 0.34, top + 40 + h * 0.36, w * 0.2,
                     h * 0.2, 12), (228, 216, 168), amp=1.6, alpha=140)
    # 席：斜铺
    fill(im, [(214, 1478), (676, 1452), (700, 1576), (230, 1606)],
         (146, 134, 110), amp=2.4, alpha=150)
    fill(im, [(220, 1468), (670, 1444), (694, 1566), (236, 1596)],
         (178, 156, 108), amp=2.6, alpha=252)
    line(im, [(220, 1468), (670, 1444), (694, 1566), (236, 1596), (220, 1468)],
         w=2.8, tone=(152, 132, 92), alpha=220)
    for k in range(9):
        line(im, [(232 + k * 52, 1465 - k * 3), (248 + k * 52, 1600 - k * 3)],
             w=1.8, tone=(156, 136, 96), alpha=160, passes=1)
    for k in range(3):
        line(im, [(226, 1506 + k * 32), (682, 1482 + k * 32)], w=1.8,
             tone=(162, 142, 100), alpha=140, passes=1)
    return im


def water(im):
    """左侧远水一道横过，三叠白浪（风波千丈）。"""
    top = [(0, 1222)]
    for x in range(0, 760, 40):
        top.append((x, 1216 + int(12 * math.sin(x / 170.0 + 0.9))))
    bot = []
    for x in range(980, -1, -40):
        bot.append((x, 1338 + int(12 * math.sin(x / 130.0 + 1.4))))
    fill(im, top + bot, (176, 190, 190), amp=2.4, alpha=238)
    fill(im, [(0, 1246), (950, 1236), (950, 1330), (0, 1332)], (160, 176, 180),
         amp=2.4, alpha=228)
    for k in range(4):
        y = 1264 + k * 20
        line(im, [(6, y), (932, y + 6)], w=2.2, tone=(206, 216, 212), alpha=176,
             passes=1)
    # 三叠浪头
    for (x, y, s) in ((110, 1248, 26), (280, 1264, 32), (470, 1244, 24)):
        line(im, [(x, y), (x + s, y - 16), (x + s * 2, y)], w=3.0, tone=WATERC,
             alpha=190, passes=2)
        line(im, [(x + 8, y + 12), (x + s + 8, y - 2), (x + s * 2 + 8, y + 12)],
             w=2.4, tone=(214, 224, 218), alpha=160, passes=1)
    return im


def fore(im):
    fill(im, [(0, 1344), (W, 1330), (W, H), (0, H)], EARTH, amp=2.8, alpha=238)
    for k in range(26):
        x = R.uniform(10, 1310)
        y = R.uniform(1600, 1750)
        line(im, [(x, y), (x + R.uniform(-10, 10), y - R.uniform(12, 26))], w=2.0,
             tone=(170, 168, 132), alpha=140, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = cloud(im)
    im = water(im)
    im = fore(im)
    im = cottage(im)
    im = fishnet(im)
    im = firewood(im)
    im = gourd_rack(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "叨叨令 · 道情", "元 · 邓玉宾", [
            "白云深处青山下，",
            "茅庵草舍无冬夏。",
            "闲来几句渔樵话，",
            "困来一枕葫芦架。",
            "您省的也么哥，",
            "您省的也么哥，",
            "煞强如风波千丈担惊怕。",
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
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.88)))
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(852, 1216), (856, 992), (1232, 992), (1236, 1216)],
           fill=PENCIL + (150,), width=2)
    d.line([(798, 1004), (862, 878 + 26), (1230, 878 + 14), (1288, 1002)],
           fill=PENCIL + (150,), width=2)
    d.line([(1004, 1216), (1004, 1090), (1088, 1090), (1088, 1216)],
           fill=PENCIL + (120,), width=2)
    d.line([(268, 1528), (274, 1082), (632, 1074), (638, 1522)],
           fill=PENCIL + (130,), width=2)
    d.line([(258, 1062), (648, 1050)], fill=PENCIL + (110,), width=2)
    d.line([(0, 1236), (716, 1230)], fill=PENCIL + (95,), width=2)
    for _ in range(18):
        x, y = R.uniform(40, 700), R.uniform(1260, 1320)
        line(im, [(x, y), (x + 30, y + 3)], w=1.4, tone=(118, 124, 138),
             alpha=50, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第072课-素描.png"),
                        ("color", "第072课-上色.png"),
                        ("final", "第072课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
