# -*- coding: utf-8 -*-
"""元曲主图 007 天净沙·离愁（李致远）

照《画法-主图-示例》：素描 → 上色 → 成片。
一图一面目：不画院子全貌，只画屋里一角——半扇窗、一炉灯、一架衣、一面镜子。
窗外竹响雨细，窗里人不在画中；镜子只照见远山，不照脸。
全图只一处亮：灯。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)

R = random.Random(20260707)

WALL = (206, 190, 162)
WALL_D = (176, 158, 130)
OUT = (206, 214, 206)
BAMBOO = (122, 142, 112)
BAMBOO_D = (96, 116, 88)
WOOD = (126, 100, 72)
WOOD_D = (96, 74, 52)
TABLE = (146, 112, 82)
CLOTH = (226, 216, 198)
MIRROR = (216, 218, 210)
MTN_M = (176, 186, 180)
LAMP = (248, 206, 130)
ROBE = (214, 198, 176)
FLOOR = (166, 136, 106)
FLOOR_D = (138, 110, 84)


def wall(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=4, grain=0.13, alpha=245)
    # 墙色压深：上面暗，下面近地更暗
    fill(im, [(0, 0), (W, 0), (W, 240), (0, 240)], (196, 180, 152), amp=4, alpha=200)
    # 墙上一幅小挂轴：淡山一幅，正对镜中那一道
    x0, y0, x1, y1 = 930, 236, 1128, 566
    fill(im, [(x0 - 12, y0 - 16), (x1 + 12, y0 - 16), (x1 + 12, y1 + 16),
              (x0 - 12, y1 + 16)], (188, 170, 142), amp=2.4, alpha=170)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (228, 220, 202),
         amp=3, grain=0.1, alpha=235)
    fill(im, [(x0 + 16, y1 - 118), (x0 + 66, y1 - 178), (x0 + 106, y1 - 140),
              (x1 - 18, y1 - 168), (x1 - 18, y1 - 108), (x0 + 16, y1 - 108)],
         (196, 200, 190), amp=2, alpha=190)
    line(im, [(x0 + 16, y1 - 118), (x0 + 66, y1 - 178), (x0 + 106, y1 - 140),
              (x1 - 18, y1 - 168)], w=2.0, tone=(168, 174, 168), alpha=180)
    for sy in (y0 - 10, y1 + 10):
        fill(im, [(x0 - 22, sy - 9), (x1 + 22, sy - 9), (x1 + 22, sy + 9),
                  (x0 - 22, sy + 9)], (140, 108, 78), amp=1.6, alpha=248)
    line(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w=2.2, tone=(166, 152, 128))
    return im


def window(im):
    """半扇窗：窗内是雨里的竹子，窗外比窗里亮。"""
    x0, y0, x1, y1 = 186, 520, 646, 1004
    # 窗内天色
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], OUT, amp=3, grain=0.11, alpha=248)
    # 竹：三根，风往右吹
    for bx, bend in [(300, 26), (420, 18), (500, 34)]:
        pts = [(bx, y1 + 6), (bx - 4, y1 - 90), (bx + bend * .5, y1 - 190),
               (bx + bend, y1 - 268)]
        branch(im, pts, 7.5, 4.0, BAMBOO, steps=18)
        for k in range(5):
            t = .3 + k * .14
            x = bx + bend * t; y = y1 - 268 * t
            line(im, [(x, y), (x + R.uniform(-34, 34), y - R.uniform(8, 26))],
                 w=3.0, tone=BAMBOO_D, alpha=200, passes=1, jit=2)
            for _ in range(4):
                lx = x + R.uniform(-30, 30); ly = y - R.uniform(4, 26)
                line(im, [(lx, ly), (lx + R.uniform(-12, 12), ly + R.uniform(6, 16))],
                     w=2.0, tone=(150, 168, 120), alpha=200, passes=1)
        # 竹节
        for k in range(4):
            yy = y1 - 40 - k * 62
            line(im, [(bx - 6, yy), (bx + 6, yy)], w=1.8, tone=BAMBOO_D, alpha=180, passes=1)
    # 雨：细斜线，落在竹上与窗上
    for _ in range(90):
        x, y = R.uniform(x0 + 6, x1 - 6), R.uniform(y0 + 6, y1 - 6)
        line(im, [(x, y), (x + R.uniform(3, 8), y + R.uniform(16, 30))],
             w=1.3, tone=(236, 240, 238), alpha=R.randint(110, 190), passes=1)
    # 窗台上一盆花，花瓣上有雨点
    px, py = 520, y1 - 8
    fill(im, [(px - 26, py), (px + 26, py), (px + 20, py - 34), (px - 20, py - 34)],
         (170, 130, 98), amp=1.6, alpha=240)
    line(im, [(px - 20, py - 34), (px + 20, py - 34)], w=2.0, tone=(132, 96, 70))
    for k in range(7):
        ex = px + R.uniform(-16, 16); ey = py - 40 - R.uniform(0, 20)
        fill(im, ell(ex, ey, 7, 5, 10), (206, 132, 126), amp=1.2, alpha=225)
    for _ in range(10):
        x, y = R.uniform(px - 20, px + 20), R.uniform(py - 60, py - 34)
        fill(im, ell(x, y, 2.4, 2.4, 8), (246, 248, 242), amp=1, alpha=230)
    # 窗框：十字格，木色压住四边
    for sx in (x0, x1):
        fill(im, [(sx - 14, y0 - 14), (sx + 14, y0 - 14), (sx + 14, y1 + 14),
                  (sx - 14, y1 + 14)], WOOD, amp=2, grain=0.13, alpha=250)
    for sy in (y0, y1):
        fill(im, [(x0 - 14, sy - 14), (x1 + 14, sy - 14), (x1 + 14, sy + 14),
                  (x0 - 14, sy + 14)], WOOD, amp=2, grain=0.13, alpha=250)
    line(im, [(x0 - 14, y0 - 14), (x1 + 14, y0 - 14)], w=2.4, tone=WOOD_D)
    line(im, [(x0 - 14, y1 + 14), (x1 + 14, y1 + 14)], w=2.4, tone=WOOD_D)
    # 窗棂两竖一横
    for k in (1, 2):
        x = x0 + (x1 - x0) * k / 3
        line(im, [(x, y0), (x, y1)], w=5.0, tone=(112, 88, 62))
    line(im, [(x0, y0 + (y1 - y0) / 2), (x1, y0 + (y1 - y0) / 2)], w=5.0,
         tone=(112, 88, 62))
    return im


def floor(im):
    """地面：木地板，光只在灯下那一块。"""
    fill(im, [(0, 1180), (W, 1180), (W, H), (0, H)], FLOOR, amp=4, grain=0.14, alpha=245)
    for k in range(5):
        y = 1216 + k * 116
        line(im, [(0, y), (W, y + 8)], w=2.4, tone=FLOOR_D, alpha=150)
    for k in range(4):
        x = 200 + k * 300
        line(im, [(x, 1180), (x + 6, H)], w=1.8, tone=FLOOR_D, alpha=110, passes=1)
    line(im, [(0, 1180), (W, 1180)], w=3.0, tone=(150, 122, 92))
    return im


def rack(im):
    """衣架：一横杆两立柱，挂一件素色衣裳，交领、两袖垂、下摆齐地。"""
    cx, base = 316, 1604
    for sx in (-84, 84):
        fill(im, [(cx + sx - 5, base), (cx + sx + 5, base), (cx + sx + 5, base - 322),
                  (cx + sx - 5, base - 322)], WOOD, amp=2, grain=0.12, alpha=250)
        fill(im, ell(cx + sx, base - 326, 7, 6, 10), WOOD, amp=1, alpha=250)
    fill(im, [(cx - 104, base - 330), (cx + 104, base - 330), (cx + 104, base - 314),
              (cx - 104, base - 314)], WOOD, amp=2, alpha=250)
    line(im, [(cx - 104, base - 330), (cx + 104, base - 330)], w=2.8, tone=WOOD_D)
    # 衣身：肩宽、腰略收、下摆展开
    fill(im, [(cx - 58, base - 316), (cx + 58, base - 316), (cx + 46, base - 236),
              (cx + 52, base - 176), (cx + 74, base - 92), (cx + 40, base - 74),
              (cx - 40, base - 74), (cx - 74, base - 92), (cx - 52, base - 176),
              (cx - 46, base - 236)], ROBE, amp=2.6, grain=0.11, alpha=250)
    line(im, [(cx - 58, base - 316), (cx - 46, base - 236), (cx - 52, base - 176),
              (cx - 74, base - 92), (cx - 40, base - 74)], w=2.6, tone=(184, 168, 146))
    line(im, [(cx + 58, base - 316), (cx + 46, base - 236), (cx + 52, base - 176),
              (cx + 74, base - 92), (cx + 40, base - 74)], w=2.6, tone=(184, 168, 146))
    line(im, [(cx - 40, base - 74), (cx + 40, base - 74)], w=2.4, tone=(184, 168, 146))
    # 交领：两道斜线，领口露一点里色
    fill(im, [(cx - 30, base - 316), (cx, base - 268), (cx + 30, base - 316),
              (cx + 16, base - 316), (cx, base - 288), (cx - 16, base - 316)],
         (198, 182, 162), amp=1.4, alpha=235)
    line(im, [(cx - 30, base - 316), (cx, base - 268), (cx + 30, base - 316)], w=2.4,
         tone=(178, 160, 138))
    # 袖：两条软垂
    for sxn in (-1, 1):
        fill(im, [(cx + sxn * 56, base - 308), (cx + sxn * 84, base - 300),
                  (cx + sxn * 86, base - 120), (cx + sxn * 62, base - 108)],
             (220, 206, 186), amp=2, alpha=248)
        line(im, [(cx + sxn * 56, base - 308), (cx + sxn * 84, base - 300),
                  (cx + sxn * 86, base - 120), (cx + sxn * 62, base - 108)], w=2.2,
             tone=(190, 174, 152), alpha=190)
        for k in range(3):
            line(im, [(cx + sxn * (62 + k * 5), base - 300), (cx + sxn * (66 + k * 7), base - 130)],
                 w=1.6, tone=(202, 188, 168), alpha=140, passes=1)
    # 腰带：一条垂下来
    fill(im, [(cx - 16, base - 250), (cx + 16, base - 250), (cx + 22, base - 176),
              (cx + 4, base - 150), (cx - 14, base - 166)], (186, 148, 126),
         amp=1.6, alpha=245)
    uniq_placeholder = None
    return im


def table(im):
    """妆台：一张矮案，台面上一面鸾镜、一盏小灯。"""
    x0, x1, top = 826, 1210, 1240
    fill(im, [(x0, top), (x1, top), (x1, top + 16), (x0, top + 16)], TABLE,
         amp=2, grain=0.13, alpha=250)
    line(im, [(x0, top), (x1, top)], w=2.6, tone=(110, 82, 58))
    line(im, [(x0, top + 16), (x1, top + 16)], w=2.4, tone=(110, 82, 58))
    for lx in (x0 + 30, x1 - 30):
        fill(im, [(lx - 8, top + 16), (lx + 8, top + 16), (lx + 8, top + 132),
                  (lx - 8, top + 132)], WOOD, amp=1.8, alpha=248)
    # 镜：椭圆，背铸鸾（只画一枚鸟纹绕边），镜面照见远山
    mx, my, rx, ry = 1000, 1030, 108, 132
    fill(im, ell(mx, my, rx + 8, ry + 8, 26), (150, 120, 88), amp=2, alpha=250)
    fill(im, ell(mx, my, rx, ry, 30), MIRROR, amp=2.4, grain=0.08, alpha=250)
    # 镜中的山：一道远脊，两道淡
    fill(im, [(mx - rx + 14, my + 22), (mx - 62, my - 22), (mx - 18, my + 6),
              (mx + 30, my - 34), (mx + 74, my + 4), (mx + rx - 12, my + 20),
              (mx + rx - 12, my + ry - 18), (mx - rx + 14, my + ry - 18)],
         (190, 200, 194), amp=2, grain=0.08, alpha=200)
    line(im, [(mx - rx + 14, my + 22), (mx - 62, my - 22), (mx - 18, my + 6),
              (mx + 30, my - 34), (mx + 74, my + 4), (mx + rx - 12, my + 20)],
         w=2.0, tone=(160, 172, 168), alpha=170)
    # 镜缘鸾纹：鸟身一笔，尾三笔
    line(im, [(mx - 78, my - 92), (mx - 52, my - 106), (mx - 40, my - 88),
              (mx - 58, my - 76)], w=2.2, tone=(150, 120, 88), alpha=200)
    for k in range(3):
        line(im, [(mx - 40, my - 88), (mx - 26 - k * 6, my - 74 + k * 10)], w=1.8,
             tone=(150, 120, 88), alpha=170, passes=1)
    # 镜座
    fill(im, [(mx - 40, top - 26), (mx + 40, top - 26), (mx + 30, top),
              (mx - 30, top)], (140, 108, 78), amp=1.6, alpha=248)
    # 灯：一盏小油灯，火苗是全图最亮
    lx = 866
    for k, a in [(150, 40), (96, 60), (58, 90)]:
        fill(im, ell(lx, top - 62, k, int(k * .8), 34), (252, 226, 176), amp=2, alpha=a)
    fill(im, [(lx - 20, top - 8), (lx + 20, top - 8), (lx + 14, top - 44),
              (lx - 14, top - 44)], (176, 140, 96), amp=1.5, alpha=250)
    fill(im, [(lx - 6, top - 46), (lx + 6, top - 46), (lx + 4, top - 56),
              (lx - 4, top - 56)], (232, 220, 196), amp=1, alpha=245)
    fill(im, [(lx, top - 58), (lx + 9, top - 92), (lx + 2, top - 126),
              (lx - 8, top - 92)], LAMP, amp=1.2, grain=0.04, alpha=252)
    fill(im, [(lx, top - 62), (lx + 5, top - 88), (lx + 1, top - 106),
              (lx - 4, top - 88)], (252, 232, 190), amp=1, alpha=230)
    return im


def windowlight(im):
    """窗光落在地上：一块斜斜的亮，窗棂的影子在里面。"""
    pts = [(222, 1200), (612, 1200), (704, 1534), (288, 1534)]
    fill(im, pts, (204, 186, 156), amp=3, grain=0.12, alpha=120)
    for k in range(1, 3):
        x = 214 + (600 - 214) * k / 3
        line(im, [(x, 1200), (x + 100, 1520)], w=6, tone=(176, 156, 128), alpha=90,
             passes=1, jit=5, taper=True)
    line(im, [(310, 1360), (652, 1360)], w=6, tone=(176, 156, 128), alpha=90,
         passes=1, jit=5, taper=True)
    return im


def shadow(im):
    """案与衣架在地上的一层影，别让东西浮起来。"""
    for cx, cy, rx, ry, a in [(1018, 1382, 190, 26, 150), (318, 1616, 110, 20, 130)]:
        fill(im, ell(cx, cy, rx, ry, 20), (140, 112, 86), amp=2, alpha=a)
    return im


def scene(im, final=False):
    im = wall(im)
    im = floor(im)
    im = windowlight(im)
    im = window(im)
    im = shadow(im)
    im = rack(im)
    im = table(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-200, -240, W + 200, H + 180], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(170))
    ink = Image.new("RGB", (W, H), (92, 78, 62))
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
                         mask.point(lambda v: int(v * 0.84)))
    d = ImageDraw.Draw(im, "RGBA")
    for pts in [[(0, 1180), (W, 1180)], [(150, 268), (604, 268)], [(150, 748), (604, 748)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (30,), width=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "天净沙 · 离愁", "元 · 李致远", [
            "敲风修竹珊珊，",
            "润花小雨斑斑，",
            "有恨心情懒懒。",
            "一声长叹，",
            "临鸾不画眉山。",
        ], title_xy=(88, 128), ink=(58, 48, 40), sub=(104, 88, 74),
           rule=(176, 132, 88))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第007课-素描.png"),
                        ("color", "第007课-上色.png"),
                        ("final", "第007课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
