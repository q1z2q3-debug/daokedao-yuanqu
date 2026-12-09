# -*- coding: utf-8 -*-
"""元曲主图 011 大德歌·冬（关汉卿）

一图一面目：雪把门压住了，人在栏杆边只给一个背影。
左面一重门楼、一条回廊栏杆、右边一株压雪的江梅、远处江上一点村灯。
色只添一味梅红，其余雪白、灰青、纸黄。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261111)

SKY = (226, 226, 212)
SNOW = (240, 238, 224)
SNOW_D = (216, 216, 204)
WOOD = (128, 106, 78)
WOOD_D = (100, 82, 60)
ROOF = (86, 84, 80)
GIRL = (86, 96, 100)
GIRL_D = (66, 74, 78)
MEI = (176, 92, 84)
FAR = (206, 212, 208)


def sky(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.4, grain=0.12, alpha=248)
    # 江：一条横带，远、白
    fill(im, [(0, 872), (W, 866), (W, 1000), (0, 1006)], FAR, amp=4, grain=0.1, alpha=235)
    line(im, [(0, 872), (W, 866)], w=2.2, tone=(186, 194, 192), alpha=150)
    # 江上村：三点屋、一盏灯
    for x, w, h in [(836, 54, 32), (896, 40, 26), (774, 46, 28)]:
        fill(im, [(x, 930), (x + w, 930), (x + w, 930 - h), (x, 930 - h)],
             (150, 156, 154), amp=2, alpha=230)
        fill(im, [(x - 10, 930 - h), (x + w + 10, 930 - h), (x + w / 2, 930 - h - 26)],
             ROOF, amp=1.6, alpha=238)
        line(im, [(x - 10, 930 - h), (x + w + 10, 930 - h)], w=2.0, tone=(120, 126, 124),
             alpha=180)
    fill(im, ell(898, 912, 5, 5, 10), (232, 186, 108), amp=1, alpha=245)
    # 雪地
    fill(im, [(0, 992), (W, 986), (W, H), (0, H)], SNOW, amp=3.6, grain=0.12, alpha=246)
    fill(im, [(0, 992), (520, 998), (700, 1042), (0, 1052)],
         SNOW_D, amp=3, alpha=150)
    return im


def gate(im):
    """一重门楼：屋檐压雪，两扇门合着，门槛下堆着雪。"""
    x0, x1, base = 120, 586, 1210
    # 门柱
    for x in (x0, x1 - 26):
        fill(im, [(x, base), (x + 26, base), (x + 26, base - 380), (x, base - 380)],
             WOOD, amp=2, grain=0.12, alpha=250)
    # 门扇
    dw = ((x1 - 26) - (x0 + 26)) / 2.0
    for k in range(2):
        x = x0 + 26 + k * dw
        fill(im, [(x, base - 14), (x + dw, base - 14), (x + dw, base - 348), (x, base - 348)],
             (150, 122, 86), amp=2.2, grain=0.13, alpha=248)
        line(im, [(x + dw, base - 14), (x + dw, base - 348)], w=2.0, tone=(112, 88, 62),
             alpha=200)
    line(im, [(x0 + 26, base - 14), (x0 + 26 + 320, base - 14)], w=2.6, tone=(108, 86, 62))
    for k in range(3):
        y = base - 80 - k * 92
        line(im, [(x0 + 30, y), (x1 - 30, y - 2)], w=2.2, tone=(120, 96, 70), alpha=160, passes=1)
    # 门环
    for x in (x0 + 108, x0 + 108 + 160):
        ring(im, x, base - 190, 17, w=3.4, tone=(178, 146, 92), alpha=225)
    # 檐：斜坡压雪
    fill(im, [(x0 - 40, base - 380), (x1 + 30, base - 380), (x1 + 70, base - 436),
              (x0 - 80, base - 436)], ROOF, amp=2, grain=0.1, alpha=246)
    fill(im, [(x0 - 84, base - 436), (x1 + 74, base - 436), (x1 + 46, base - 462),
              (x0 - 60, base - 462)], SNOW, amp=2.4, grain=0.12, alpha=250)
    for k in range(14):
        x = x0 - 70 + k * 40
        line(im, [(x, base - 462), (x + R.uniform(-4, 4), base - 440)],
             w=2.2, tone=SNOW_D, alpha=170, passes=1)
    # 门槛一条木，压着雪
    fill(im, [(x0 + 10, base - 26), (x1 - 10, base - 26), (x1 - 10, base - 4),
              (x0 + 10, base - 4)], (128, 104, 74), amp=1.8, alpha=250)
    for k in range(3):
        for j in range(9):
            fill(im, ell(x0 + 46 + j * 44, base - 200 + k * 62, 4, 4, 8),
                 (108, 84, 58), amp=1, alpha=230)
    # 门槛雪
    fill(im, [(x0 - 10, base), (x1 + 10, base), (x1 + 26, base + 46), (x0 - 26, base + 46)],
         SNOW, amp=2.8, grain=0.12, alpha=250)
    fill(im, [(x0 - 60, base + 10), (x0 + 4, base - 30), (x0 + 10, base + 40)],
         SNOW, amp=2.2, alpha=230)
    fill(im, [(x1 - 4, base - 30), (x1 + 60, base + 10), (x1 - 10, base + 40)],
         SNOW, amp=2.2, alpha=230)
    return im


def rail(im):
    """回廊栏杆：一道斜下去的扶手，几根望柱，柱头都顶着雪。"""
    p0, p1 = (596, 1130), (1218, 1052)
    line(im, [p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + 4), p1],
         w=11, tone=WOOD, alpha=245)
    for k in range(8):
        t = k / 7.0
        x = p0[0] + t * (p1[0] - p0[0])
        y = p0[1] + t * (p1[1] - p0[1])
        fill(im, [(x - 7, y), (x + 7, y), (x + 7, y + 146 - t * 8), (x - 7, y + 146 - t * 8)],
             WOOD_D, amp=1.6, alpha=245)
        fill(im, ell(x, y - 10, 13, 8, 14), SNOW, amp=1.6, alpha=250)
        line(im, ell(x, y - 10, 13, 8, 14) + [(x + 13, y - 10)], w=1.6, tone=SNOW_D, alpha=170)
    # 下横枋
    line(im, [(p0[0], 1130 + 122), (p1[0], 1052 + 114)], w=7, tone=WOOD, alpha=220)
    # 台阶下的雪堆
    fill(im, [(560, 1230), (1240, 1196), (1256, 1258), (540, 1284)],
         SNOW, amp=3, grain=0.12, alpha=246)
    return im


def girl(im):
    """凭阑人：只有背影——发髻、披风、倚着栏杆的一只手。"""
    cx, base = 902, 1128
    h = 302
    # 披风：一片下宽上窄的形
    fill(im, [(cx - 46, base), (cx + 46, base), (cx + 34, base - 140),
              (cx + 26, base - h + 46), (cx - 26, base - h + 46),
              (cx - 34, base - 140)], GIRL, amp=2.4, grain=0.13, alpha=250)
    line(im, [(cx - 46, base), (cx - 34, base - 140), (cx - 26, base - h + 46)],
         w=2.0, tone=GIRL_D, alpha=200)
    line(im, [(cx + 46, base), (cx + 34, base - 140), (cx + 26, base - h + 46)],
         w=2.0, tone=GIRL_D, alpha=200)
    # 肩上一道雪
    line(im, [(cx - 26, base - h + 50), (cx - 8, base - h + 46), (cx + 26, base - h + 50)],
         w=4.0, tone=SNOW, alpha=250)
    # 发髻：两个圆
    fill(im, ell(cx, base - h + 16, 22, 20, 16), (58, 52, 46), amp=1.6, alpha=250)
    fill(im, ell(cx - 12, base - h - 6, 11, 10, 12), (48, 44, 40), amp=1.2, alpha=248)
    fill(im, ell(cx + 12, base - h - 6, 11, 10, 12), (48, 44, 40), amp=1.2, alpha=248)
    line(im, [(cx - 20, base - h + 10), (cx - 26, base - h + 46)], w=2.0,
         tone=(70, 62, 54), alpha=200, passes=1)
    # 手：搭在栏杆上
    fill(im, ell(cx + 70, 1102, 14, 9, 14), (196, 172, 148), amp=1.4, alpha=245)
    line(im, [(cx + 50, 1110), (cx + 70, 1102)], w=7, tone=GIRL, alpha=240)
    # 脚下一小片被踩实的雪
    fill(im, ell(cx, base + 8, 54, 12, 16), (226, 226, 212), amp=2, alpha=210)
    return im


def mei(im):
    """江梅：一株老枝从右下斜进来，压着雪，开几朵红。"""
    trunk = [(1330, 1700), (1252, 1540), (1208, 1380), (1156, 1200), (1120, 1020), (1130, 890)]
    branch(im, trunk, 34, 9, (92, 82, 68), steps=26)
    # 侧枝：四条，长短不一
    tips = []
    for (bx, by), (ex, ey) in [((1240, 1490), (1120, 1560)),
                               ((1196, 1330), (1046, 1396)),
                               ((1150, 1160), (1012, 1196)),
                               ((1118, 1000), (1016, 1030))]:
        line(im, [(bx, by), ((bx + ex) / 2, (by + ey) / 2 - 14), (ex, ey)],
             w=7, tone=(92, 82, 68), passes=1)
        tips.append((ex, ey))
    for k in range(4):
        t = .28 + k * .17
        x = 1330 + t * (1130 - 1330); y = 1700 + t * (890 - 1700)
        line(im, [(x, y), (x - R.uniform(30, 60), y + R.uniform(10, 40))], w=3.0,
             tone=(96, 86, 70), passes=1)
        tips.append((x - 40, y + 20))
    for k in range(10):
        t = k / 9.0
        x = 1330 + t * (1130 - 1330); y = 1700 + t * (890 - 1700)
        line(im, [(x, y), (x - 10, y - R.uniform(16, 34))], w=2.0,
             tone=(74, 66, 56), alpha=120, passes=1)
    # 枝上压雪：一条白线顺主干
    line(im, [(p[0] - 8, p[1]) for p in trunk], w=6, tone=SNOW, alpha=210)
    # 梅花：开在枝梢，一朵五瓣
    spots = [(1130, 890)] + tips + [(1088, 1120), (1210, 1430)]
    for x, y in spots:
        for k in range(5):
            a = k * 2 * math.pi / 5 + .35
            fill(im, ell(x + 15 * math.cos(a), y + 12 * math.sin(a), 9.5, 8, 10),
                 MEI, amp=1.4, alpha=246)
        fill(im, ell(x, y, 5, 5, 8), (234, 198, 122), amp=1, alpha=240)
    return im


def snow(im):
    for _ in range(120):
        x, y = R.uniform(-20, W + 20), R.uniform(-10, H)
        r = R.uniform(2, 6)
        fill(im, ell(x, y, r, r, 8), (250, 250, 240), amp=1, alpha=R.randint(150, 235))
    for _ in range(10):
        x, y = R.uniform(60, 1260), R.uniform(1300, 1720)
        fill(im, ell(x, y, R.uniform(20, 46), R.uniform(8, 14), 14), (246, 244, 230),
             amp=2, alpha=210)
    return im


def scene(im, final=False):
    im = sky(im)
    im = gate(im)
    im = mei(im)
    im = girl(im)
    im = rail(im)
    im = snow(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (244, 240, 226))
    return Image.composite(im, ink, mask)


def paper_tooth(im):
    n = Image.effect_noise((W, H), 10)
    return ImageChops.add(im, Image.merge("RGB", [n.point(lambda v: int(v * 0.022))] * 3))


def sketch_from(im):
    mask = edge_mask(scene(paper()))
    md = ImageDraw.Draw(mask)
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    im = Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                         mask.point(lambda v: int(v * 0.82)))
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(470, 1300), (1160, 1216)], fill=PENCIL + (45,), width=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "大德歌 · 冬", "元 · 关汉卿", [
            "雪纷纷，掩重门，",
            "不由人不断魂。",
            "瘦损江梅韵，",
            "那里是清江江上村？",
            "香闺里冷落谁瞅问？",
            "好一个憔悴的凭阑人。",
        ], title_xy=(92, 150), ink=(52, 54, 52), sub=(96, 100, 96),
           rule=(176, 92, 84))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第011课-素描.png"),
                        ("color", "第011课-上色.png"),
                        ("final", "第011课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
