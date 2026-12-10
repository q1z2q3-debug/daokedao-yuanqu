# -*- coding: utf-8 -*-
"""元曲主图 070 人月圆·会稽怀古（张可久）

一图一面目：夜水、满塘荷叶、一轮明月。
上半：远岸一排树影，树里只露出一角寺檐（林深藏却云门寺）；
岸上一株老树立着，旁边一块斜的荒碑，碑面无字（老树荒碑）；草间一口小石井（烧丹傍井）。
下半：一片荷叶铺到底，水面上一轮月的倒影（清风鉴水）；月边一缕薄云，像给它披了件衣（明月天衣）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261213)
SKY = (198, 206, 214)
SKY2 = (214, 220, 218)
WATER = (186, 200, 200)
WATER2 = (170, 188, 188)
MOON = (248, 244, 220)
TREE = (116, 128, 112)
TREE2 = (98, 110, 96)
LEAF = (136, 152, 118)
LEAF2 = (118, 136, 102)
LEAF3 = (158, 172, 134)
STELE = (198, 192, 174)
STELE2 = (172, 166, 148)
WELL = (188, 182, 164)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 900), (0, 900)], SKY, amp=3.0, grain=0.09,
         alpha=252)
    fill(im, [(0, 600), (W, 600), (W, 904), (0, 904)], SKY2, amp=2.6, alpha=228)
    return im


def shore(im):
    """远岸：一排树影，树里只露一角寺檐。"""
    fill(im, [(0, 900), (0, 856), (W, 846), (W, 900)], (170, 172, 152), amp=2.6,
         alpha=238)
    # 寺檐：藏在树后，只出一角
    fill(im, [(318, 806), (366, 786), (404, 792), (410, 812)], (150, 100, 78),
         amp=2.0, alpha=232)
    line(im, [(316, 806), (368, 782), (406, 790), (412, 812)], w=3.0,
         tone=(120, 84, 66), alpha=228, passes=2)
    fill(im, [(340, 812), (340, 856), (394, 856), (394, 812)], (226, 218, 200),
         amp=2.0, alpha=238)
    # 一排树：树冠连成影
    for i in range(16):
        x = 20 + i * 88 + R.uniform(-14, 14)
        h = R.uniform(96, 150)
        branch(im, [(x, 880), (x - 4, 880 - h * 0.5), (x + 8, 880 - h * 0.9)],
               10, 3, (96, 88, 72))
        for k in range(3):
            fill(im, ell(x + R.uniform(-30, 30), 880 - h + R.uniform(-16, 14),
                         R.uniform(30, 44), R.uniform(24, 34), 18),
                 TREE if k else TREE2, amp=2.4, alpha=222)
    # 近一点的岸线，颜色压深
    fill(im, [(0, 906), (W, 896), (W, 940), (0, 952)], (156, 158, 138), amp=2.4,
         alpha=232)
    return im


def moon(im):
    """月：大圆，边上一缕薄云当衣。"""
    fill(im, ell(950, 470, 104, 104, 34), MOON, amp=2.4, alpha=252)
    # 光环
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([950 - 150, 470 - 150, 950 + 150, 470 + 150], fill=MOON + (60,))
    lay = lay.filter(ImageFilter.GaussianBlur(26))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    # 薄云：两道，横过月下沿
    lay2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(lay2)
    for (cx, cy, rx, ry, a) in ((930, 560, 150, 26, 168), (1030, 592, 120, 22, 150),
                                (860, 540, 110, 20, 140)):
        d2.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(240, 238, 226) + (a,))
    lay2 = lay2.filter(ImageFilter.GaussianBlur(10))
    im = Image.alpha_composite(im.convert("RGBA"), lay2).convert("RGB")
    return im


def water(im):
    fill(im, [(0, 950), (W, 950), (W, H), (0, H)], WATER, amp=2.8, alpha=246)
    fill(im, [(0, 1240), (W, 1210), (W, H), (0, H)], WATER2, amp=2.6, alpha=232)
    # 月的倒影：一串横的亮斑
    for k in range(9):
        y = 980 + k * 26
        w = 96 - k * 7
        fill(im, ell(950, y, w, 8, 14), (240, 238, 218), amp=1.6,
             alpha=190 - k * 8)
    # 水纹
    for k in range(10):
        y = 1040 + k * 46
        line(im, [(30 + (k % 3) * 70, y), (1290 - (k % 4) * 60, y + 5)], w=2.0,
             tone=(212, 222, 220), alpha=112, passes=1)
    return im


def lotus(im):
    """十里荷花：成片荷叶，铺在水面上。"""
    def pad(cx, cy, r, tone, alpha=232):
        """荷叶：圆叶带一道开口，叶背压暗一圈。"""
        gap = 0.75
        pts = []
        for i in range(28):
            t = gap + (i / 27.0) * (2 * math.pi - gap * 2)
            pts.append((cx + r * math.cos(t), cy + r * 0.6 * math.sin(t)))
        fill(im, pts, tone, amp=2.2, alpha=alpha)
        # 叶缘：一圈略暗
        line(im, pts + [pts[0]], w=2.0, tone=LEAF2, alpha=150, passes=1)
        # 叶脉
        for a2 in (-0.8, 0.0, 0.8):
            line(im, [(cx, cy), (cx + r * math.cos(a2) * 0.9,
                                  cy + r * 0.56 * math.sin(a2))], w=1.4,
                 tone=LEAF2, alpha=132, passes=1)

    rows = (1150, 1236, 1326, 1424, 1530, 1640)
    for ri, y in enumerate(rows):
        n = 8 if ri < 2 else 7
        for i in range(n):
            x = 40 + i * (1240 / max(n - 1, 1)) + R.uniform(-30, 30)
            r = R.uniform(40, 62) * (1.0 + ri * 0.1)
            pad(x, y + R.uniform(-18, 18), r,
                R.choice([LEAF, LEAF2, LEAF3]), alpha=R.randint(214, 240))
            # 叶下一道影，让叶子浮在水上
            fill(im, ell(x + 4, y + r * 0.42, r * 0.94, r * 0.16, 14),
                 (152, 170, 170), amp=1.6, alpha=120)
            # 叶心一点与几道褶
            fill(im, ell(x, y, 5, 4, 8), LEAF2, amp=1.2, alpha=180)
            for t2 in (2.1, 3.6, 5.2):
                line(im, [(x, y), (x + r * 0.72 * math.cos(t2),
                                    y + r * 0.44 * math.sin(t2))], w=1.2,
                     tone=LEAF2, alpha=120, passes=1)
    # 几支荷茎与两个花苞
    branch(im, [(300, 1096), (286, 1010), (300, 946)], 6, 3, (126, 140, 108))
    fill(im, ell(300, 930, 16, 26, 14), (226, 196, 196), amp=1.8, alpha=232)
    branch(im, [(742, 1088), (752, 1022), (744, 972)], 6, 3, (126, 140, 108))
    fill(im, ell(742, 958, 14, 24, 14), (222, 192, 192), amp=1.8, alpha=230)
    return im


def old_tree_stele(im):
    """岸上一株老树，旁边一块斜的荒碑；草间一口小井。"""
    # 老树：干粗、折两折，冠稀疏
    branch(im, [(1216, 946), (1198, 840), (1230, 742), (1206, 660)], 22, 5,
           (104, 92, 74))
    for (cx, cy, r) in ((1176, 640, 54), (1252, 668, 46), (1204, 700, 40),
                        (1150, 690, 34)):
        fill(im, ell(cx, cy, r, r * 0.78, 18), (128, 140, 116), amp=2.4, alpha=226)
    # 荒碑：斜立，面无字
    fill(im, [(1064, 946), (1078, 812), (1126, 802), (1136, 944)], STELE,
         amp=2.4, alpha=244)
    fill(im, [(1078, 812), (1126, 802), (1122, 826), (1074, 836)], STELE2,
         amp=1.8, alpha=220)
    line(im, [(1084, 860), (1130, 850)], w=2.0, tone=STELE2, alpha=170, passes=1)
    # 井：石圈，一口
    wx, wy = 640, 900
    ring = ell(wx, wy, 48, 22, 20)
    line(im, ring + [ring[0]], w=6.0, tone=WELL, alpha=236, passes=2)
    fill(im, ell(wx, wy + 2, 34, 14, 16), (150, 156, 146), amp=1.6, alpha=232)
    # 井边草
    for k in range(6):
        x = wx - 60 + k * 24
        line(im, [(x, 906), (x + R.uniform(-8, 8), 906 - R.uniform(18, 34))],
             w=2.0, tone=(146, 158, 120), alpha=178, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = moon(im)
    im = shore(im)
    im = water(im)
    im = lotus(im)
    im = old_tree_stele(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "人月圆 · 会稽怀古", "元 · 张可久", [
            "林深藏却云门寺，回首若耶溪。",
            "苎萝人去，蓬莱山在，老树荒碑。",
            "神仙何处，烧丹傍井，试墨临池。",
            "荷花十里，清风鉴水，明月天衣。",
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
    d.line([(0, 900), (1328, 890)], fill=PENCIL + (110,), width=2)
    d.line([(950, 400), (950, 590)], fill=PENCIL + (60,), width=1)
    for _ in range(26):
        x, y = R.uniform(40, 1280), R.uniform(1100, 1600)
        line(im, [(x, y), (x + 24, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=52, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第070课-素描.png"),
                        ("color", "第070课-上色.png"),
                        ("final", "第070课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
