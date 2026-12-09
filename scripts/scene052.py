# -*- coding: utf-8 -*-
"""元曲主图 052 山坡羊·闺思（张可久）

一图一面目：春闺里面，床帐半垂着，被窝还暖着（香温鸳被），被子掀开一角，
露着里子，鸳鸯绣在被面上。窗在右边，窗外柳枝伸进来，柳絮一阵一阵飘，
落在枕上、被上，白得像雪。人睡着了，不在画里。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260802)
FLOOR = (214, 196, 176)
WALL = (230, 214, 196)
BED = (150, 116, 88)
BED2 = (118, 88, 66)
QUILT = (224, 186, 176)
QUILT2 = (196, 154, 148)
QUILTIN = (242, 226, 206)
PILLOW = (246, 240, 228)
PILLOW2 = (214, 204, 186)
CURT = (238, 226, 216)
CURT2 = (198, 182, 172)
MET = (176, 156, 112)
WIN = (232, 224, 206)
WIN2 = (152, 128, 104)
LEAF = (150, 168, 120)
CATKIN = (232, 232, 224)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 1330), (W, 1346), (W, H), (0, H)], FLOOR, amp=3.0, grain=0.12,
         alpha=246)
    return im


def window(im):
    """右窗：方格窗开在半墙，窗外柳枝垂下来，絮子飘进屋。"""
    x0, y0, x1, y1 = 900, 380, 1258, 900
    fill(im, [(x0 - 16, y0 - 16), (x1 + 16, y0 - 16), (x1 + 16, y1 + 16),
              (x0 - 16, y1 + 16)], WIN2, amp=2.6, alpha=242)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], WIN, amp=2.6, alpha=250)
    for k in range(3):
        yy = y0 + (y1 - y0) * (k + 1) / 4
        line(im, [(x0, yy), (x1, yy)], w=4.6, tone=WIN2, alpha=214, passes=1)
    for k in range(3):
        xx = x0 + (x1 - x0) * (k + 1) / 4
        line(im, [(xx, y0), (xx, y1)], w=4.6, tone=WIN2, alpha=214, passes=1)
    # 柳枝：从窗框上方垂下，梢子越垂越低
    for idx, (bx, by, ex, ey) in enumerate((
            (1216, 392, 1170, 852), (1082, 392, 1016, 760))):
        branch(im, [(bx, by), ((bx + ex) // 2 + 16, (by + ey) // 2), (ex, ey)],
               w0=9 if idx == 0 else 6, w1=2, color=LEAF, alpha=228, steps=16)
        for m in range(9):
            t = m / 8
            lx = bx + (ex - bx) * t + 18 * math.sin(m * 1.6)
            ly = by + (ey - by) * t
            for side in (-1, 1):
                fill(im, ell(lx + side * 12, ly + 6, 11, 6, 8), LEAF, amp=1.4,
                     alpha=218)
    return im


def curtain(im):
    """左帐：一条垂纱，边上有褶，上端有帐钩。"""
    left, right = 120, 392
    im_pts = [(left, 92)]
    for k in range(1, 14):
        im_pts.append((left + 10 * math.sin(k * 0.55), 92 + k * 88))
    back = [(right, 92 + k * 88) for k in range(0, 14)]
    fill(im, im_pts + back[::-1], CURT, amp=2.8, alpha=246)
    # 横杆与帐钩
    fill(im, [(86, 78), (430, 78), (430, 100), (86, 100)], MET, amp=2.0, alpha=232)
    line(im, [(300, 100), (346, 148), (392, 126)], w=5.0, tone=MET, alpha=224,
         passes=1)
    # 褶
    for off in (58, 116, 178, 238):
        line(im, [(left + off, 106), (left + off + 6 * math.sin(2), 640),
                  (left + off - 4, 1180)], w=2.2, tone=CURT2, alpha=170, passes=1)
    # 垂下的内影
    fill(im, im_pts[-3:] + [(right, 1292), (left + 30, 1268)], CURT2, amp=2.2,
         alpha=60)
    line(im, im_pts + [(136, 1220)], w=3.0, tone=CURT2, alpha=190)
    return im


def bed(im):
    """床：斜看的床面，枕在左，被盖满，右边掀开一角露里子。"""
    top = [(560, 1104), (1246, 1072), (1294, 1320), (600, 1352)]
    fill(im, top + [top[0]], QUILT, amp=2.8, alpha=246)
    # 床沿（前侧板）
    fill(im, [(600, 1352), (1294, 1320), (1294, 1392), (600, 1424)], BED,
         amp=2.6, alpha=244)
    line(im, [(600, 1352), (1294, 1320)], w=3.0, tone=BED2, alpha=200)
    # 床腿
    for (lx, ly) in ((620, 1420), (1274, 1388)):
        fill(im, [(lx - 16, ly), (lx + 16, ly), (lx + 16, ly + 96), (lx - 16, ly + 96)],
             BED2, amp=2.4, alpha=238)
    # 枕：左端，方枕带一点鼓
    fill(im, [(616, 1052), (806, 1038), (826, 1134), (634, 1148)], PILLOW,
         amp=2.4, alpha=248)
    fill(im, ell(716, 1046, 108, 26, 26), PILLOW, amp=2.2, alpha=246)
    fill(im, [(630, 1112), (820, 1098), (822, 1134), (632, 1148)], PILLOW2,
         amp=2.0, alpha=120)
    line(im, [(616, 1050), (806, 1036)], w=3.0, tone=PILLOW2, alpha=200)
    line(im, [(632, 1146), (824, 1132)], w=2.4, tone=PILLOW2, alpha=178)
    # 被角：右侧掀开，翻过来一块里子
    fill(im, [(1006, 1082), (1246, 1072), (1272, 1252), (1088, 1262), (1040, 1160)],
         QUILTIN, amp=2.6, alpha=244)
    line(im, [(1006, 1082), (1040, 1160), (1088, 1262)], w=3.4, tone=QUILT2,
         alpha=196)
    # 被头折边
    fill(im, [(806, 1090), (1010, 1082), (1016, 1140), (810, 1150)], QUILT2,
         amp=2.2, alpha=90)
    line(im, [(806, 1090), (1010, 1082)], w=2.4, tone=QUILT2, alpha=170)
    # 褶：被面上的两道浅痕
    line(im, [(660, 1200), (880, 1216), (1000, 1196)], w=2.6, tone=QUILT2, alpha=186)
    # 鸳鸯：一对，一前一后
    for (cx, cy, sc) in ((836, 1216, 1.0), (930, 1270, 0.82)):
        fill(im, ell(cx, cy, 46 * sc, 28 * sc, 22), (240, 214, 186), amp=2.0, alpha=238)
        fill(im, ell(cx + 30 * sc, cy - 26 * sc, 16 * sc, 14 * sc, 16),
             (240, 214, 186), amp=1.8, alpha=236)
        fill(im, ell(cx + 44 * sc, cy - 25 * sc, 7 * sc, 5 * sc, 10), (198, 118, 104),
             amp=1.4, alpha=228)
        line(im, [(cx - 44 * sc, cy - 6 * sc), (cx - 24 * sc, cy - 16 * sc)],
             w=3.0, tone=QUILT2, alpha=204, passes=1)
    return im


def catkins(im):
    """柳絮：一阵一阵，落在枕上、被上。"""
    for k in range(40):
        px = R.uniform(620, 1260)
        py = R.uniform(900, 1400)
        rr = R.uniform(3, 6)
        fill(im, ell(px, py, rr, rr * 0.8, 8), CATKIN, amp=1.2, alpha=238)
    for (px, py) in ((700, 1120), (900, 1096), (1200, 1180), (760, 1300)):
        for k in range(5):
            fill(im, ell(px + R.uniform(-12, 12), py + R.uniform(-8, 8),
                         R.uniform(5, 9), R.uniform(4, 7), 8), CATKIN, amp=1.2,
                 alpha=242)
    return im


def slipper(im):
    """地上歪着一只绣鞋，一只就够了。"""
    cx, cy = 520, 1560
    fill(im, ell(cx, cy, 70, 26, 22), (162, 84, 92), amp=2.2, alpha=244)
    fill(im, ell(cx + 18, cy - 20, 32, 16, 14), (162, 84, 92), amp=2.0, alpha=240)
    ring = ell(cx, cy, 70, 26, 22)
    line(im, ring + [ring[0]], w=2.6, tone=(112, 58, 66), alpha=198)
    return im



def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = curtain(im)
    im = bed(im)
    im = catkins(im)
    im = slipper(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "山坡羊 · 闺思", "元 · 张可久", [
            "云松螺髻，香温鸳被，",
            "掩春闺一觉伤春睡。",
            "柳花飞，小琼姬，",
            "一声「雪下呈祥瑞」，",
            "团圆梦儿生唤起。",
            "谁，不做美？呸，却是你！",
        ], title_xy=(70, 112), ink=(48, 40, 36), sub=(104, 88, 80),
           rule=(188, 150, 92))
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
    for pts in [[(600, 1280), (1250, 1280)], [(868, 560), (1252, 1122)]]:
        d.line(pts, fill=PENCIL + (28,), width=1)
    for _ in range(28):
        x, y = R.uniform(80, 1260), R.uniform(1300, 1740)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=60, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第052课-素描.png"),
                        ("color", "第052课-上色.png"),
                        ("final", "第052课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
