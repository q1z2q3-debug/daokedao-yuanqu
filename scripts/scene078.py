# -*- coding: utf-8 -*-
"""元曲主图 078 天净沙·春闺（李致远）

一图一面目：一朵云被风吹卷成一个环，像发髻。
天：夜将深的淡青，左下一弯月牙。
中：画楼的一段阑干横过，两根立柱，双横栏。
栏上：搭一件薄罗衣，衣身垂到栏外，一只袖搭在栏上（罗衣特地春寒）。
栏下：落花懒慢——三五片花瓣在半空慢慢飘，地上几片。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261221)
SKY = (206, 210, 220)
SKY2 = (188, 194, 208)
CLOUD = (246, 246, 244)
CLOUD2 = (232, 234, 236)
MOON = (248, 242, 220)
RAIL = (150, 132, 116)
RAIL2 = (122, 106, 92)
ROBE = (240, 232, 224)
ROBE2 = (222, 212, 204)
PETAL = (228, 176, 178)
PETAL2 = (208, 148, 152)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 1000), (0, 1000)], SKY, amp=3.0, grain=0.08,
         alpha=248)
    fill(im, [(0, 980), (W, 980), (W, H), (0, H)], SKY2, amp=3.2, grain=0.08,
         alpha=246)
    return im


def moon(im):
    """璧月低悬玉弯：左下低处一弯月牙（外弧右、内弧偏右上）。"""
    cx, cy, r = 262, 776, 82
    outer, inner = [], []
    for i in range(25):
        t = -1.25 + (i / 24.0) * 2.5
        outer.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    for i in range(24, -1, -1):
        t = -1.25 + (i / 24.0) * 2.5
        inner.append((cx + 34 + (r - 12) * math.cos(t), cy - 8 + (r - 12) * math.sin(t)))
    fill(im, outer + inner, MOON, amp=2.0, alpha=250)
    # 月晕
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - r - 20, cy - r - 20, cx + r + 34, cy + r + 20],
              fill=(252, 246, 214, 66))
    lay = lay.filter(ImageFilter.GaussianBlur(26))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def cloud_ring(im):
    """粉云吹做修鬟：一朵云被风卷成一个环（一圈软团围成的环，右边拖一缕）。"""
    cx, cy = 880, 566
    for i in range(9):
        a = (i / 9.0) * 2 * math.pi + 0.3
        bx = cx + 92 * math.cos(a) * 1.24
        by = cy + 62 * math.sin(a)
        rr = 46 + 8 * ((i % 3) - 1)
        fill(im, ell(bx, by, rr, rr * 0.82, 34), CLOUD, amp=3.2, alpha=244)
    # 环心留一层淡
    fill(im, ell(cx, cy, 52, 36, 30), CLOUD2, amp=2.6, alpha=236)
    # 右拖一缕云尾（两条软带）
    for k in range(2):
        pts = []
        for i in range(18):
            t = i / 17.0
            pts.append((cx + 110 + t * 214, cy - 26 + k * 40 + 30 * math.sin(t * 2.4)))
        for i in range(18):
            t = 1 - i / 17.0
            pts.append((cx + 110 + t * 190, cy - 2 + k * 34 - 20 * math.sin(t * 2.0)))
        fill(im, pts, CLOUD2, amp=3.0, alpha=226)
    return im


def rail(im):
    """画楼一段阑干：两道细横栏、三根立柱、栏下一道挂落（三小格）。"""
    x0, x1 = 104, 712
    y = 1096
    for dy in (0, 78):
        fill(im, [(x0, y + dy), (x1, y + dy - 4), (x1, y + dy + 12), (x0, y + dy + 16)],
             RAIL, amp=2.2, alpha=248)
        line(im, [(x0, y + dy + 2), (x1, y + dy + 3)], w=1.8, tone=(104, 90, 76),
             alpha=196)
    for px in (148, 428, 678):
        fill(im, [(px - 11, y - 26), (px + 11, y - 26), (px + 11, 1204), (px - 11, 1204)],
             RAIL2, amp=2.2, alpha=246)
    for px in (288, 556):
        fill(im, [(px - 7, y + 2), (px + 7, y + 2), (px + 7, y + 76), (px - 7, y + 76)],
             RAIL2, amp=1.8, alpha=238)
    # 挂落：栏下窄格
    gy = y + 96
    gh = 74
    for (yy, w2) in ((gy, 3.4), (gy + gh, 3.4)):
        fill(im, [(x0 + 6, yy - 4), (x1 - 6, yy - 4), (x1 - 6, yy + 6), (x0 + 6, yy + 6)],
             RAIL2, amp=2.0, alpha=242)
    for k in range(5):
        gx = x0 + 30 + k * 132
        for px in (gx, gx + 62):
            fill(im, [(px - 4, gy), (px + 4, gy), (px + 4, gy + gh), (px - 4, gy + gh)],
                 RAIL2, amp=1.8, alpha=238)
        # 花格：一点曲尺纹
        line(im, [(gx + 6, gy + 20), (gx + 56, gy + 20)], w=2.0, tone=(122, 106, 90),
             alpha=220)
        line(im, [(gx + 6, gy + 52), (gx + 56, gy + 52)], w=2.0, tone=(122, 106, 90),
             alpha=220)
        line(im, [(gx + 31, gy + 8), (gx + 31, gy + 66)], w=2.4, tone=(122, 106, 90),
             alpha=230)
    # 挂落下方地面一线
    line(im, [(x0 - 10, gy + 84), (x1 + 10, gy + 82)], w=2.0, tone=(158, 152, 146),
         alpha=180)
    return im


def robe(im):
    """罗衣搭栏：衣身垂过栏下，右袖搭在栏上，一条衣带垂得更长。"""
    body = [(250, 1082), (284, 1064), (340, 1072), (362, 1092),
            (356, 1290), (392, 1420), (332, 1446), (268, 1420), (264, 1250),
            (240, 1150)]
    fill(im, body, ROBE, amp=3.0, alpha=248)
    line(im, body + [body[0]], w=2.0, tone=(188, 180, 172), alpha=170, jit=1)
    for k in range(4):
        x = 262 + k * 24
        line(im, [(x, 1096), (x + 3, 1370 - k * 14)], w=1.8, tone=(200, 190, 182),
             alpha=160)
    fill(im, [(262, 1082), (278, 1066), (300, 1074), (286, 1088)], ROBE2, amp=2.2,
         alpha=240)
    fill(im, [(300, 1074), (322, 1066), (340, 1078), (322, 1088)], ROBE2, amp=2.2,
         alpha=238)
    # 右袖搭栏，袖口垂出
    sl = [(336, 1074), (398, 1058), (452, 1070), (446, 1104), (396, 1114),
          (352, 1106)]
    fill(im, sl, ROBE, amp=2.8, alpha=246)
    fill(im, [(446, 1104), (486, 1140), (444, 1178), (412, 1136)], ROBE2, amp=2.4,
         alpha=238)
    line(im, [(338, 1076), (400, 1060), (450, 1072)], w=2.0, tone=(198, 188, 180),
         alpha=168)
    # 衣带
    band = [(300, 1080), (312, 1076), (316, 1280), (330, 1470), (312, 1478),
            (300, 1290)]
    fill(im, band, ROBE2, amp=2.2, alpha=236)
    return im


def petals(im):
    """落花懒慢：半空慢慢飘几片，地上几片。"""
    def petal(cx, cy, s, ang, tone, alpha):
        pts = []
        for i in range(9):
            t = i / 8.0 * 2 * math.pi
            rr = s * (1.0 + 0.34 * math.cos(2 * t))
            xx, yy = rr * math.cos(t), rr * 0.66 * math.sin(t)
            pts.append((cx + xx * math.cos(ang) - yy * math.sin(ang),
                        cy + xx * math.sin(ang) + yy * math.cos(ang)))
        fill(im, pts, tone, amp=1.8, alpha=alpha)

    for (x, y, s, a) in ((556, 806, 20, 0.4), (620, 918, 17, -0.6),
                         (516, 986, 19, 0.9), (654, 1058, 16, 0.2),
                         (462, 1130, 18, -0.3), (706, 1002, 15, 0.7),
                         (596, 1120, 14, -0.9)):
        petal(x, y, s, a, PETAL, 240)
    for (x, y, s, a) in ((292, 1640, 22, 0.5), (380, 1694, 19, -0.4),
                         (466, 1636, 21, 0.8), (546, 1702, 17, 0.1),
                         (636, 1658, 20, -0.7), (712, 1712, 16, 0.3)):
        petal(x, y, s, a, PETAL2, 232)
    return im


def wind_lines(im):
    for k in range(4):
        y = 700 + k * 90
        line(im, [(300 + k * 20, y), (720 + k * 10, y - 10)], w=1.6,
             tone=(198, 202, 212), alpha=90, passes=1, jit=2)
    return im


def scene(im, final=False):
    im = bg(im)
    im = cloud_ring(im)
    im = moon(im)
    im = wind_lines(im)
    im = rail(im)
    im = robe(im)
    im = petals(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "天净沙 · 春闺", "元 · 李致远", [
            "画楼徙倚阑干，",
            "粉云吹做修鬟，",
            "璧月低悬玉弯。",
            "落花懒慢，",
            "罗衣特地春寒。",
        ], title_xy=(70, 112), ink=(40, 42, 48), sub=(80, 86, 96),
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
    ink = Image.new("RGB", (W, H), (220, 220, 218))
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.9)))
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(96, 1104), (716, 1100)], fill=(60, 64, 70, 190), width=2)
    d.line([(96, 1188), (716, 1184)], fill=(60, 64, 70, 180), width=2)
    for x in (140, 430, 686):
        d.line([(x, 1072), (x, 1176)], fill=(60, 64, 70, 170), width=2)
    d.line([(250, 1092), (240, 1500)], fill=(60, 64, 70, 160), width=2)
    d.line([(352, 1100), (330, 1512)], fill=(60, 64, 70, 160), width=2)
    d.arc([176, 706, 324, 854], 40, 320, fill=(60, 64, 70, 150), width=2)
    d.arc([806, 486, 954, 634], 0, 350, fill=(60, 64, 70, 140), width=2)
    for _ in range(8):
        x, y = R.uniform(60, 1260), R.uniform(1250, 1740)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(126, 132, 140), alpha=60,
             passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第078课-素描.png"),
                        ("color", "第078课-上色.png"),
                        ("final", "第078课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
