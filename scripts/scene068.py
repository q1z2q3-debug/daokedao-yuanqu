# -*- coding: utf-8 -*-
"""元曲主图 068 山坡羊·燕城述怀（刘致）

一图一面目：荒城不在远处，就在草里。
中景一段残城墙，只剩三四个城齿，墙根被土与草掩住半截；
近景整片高草，草里半埋着一方铜印（轩裳无计）、一只倒扣的酒碗（青山尽解招人醉）、一块塌石；
西风从右来，几道斜风线，草叶往左倒。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261211)
SKY = (236, 228, 210)
FAR = (172, 178, 166)
FAR2 = (156, 164, 154)
WALL = (178, 168, 148)
WALL2 = (152, 142, 124)
EARTH = (204, 190, 162)
EARTH2 = (186, 172, 144)
GRASS = (152, 160, 116)
GRASS2 = (126, 138, 96)
GRASS3 = (176, 178, 128)
BRONZE = (140, 116, 78)
BOWL = (178, 166, 144)
CLOUD = (242, 234, 218)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def hills(im):
    """远山两重，压在天边右半。"""
    fill(im, [(300, 1030), (420, 830), (560, 740), (700, 800), (860, 720),
              (1010, 796), (1150, 736), (1328, 800), (1328, 1030)], FAR,
         amp=3.2, alpha=204)
    fill(im, [(520, 1034), (640, 890), (760, 830), (900, 880), (1040, 824),
              (1180, 884), (1328, 850), (1328, 1034)], FAR2, amp=2.8, alpha=214)
    # 一抹云，横着走
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry) in ((880, 660, 170, 34), (1080, 690, 140, 28)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=CLOUD + (168,))
    lay = lay.filter(ImageFilter.GaussianBlur(12))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    # 孤树：山脚，细干疏冠
    branch(im, [(1206, 1016), (1214, 940), (1198, 884)], 12, 4, (118, 102, 78))
    for (cx, cy, r) in ((1188, 856, 34), (1222, 872, 30), (1206, 900, 26)):
        fill(im, ell(cx, cy, r, r * 0.8, 18), (150, 162, 118), amp=2.4, alpha=222)
    return im


def city(im):
    """荒城残墙：三四个城齿，墙根被土草掩住半截。"""
    x0, x1, base = 486, 1210, 1032
    # 墙身
    fill(im, [(x0, base), (x0 + 12, 918), (x1 - 10, 906), (x1, base)], WALL,
         amp=3.0, alpha=246)
    # 墙面斑驳：几块剥落的浅斑
    for (cx, cy, rx, ry) in ((620, 980, 44, 20), (812, 968, 60, 22),
                             (1010, 976, 46, 18), (1140, 962, 34, 16)):
        fill(im, ell(cx, cy, rx, ry, 14), (200, 192, 174), amp=1.8, alpha=210)
    # 城齿：只留四截，缺的比在的多
    for (x, w) in ((500, 54), (596, 44), (700, 38), (860, 50), (1000, 42),
                   (1120, 46)):
        fill(im, [(x, 916), (x + 4, 856), (x + w - 4, 852), (x + w, 914)],
             WALL, amp=2.2, alpha=242)
        fill(im, [(x + 4, 858), (x + w - 6, 854), (x + w - 10, 872), (x + 8, 876)],
             WALL2, amp=1.8, alpha=214)
    # 墙根堆土
    fill(im, [(x0 - 20, base), (x0 + 40, 1006), (x1 - 60, 1000), (x1 + 30, 1030),
              (x1 + 10, 1062), (x0 - 20, 1060)], EARTH2, amp=2.8, alpha=236)
    # 一道裂缝
    line(im, [(700, 918), (712, 962), (704, 1004)], w=2.4, tone=WALL2, alpha=196,
         passes=1)
    # 塌下的一块墙石，躺在墙脚
    fill(im, [(1046, 1048), (1052, 1010), (1108, 1004), (1118, 1046),
              (1080, 1056)], (176, 168, 150), amp=2.2, alpha=238)
    return im


def earth(im):
    """近景土坡 + 草。"""
    top = [(0, 1052)]
    for x in range(0, W + 1, 40):
        top.append((x, 1044 + int(16 * math.sin(x / 210.0 + 0.6))))
    fill(im, top + [(W, H), (0, H)], EARTH, amp=3.0, alpha=246)
    band = [(0, 1236)]
    for x in range(0, W + 1, 44):
        band.append((x, 1228 + int(20 * math.sin(x / 260.0 + 1.0))))
    fill(im, band + [(W, H), (0, H)], EARTH2, amp=2.8, alpha=232)
    return im


def blade(im, x, y, h, ang, tone, alpha=200, wdt=3.0):
    tip = (x + math.sin(ang) * h, y - math.cos(ang) * h)
    mid = (x + math.sin(ang * 0.8) * h * 0.55 + 2, y - math.cos(ang * 0.8) * h * 0.55)
    line(im, [(x, y), mid, tip], w=wdt, tone=tone, alpha=alpha, passes=1, taper=True)


def tuft(im, x, y, h, spread=7, alpha=214, wdt=3.4):
    """一丛草：五到七片，长短不一，风往左倒。"""
    n = R.randint(4, 7)
    for _ in range(n):
        dx = R.uniform(-spread, spread)
        hh = h * R.uniform(0.6, 1.06)
        ang = R.uniform(-0.46, -0.12) + dx * 0.02
        tone = R.choice([GRASS, GRASS2, GRASS3])
        blade(im, x + dx, y, hh, ang, tone, alpha=R.randint(alpha - 40, alpha), wdt=wdt)
    return im


def grass_back(im):
    for i in range(34):
        tuft(im, 24 + i * 40 + R.uniform(-10, 10), R.uniform(1054, 1110),
             R.uniform(90, 130), alpha=190, wdt=3.0)
    return im


def grass_mid(im):
    for i in range(40):
        tuft(im, 8 + i * 34 + R.uniform(-12, 12), R.uniform(1120, 1260),
             R.uniform(110, 160), alpha=210, wdt=3.6)
    return im


def grass_front(im):
    for i in range(46):
        tuft(im, 4 + i * 30 + R.uniform(-12, 12), R.uniform(1320, 1560),
             R.uniform(120, 190), alpha=232, wdt=4.2)
    return im


def grass_over(im):
    """压在两件物上的一撮草，让它们确实半埋在草里。"""
    for (x, y, h) in ((770, 1280, 90), (838, 1290, 104), (500, 1256, 96),
                      (426, 1250, 88), (884, 1268, 78)):
        tuft(im, x, y, h, spread=6, alpha=206, wdt=3.0)
    return im


def seal_stone(im):
    """草里斜埋一方铜印：方柱，顶上一个小环钮，只露上半截。"""
    cx, cy = 812, 1268
    ang = math.radians(14)
    # 印身：一个略斜的长方，上窄下宽
    pts = [(-58, 0), (-50, -96), (52, -88), (58, 6)]
    rot = [(cx + x * math.cos(ang) - y * math.sin(ang),
            cy + x * math.sin(ang) + y * math.cos(ang)) for (x, y) in pts]
    fill(im, rot, BRONZE, amp=2.4, alpha=248)
    # 顶面：一层亮
    tp = [(-50, -96), (52, -88), (46, -112), (-44, -120)]
    rot2 = [(cx + x * math.cos(ang) - y * math.sin(ang),
             cy + x * math.sin(ang) + y * math.cos(ang)) for (x, y) in tp]
    fill(im, rot2, (166, 142, 100), amp=2.0, alpha=244)
    # 钮：一个环
    knx, kny = cx - 4, cy - 132
    kn = ell(knx, kny, 18, 12, 14)
    line(im, kn + [kn[0]], w=4.0, tone=(126, 104, 70), alpha=228, passes=2)
    # 印身边线
    line(im, [rot[2], rot[1]], w=2.2, tone=(112, 92, 62), alpha=204, passes=1)
    line(im, [rot[1], rot[0]], w=2.0, tone=(112, 92, 62), alpha=180, passes=1)
    # 埋进土里的一段：土盖上来
    fill(im, [(cx - 76, cy - 6), (cx + 76, cy - 18), (cx + 70, cy + 26),
              (cx - 70, cy + 28)], EARTH2, amp=2.4, alpha=244)
    return im


def bowl(im):
    """草丛里一只倒扣的酒碗。"""
    cx, cy = 462, 1204
    fill(im, ell(cx, cy, 60, 28, 18), BOWL, amp=2.2, alpha=246)
    # 碗底朝上的一圈
    fill(im, ell(cx, cy - 10, 26, 10, 12), (186, 174, 152), amp=1.6, alpha=228)
    r0 = ell(cx, cy, 60, 28, 18)
    line(im, r0 + [r0[0]], w=2.6, tone=(132, 120, 100), alpha=200)
    return im


def wind(im):
    """西风：几道斜线，从右往左。"""
    for k in range(5):
        y = 760 + k * 62
        line(im, [(1300 - k * 20, y), (900 - k * 40, y - 26)], w=2.0,
             tone=(210, 202, 184), alpha=120, passes=1)
    # 飘起来的几片草叶
    for (x, y, a) in ((1180, 1080, -0.9), (1090, 1146, -1.1), (1244, 1150, -0.7)):
        line(im, [(x, y), (x - 46, y - 34)], w=2.2, tone=GRASS3, alpha=170, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = wind(im)
    im = city(im)
    im = earth(im)
    im = grass_back(im)
    im = grass_mid(im)
    im = seal_stone(im)
    im = bowl(im)
    im = grass_front(im)
    im = grass_over(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "山坡羊 · 燕城述怀", "元 · 刘致", [
            "云山有意，轩裳无计，",
            "被西风吹断功名泪。",
            "去来兮，再休提！",
            "青山尽解招人醉，",
            "得失到头皆物理。",
            "得，他命里；失，咱命里。",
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
    for pts in [[(0, 1032), (1328, 1030)], [(486, 918), (1210, 906)],
                [(0, 1052), (1328, 1044)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    # 城墙轮廓：色差太弱，素描里另补一遍线
    d.line([(486, 1032), (498, 918), (1200, 906), (1210, 1032)],
           fill=PENCIL + (150,), width=2)
    for (x, w) in ((500, 54), (596, 44), (700, 38), (860, 50), (1000, 42),
                   (1120, 46)):
        d.line([(x, 916), (x + 4, 856), (x + w - 4, 852), (x + w, 914), (x, 916)],
               fill=PENCIL + (150,), width=2)
    for _ in range(24):
        x, y = R.uniform(80, 1240), R.uniform(1100, 1500)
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
    for stage, name in [("sketch", "第068课-素描.png"),
                        ("color", "第068课-上色.png"),
                        ("final", "第068课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
