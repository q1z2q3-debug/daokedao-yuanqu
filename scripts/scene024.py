# -*- coding: utf-8 -*-
"""元曲主图 024 清江引·野兴（马致远）

一图一面目：山脚下一片水，水里横着一叶空舟，舟尾搁一把柴斧、船头搭一领绿蓑衣；
岸上沙地里两串脚印从舟那头、从石那头走到青石边上才散开；
青石面上两个坐窝，人不在，坐窝还活着。月只露半个，压在山脊那边。
全画只添水青、蓑绿、沙黄三处颜色。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261224)
SKY = (232, 224, 204)
HILL = (196, 200, 190)
HILLD = (164, 168, 158)
WATER = (188, 202, 196)
WATERD = (150, 166, 162)
SAND = (224, 208, 172)
SANDD = (196, 178, 142)
STONE = (184, 182, 172)
STONED = (152, 150, 140)
WOOD = (132, 108, 84)
WOADD = (104, 84, 64)
RAINCOAT = (146, 158, 118)
RAIND = (116, 128, 92)
MOON = (250, 244, 224)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.4, grain=0.12, alpha=248)
    return im


def hill(im):
    """远山一条脊线，脊那边压着半个月。"""
    # 月：先画，后让山脊压住下半
    fill(im, ell(566, 598, 116, 110, 34), (243, 236, 214), amp=2.0, grain=0.06,
         alpha=250)
    ring_line = ell(566, 592, 118, 118, 34) + [(566 + 118, 592)]
    line(im, ring_line, w=1.6, tone=(224, 214, 180), alpha=140, passes=1)
    # 山：两重，左高右低
    fill(im, [(0, 760), (180, 610), (420, 626), (700, 580), (960, 640),
              (1180, 676), (W, 700), (W, 980), (0, 1000)], HILL, amp=5.0,
         grain=0.1, alpha=246)
    fill(im, [(0, 900), (260, 828), (620, 860), (980, 800), (W, 838),
              (W, 1040), (0, 1060)], HILLD, amp=4.0, grain=0.09, alpha=242)
    # 山脊线
    line(im, [(0, 760), (180, 610), (420, 626), (700, 580), (960, 640),
              (1180, 676), (W, 700)], w=2.4, tone=HILLD, alpha=190)
    # 脊上一线淡亮
    line(im, [(0, 736), (176, 588), (424, 604), (700, 558), (962, 618),
              (1182, 654), (W, 678)], w=6.0, tone=(214, 216, 204), alpha=110,
         passes=1)
    # 山脚几道皴
    for k in range(7):
        x = 60 + k * 180 + R.uniform(-20, 20)
        line(im, [(x, 760 + R.uniform(0, 30)), (x + 30, 830 + R.uniform(0, 40))],
             w=1.6, tone=HILLD, alpha=95, passes=1)
    return im


def water(im):
    fill(im, [(0, 986), (W, 1052), (W, 1212), (0, 1146)], WATER, amp=3.6,
         grain=0.1, alpha=246)
    line(im, [(0, 986), (W, 1052)], w=2.2, tone=WATERD, alpha=190)
    fill(im, [(0, 986), (W, 1052), (W, 1092), (0, 1022)], (214, 224, 214), amp=3.0,
         alpha=170)
    # 三四道水纹，只在右边空处
    for i, y in enumerate((1076, 1114, 1160)):
        x0 = 700 + i * 40
        line(im, [(x0, y), (x0 + 320 - i * 60, y + 14)], w=1.6, tone=WATERD,
             alpha=110, passes=1)
    return im


def shore(im):
    fill(im, [(0, 1146), (W, 1212), (W, H), (0, H)], SAND, amp=3.6, grain=0.12,
         alpha=248)
    line(im, [(0, 1146), (W, 1212)], w=2.6, tone=SANDD, alpha=190)
    return im


def boat(im):
    """水里横着一叶空舟：两头翘，船心空。"""
    hull = [(172, 1174), (296, 1234), (470, 1250), (642, 1232), (708, 1186),
            (652, 1274), (470, 1310), (292, 1282), (182, 1232)]
    fill(im, hull, WOOD, amp=2.6, grain=0.09, alpha=250)
    line(im, [(172, 1174), (296, 1234), (470, 1250), (642, 1232), (708, 1186)],
         w=3.4, tone=WOADD, alpha=220)
    line(im, [(708, 1186), (652, 1274), (470, 1310)], w=2.8, tone=WOADD, alpha=190)
    # 船板两道
    line(im, [(214, 1210), (664, 1236)], w=1.8, tone=WOADD, alpha=140, passes=1)
    line(im, [(250, 1260), (640, 1284)], w=1.8, tone=WOADD, alpha=120, passes=1)
    # 船头一领蓑衣搭着，垂一片下来
    coat = [(200, 1182), (284, 1168), (350, 1194), (342, 1252), (290, 1296),
            (218, 1272), (194, 1224)]
    fill(im, coat, RAINCOAT, amp=2.8, grain=0.12, alpha=250)
    for k in range(7):
        x = 218 + k * 20
        line(im, [(x, 1184), (x - 10 + R.uniform(-3, 3), 1280)], w=1.5, tone=RAIND,
             alpha=130, passes=1)
    line(im, coat + [(200, 1182)], w=2.2, tone=RAIND, alpha=200)
    # 舟尾搁一把柴斧：柄朝外，刃口压着船板
    line(im, [(560, 1264), (694, 1206)], w=7.0, tone=WOOD, alpha=240, passes=2)
    head = [(694, 1184), (736, 1196), (744, 1244), (702, 1234)]
    fill(im, head, (168, 170, 168), amp=2.2, alpha=250)
    line(im, head + [(694, 1184)], w=2.0, tone=(132, 134, 132), alpha=200)
    # 缆绳：从船头系到岸上木桩
    line(im, [(182, 1220), (116, 1188), (92, 1196)], w=2.2, tone=(160, 138, 108),
         alpha=170, passes=1)
    fill(im, ell(88, 1184, 11, 13, 14), (150, 128, 100), amp=1.6, alpha=240)
    return im


def stone(im):
    """青石一块，石面两个坐窝。"""
    body = [(904, 1322), (972, 1274), (1128, 1264), (1242, 1286), (1318, 1352),
            (1332, 1436), (1252, 1504), (1118, 1540), (988, 1526), (922, 1462),
            (888, 1388)]
    fill(im, body, STONE, amp=3.0, grain=0.1, alpha=250)
    line(im, body + [(906, 1310)], w=2.4, tone=STONED, alpha=200)
    # 顶面斜斜一块亮
    top = [(910, 1324), (974, 1276), (1128, 1266), (1240, 1288),
           (1266, 1342), (1012, 1382), (930, 1372)]
    fill(im, top, (198, 196, 186), amp=2.4, alpha=246)
    line(im, top + [(912, 1312)], w=2.0, tone=STONED, alpha=170)
    # 两个坐窝：并排，浅浅的
    for cx, cy in ((1024, 1350), (1152, 1338)):
        fill(im, ell(cx, cy, 54, 26, 26), (160, 158, 148), amp=2.6, alpha=190)
        line(im, ell(cx, cy, 52, 24, 26) + [(cx + 52, cy)], w=1.6,
             tone=(128, 126, 118), alpha=150, passes=1)
    # 石边一道裂纹
    line(im, [(1006, 1432), (1046, 1470), (1028, 1516)], w=1.6, tone=STONED,
         alpha=130, passes=1)
    return im


def gear(im):
    """石脚边：一支鱼竿横着，一只鱼篓立着。"""
    line(im, [(700, 1520), (1010, 1476)], w=3.4, tone=WOOD, alpha=230, passes=2)
    line(im, [(1010, 1476), (1090, 1444)], w=1.6, tone=WOADD, alpha=160, passes=1)
    # 篓
    fill(im, [(620, 1446), (712, 1436), (726, 1552), (612, 1560)], (196, 176, 132),
         amp=2.8, grain=0.12, alpha=250)
    for k in range(4):
        y = 1462 + k * 24
        line(im, [(622, y), (722, y - 10)], w=1.5, tone=(158, 138, 100), alpha=130,
             passes=1)
    fill(im, ell(668, 1440, 48, 12, 22), (176, 156, 116), amp=2.0, alpha=246)
    # 篓里一支短竿头
    line(im, [(660, 1438), (652, 1388)], w=2.4, tone=WOOD, alpha=200)
    return im


def tracks(im):
    """两串脚印：从舟边走来的、从远处走来的，到石边才散。"""
    a = (268, 1300)
    b = (940, 1380)
    for k in range(7):
        t = k / 6.0
        x = a[0] + (b[0] - a[0]) * t + R.uniform(-6, 6)
        y = a[1] + (b[1] - a[1]) * t + R.uniform(-4, 4)
        for j, dx in ((0, -16), (1, 16)):
            fill(im, ell(x + dx, y + (10 if j else 0), 16, 9, 16), (200, 184, 150),
                 amp=1.8, alpha=120)
    c = (1290, 1180)
    for k in range(6):
        t = k / 5.0
        x = c[0] - 150 * t + R.uniform(-5, 5)
        y = c[1] + 150 * t + R.uniform(-4, 4)
        for j, dx in ((0, -14), (1, 14)):
            fill(im, ell(x + dx, y + (9 if j else 0), 15, 8, 16), (200, 184, 150),
                 amp=1.8, alpha=118)
    return im


def willow(im):
    """岸头一株柳根，柳丝只垂到水面。"""
    trunk = [(1262, 1164), (1230, 976), (1244, 828)]
    branch(im, trunk, 15, 6, WOADD, alpha=240)
    branch(im, [(1240, 900), (1150, 862), (1074, 900)], 8, 3, WOADD, alpha=230)
    branch(im, [(1236, 962), (1160, 940)], 6, 3, WOADD, alpha=200)
    for k, (x, y, ln) in enumerate((
            (1244, 822, 150), (1218, 852, 190), (1268, 860, 170),
            (1204, 894, 210), (1280, 906, 160), (1120, 906, 220),
            (1074, 918, 200), (1162, 948, 240))):
        ln += 90
        pts = [(x, y)]
        for i in range(6):
            pts.append((x + math.sin(i * 0.5 + k) * 16, y + ln * (i + 1) / 6))
        line(im, pts, w=2.0, tone=(150, 160, 122), alpha=150, passes=1)
        for p in pts[2:]:
            dab(im, [(p[0], p[1])], (156, 166, 128), r=4.0, n=2, alpha=140)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hill(im)
    im = water(im)
    im = shore(im)
    im = tracks(im)
    im = boat(im)
    im = stone(im)
    im = gear(im)
    im = willow(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (246, 240, 222))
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
        sp.caption(ImageDraw.Draw(im), "清江引 · 野兴", "元 · 马致远", [
            "樵夫觉来山月底，钓叟来寻觅。",
            "你把柴斧抛，我把鱼船弃。",
            "寻取个稳便处闲坐地。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第024课-素描.png"),
                        ("color", "第024课-上色.png"),
                        ("final", "第024课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
