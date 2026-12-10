# -*- coding: utf-8 -*-
"""元曲主图 079 折桂令·九日（张可久）

一图一面目：案上一顶乌纱帽，帽翅歪着。
天：淡橘灰的暮色，右上一道斜阳横带。
上：一行归雁横过（归雁横秋），右上远处几点寒鸦。
中：青山两重，压在右边。
案：石案一张，案上乌纱帽（斜搁、两翅）、三只金杯（错落，两只倒了）、
    案右斜倚一面琵琶。
前景：菊丛三簇（明日黄花），几道西风线。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261222)
SKY = (216, 210, 200)
SKY2 = (198, 190, 178)
HILL = (128, 148, 146)
HILL2 = (104, 124, 124)
STONE = (162, 152, 138)
STONE2 = (138, 128, 116)
BLACK = (64, 62, 62)
GOLD = (216, 174, 92)
GOLD2 = (196, 152, 74)
WOOD = (150, 116, 86)
CHRYS = (236, 196, 88)
CHRYS2 = (214, 168, 66)
SUN = (238, 166, 96)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 930), (0, 930)], SKY, amp=3.0, grain=0.08,
         alpha=248)
    fill(im, [(0, 920), (W, 920), (W, H), (0, H)], (206, 198, 186), amp=3.2,
         grain=0.08, alpha=246)
    # 一抹斜阳：右上两道细横带
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.polygon([(760, 336), (1328, 296), (1328, 360), (748, 404)], fill=SUN + (120,))
    d.polygon([(860, 236), (1328, 208), (1328, 252), (852, 282)], fill=SUN + (80,))
    lay = lay.filter(ImageFilter.GaussianBlur(30))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    return im


def hills(im):
    """青山两重：前山三峰，后山淡一重，只到地平线。"""
    far = [(430, 930), (540, 848), (640, 782), (740, 726), (820, 690), (900, 736),
           (980, 752), (1080, 700), (1180, 742), (1328, 712)]
    fill(im, far + [(1328, 930), (430, 930)], (150, 168, 164), amp=2.8, alpha=210)
    near = [(470, 930), (566, 862), (660, 792), (760, 716), (846, 660), (930, 726),
            (1010, 758), (1110, 692), (1206, 748), (1328, 722)]
    fill(im, near + [(1328, 930), (470, 930)], HILL, amp=2.8, alpha=224)
    lines = [(760, 716), (846, 660), (930, 726)]
    line(im, lines, w=2.2, tone=(104, 126, 124), alpha=170, passes=1)
    line(im, [(1110, 692), (1206, 748), (1328, 722)], w=2.2, tone=(104, 126, 124),
         alpha=170, passes=1)
    for k in range(3):
        line(im, [(700 + k * 70, 800 + k * 22), (1328, 764 + k * 24)], w=2.0,
             tone=(146, 164, 160), alpha=130, passes=1)
    return im


def geese(im):
    """归雁横秋：一行七只，横斜过去。"""
    for k in range(7):
        x = 340 + k * 86
        y = 560 + int(26 * math.sin(k * 0.7)) - k * 4
        for s in (-1, 1):
            line(im, [(x, y + 6), (x + s * 15, y - 4)], w=3.0, tone=(86, 84, 82),
                 alpha=220, passes=1)
    return im


def crows(im):
    """数点寒鸦：右上远空几点。"""
    for (x, y, s) in ((1160, 246, 9), (1236, 300, 8), (1096, 330, 7), (1268, 372, 7)):
        for k in (-1, 1):
            line(im, [(x, y + s * 0.5), (x + k * s, y - s * 0.6)], w=2.6,
                 tone=(70, 68, 66), alpha=210, passes=1)
    return im


def table(im):
    """石案：台面一块，两条腿。"""
    x0, x1, top = 128, 640, 1114
    fill(im, [(x0, top), (x1, top - 6), (x1, top + 24), (x0, top + 30)], STONE,
         amp=2.4, alpha=250)
    line(im, [(x0 + 6, top + 1), (x1 - 4, top - 4)], w=2.4, tone=(132, 122, 110),
         alpha=200)
    for px in (180, 582):
        fill(im, [(px - 17, top + 28), (px + 17, top + 28), (px + 21, 1356),
                  (px - 21, 1356)], STONE2, amp=2.4, alpha=246)
    line(im, [(128, 1366), (640, 1360)], w=2.0, tone=(168, 160, 150), alpha=160)
    return im


def hat(im):
    """乌纱帽：帽身斜搁，两翅歪着。"""
    cx, cy = 258, 1058
    # 帽身：椭圆压扁
    fill(im, ell(cx, cy, 54, 38, 40), BLACK, amp=2.6, alpha=250)
    fill(im, ell(cx, cy - 10, 47, 22, 30), (78, 76, 76), amp=2.4, alpha=240)
    # 帽顶小圆
    fill(im, ell(cx + 6, cy - 40, 26, 16, 18), BLACK, amp=2.2, alpha=248)
    # 两翅：左右各一对，翅尖上翘
    for s in (-1, 1):
        pts = [(cx + s * 48, cy - 10), (cx + s * 108, cy - 30),
               (cx + s * 158, cy - 20), (cx + s * 108, cy - 2)]
        fill(im, pts, BLACK, amp=2.4, alpha=246)
        line(im, [(cx + s * 48, cy - 8), (cx + s * 108, cy - 27), (cx + s * 156, cy - 18)],
             w=2.2, tone=(96, 94, 92), alpha=190)
    # 帽下阴影
    fill(im, ell(cx, cy + 26, 50, 9, 16), (120, 114, 106), amp=1.8, alpha=170)
    return im


def cups(im):
    """金杯错落：三只，两只立、一只倒。"""
    def cup(cx, cy, w=26, h=40):
        fill(im, [(cx - w, cy), (cx - w * 0.78, cy - h), (cx + w * 0.78, cy - h),
                  (cx + w, cy)], GOLD2, amp=2.0, alpha=248)
        fill(im, ell(cx, cy - h, w * 0.86, w * 0.30, 16), GOLD, amp=1.6, alpha=246)
        fill(im, ell(cx, cy - h + 2, w * 0.62, w * 0.20, 12), (176, 132, 62), amp=1.6,
             alpha=200)
        line(im, [(cx - w * 0.5, cy - h + 8), (cx - w * 0.3, cy - 8)], w=1.6,
             tone=(248, 218, 156), alpha=150)
        # 圈足
        fill(im, [(cx - w * 0.5, cy), (cx + w * 0.5, cy), (cx + w * 0.46, cy + 8),
                  (cx - w * 0.46, cy + 8)], (170, 130, 64), amp=1.6, alpha=230)

    cup(372, 1102)
    cup(560, 1108, 24, 36)
    # 倒杯：口朝左
    cx, cy = 452, 1096
    fill(im, [(cx - 40, cy + 6), (cx + 34, cy - 12), (cx + 38, cy + 14),
              (cx - 34, cy + 30)], GOLD2, amp=2.0, alpha=246)
    fill(im, ell(cx - 40, cy + 18, 10, 20, 16), GOLD, amp=1.6, alpha=242)
    fill(im, ell(cx - 8, cy + 34, 30, 9, 14), (200, 184, 152), amp=1.8, alpha=110)
    return im


def pipa(im):
    """玉手琵琶：一面琵琶靠案右端，立在地上。"""
    cx, cy = 706, 1160
    # 影
    fill(im, ell(cx + 26, cy + 148, 78, 16, 18), (196, 186, 172), amp=1.8, alpha=150)
    # 琴身：梨形
    pts = []
    for i in range(40):
        a = -math.pi * 0.5 + (i / 39.0) * 2 * math.pi
        rr = 1.0 + 0.30 * math.cos(a)
        pts.append((cx + 74 * rr * math.cos(a) * 0.9, cy + 100 * rr * math.sin(a)))
    fill(im, pts, WOOD, amp=2.6, alpha=248)
    fill(im, ell(cx, cy + 6, 57, 74, 30), (170, 134, 100), amp=2.4, alpha=238)
    # 琴颈
    fill(im, [(cx - 17, cy - 100), (cx + 17, cy - 100), (cx + 20, cy - 256),
              (cx - 20, cy - 256)], WOOD, amp=2.2, alpha=246)
    # 头
    fill(im, ell(cx, cy - 268, 26, 18, 20), (128, 96, 70), amp=2.2, alpha=246)
    for k in range(3):
        line(im, [(cx - 10, cy - 274), (cx + 10, cy - 262 + k * 5)], w=1.6,
             tone=(96, 72, 52), alpha=200)
    for k in (-1, 1):
        for j in range(2):
            line(im, [(cx + k * 18, cy - 232 + j * 20), (cx + k * 34, cy - 228 + j * 20)],
                 w=2.4, tone=(112, 84, 58), alpha=220)
    # 覆手
    fill(im, [(cx - 24, cy + 74), (cx + 24, cy + 74), (cx + 20, cy + 96),
              (cx - 20, cy + 96)], (96, 74, 54), amp=1.8, alpha=240)
    for k in range(4):
        sx = cx - 7 + k * 5
        line(im, [(sx, cy + 74), (sx, cy - 246)], w=1.2, tone=(228, 220, 200), alpha=110,
             passes=1)
    for k in (-1, 1):
        fill(im, ell(cx + k * 32, cy - 26, 8, 17, 20), (110, 82, 58), amp=1.8, alpha=210)
    return im


def chrys(im):
    """明日黄花：两簇菊，每簇五六朵，深绿茎叶。"""
    def one(cx, cy, s, tone):
        line(im, [(cx, cy + s * 26), (cx + 6, cy + s * 150)], w=3.2,
             tone=(92, 112, 70), alpha=228)
        for k in (-1, 1):
            fill(im, ell(cx + k * 30, cy + s * 104, 24, 9, 16), (100, 122, 74), amp=2.0,
                 alpha=230)
            fill(im, ell(cx + k * 46, cy + s * 60, 18, 7, 16), (100, 122, 74), amp=2.0,
                 alpha=226)
        for ring, (rr, nn) in enumerate(((s * 34, 14), (s * 22, 10))):
            for i in range(nn):
                a = (i / nn) * 2 * math.pi + ring * 0.32
                px = cx + rr * math.cos(a)
                py = cy + rr * 0.86 * math.sin(a)
                fill(im, ell(px, py, 8, 13, 12), tone, amp=1.8, alpha=244)
        fill(im, ell(cx, cy, s * 9, s * 9, 10), (188, 138, 52), amp=1.6, alpha=242)

    for (dx, dy, ss) in ((-78, 40, 0.86), (0, 0, 1.0), (74, 34, 0.90)):
        one(250 + dx, 1508 + dy, ss, CHRYS if (dx + dy) % 2 else CHRYS2)
    for (dx, dy, ss) in ((-72, 36, 0.9), (4, 0, 1.0), (80, 42, 0.84)):
        one(1032 + dx, 1512 + dy, ss, CHRYS if (dx + dy) % 2 else CHRYS2)
    return im


def wind(im):
    """西风：几道斜扫的风线。"""
    for k in range(5):
        y = 700 + k * 76
        pts = []
        for i in range(12):
            t = i / 11.0
            pts.append((180 + t * 640, y + 16 * math.sin(t * 3.0 + k) - t * 22))
        line(im, pts, w=1.6, tone=(206, 200, 190), alpha=86, passes=1, jit=2)
    return im


def scene(im, final=False):
    im = bg(im)
    im = hills(im)
    im = geese(im)
    im = crows(im)
    im = wind(im)
    im = table(im)
    im = hat(im)
    im = cups(im)
    im = pipa(im)
    im = chrys(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "折桂令 · 九日", "元 · 张可久", [
            "对青山强整乌纱。",
            "归雁横秋，",
            "倦客思家。",
            "翠袖殷勤，",
            "金杯错落，",
            "玉手琵琶。",
            "人老去西风白发，",
            "蝶愁来明日黄花。",
            "回首天涯，",
            "一抹斜阳，",
            "数点寒鸦。",
        ], title_xy=(70, 112), ink=(40, 40, 42), sub=(82, 80, 78),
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
    d.line([(150, 1078), (700, 1072)], fill=(60, 64, 70, 190), width=2)
    d.line([(206, 1106), (206, 1330)], fill=(60, 64, 70, 170), width=2)
    d.line([(638, 1106), (638, 1330)], fill=(60, 64, 70, 170), width=2)
    d.ellipse([230, 966, 354, 1054], outline=(60, 64, 70, 170), width=2)
    d.line([(292, 1010), (170, 976)], fill=(60, 64, 70, 160), width=2)
    d.line([(292, 1010), (444, 976)], fill=(60, 64, 70, 160), width=2)
    d.ellipse([700, 872, 884, 1150], outline=(60, 64, 70, 160), width=2)
    d.line([(792, 880), (792, 664)], fill=(60, 64, 70, 160), width=2)
    d.line([(560, 940), (1328, 800)], fill=(60, 64, 70, 150), width=2)
    for x in (236, 322, 884, 972):
        d.line([(x, 1520), (x + 6, 1660)], fill=(60, 64, 70, 140), width=2)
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
    for stage, name in [("sketch", "第079课-素描.png"),
                        ("color", "第079课-上色.png"),
                        ("final", "第079课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
