# -*- coding: utf-8 -*-
"""元曲主图 069 折桂令·题金山寺（赵禹圭）

一图一面目：江心一山一寺，一半被烟遮，一半被云埋。
横看：上半天，中间一座石山从水里起来，山上两层楼台、山腰一处小亭；
山下江面宽阔，山影倒在水里；左侧一片浓云吞掉山的左半，右侧一条薄烟横过山腰；
前景右下角一块小礁石，石上一只倾倒的酒盏，酒液直落进江里。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261212)
SKY = (228, 230, 222)
SKY2 = (214, 220, 214)
WATER = (178, 194, 192)
WATER2 = (156, 176, 176)
ROCK = (198, 184, 160)
ROCK2 = (176, 160, 136)
ROCK3 = (150, 134, 110)
ROOF = (146, 94, 72)
WALLW = (226, 220, 204)
MIST = (242, 240, 230)
WINE = (206, 176, 132)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 760), (0, 760)], SKY, amp=3.0, grain=0.09,
         alpha=252)
    fill(im, [(0, 470), (W, 470), (W, 770), (0, 770)], SKY2, amp=2.6, alpha=232)
    return im


def river(im):
    """长江：水面宽阔，横到画外。"""
    fill(im, [(0, 760), (W, 760), (W, H), (0, H)], WATER, amp=2.8, alpha=246)
    fill(im, [(0, 1130), (W, 1100), (W, H), (0, H)], WATER2, amp=2.6, alpha=236)
    # 水纹：长横线，越下越疏
    for k in range(14):
        y = 800 + k * 56
        line(im, [(40 + (k % 3) * 60, y), (1288 - (k % 4) * 50, y + 6)], w=2.0,
             tone=(216, 226, 222), alpha=118, passes=1)
    return im


def temple(im):
    """山上的楼台：两层檐、两处小亭；山顶一座小塔。"""
    def eave(x0, x1, y, tall=0):
        # 檐：一条向两端挑起的曲线
        pts = []
        for i in range(13):
            t = i / 12.0
            x = x0 + (x1 - x0) * t
            yy = y - 10 * math.sin(math.pi * t) + (6 if (t < .1 or t > .9) else 0)
            pts.append((x, yy))
        line(im, pts + [(x1 + 10, y + 12), (x0 - 10, y + 12)], w=3.4, tone=ROOF,
             alpha=238, passes=2)
        fill(im, pts + [(x1 + 8, y + 16), (x0 - 8, y + 16)], ROOF, amp=2.2,
             alpha=236)
        # 檐下白墙
        fill(im, [(x0 + 8, y + 16), (x1 - 8, y + 16), (x1 - 8, y + 16 + tall),
                  (x0 + 8, y + 16 + tall)], WALLW, amp=2.2, alpha=240)
        # 窗：两扇
        wc = (x0 + x1) / 2
        for dx in (-26, 26):
            fill(im, [(wc + dx - 12, y + 26), (wc + dx + 12, y + 26),
                      (wc + dx + 12, y + 16 + tall - 8), (wc + dx - 12, y + 16 + tall - 8)],
                 (120, 108, 92), amp=1.8, alpha=210)

    # 山顶小塔：细身、三层檐、尖顶
    fill(im, [(786, 446), (788, 348), (810, 348), (812, 446)], (234, 228, 212),
         amp=2.0, alpha=242)
    for k in range(3):
        y = 372 + k * 26
        fill(im, [(776, y - 8), (822, y - 8), (824, y + 2), (774, y + 2)], ROOF,
             amp=1.6, alpha=232)
    fill(im, [(770, 406), (828, 406), (830, 414), (768, 414)], ROOF, amp=1.4,
         alpha=228)
    fill(im, [(792, 322), (804, 322), (800, 348), (796, 348)], ROOF, amp=1.4,
         alpha=234)
    # 崖上一处台：两层檐，压在右侧石面上
    eave(846, 1010, 512, tall=76)
    eave(878, 976, 448, tall=52)
    # 山腰小亭
    eave(906, 986, 664, tall=44)
    fill(im, [(938, 704), (942, 780), (950, 780), (952, 704)], (128, 112, 92),
         amp=1.8, alpha=226)
    return im


def mountain(im):
    """江心石山：两峰，崖面两三级，山脚入水。"""
    fill(im, [(356, 900), (372, 800), (386, 700), (402, 600), (432, 520),
              (500, 452), (600, 404), (668, 376), (716, 402), (756, 452), (800, 430),
              (852, 470), (900, 556), (948, 660), (996, 780), (1040, 900)],
         ROCK, amp=3.2, alpha=244)
    # 右峰：一条亮脊
    fill(im, [(756, 452), (800, 430), (852, 470), (900, 556), (860, 560),
              (820, 484), (780, 462)], (212, 198, 172), amp=2.0, alpha=214)
    # 右崖面：一层暗
    fill(im, [(852, 470), (900, 556), (948, 660), (996, 780), (1040, 900),
              (952, 900), (904, 764), (866, 650), (828, 540)], ROCK2, amp=2.6,
         alpha=224)
    # 崖面竖纹：几道
    for x in (600, 660, 720, 800, 880, 940):
        top = 420 + abs(x - 700) * 0.35
        line(im, [(x, top + 40), (x + 6, 700 + R.uniform(-30, 30))], w=2.0,
             tone=ROCK3, alpha=142, passes=1)
    # 层理：三道横折
    layers = [([(400, 796), (500, 782), (620, 794), (760, 786), (900, 796),
                (1000, 790)], 150),
              ([(444, 690), (560, 676), (700, 690), (860, 682), (960, 692)], 136),
              ([(500, 590), (620, 580), (760, 592), (860, 586)], 122)]
    for pts, a in layers:
        line(im, pts, w=2.2, tone=ROCK3, alpha=a, passes=1)
    # 苔点
    for _ in range(18):
        x = R.uniform(420, 1000); y = R.uniform(680, 890)
        fill(im, ell(x, y, R.uniform(4, 10), R.uniform(3, 7), 10),
             (146, 156, 122), amp=1.4, alpha=178)
    return im


def reflection(im):
    """山水相辉：山影倒落江中。"""
    fill(im, [(420, 900), (470, 1010), (520, 1104), (560, 1176), (614, 1220),
              (690, 1244), (762, 1252), (830, 1232), (884, 1184), (920, 1128),
              (966, 1060), (1000, 900)], (172, 188, 186), amp=3.4, alpha=214)
    for k in range(5):
        y = 940 + k * 52
        line(im, [(430, y), (990, y + 8)], w=2.2, tone=(196, 208, 204), alpha=130,
             passes=1)
    return im


def mist(im):
    """一半烟遮，一半云埋：左一大团云吞掉山左半，右边一条长烟横过。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cx, cy, rx, ry, a) in ((520, 600, 190, 120, 226), (420, 520, 160, 104, 214),
                                (600, 540, 176, 110, 220), (470, 690, 180, 96, 210),
                                (640, 660, 150, 88, 200), (330, 640, 130, 90, 196)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=MIST + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(24))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    # 右边一条薄烟：横长，淡，压在水线上
    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(lay2)
    for (cx, cy, rx, ry, a) in ((1080, 800, 260, 34, 176), (1240, 790, 200, 30, 168),
                                (960, 826, 180, 26, 150)):
        d2.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=MIST + (a,))
    lay2 = lay2.filter(ImageFilter.GaussianBlur(16))
    im = Image.alpha_composite(im.convert("RGBA"), lay2).convert("RGB")
    return im


