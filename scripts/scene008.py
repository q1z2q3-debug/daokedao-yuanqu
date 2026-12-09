# -*- coding: utf-8 -*-
"""元曲主图 008 大德歌·春（关汉卿）

照《画法-主图-示例》：素描 → 上色 → 成片。
一图一面目：这一幅仰看檐口——瓦当压住天，燕子在檐下衔泥，
柳枝从左边垂进来，子规站在枝上叫；门下没有人，路是空的。
主视线由檐往下落到空门；色只添一味柳绿，其余纸、瓦、灰。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)

R = random.Random(20260808)

SKY = (238, 232, 212)
TILE = (110, 96, 78)
TILE_L = (142, 124, 98)
TILE_D = (86, 74, 60)
RAFT = (176, 150, 112)
WILLOW = (158, 182, 112)
WILLOW_D = (126, 152, 92)
CATKIN = (248, 244, 228)
BIRD = (138, 90, 70)
BIRD_D = (104, 66, 52)
BIRD_W = (222, 200, 178)
HUT = (226, 216, 194)
DOOR = (96, 86, 72)
GROUND = (216, 212, 184)
MTN = (200, 208, 190)


def sky(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=4, grain=0.12, alpha=245)
    fill(im, [(0, 620), (400, 606), (820, 630), (1328, 612), (1328, 1100), (0, 1100)],
         (228, 228, 204), amp=5, grain=0.12, alpha=150)
    # 远山一道，只露脊
    fill(im, [(0, 1010), (200, 976), (420, 1006), (640, 970), (880, 1004),
              (1120, 972), (1328, 998), (1328, 1120), (0, 1120)],
         MTN, amp=4, grain=0.10, alpha=200)
    line(im, [(0, 1010), (200, 976), (420, 1006), (640, 970), (880, 1004),
              (1120, 972), (1328, 998)], w=2.0, tone=(170, 182, 166), alpha=140)
    return im


def eave(im):
    """仰看檐口：一条瓦坡压住天，瓦当一排压在沿上，椽头一排藏在沿下。"""
    def edge_y(x):
        if x <= 700:
            return 206 + 30 * (x / 700.0)
        return 236 - 40 * ((x - 700) / 628.0)

    band = [(0, -10), (W, -10), (W, 196), (700, 236), (0, 206)]
    fill(im, band, TILE, amp=2.4, grain=0.13, alpha=252)
    # 瓦垄：顺坡的窄线
    for k in range(21):
        x = -30 + k * 66
        y0 = -10
        y1 = edge_y(x) + 6
        line(im, [(x, y0), (x + 22, y1)], w=6, tone=TILE_L, alpha=140, passes=1, jit=2)
    # 沿口厚边
    edge = [(0, 206), (700, 236), (W, 196), (W, 226), (700, 266), (0, 236)]
    fill(im, edge, TILE_D, amp=2, grain=0.1, alpha=250)
    line(im, [(0, 206), (700, 236), (W, 196)], w=3.4, tone=(68, 58, 46))
    # 瓦当：正压在这条沿上
    for k in range(20):
        x = 18 + k * 68
        y = edge_y(x) + 12
        fill(im, ell(x, y, 14, 14, 16), TILE_L, amp=1.5, alpha=250)
        line(im, ell(x, y, 14, 14, 16) + [(x + 14, y)], w=2.0, tone=TILE_D)
        line(im, [(x - 5, y), (x + 5, y)], w=1.6, tone=TILE_D, passes=1)
    # 椽头：沿下一排短木
    for k in range(18):
        x = 40 + k * 74
        y = edge_y(x) + 38
        fill(im, ell(x, y, 11, 8, 12), RAFT, amp=1.4, alpha=246)
        line(im, ell(x, y, 11, 8, 12) + [(x + 11, y)], w=1.6, tone=(146, 122, 88))
    return im


def nest(im):
    """檐下燕巢：泥巢一只，两只燕衔泥回来，一停一飞。"""
    cx, cy = 966, 372
    fill(im, ell(cx, cy, 46, 26, 22) + [(cx + 46, cy + 6), (cx - 46, cy + 6)],
         (150, 122, 92), amp=2.2, grain=0.16, alpha=250)
    line(im, ell(cx, cy, 46, 26, 22) + [(cx + 46, cy + 4)], w=2.6, tone=(112, 88, 64))
    for k in range(14):
        x = cx + R.uniform(-40, 40); y = cy + R.uniform(-20, 6)
        line(im, [(x, y), (x + R.uniform(-12, 12), y + R.uniform(4, 14))],
             w=2.0, tone=(176, 148, 108), alpha=210, passes=1)
    # 停在巢沿的燕：一只立巢边，一只正飞回，剪尾拖两条长线
    for bx, by, s_, flip, perch in [(cx - 4, cy - 30, 1.32, 1, True),
                                    (cx + 92, cy - 104, 1.2, -1, False)]:
        # 剪尾（两条长飘带）
        for dy in (-4, 4):
            line(im, [(bx - flip * 14 * s_, by + 4 * s_),
                      (bx - flip * 44 * s_, by + (6 + dy) * s_),
                      (bx - flip * 66 * s_, by + (2 + dy * 2.2) * s_)],
                 w=2.2, tone=BIRD, passes=2, jit=1.2)
        # 身
        fill(im, ell(bx, by + 3 * s_, 15 * s_, 8.5 * s_, 14), BIRD, amp=1.4, alpha=250)
        line(im, ell(bx, by + 3 * s_, 15 * s_, 8.5 * s_, 14) + [(bx + 15 * s_, by + 3 * s_)],
             w=2.2, tone=BIRD_D, alpha=200)
        # 翅：一撇压在身上
        line(im, [(bx - flip * 4 * s_, by + 1 * s_), (bx - flip * 18 * s_, by - 14 * s_),
                  (bx - flip * 30 * s_, by + 1 * s_),
                  (bx - flip * 16 * s_, by + 7 * s_)],
             w=2.6, tone=BIRD_D, alpha=230, passes=1)
        # 头与喙
        fill(im, ell(bx + flip * 12 * s_, by - 4 * s_, 7 * s_, 6.4 * s_, 12), BIRD_D, amp=1, alpha=250)
        line(im, [(bx + flip * 18 * s_, by - 5 * s_), (bx + flip * 25 * s_, by - 3 * s_)],
             w=2.0, tone=(228, 184, 96))
        # 眼里一点白
        fill(im, ell(bx + flip * 11 * s_, by - 5.5 * s_, 1.8, 1.8, 6), (238, 230, 210), amp=1, alpha=210)
        # 衔的泥
        fill(im, ell(bx + flip * 26 * s_, by - 2 * s_, 4.2 * s_, 3.2 * s_, 8),
             (168, 136, 96), amp=1, alpha=246)
        # 爪
        if perch:
            for dx in (2, 7):
                line(im, [(bx + (dx - 6) * s_, by + 10 * s_), (bx + (dx - 6) * s_, by + 18 * s_),
                          (bx + (dx - 4) * s_, by + 20 * s_)],
                     w=1.8, tone=(206, 176, 132), passes=1)
    return im


def willow(im):
    """柳枝：从左上垂进来，梢子带絮。"""
    x, y = -30, 764
    trunk = [(x, y - 40), (120, 754), (250, 766)]
    branch(im, trunk, 9, 4, (132, 116, 84), steps=18)
    for k in range(30):
        sx = R.uniform(-20, 300); sy = R.uniform(744, 780)
        L = R.uniform(160, 340); bend = R.uniform(-24, 30)
        line(im, [(sx, sy), (sx + bend * .4, sy + L * .35),
                  (sx + bend, sy + L * .72), (sx + bend * .6, sy + L)],
             w=2.2, tone=WILLOW, alpha=228, passes=1, jit=1.8)
    for _ in range(60):
        x2, y2 = R.uniform(-20, 330), R.uniform(752, 1060)
        dab(im, [(x2, y2)], WILLOW_D, r=3.4, n=3, alpha=225)
    return im


def catkins(im):
    """柳絮：白的，轻的，往右上飘；地上落几团。"""
    for _ in range(38):
        x = R.uniform(560, 1260)
        y = R.uniform(340, 980) + (x - 560) * 0.10
        t = R.uniform(.6, 1.7)
        fill(im, ell(x, y, 4 + t * 3, 3 + t * 2.4, 10), CATKIN, amp=1, alpha=R.randint(150, 235))
    for _ in range(6):
        x, y = R.uniform(140, 1180), R.uniform(1600, 1720)
        fill(im, ell(x, y, R.uniform(16, 30), R.uniform(7, 12), 14), (242, 238, 218),
             amp=1.6, alpha=200)
    return im


def cuckoo(im):
    """子规：站在柳枝上，张口叫，三道声线，都朝「归」的方向。"""
    bx, by = 452, 812
    fill(im, ell(bx, by, 22, 14, 18), BIRD, amp=1.4, alpha=250)
    line(im, ell(bx, by, 22, 14, 18) + [(bx + 22, by)], w=2.2, tone=BIRD_D)
    fill(im, ell(bx + 18, by - 9, 8, 8, 12), BIRD_D, amp=1)
    line(im, [(bx + 25, by - 11), (bx + 34, by - 8)], w=2.2, tone=(226, 168, 92))
    # 尾：长，往下
    line(im, [(bx - 20, by + 4), (bx - 46, by + 12), (bx - 62, by + 6)], w=2.6, tone=BIRD_D)
    line(im, [(bx - 20, by + 4), (bx - 44, by + 18), (bx - 58, by + 16)], w=2.2, tone=BIRD_D)
    # 翅
    line(im, [(bx - 2, by), (bx - 16, by - 18), (bx - 26, by - 8)], w=2.4, tone=(120, 78, 60))
    # 爪
    line(im, [(bx - 4, by + 13), (bx - 6, by + 24)], w=1.8, tone=(150, 130, 96), passes=1)
    line(im, [(bx + 6, by + 13), (bx + 8, by + 24)], w=1.8, tone=(150, 130, 96), passes=1)
    # 声线
    for k in range(3):
        r0 = 26 + k * 12
        pts = [(bx + 40 + r0 * math.cos(a), by - 12 - r0 * math.sin(a) * .5)
               for a in [-0.5 + i * 0.13 for i in range(9)]]
        line(im, pts, w=2.2, tone=(190, 160, 120), alpha=140, passes=1, jit=1.6)
    return im


def gate(im):
    """院门：一扇开着，门内是黑的；门框是暖木。"""
    cx, base = 700, 1330
    w, h = 300, 250
    # 一段院墙：门不是孤零零一块板
    fill(im, [(400, base), (1010, base), (1010, 1104), (400, 1104)],
         HUT, amp=2.6, grain=0.13, alpha=248)
    line(im, [(400, 1104), (1010, 1104)], w=2.6, tone=(150, 138, 114))
    line(im, [(400, 1104), (400, base)], w=2.4, tone=(150, 138, 114))
    # 墙头压瓦
    fill(im, [(386, 1104), (1024, 1104), (1024, 1128), (386, 1128)],
         (122, 110, 92), amp=1.8, alpha=250)
    for k in range(13):
        x = 396 + k * 50
        line(im, [(x, 1104), (x, 1130)], w=1.6, tone=(92, 82, 68), alpha=160, passes=1)
    # 门框
    for x0 in (cx - w / 2 - 22, cx + w / 2):
        fill(im, [(x0, base), (x0 + 22, base), (x0 + 22, base - h - 26),
                  (x0, base - h - 26)], (150, 124, 90), amp=2, grain=0.12, alpha=250)
        line(im, [(x0, base), (x0, base - h - 26)], w=2.2, tone=(112, 90, 66))
    fill(im, [(cx - w / 2 - 22, base - h - 44), (cx + w / 2 + 22, base - h - 44),
              (cx + w / 2 + 22, base - h - 22), (cx - w / 2 - 22, base - h - 22)],
         (150, 124, 90), amp=2, alpha=250)
    # 门内暗
    fill(im, [(cx - w / 2, base), (cx + w / 2 - 40, base),
              (cx + w / 2 - 40, base - h), (cx - w / 2, base - h)],
         DOOR, amp=2, grain=0.1, alpha=245)
    # 门扇：一扇偏开
    fill(im, [(cx + w / 2 - 40, base), (cx + w / 2 - 40, base - h + 10),
              (cx + w / 2 + 6, base - h + 16), (cx + w / 2 + 6, base - 6)],
         (168, 142, 104), amp=2, grain=0.12, alpha=248)
    line(im, [(cx + w / 2 - 40, base), (cx + w / 2 - 40, base - h + 10)], w=2.2,
         tone=(120, 96, 70))
    for k in range(3):
        yy = base - 40 - k * 70
        line(im, [(cx + w / 2 - 32, yy), (cx + w / 2 + 2, yy - 4)], w=2.2,
             tone=(132, 106, 78), alpha=170, passes=1)
    # 门环
    ring(im, cx + w / 2 - 18, base - 130, 12, w=3.2, tone=(186, 152, 92), alpha=220)
    return im


def ground(im):
    fill(im, [(0, 1120), (W, 1120), (W, H), (0, H)], GROUND, amp=4, grain=0.13, alpha=245)
    # 石阶与路：从门下往外
    pts = [(cx0, 1352) for cx0 in []]
    fill(im, [(560, 1332), (840, 1332), (900, 1776), (500, 1776)],
         (208, 204, 176), amp=3.4, grain=0.13, alpha=235)
    for k in range(6):
        y = 1380 + k * 66
        line(im, [(560 + k * 6, y), (840 - k * 6, y + 4)], w=2.0,
             tone=(186, 182, 154), alpha=150)
    for _ in range(50):
        x, y = R.uniform(60, 1260), R.uniform(1400, 1740)
        line(im, [(x, y), (x + R.uniform(-8, 10), y - R.uniform(12, 26))],
             w=1.9, tone=(146, 166, 108), alpha=145, passes=1, jit=1.2)
    return im


def scene(im, final=False):
    im = sky(im)
    im = eave(im)
    im = nest(im)
    im = willow(im)
    im = cuckoo(im)
    im = ground(im)
    im = gate(im)
    im = catkins(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-260, -300, W + 260, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (248, 242, 226))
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
    for pts in [[(0, 1120), (W, 1120)], [(560, 1332), (840, 1332)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (30,), width=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "大德歌 · 春", "元 · 关汉卿", [
            "子规啼，不如归，",
            "道是春归人未归。",
            "几日添憔悴，",
            "虚飘飘柳絮飞。",
            "一春鱼雁无消息，",
            "则见双燕斗衔泥。",
        ], title_xy=(92, 268), ink=(58, 50, 42), sub=(104, 92, 76),
           rule=(182, 134, 86))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第008课-素描.png"),
                        ("color", "第008课-上色.png"),
                        ("final", "第008课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
