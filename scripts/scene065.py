# -*- coding: utf-8 -*-
"""元曲主图 065 雁儿落带得胜令·归隐（汪元亨）

一图两面目：窗里一盏月，窗外一枝桂。
左边方窗，格眼稀，窗外一重山影；窗格里探进一枝桂，结着一簇细黄花（秋风桂子香）。
右下一张矮案，案上一只酒壶、两只杯，一只满、一只倒着（壶觞）；壶边斜倚一枝松，松针上沾着黄粉（夜月松花酿）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20260815)
WALL = (206, 206, 200)
NIGHT = (206, 208, 196)
FRAME = (124, 104, 82)
MOON = (246, 240, 208)
HILL = (168, 174, 164)
GUI = (146, 164, 116)
GUI2 = (118, 138, 92)
FLOW = (238, 208, 108)
CLAY = (176, 140, 106)
CUP = (228, 220, 200)
PINE = (120, 140, 112)
POLLEN = (230, 204, 132)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    return im


def window(im):
    """方窗：格眼稀，窗外一重山，窗里一盏月。"""
    x0, y0, x1, y1 = 90, 500, 740, 1240
    fill(im, [(x0 - 16, y0 - 16), (x1 + 16, y0 - 16), (x1 + 16, y1 + 16),
              (x0 - 16, y1 + 16)], FRAME, amp=2.6, alpha=242)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], NIGHT, amp=2.4, alpha=248)
    # 窗外山影：两道
    fill(im, [(x0, y0 + 360), (x0 + 140, y0 + 280), (x0 + 300, y0 + 334),
              (x0 + 460, y0 + 278), (x1, y0 + 326), (x1, y1), (x0, y1)], HILL,
         amp=2.6, alpha=210)
    fill(im, [(x0, y0 + 440), (x0 + 220, y0 + 392), (x0 + 420, y0 + 438),
              (x1, y0 + 400), (x1, y1), (x0, y1)], (150, 158, 148), amp=2.4, alpha=220)
    # 月
    fill(im, ell(x0 + 180, y0 + 132, 54, 54, 30), MOON, amp=2.2, alpha=250)
    # 格眼：三横两竖
    for k in range(3):
        yy = y0 + (y1 - y0) * (k + 1) / 4
        line(im, [(x0, yy), (x1, yy)], w=5.0, tone=FRAME, alpha=206, passes=1)
    for k in range(2):
        xx = x0 + (x1 - x0) * (k + 1) / 3
        line(im, [(xx, y0), (xx, y1)], w=5.0, tone=FRAME, alpha=206, passes=1)
    return im


def osmanthus(im):
    """一枝桂：从窗右下探进来，细黄花成簇。"""
    line(im, [(700, 1230), (652, 1110), (676, 990), (630, 890), (660, 796)], w=6.0,
         tone=(118, 100, 78), alpha=224, passes=1)
    line(im, [(660, 810), (520, 736), (420, 696)], w=4.0, tone=(118, 100, 78),
         alpha=214, passes=1)
    line(im, [(650, 970), (726, 914), (760, 876)], w=3.6, tone=(118, 100, 78),
         alpha=210, passes=1)
    # 叶：三对
    for (lx, ly, s) in ((600, 800, 34), (700, 850, 30), (500, 660, 28),
                        (790, 780, 26), (440, 640, 24)):
        fill(im, ell(lx, ly, s, s // 2, 22), GUI, amp=1.8, alpha=224)
        line(im, [(lx - s + 6, ly), (lx + s - 6, ly)], w=1.4, tone=GUI2, alpha=160,
             passes=1)
    # 花簇：细黄花，三五朵攒成一簇
    for (fx, fy) in ((556, 794), (600, 834), (474, 722), (750, 876), (734, 910),
                     (660, 758), (700, 780)):
        for k in range(5):
            a2 = k * 72 + 18
            fill(im, ell(fx + int(11 * math.cos(math.radians(a2))),
                         fy + int(11 * math.sin(math.radians(a2))), 6, 6, 10),
                 FLOW, amp=1.4, alpha=232)
        fill(im, ell(fx, fy, 4, 4, 8), (198, 152, 62), amp=1.2, alpha=210)
    return im


def table(im):
    fill(im, [(880, 1232), (1250, 1214), (1262, 1268), (872, 1288)], (168, 136, 106),
         amp=2.4, alpha=242)
    for (lx, ly) in ((930, 1282), (1198, 1266)):
        fill(im, [(lx - 14, ly), (lx + 14, ly), (lx + 12, ly + 132), (lx - 12, ly + 132)],
             (136, 108, 82), amp=2.2, alpha=238)
    return im


def wine(im):
    """酒壶：圆肚、细颈、有提梁；两只杯，一只满一只倒着。"""
    body = ell(1016, 1162, 78, 66, 26)
    fill(im, body, CLAY, amp=2.6, alpha=246)
    line(im, body + [body[0]], w=2.2, tone=(148, 112, 82), alpha=186, passes=1)
    fill(im, [(994, 1106), (1042, 1104), (1042, 1138), (992, 1140)], CLAY,
         amp=2.0, alpha=240)
    fill(im, [(982, 1094), (1054, 1092), (1052, 1112), (980, 1114)], (192, 154, 116),
         amp=1.8, alpha=242)
    # 提梁
    line(im, [(988, 1108), (1016, 1064), (1048, 1106)], w=3.4, tone=(158, 122, 88),
         alpha=214, passes=1)
    # 壶身一道纹
    line(im, [(948, 1172), (1086, 1168)], w=2.2, tone=(206, 178, 138), alpha=160,
         passes=1)
    # 杯一：满的，浅色酒面（在壶左前）
    fill(im, [(902, 1176), (968, 1170), (974, 1224), (898, 1230)], CUP,
         amp=2.4, alpha=246)
    line(im, [(902, 1180), (968, 1174)], w=2.4, tone=(208, 200, 182), alpha=190,
         passes=1)
    fill(im, ell(936, 1176, 30, 10, 12), (230, 210, 162), amp=1.6, alpha=232)
    # 杯二：倒着（在壶右前）
    fill(im, [(1084, 1214), (1156, 1208), (1152, 1238), (1080, 1244)], CUP,
         amp=2.4, alpha=244)
    line(im, [(1092, 1226), (1150, 1220)], w=2.6, tone=(196, 188, 168), alpha=190,
         passes=1)
    return im


def pine(im):
    """壶边一枝松：三团针，扇形铺开，针尖沾黄粉。"""
    line(im, [(1176, 1240), (1196, 1140), (1170, 1050), (1206, 962)], w=6.4,
         tone=(112, 94, 72), alpha=224, passes=1)
    for (cx, cy, ang, L, n) in ((1170, 1048, 1.55, 96, 34), (1206, 962, 1.05, 84, 30),
                                (1198, 1122, 2.05, 72, 26)):
        for k in range(n):
            a3 = ang + (k / max(n - 1, 1) - 0.5) * 2.0
            x2 = cx + L * math.cos(a3)
            y2 = cy - L * math.sin(a3)
            line(im, [(cx, cy), (x2, y2)], w=1.9, tone=PINE, alpha=212, passes=1)
        fill(im, ell(cx, cy, 8, 8, 8), (104, 124, 96), amp=1.4, alpha=214)
        for k in range(3):
            fill(im, ell(cx + R.uniform(-24, 24), cy - R.uniform(12, 30), 5, 4, 8),
                 POLLEN, amp=1.3, alpha=206)
    return im


def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = osmanthus(im)
    im = table(im)
    im = wine(im)
    im = pine(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "雁儿落带得胜令 · 归隐", "元 · 汪元亨", [
            "闲来无妄想，静里多情况。",
            "物情螳捕蝉，世态蛇吞象。",
            "直志定行藏，屈指数兴亡。",
            "湖海襟怀阔，山林兴味长。",
            "壶觞，夜月松花酿；",
            "轩窗，秋风桂子香。",
        ], title_xy=(74, 112), ink=(46, 44, 40), sub=(104, 96, 84),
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
    for pts in [[(880, 1232), (1250, 1214)], [(90, 420), (760, 420)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(20):
        x, y = R.uniform(80, 500), R.uniform(1300, 1700)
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
    for stage, name in [("sketch", "第065课-素描.png"),
                        ("color", "第065课-上色.png"),
                        ("final", "第065课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