def rock_wine(im):
    """前景：一块小礁石，石上一只倾倒的酒盏，酒液落江。"""
    cx, cy = 1122, 1320
    fill(im, [(cx - 120, cy + 56), (cx - 92, cy - 16), (cx - 30, cy - 52),
              (cx + 58, cy - 40), (cx + 104, cy + 6), (cx + 108, cy + 58)],
         ROCK2, amp=2.6, alpha=244)
    fill(im, [(cx - 60, cy - 18), (cx - 20, cy - 38), (cx + 34, cy - 30),
              (cx + 40, cy - 6), (cx - 56, cy + 4)], (168, 152, 128), amp=2.0,
         alpha=232)
    # 酒坛：横倒在石上，坛口朝江
    bx, by = cx + 4, cy - 66
    fill(im, ell(bx - 26, by - 22, 54, 44, 20), (186, 156, 118), amp=2.4, alpha=246)
    fill(im, ell(bx - 26, by - 30, 54, 34, 20), (204, 176, 138), amp=2.2, alpha=238)
    # 坛颈与口：朝右下
    neck = [(bx + 18, by - 46), (bx + 44, by - 30), (bx + 56, by - 4),
            (bx + 30, by - 4)]
    fill(im, neck, (196, 168, 128), amp=2.0, alpha=244)
    mth = ell(bx + 52, by - 4, 12, 20, 14)
    line(im, mth + [mth[0]], w=3.0, tone=(150, 126, 92), alpha=210, passes=1)
    # 坛身一道绳纹
    line(im, [(bx - 62, by - 26), (bx + 4, by - 44)], w=2.6, tone=(158, 130, 96),
         alpha=186, passes=1)
    # 酒液：一道细线落进江里，江面一小片深
    line(im, [(bx + 60, by + 2), (bx + 80, by + 22), (bx + 88, by + 26)],
         w=3.6, tone=WINE, alpha=206, passes=1)
    line(im, [(bx + 86, by + 28), (bx + 92, cy + 40), (bx + 94, cy + 58)],
         w=4.0, tone=WINE, alpha=196, passes=1)
    fill(im, ell(cx + 86, cy + 56, 64, 18, 16), (192, 176, 138), amp=1.8,
         alpha=196)
    return im


def scene(im, final=False):
    im = bg(im)
    im = river(im)
    im = mountain(im)
    im = temple(im)
    im = reflection(im)
    im = rock_wine(im)
    im = mist(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "折桂令 · 题金山寺", "元 · 赵禹圭", [
            "长江浩浩西来，",
            "水面云山，山上楼台。",
            "山水相辉，楼台相映，",
            "天地安排。",
            "诗句就云山动色，",
            "酒杯倾天地忘怀。",
            "醉眼睁开，遥望蓬莱：",
            "一半烟遮，一半云埋。",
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
    # 山与倒影的轮廓，色差弱处补线
    d.line([(420, 900), (470, 760), (520, 640), (560, 520), (614, 440),
            (690, 400), (762, 380), (830, 412), (884, 500), (920, 600),
            (966, 720), (1000, 900)], fill=PENCIL + (140,), width=2)
    d.line([(0, 760), (1328, 760)], fill=PENCIL + (120,), width=2)
    for pts in [[(60, 900), (1328, 900)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(24):
        x, y = R.uniform(60, 1260), R.uniform(980, 1500)
        line(im, [(x, y), (x + 26, y + 3)], w=1.4, tone=(118, 124, 138),
             alpha=52, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第069课-素描.png"),
                        ("color", "第069课-上色.png"),
                        ("final", "第069课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
