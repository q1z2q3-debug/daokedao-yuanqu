# -*- coding: utf-8 -*-
"""元曲主图 005 天净沙·即事（乔吉）

照《画法-主图-示例》：素描 → 上色 → 成片。
一图一面目：这一幅不画全景，画「从门里往外看」——门框是画框，
院子里花柳莺燕都满，一个小姑娘的背影站在门槛上，脸不给人看。
主视线由内向外；色只添一味嫩粉（花与裙），其余仍是纸、墨、木、绿。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)

R = random.Random(20260505)

WALL = (232, 224, 202)
WALL_D = (214, 204, 180)
GROUND = (222, 214, 186)
STONE = (206, 202, 186)
WOOD = (128, 100, 72)
WOOD_D = (96, 74, 52)
GREEN = (168, 192, 120)
GREEN_D = (132, 164, 96)
PINK = (226, 154, 156)
PINK_L = (240, 186, 182)
BIRD = (72, 62, 50)
HAIR = (48, 42, 38)
SKIN = (238, 208, 180)
DRESS = (238, 200, 196)
SASH = (196, 132, 120)

FR_L, FR_R, FR_T = 132, 1196, 118   # 门框内沿


def wall(im):
    """屋里一堵墙、一片天，都是淡的。"""
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3, grain=0.12, alpha=245)
    fill(im, [(FR_L, FR_T), (FR_R, FR_T), (FR_R, 900), (FR_L, 900)],
         (206, 220, 208), amp=4, grain=0.13, alpha=240)
    for k in range(3):
        y = FR_T + 180 + k * 90
        line(im, [(FR_L + 40, y), (FR_R - 40, y - 16)], w=14,
             tone=(232, 236, 226), alpha=80, passes=1, jit=10, taper=True)
    # 院墙：外头还有一道矮墙
    fill(im, [(FR_L, 900), (FR_R, 900), (FR_R, 980), (FR_L, 980)],
         (242, 236, 220), amp=2, alpha=245)
    line(im, [(FR_L, 900), (FR_R, 900)], w=2.6, tone=(184, 172, 148))
    return im


def ground(im):
    fill(im, [(FR_L, 980), (FR_R, 980), (FR_R, H), (FR_L, H)], GROUND, amp=3.4, grain=0.13)
    # 砖缝
    for k in range(6):
        y = 1010 + k * 118
        line(im, [(FR_L, y), (FR_R, y + 6)], w=2.0, tone=(200, 194, 174), alpha=150)
    for k in range(9):
        x = FR_L + 20 + k * 120
        line(im, [(x, 1010 + (k % 6) * 118), (x, 1128 + (k % 6) * 118)], w=1.6,
             tone=(204, 198, 178), alpha=110, passes=1)
    # 台阶两道，往上收
    for k, y in enumerate([1290, 1400]):
        fill(im, [(FR_L, y), (FR_R, y), (FR_R, y + 40), (FR_L, y + 40)],
             (214, 208, 190), amp=2, alpha=240)
        line(im, [(FR_L, y), (FR_R, y)], w=2.2, tone=(188, 182, 164), alpha=170)
    # 门槛：一道高起来的木槛
    fill(im, [(FR_L, 1592), (FR_R, 1592), (FR_R, 1646), (FR_L, 1646)],
         (178, 150, 116), amp=2, alpha=248)
    line(im, [(FR_L, 1592), (FR_R, 1592)], w=2.6, tone=(140, 112, 82))
    line(im, [(FR_L, 1646), (FR_R, 1646)], w=2.4, tone=(140, 112, 82))
    return im


def frame(im):
    """门框：左右两根立柱、一道横枋，压在画边上，替我们取景。"""
    for x0, x1 in [(0, FR_L), (FR_R, W)]:
        fill(im, [(x0, 0), (x1, 0), (x1, H), (x0, H)], WOOD, amp=2.6, grain=0.14, alpha=250)
        line(im, [(x0, 0), (x1, 0)], w=2.4, tone=WOOD_D)
        # 木纹
        for k in range(5):
            x = x0 + 16 + k * (x1 - x0 - 32) / 4
            line(im, [(x, 40), (x - 8, 560), (x + 6, 1080), (x, H - 30)], w=2.0,
                 tone=WOOD_D, alpha=130, passes=1, jit=2)
    fill(im, [(0, 0), (W, 0), (W, FR_T), (0, FR_T)], WOOD, amp=2.6, grain=0.14, alpha=250)
    line(im, [(0, FR_T), (W, FR_T)], w=2.6, tone=WOOD_D)
    # 框内描一道细边，界线清楚
    line(im, [(FR_L, FR_T), (FR_L, H)], w=2.2, tone=WOOD_D, alpha=200)
    line(im, [(FR_R, FR_T), (FR_R, H)], w=2.2, tone=WOOD_D, alpha=200)
    return im


def willow(im):
    """柳从左上垂下来，梢子点到窗心。"""
    x, y = 648, 118
    trunk = [(x, FR_T - 4), (x - 8, 210), (x + 6, 300)]
    branch(im, trunk, 11, 4.4, (128, 112, 84), steps=18)
    for dx, dy in [(-46, -30), (40, -26)]:
        branch(im, [(x + 4, 292), (x + dx * .6, 292 + dy * .7), (x + dx, 292 + dy)],
               5.2, 1.6, (128, 112, 84), steps=14)
    for k in range(30):
        sx = x + R.uniform(-72, 72); sy = 300 + R.uniform(-30, 14)
        L = R.uniform(220, 430); bend = R.uniform(4, 34)
        line(im, [(sx, sy), (sx + bend * .3, sy + L * .35),
                  (sx + bend, sy + L * .7), (sx + bend * .5, sy + L)],
             w=2.2, tone=(158, 186, 110), alpha=230, passes=1, jit=1.8)
    for _ in range(80):
        x2, y2 = x + R.uniform(-80, 90), R.uniform(300, 700)
        dab(im, [(x2, y2)], (146, 178, 98), r=3.6, n=3, alpha=225)
    return im


def blossoms(im):
    """花丛：从右下角涌上来，一团粉，底下压绿。"""
    base = [(FR_R, 1000), (FR_R - 130, 1050), (FR_R - 260, 1180),
            (FR_R - 300, 1400), (FR_R - 180, 1560), (FR_R, 1600)]
    fill(im, base, (188, 206, 150), amp=3, grain=0.14, alpha=235)
    for k in range(7):
        bx0, by0 = FR_R - R.uniform(40, 150), 1600
        bx1 = FR_R - R.uniform(60, 280); by1 = R.uniform(1080, 1300)
        branch(im, [(bx0, by0), ((bx0 + bx1) / 2, (by0 + by1) / 2 + 30), (bx1, by1)],
               5.0, 1.6, (132, 116, 88), steps=16)
    for _ in range(120):
        x = R.uniform(FR_R - 300, FR_R); y = R.uniform(1010, 1580)
        t = (x - (FR_R - 300)) / 300
        if y > 1560 - t * 60:
            continue
        dab(im, [(x, y)], (200, 176, 132) if R.random() < .2 else GREEN_D,
            r=R.uniform(3, 6), n=4, alpha=210)
    # 花：三朵一团
    for _ in range(42):
        cx = R.uniform(FR_R - 290, FR_R - 10); cy = R.uniform(1040, 1560)
        r = R.uniform(7, 13)
        for k in range(5):
            a = k * 2 * math.pi / 5 + R.uniform(-.2, .2)
            fill(im, ell(cx + r * .7 * math.cos(a), cy + r * .7 * math.sin(a),
                         r * .62, r * .62, 10),
                 PINK if R.random() < .7 else PINK_L, amp=1.4, alpha=225)
        fill(im, ell(cx, cy, r * .38, r * .38, 8), (232, 198, 130), amp=1, alpha=235)
    return im


def birds(im):
    """莺一对在柳上，燕一对在院心飞。"""
    for bx, by, s in [(452, 452, 1.0), (548, 512, .8)]:
        fill(im, ell(bx, by, 15 * s, 10 * s, 14), (206, 178, 96), amp=1.2, alpha=245)
        line(im, ell(bx, by, 15 * s, 10 * s, 14) + [(bx + 15 * s, by)], w=2.2)
        fill(im, ell(bx + 12 * s, by - 7 * s, 6.5 * s, 6.5 * s, 10), (214, 190, 112), amp=1)
        line(im, [(bx + 17 * s, by - 9 * s), (bx + 27 * s, by - 6 * s)], w=1.8,
             tone=(212, 140, 60))
        line(im, [(bx - 14 * s, by), (bx - 28 * s, by + 8 * s)], w=2.2, tone=(168, 140, 72))
    for gx, gy, s in [(760, 600, 1.05), (900, 690, .9)]:
        line(im, [(gx - 32 * s, gy), (gx - 9 * s, gy - 14 * s), (gx, gy - 4 * s),
                  (gx + 9 * s, gy - 15 * s), (gx + 32 * s, gy - 2 * s)],
             w=3.2, tone=BIRD, jit=1.1)
        line(im, [(gx - 32 * s, gy), (gx - 44 * s, gy + 8 * s)], w=2.2, tone=BIRD, passes=1)
        line(im, [(gx + 32 * s, gy - 2 * s), (gx + 44 * s, gy + 6 * s)], w=2.2,
             tone=BIRD, passes=1)
        fill(im, ell(gx, gy + 1, 8 * s, 4.4 * s, 12), BIRD, amp=1, alpha=232)
    return im


def butterflies(im):
    for cx, cy, s in [(600, 1010, 1.0), (520, 1240, .8)]:
        for side in (-1, 1):
            fill(im, ell(cx + side * 12 * s, cy - 6 * s, 12 * s, 14 * s, 12),
                 (238, 220, 236), amp=1.4, alpha=200)
            line(im, ell(cx + side * 12 * s, cy - 6 * s, 12 * s, 14 * s, 12) + [(cx + side * 12 * s, cy + 16 * s)],
                 w=1.6, tone=(186, 160, 170), alpha=180)
        line(im, [(cx, cy + 8 * s), (cx, cy - 20 * s)], w=2.2, tone=BIRD, passes=1, taper=True)
        line(im, [(cx, cy - 18 * s), (cx - 8 * s, cy - 28 * s)], w=1.6, tone=BIRD, passes=1)
        line(im, [(cx, cy - 18 * s), (cx + 8 * s, cy - 28 * s)], w=1.6, tone=BIRD, passes=1)
    return im


def girl(im):
    """小姑娘背影：站在门槛内，侧背对着我们，脸不画。"""
    cx, feet = 700, 1600
    h = 250
    # 影
    fill(im, ell(cx + 6, feet + 6, 46, 14, 16), (196, 190, 172), amp=1.4, alpha=180)
    # 裙：两片下摆，襦在上
    fill(im, [(cx - 30, feet - 96), (cx + 32, feet - 96), (cx + 54, feet),
              (cx - 50, feet)], DRESS, amp=2.2, grain=0.12, alpha=250)
    line(im, [(cx - 30, feet - 96), (cx - 50, feet)], w=2.4, tone=(210, 158, 156))
    line(im, [(cx + 32, feet - 96), (cx + 54, feet)], w=2.4, tone=(210, 158, 156))
    line(im, [(cx - 50, feet), (cx + 54, feet)], w=2.6, tone=(210, 158, 156))
    # 裙褶
    for dx in (-18, 0, 18):
        line(im, [(cx + dx, feet - 92), (cx + dx * 1.4, feet - 6)], w=1.8,
             tone=(214, 168, 164), alpha=170, passes=1, jit=1.2)
    # 上身
    fill(im, [(cx - 26, feet - 160), (cx + 26, feet - 160), (cx + 34, feet - 92),
              (cx - 32, feet - 92)], (244, 214, 206), amp=1.8, alpha=248)
    line(im, [(cx - 26, feet - 160), (cx - 32, feet - 92)], w=2.2, tone=(216, 170, 166))
    line(im, [(cx + 26, feet - 160), (cx + 34, feet - 92)], w=2.2, tone=(216, 170, 166))
    # 腰带
    fill(im, [(cx - 30, feet - 112), (cx + 32, feet - 112), (cx + 32, feet - 98),
              (cx - 30, feet - 98)], SASH, amp=1.2, alpha=240)
    # 手臂：左手垂着，右手提着裙
    line(im, [(cx - 24, feet - 148), (cx - 40, feet - 120), (cx - 34, feet - 92)],
         w=8, tone=(240, 208, 196))
    line(im, [(cx + 24, feet - 148), (cx + 42, feet - 124), (cx + 38, feet - 100)],
         w=8, tone=(240, 208, 196))
    fill(im, ell(cx - 34, feet - 92, 6, 5, 10), SKIN, amp=1, alpha=240)
    fill(im, ell(cx + 38, feet - 100, 6, 5, 10), SKIN, amp=1, alpha=240)
    # 颈与头（只到耳后，不画脸）
    line(im, [(cx - 4, feet - 160), (cx - 2, feet - 178)], w=10, tone=SKIN)
    fill(im, ell(cx, feet - 196, 26, 28, 18), SKIN, amp=1.4, alpha=248)
    fill(im, ell(cx - 2, feet - 200, 27, 28, 18), HAIR, amp=1.8, alpha=250)
    # 双髻
    for dx in (-20, 20):
        fill(im, ell(cx + dx, feet - 224, 11, 11, 12), HAIR, amp=1.2, alpha=250)
        line(im, ell(cx + dx, feet - 224, 11, 11, 12) + [(cx + dx, feet - 214)], w=1.8,
             tone=(70, 62, 56), alpha=180)
    # 发绳
    for dx in (-20, 20):
        line(im, [(cx + dx - 5, feet - 210), (cx + dx + 5, feet - 208)], w=2.2,
             tone=(196, 116, 108))
    # 一点点侧脸的耳与腮，不画五官
    fill(im, ell(cx - 22, feet - 192, 5, 7, 10), (232, 196, 170), amp=1, alpha=235)
    return im


def petals(im):
    for _ in range(16):
        x, y = R.uniform(FR_L + 40, FR_R - 40), R.uniform(1620, 1740)
        fill(im, ell(x, y, R.uniform(6, 11), R.uniform(4, 6), 10), PINK, amp=1.2,
             alpha=R.randint(160, 225))
    return im


def scene(im, final=False):
    im = wall(im)
    im = ground(im)
    im = willow(im)
    im = blossoms(im)
    im = birds(im)
    im = butterflies(im)
    im = girl(im)
    im = petals(im)
    im = frame(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-260, -300, W + 260, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (250, 244, 230))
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
    for pts in [[(FR_L, 0), (FR_L, H)], [(FR_R, 0), (FR_R, H)],
                [(0, 980), (FR_R, 980)], [(0, 1592), (FR_R, 1592)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (30,), width=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "天净沙 · 即事", "元 · 乔吉", [
            "莺莺燕燕春春，",
            "花花柳柳真真。",
            "事事风风韵韵，",
            "娇娇嫩嫩，",
            "停停当当人人。",
        ], title_xy=(88, 128), ink=(60, 52, 46), sub=(110, 96, 82),
           rule=(184, 132, 88))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第005课-素描.png"),
                        ("color", "第005课-上色.png"),
                        ("final", "第005课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
