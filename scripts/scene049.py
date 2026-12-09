# -*- coding: utf-8 -*-
"""元曲主图 049 山坡羊·燕子（赵善庆）

一图一面目：一条乌衣巷。两面高墙夹出一条窄路，夕阳斜着从右后照进来，
把墙影长长地压在路面上（「巷陌乌衣夕照斜」）。巷口尽头一座旧门楼，
朱漆剥落、门钉剩几颗、门额空白（「春风堂上寻王谢」——堂还在，人不在）。
门楼檐下一排旧燕巢，两只燕蹲在檐口；天上三四只燕正飞着
（「来也春社，去也秋社」）。画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260601)
SKY = (242, 222, 190)
SUN = (238, 176, 118)
WALL = (198, 184, 158)
WALL2 = (166, 152, 126)
WALL3 = (134, 120, 96)
WALL_L = (222, 208, 178)
LANE = (206, 190, 162)
LANE2 = (168, 152, 126)
SHADOW = (150, 136, 112)
GATE = (146, 116, 88)
GATE2 = (110, 84, 62)
TILE = (120, 108, 92)
TILE2 = (90, 80, 68)
SWALLOW = (54, 50, 46)
NEST = (150, 128, 96)
GY = 1300


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    # 斜阳：右下角一大团暖光
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([560, 200, 1660, 1240], fill=(SUN[0], SUN[1], SUN[2], 58))
    layer = layer.filter(ImageFilter.GaussianBlur(96))
    im = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")
    return im


def lane(im):
    """路面：一条从下往上收窄的窄巷。"""
    fill(im, [(300, H), (1028, H), (852, 1188), (596, 1188)], LANE, amp=2.8,
         grain=0.12, alpha=246)
    line(im, [(300, H), (596, 1188)], w=2.8, tone=LANE2, alpha=190)
    line(im, [(1028, H), (852, 1188)], w=2.8, tone=LANE2, alpha=190)
    # 石板缝：几条横线，越远越密
    for k in range(7):
        t = k / 7
        yy = 1320 + t * (H - 1320) * 0.92
        half = 116 + t * 348
        line(im, [(632 - half, yy), (992 + half * 0.9, yy - 6)], w=2.0,
             tone=LANE2, alpha=150, passes=1)
    return im


def left_wall(im):
    """左墙：白墙、青砖裙、瓦檐压顶，墙面大片受光。"""
    wall = [(0, 1020), (596, 1150), (302, H), (0, H)]
    fill(im, wall, WALL, amp=3.0, grain=0.12, alpha=248)
    # 墙面亮部
    fill(im, [(0, 1042), (300, 1124), (170, 1500), (0, 1500)], WALL_L, amp=2.6,
         alpha=200)
    # 砖裙
    fill(im, [(0, 1410), (470, 1490), (240, H), (0, H)], WALL2, amp=2.6, alpha=240)
    for k in range(6):
        yy = 1444 + k * 52
        line(im, [(0, yy), (470 - k * 40, yy + 20)], w=1.8, tone=WALL3, alpha=140,
             passes=1)
    # 瓦檐
    line(im, [(0, 1012), (300, 1078), (596, 1140)], w=17, tone=TILE, alpha=236)
    line(im, [(0, 1032), (300, 1098), (596, 1160)], w=6, tone=TILE2, alpha=200)
    for k in range(14):
        x0 = k * 44
        line(im, [(x0, 1032 + k * 8.4), (x0 + 38, 1040 + k * 8.4)], w=3.0,
             tone=TILE2, alpha=170, passes=1)
    return im


def right_wall(im):
    """右墙：背光，暗一档；墙上留一个空窗洞。"""
    wall = [(1328, 1018), (852, 1150), (1030, H), (1328, H)]
    fill(im, wall, WALL2, amp=3.0, grain=0.12, alpha=248)
    line(im, [(1328, 1010), (852, 1142)], w=17, tone=TILE, alpha=230)
    line(im, [(1328, 1030), (852, 1162)], w=6, tone=TILE2, alpha=196)
    # 空窗洞：长方，里头发黑
    wx, wy = 1040, 1360
    fill(im, [(wx - 62, wy), (wx + 62, wy), (wx + 56, wy - 96), (wx - 56, wy - 96)],
         (104, 92, 74), amp=2.4, alpha=240)
    line(im, [(wx - 62, wy), (wx - 56, wy - 96), (wx + 56, wy - 96), (wx + 62, wy),
              (wx - 62, wy)], w=2.8, tone=(84, 74, 58), alpha=200)
    return im


def gate(im):
    """巷口的旧门楼：瓦顶、空门额、两扇斑驳朱门，门脚落在巷子里。"""
    x0, x1 = 556, 892
    top = 1050          # 门额上缘
    base = 1366         # 门脚
    # 瓦顶
    # 双坡瓦顶
    fill(im, [(x0 - 62, top - 24), (x0 - 34, top - 92), (x1 + 34, top - 92),
              (x1 + 62, top - 24), (x1 + 62, top - 6), (x0 - 62, top - 6)],
         TILE, amp=2.6, alpha=246)
    fill(im, [(x0 - 26, top - 88), (x1 + 26, top - 88), (x1 + 30, top - 40),
              (x0 - 30, top - 40)], (138, 126, 108), amp=2.2, alpha=238)
    # 屋脊压顶
    fill(im, [(x0 - 30, top - 100), (x1 + 30, top - 100), (x1 + 30, top - 88),
              (x0 - 30, top - 88)], (104, 94, 80), amp=1.8, alpha=240)
    for k in range(11):
        xx = x0 - 52 + k * 38
        line(im, [(xx, top - 26), (xx + 10, top - 84)], w=2.2, tone=TILE2, alpha=150,
             passes=1)
    # 门墙
    fill(im, [(x0, base), (x1, base), (x1, top), (x0, top)], GATE, amp=2.8, alpha=246)
    # 门额：空着，只有一圈线脚
    fill(im, [(x0 + 8, top + 44), (x1 - 8, top + 44), (x1 - 8, top + 4),
              (x0 + 8, top + 4)], (124, 96, 70), amp=2.2, alpha=240)
    line(im, [(x0 + 8, top + 4), (x1 - 8, top + 4), (x1 - 8, top + 44),
              (x0 + 8, top + 44), (x0 + 8, top + 4)], w=2.0, tone=GATE2, alpha=180)
    # 两扇门
    half = (x1 - x0) // 2
    for sx in (x0 + 6, x0 + half + 2):
        wdt = half - 10
        fill(im, [(sx, base), (sx + wdt, base), (sx + wdt, top + 54),
                  (sx, top + 54)], (128, 96, 68), amp=2.4, alpha=244)
        line(im, [(sx, base), (sx, top + 54)], w=2.6, tone=GATE2, alpha=190)
        line(im, [(sx + wdt, base), (sx + wdt, top + 54)], w=2.6, tone=GATE2,
             alpha=190)
        # 剥落的漆：几块浅斑
        for _ in range(5):
            px = sx + R.uniform(8, wdt - 10)
            py = top + 80 + R.uniform(0, base - top - 110)
            fill(im, ell(px, py, R.uniform(5, 13), R.uniform(4, 9), 10),
                 (166, 140, 106), amp=1.6, alpha=190)
        # 门钉：三行三列，缺两颗
        for r in range(3):
            for c in range(3):
                if (r, c) in ((1, 1), (2, 2)):
                    continue
                px = sx + 26 + c * 44
                py = top + 96 + r * 78
                fill(im, ell(px, py, 8, 8, 10), (190, 172, 128), amp=1.4, alpha=228)
    line(im, [(x0 + half, base), (x0 + half, top + 54)], w=3.0, tone=GATE2, alpha=210)
    # 门槛与台阶
    fill(im, [(x0 - 6, base), (x1 + 6, base), (x1 + 6, base + 26), (x0 - 6, base + 26)],
         (118, 96, 72), amp=2.2, alpha=240)
    for k in range(2):
        fill(im, [(x0 - 22 - k * 16, base + 26 + k * 20),
                  (x1 + 22 + k * 16, base + 26 + k * 20),
                  (x1 + 26 + k * 16, base + 46 + k * 20),
                  (x0 - 26 - k * 16, base + 46 + k * 20)], (184, 172, 146),
             amp=2.2, alpha=238)
    return im


def eaves(im):
    """门楼檐口的瓦与旧燕巢。"""
    line(im, [(560, 934), (724, 900), (888, 934)], w=13, tone=TILE, alpha=232)
    line(im, [(560, 952), (724, 918), (888, 952)], w=5, tone=TILE2, alpha=190)
    for cx in (662, 790):
        fill(im, ell(cx, 962, 30, 13, 14), NEST, amp=2.2, alpha=242)
        line(im, ell(cx, 962, 30, 13, 14) + [ell(cx, 962, 30, 13, 14)[0]], w=2.2,
             tone=(112, 94, 70), alpha=180)
        line(im, [(cx - 14, 954), (cx + 12, 972)], w=1.8, tone=(112, 94, 70),
             alpha=160, passes=1)
    return im


def swallow(im, cx, cy, s=1.0, flip=1):
    """一只燕：身一弧、尾两叉、翅两片。"""
    ax = 26 * s * flip
    fill(im, ell(cx, cy, 14 * s, 8 * s, 12), SWALLOW, amp=1.6, alpha=240)
    # 尾
    line(im, [(cx - ax, cy + 2), (cx - ax * 1.9, cy + 8 * s)], w=3.0 * s,
         tone=SWALLOW, alpha=230, passes=1)
    line(im, [(cx - ax, cy - 2), (cx - ax * 1.7, cy - 10 * s)], w=2.6 * s,
         tone=SWALLOW, alpha=220, passes=1)
    # 翅
    line(im, [(cx + 2, cy - 4), (cx + ax * 1.2, cy - 22 * s)], w=4.0 * s,
         tone=SWALLOW, alpha=236, passes=1)
    line(im, [(cx - 4, cy + 2), (cx - ax * 0.8, cy + 20 * s)], w=3.4 * s,
         tone=SWALLOW, alpha=226, passes=1)
    # 头
    fill(im, ell(cx + ax * 0.5, cy - 4 * s, 6 * s, 5 * s, 8), SWALLOW, amp=1.2,
         alpha=240)
    return im


def swallows(im):
    # 檐口两只蹲着
    # 天上四只
    for (cx, cy, sv, fl) in ((372, 676, 1.7, 1), (286, 812, 1.4, -1),
                             (1006, 604, 1.6, -1), (1136, 862, 1.3, 1)):
        swallow(im, cx, cy, sv, fl)
    return im


def shadow(im):
    """墙影：一道长条斜压在路面上。"""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.polygon([(592, 1190), (852, 1186), (1028, H), (700, H)],
              fill=(SHADOW[0], SHADOW[1], SHADOW[2], 118))
    layer = layer.filter(ImageFilter.GaussianBlur(10))
    return Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")


def scene(im, final=False):
    im = bg(im)
    im = lane(im)
    im = left_wall(im)
    im = right_wall(im)
    im = gate(im)
    im = shadow(im)
    im = swallows(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "山坡羊 · 燕子", "元 · 赵善庆", [
            "来时春社，去时秋社，",
            "年年来去搬寒热。",
            "语喃喃，忙劫劫，",
            "春风堂上寻王谢，巷陌乌衣夕照斜。",
            "兴，多见些；亡，都尽说。",
        ], title_xy=(74, 116), ink=(46, 44, 38), sub=(94, 90, 82),
           rule=(190, 158, 92))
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
    for pts in [[(300, H), (596, 1188), (852, 1188), (1028, H)],
                [(0, 1310), (596, 1310)], [(852, 1310), (1328, 1310)]]:
        d.line(pts, fill=PENCIL + (30,), width=1)
    for _ in range(36):
        x, y = R.uniform(360, 1000), R.uniform(1340, 1740)
        line(im, [(x, y), (x + 30, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=68, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第049课-素描.png"),
                        ("color", "第049课-上色.png"),
                        ("final", "第049课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
