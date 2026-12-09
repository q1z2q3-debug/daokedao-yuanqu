# -*- coding: utf-8 -*-
"""元曲主图 009 大德歌·夏（关汉卿）

一图一面目：整幅由窗棂切成方格，人在屋里，眼在窗外。
窗外绿杨高、系马桩空着；窗内案上一枝石榴花，红得刺眼。
色只添石榴一味红，其余纸、木、绿灰。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260909)

SKY = (236, 230, 208)
WALL = (230, 218, 190)
WOOD = (168, 132, 88)
WOOD_D = (132, 102, 68)
LEAF = (146, 168, 104)
LEAF_D = (116, 140, 88)
RED = (176, 62, 52)
RED_D = (142, 44, 40)
MTN = (198, 206, 186)
STEP = (212, 206, 178)
MIRROR = (170, 176, 168)

WIN = (424, 152, 1176, 1046)


def outdoor(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.4, grain=0.12, alpha=246)
    # 远山与墙外的一段地
    fill(im, [(420, 880), (600, 846), (800, 872), (1000, 842), (1176, 866),
              (1176, 1080), (420, 1080)], MTN, amp=4, grain=0.1, alpha=200)
    line(im, [(420, 880), (600, 846), (800, 872), (1000, 842), (1176, 866)],
         w=2.0, tone=(172, 184, 168), alpha=140)
    # 石阶：往门口去
    fill(im, [(700, 900), (980, 900), (1040, 1080), (640, 1080)], STEP,
         amp=3.4, grain=0.12, alpha=235)
    for k in range(4):
        y = 920 + k * 40
        line(im, [(700 - k * 8, y), (980 + k * 8, y + 3)], w=2.0,
             tone=(188, 182, 154), alpha=150)
    # 绿杨：树干从窗下伸到画外
    branch(im, [(952, 1080), (940, 900), (930, 720), (946, 560)], 22, 10,
           (138, 120, 86), steps=22)
    for k in range(6):
        line(im, [(946, 560 + k * 8), (946 + R.uniform(-70, 70), 470 - k * 20),
                  (946 + R.uniform(-120, 120), 400 - k * 26)], w=5,
             tone=(150, 132, 96), passes=1)
    # 叶：一团一团压在窗子上半
    for _ in range(54):
        x = R.uniform(620, 1170); y = R.uniform(180, 700)
        r = R.uniform(18, 40)
        fill(im, ell(x, y, r, r * .92, 18), LEAF, amp=3, grain=0.14, alpha=R.randint(180, 236))
        if R.random() < .4:
            fill(im, ell(x + R.uniform(-14, 14), y + R.uniform(-12, 12), r * .62, r * .56, 16),
                 LEAF_D, amp=2.4, alpha=200)
    # 系马桩：空着，绳垂下来
    px, py = 806, 1000
    fill(im, [(px - 13, py), (px + 13, py), (px + 9, py - 168), (px - 9, py - 168)],
         WOOD_D, amp=2, grain=0.14, alpha=248)
    line(im, [(px - 9, py - 168), (px + 9, py - 168)], w=2.4, tone=(96, 72, 50))
    line(im, [(px + 9, py - 150), (px + 46, py - 92), (px + 58, py - 34),
              (px + 44, py + 6)], w=2.4, tone=(196, 172, 132), alpha=220, passes=1)
    line(im, [(px + 58, py - 34), (px + 92, py - 22)], w=2.0, tone=(196, 172, 132),
         alpha=180, passes=1)
    # 桩影
    fill(im, ell(px + 6, py + 6, 40, 10, 14), (198, 194, 168), amp=2, alpha=170)
    return im


def room(im):
    # 左墙：给题款一块整地
    fill(im, [(0, 0), (420, 0), (420, H), (0, H)], WALL, amp=3, grain=0.13, alpha=250)
    # 上墙一条、下墙一整块
    fill(im, [(420, 0), (W, 0), (W, 152), (420, 152)], WALL, amp=2.6, grain=0.12, alpha=250)
    fill(im, [(0, 1046), (W, 1046), (W, H), (0, H)], WALL, amp=3.2, grain=0.13, alpha=250)
    # 墙缝：一道横过窗下的水磨线
    line(im, [(0, 1046), (420, 1046)], w=2.0, tone=(204, 190, 162), alpha=160)
    return im


def lattice(im):
    x0, y0, x1, y1 = WIN
    # 窗框：外框厚，里框细分四栏三行
    fr = 22
    for r in [(x0, y0, x1, y0 + fr), (x0, y1 - fr, x1, y1),
              (x0, y0, x0 + fr, y1), (x1 - fr, y0, x1, y1)]:
        fill(im, [(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])],
             WOOD, amp=1.8, grain=0.12, alpha=250)
    # 棂条
    for i in range(1, 4):
        x = x0 + i * (x1 - x0) / 4.0
        fill(im, [(x - 7, y0), (x + 7, y0), (x + 7, y1), (x - 7, y1)],
             WOOD, amp=1.4, alpha=248)
    for j in range(1, 3):
        y = y0 + j * (y1 - y0) / 3.0
        fill(im, [(x0, y - 7), (x1, y - 7), (x1, y + 7), (x0, y + 7)],
             WOOD, amp=1.4, alpha=248)
    # 棂条上一点受光的边
    for i in range(1, 4):
        x = x0 + i * (x1 - x0) / 4.0
        line(im, [(x + 7, y0 + 20), (x + 7, y1 - 20)], w=1.8,
             tone=(196, 162, 116), alpha=120)
    # 竹帘：半垂，只遮上格
    for k in range(22):
        y = y0 + 8 + k * 8
        line(im, [(x0 + 24, y), (x1 - 24 - (0 if k < 8 else (k - 8) * 4), y)],
             w=3.0, tone=(212, 194, 158), alpha=150, passes=1)
    line(im, [(x0 + 26, y0 + 12), (x1 - 26, y0 + 12)], w=5, tone=WOOD_D, alpha=220)
    return im


def sill(im):
    x0, y0, x1, y1 = WIN
    fill(im, [(x0 - 26, y1), (x1 + 26, y1), (x1 + 26, y1 + 42), (x0 - 26, y1 + 42)],
         (182, 148, 102), amp=2.0, grain=0.12, alpha=250)
    line(im, [(x0 - 26, y1 + 42), (x1 + 26, y1 + 42)], w=2.6, tone=(138, 106, 72))
    fill(im, [(x0 - 26, y1 + 42), (x1 + 26, y1 + 42), (x1 + 40, y1 + 78), (x0 - 40, y1 + 78)],
         (204, 194, 166), amp=2.0, alpha=190)
    return im


def table(im):
    """案：一瓶石榴花，一面铜镜，都在窗下。"""
    ty, tx0, tx1 = 1272, 58, 400
    fill(im, [(tx0, ty), (tx1, ty), (tx1 + 10, ty + 34), (tx0 - 10, ty + 34)],
         WOOD, amp=2.2, grain=0.13, alpha=250)
    line(im, [(tx0, ty), (tx1, ty)], w=2.8, tone=(122, 92, 60))
    for x in (tx0 + 26, tx1 - 34):
        fill(im, [(x, ty + 34), (x + 18, ty + 34), (x + 18, ty + 150), (x, ty + 150)],
             WOOD_D, amp=2, alpha=245)
    # 花瓶
    vx, vy = 168, ty - 6
    fill(im, [(vx - 26, vy), (vx + 26, vy), (vx + 20, vy - 24), (vx + 12, vy - 34),
              (vx - 12, vy - 34), (vx - 20, vy - 24)], (96, 108, 100),
         amp=2, grain=0.12, alpha=250)
    line(im, [(vx - 26, vy), (vx + 26, vy)], w=2.2, tone=(74, 84, 78))
    line(im, [(vx - 20, vy - 24), (vx - 12, vy - 34)], w=1.8, tone=(74, 84, 78))
    # 石榴枝：一枝斜上，三朵红花、两个果
    branch(im, [(vx, vy - 34), (vx - 6, vy - 96), (vx + 22, vy - 168),
                (vx + 8, vy - 232)], 5, 2, (128, 110, 76), steps=16)
    for ang, ln in [(34, 120), (-18, 150), (72, 96)]:
        line(im, [(vx + 8, vy - 232), (vx + 8 + ln * math.sin(math.radians(ang)),
                                      vy - 232 - ln * math.cos(math.radians(ang)))],
             w=3.0, tone=(128, 110, 76), passes=1)
    for _ in range(9):
        x = vx + R.uniform(-30, 46); y = vy - R.uniform(120, 300)
        fill(im, ell(x, y, 14, 6, 12), (140, 156, 96), amp=1.6, alpha=220)
    for x, y, r in [(vx - 22, vy - 246, 22), (vx + 34, vy - 274, 24), (vx + 6, vy - 300, 18)]:
        fill(im, ell(x, y, r, r * .92, 18), RED, amp=2.2, grain=0.14, alpha=248)
        for k in range(5):
            a = k * math.pi / 2.6
            fill(im, ell(x + r * 1.1 * math.cos(a), y + r * .7 * math.sin(a), 7, 5, 10),
                 RED_D, amp=1.4, alpha=210)
    # 石榴果：两个，垂着
    for x, y in [(vx - 34, vy - 150), (vx + 42, vy - 120)]:
        fill(im, ell(x, y, 15, 17, 14), (162, 74, 52), amp=2, alpha=246)
        line(im, [(x, y - 16), (x, y - 26)], w=2.0, tone=(120, 96, 66))
        line(im, [(x - 5, y - 26), (x, y - 32), (x + 5, y - 26)], w=1.8,
             tone=(120, 96, 66), passes=1)
    # 铜镜：立着，照不出人，只照见窗格的一角
    mx, my = 330, ty - 58
    fill(im, ell(mx, my, 46, 42, 20), MIRROR, amp=2, grain=0.1, alpha=248)
    line(im, ell(mx, my, 46, 42, 20) + [(mx + 46, my)], w=2.4, tone=(118, 126, 118))
    fill(im, ell(mx, my, 34, 31, 20), (204, 210, 200), amp=1.6, alpha=210)
    line(im, [(mx - 34, my - 8), (mx - 34, my + 14), (mx + 22, my + 14)], w=2.0,
         tone=WOOD, passes=1)
    line(im, [(mx - 2, my + 46), (mx - 2, my + 62), (mx + 26, my + 74)], w=3.0, tone=WOOD_D)
    return im


def shade(im):
    # 窗前一片斜光：地上一条，案上一条
    fill(im, [(470, 1130), (1120, 1110), (1180, 1300), (520, 1310)],
         (246, 240, 220), amp=3, grain=0.08, alpha=120)
    for _ in range(26):
        x, y = R.uniform(60, 400), R.uniform(1330, 1500)
        fill(im, ell(x, y, R.uniform(10, 26), R.uniform(4, 8), 10),
             (208, 198, 172), amp=1.4, alpha=110)
    return im


def scene(im, final=False):
    im = outdoor(im)
    im = room(im)
    im = lattice(im)
    im = sill(im)
    im = table(im)
    im = shade(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-260, -300, W + 260, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (246, 240, 222))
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
    for pts in [[(420, 0), (420, H)], [(424, 1046), (1176, 1046)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (35,), width=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "大德歌 · 夏", "元 · 关汉卿", [
            "俏冤家，在天涯，",
            "偏那里绿杨堪系马。",
            "困坐南窗下，",
            "数对清风想念他。",
            "蛾眉淡了教谁画？",
            "瘦岩岩羞带石榴花。",
        ], title_xy=(64, 236), ink=(56, 48, 40), sub=(102, 90, 74),
           rule=(176, 70, 58))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第009课-素描.png"),
                        ("color", "第009课-上色.png"),
                        ("final", "第009课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
