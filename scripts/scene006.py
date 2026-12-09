# -*- coding: utf-8 -*-
"""元曲主图 006 天净沙·鲁卿庵中（张可久）

照《画法-主图-示例》：素描 → 上色 → 成片。
一图一面目：这一幅是「收」——从溪桥往里收，过石阶、到山门、最后停在小小山斋。
主视线由外向内，斜着一条石阶把人引进画里；全图只一处红（红叶），其余是苍青与苔绿。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, ring, crom, branch, ell,
                              edge_mask, PENCIL, INK)

R = random.Random(20260606)

SKY = (168, 191, 182)
SKY_L = (216, 222, 208)
CLOUD = (206, 216, 208)
MTN = (150, 170, 160)
MTN_D = (176, 192, 180)
WATER = (142, 172, 166)
WATER_D = (118, 150, 146)
STONE = (166, 172, 158)
STONE_D = (140, 148, 134)
MOSS = (118, 146, 96)
PINE = (74, 100, 76)
PINE_D = (54, 78, 58)
TRUNK = (110, 96, 74)
HUT = (214, 204, 180)
ROOF = (126, 112, 92)
RED = (180, 80, 60)
WHITE = (240, 238, 226)
HOR = 1010


def sky(im):
    fill(im, [(0, 0), (W, 0), (W, HOR), (1000, HOR + 12), (700, HOR - 4),
              (380, HOR + 8), (0, HOR - 2)], SKY, amp=4, grain=0.12, alpha=242)
    fill(im, [(0, 640), (380, 626), (820, 648), (1120, 620), (1328, 636),
              (1328, HOR + 10), (1000, HOR + 14), (700, HOR - 2), (0, HOR)],
         SKY_L, amp=6, grain=0.12, alpha=190)
    line(im, [(0, HOR - 2), (380, HOR + 8), (700, HOR - 4), (1000, HOR + 12),
              (1328, HOR)], w=2.0, tone=(146, 162, 154), alpha=130)
    return im


def clouds(im):
    """苍云：一道薄云横在山腰，大笔扫过，不着形。"""
    pts = [(60, 842), (320, 816), (640, 848), (920, 812), (1180, 842), (1300, 830)]
    for j in range(3):
        line(im, [(p[0], p[1] + j * 18) for p in pts], w=46 - j * 12,
             tone=CLOUD, alpha=max(26, 78 - j * 22), passes=1, jit=14, taper=True)
    return im


def mountains(im):
    for pts, c, tone in [
        ([(0, HOR - 4), (180, HOR - 62), (400, HOR - 16), (620, HOR - 70),
          (860, HOR - 18), (1080, HOR - 58), (1328, HOR - 22), (1328, HOR + 70), (0, HOR + 70)],
         MTN_D, (146, 164, 156)),
        ([(0, HOR + 44), (260, HOR + 8), (540, HOR + 46), (820, HOR + 4),
          (1080, HOR + 42), (1328, HOR + 10), (1328, HOR + 130), (0, HOR + 130)],
         MTN, (128, 148, 142))]:
        fill(im, pts, c, amp=4, grain=0.12, alpha=248)
        line(im, pts[:7], w=2.8, tone=tone, alpha=170)
    return im


def water(im):
    """秋水迢迢：一条长水横过去，水面浅，远处与山脚接住。"""
    body = [(0, 1138), (240, 1120), (520, 1142), (800, 1122), (1080, 1144),
            (1328, 1128), (1328, 1330), (1080, 1338), (800, 1318), (520, 1334),
            (240, 1318), (0, 1324)]
    fill(im, body, WATER, amp=3.4, grain=0.12, alpha=240)
    line(im, body[:6], w=3.2, tone=(104, 134, 130))
    line(im, body[6:], w=2.4, tone=(116, 146, 142), alpha=170)
    for x0, y0, L in [(180, 1226, 120), (520, 1256, 96), (880, 1216, 130),
                      (1120, 1280, 90)]:
        line(im, [(x0, y0), (x0 + L * .5, y0 - 6), (x0 + L, y0)], w=2.6,
             tone=(196, 214, 206), alpha=180)
    return im


def bank(im):
    fill(im, [(0, 1320), (420, 1330), (880, 1322), (1328, 1332),
              (1328, H), (0, H)], (196, 200, 182), amp=3.6, grain=0.13, alpha=245)
    line(im, [(0, 1320), (420, 1330), (880, 1322), (1328, 1332)], w=3,
         tone=(172, 178, 156), alpha=120, passes=1, jit=4)
    for _ in range(58):
        x, y = R.uniform(60, 1260), R.uniform(1360, 1720)
        line(im, [(x, y), (x + R.uniform(-8, 10), y - R.uniform(10, 22))],
             w=1.9, tone=(146, 162, 118), alpha=140, passes=1, jit=1.2)
    return im


def bank_stone(im):
    """岸上零散石块，夹在草里，填住中景的空白。"""
    for cx, cy, rx, ry in [(608, 1348, 34, 15), (652, 1362, 26, 12),
                           (1002, 1352, 30, 13), (170, 1350, 28, 12)]:
        fill(im, ell(cx, cy, rx, ry, 16), STONE, amp=2, grain=0.14, alpha=240)
        line(im, ell(cx, cy, rx, ry, 16) + [(cx + rx, cy)], w=2.0, tone=STONE_D, alpha=180)
    return im


def bridge(im):
    """溪桥：石拱一座，桥面平，三根望柱，不做交叉的栏杆线。"""
    x0, x1, base = 210, 500, 1318
    deck = 1276
    body = [(x0, base), (x0 + 10, base - 20), (x0 + 96, base - 36),
            (x1 - 96, base - 36), (x1 - 10, base - 20), (x1, base)]
    fill(im, body, (188, 178, 154), amp=2.2, grain=0.14, alpha=248)
    line(im, body, w=3.0, tone=(112, 100, 82))
    # 桥面
    fill(im, [(x0 - 12, deck), (x1 + 12, deck), (x1 + 12, deck + 12),
              (x0 - 12, deck + 12)], (204, 194, 168), amp=1.8, grain=0.12, alpha=250)
    line(im, [(x0 - 12, deck), (x1 + 12, deck)], w=2.6, tone=(116, 104, 84))
    # 桥洞
    fill(im, ell((x0 + x1) / 2, base - 4, 78, 26, 22) + [(x1 - 96, base - 4), (x0 + 96, base - 4)],
         (132, 158, 154), amp=1.6, alpha=240)
    # 望柱（只竖不横）
    for t in (.16, .5, .84):
        px = x0 - 6 + (x1 - x0 + 12) * t
        line(im, [(px, deck + 2), (px, deck - 26)], w=3.4, tone=(112, 100, 80))
        fill(im, ell(px, deck - 28, 4.5, 4, 10), (124, 112, 88), amp=1, alpha=240)
    return im


def walker(im):
    """探梅人：桥上背影，斗笠、竹杖，只有一影。"""
    cx, feet = 352, 1268
    # 影
    fill(im, ell(cx, feet + 4, 18, 6, 12), (176, 184, 170), amp=1.2, alpha=180)
    # 袍
    fill(im, [(cx - 11, feet - 44), (cx + 11, feet - 44), (cx + 16, feet),
              (cx - 16, feet)], (222, 216, 206), amp=1.8, grain=0.1, alpha=248)
    line(im, [(cx - 11, feet - 44), (cx - 16, feet)], w=1.8, tone=(190, 184, 170))
    line(im, [(cx + 11, feet - 44), (cx + 16, feet)], w=1.8, tone=(190, 184, 170))
    # 肩与头
    line(im, [(cx, feet - 44), (cx, feet - 52)], w=7, tone=(214, 200, 184))
    fill(im, ell(cx, feet - 58, 9, 9, 12), (222, 206, 190), amp=1, alpha=245)
    # 斗笠
    fill(im, [(cx - 20, feet - 60), (cx, feet - 78), (cx + 20, feet - 60),
              (cx, feet - 64)], (196, 172, 128), amp=1.4, alpha=250)
    line(im, [(cx - 20, feet - 60), (cx, feet - 78), (cx + 20, feet - 60)], w=2.2,
         tone=(160, 138, 96))
    # 杖
    line(im, [(cx + 20, feet + 8), (cx + 26, feet - 52)], w=2.4, tone=(126, 108, 82))
    return im


def steps(im):
    """石阶：从前景右下往山门走，一级一级往上收，越上越窄。"""
    n = 7
    xs = [900, 872, 846, 822, 800, 780, 762]
    ys = [1628, 1580, 1534, 1490, 1448, 1408, 1370]
    for i in range(n - 1):
        wd0 = 118 - i * 9; wd1 = 118 - (i + 1) * 9
        x0, y0 = xs[i], ys[i]; x1, y1 = xs[i + 1], ys[i + 1]
        # 竖面（踏级正面）
        fill(im, [(x0 - wd0 / 2, y0), (x0 + wd0 / 2, y0),
                  (x1 + wd1 / 2, y0 - 14), (x1 - wd1 / 2, y0 - 14)],
             (172, 176, 158), amp=1.6, grain=0.12, alpha=246)
        line(im, [(x0 - wd0 / 2, y0), (x1 - wd1 / 2, y0 - 14)], w=2.2, tone=STONE_D)
        # 踏面
        fill(im, [(x1 - wd1 / 2, y0 - 14), (x1 + wd1 / 2, y0 - 14),
                  (x1 + wd1 / 2, y1 - 14), (x1 - wd1 / 2, y1 - 14)],
             (196, 198, 178), amp=1.8, grain=0.12, alpha=246)
        line(im, [(x1 - wd1 / 2, y0 - 14), (x1 + wd1 / 2, y0 - 14)], w=2.0,
             tone=(158, 162, 142), alpha=160)
    # 石帮：阶边一道浅带
    line(im, [(xs[0] - 66, ys[0]), (xs[-1] - 34, ys[-1])], w=5,
         tone=(180, 182, 160), alpha=160, passes=1, jit=4, taper=True)
    # 阶上苔点
    for _ in range(12):
        i = R.randint(0, 5)
        x = xs[i] + R.uniform(-40, 40); y = ys[i] + R.uniform(-6, 6)
        dab(im, [(x, y)], MOSS, r=4, n=3, alpha=190)
    return im


def gate(im):
    """山门：两根石柱、一片瓦顶，门内是暗的。"""
    cx, base = 742, 1370
    gap, hh = 74, 96
    for sx in (-1, 1):
        x = cx + sx * gap / 2
        fill(im, [(x - 13, base), (x + 13, base), (x + 13, base - hh),
                  (x - 13, base - hh)], (188, 186, 168), amp=2, grain=0.12, alpha=248)
        line(im, [(x - 13, base), (x - 13, base - hh)], w=2.2, tone=(140, 140, 124))
        line(im, [(x + 13, base), (x + 13, base - hh)], w=2.2, tone=(140, 140, 124))
    # 门内暗
    fill(im, [(cx - gap / 2 + 13, base), (cx + gap / 2 - 13, base),
              (cx + gap / 2 - 13, base - hh + 10), (cx - gap / 2 + 13, base - hh + 10)],
         (110, 112, 100), amp=1.6, alpha=235)
    # 瓦顶
    fill(im, [(cx - gap / 2 - 48, base - hh), (cx - gap / 2 - 14, base - hh - 34),
              (cx, base - hh - 48), (cx + gap / 2 + 14, base - hh - 34),
              (cx + gap / 2 + 48, base - hh), (cx + gap / 2 + 20, base - hh + 8),
              (cx, base - hh - 20), (cx - gap / 2 - 20, base - hh + 8)], ROOF,
         amp=1.8, grain=0.14, alpha=250)
    line(im, [(cx - gap / 2 - 48, base - hh), (cx - gap / 2 - 14, base - hh - 34),
              (cx, base - hh - 48), (cx + gap / 2 + 14, base - hh - 34),
              (cx + gap / 2 + 48, base - hh)], w=2.8, tone=(104, 94, 78))
    # 门额一块素板（不写字）
    fill(im, [(cx - 30, base - hh - 6), (cx + 30, base - hh - 6),
              (cx + 30, base - hh + 16), (cx - 30, base - hh + 16)],
         (214, 204, 178), amp=1.2, alpha=240)
    return im


def hut(im):
    """山斋：一间小小屋，红叶斜在屋后。"""
    cx, base = 1104, 1316
    w, h = 150, 100
    fill(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h)], HUT, amp=2, grain=0.13, alpha=248)
    line(im, [(cx - w / 2, base), (cx + w / 2, base), (cx + w / 2, base - h),
              (cx - w / 2, base - h), (cx - w / 2, base)], w=2.8, tone=(150, 142, 118))
    # 瓦顶
    fill(im, [(cx - w / 2 - 26, base - h + 4), (cx - w / 2 + 2, base - h - 42),
              (cx, base - h - 58), (cx + w / 2 - 2, base - h - 42),
              (cx + w / 2 + 26, base - h + 4), (cx + w / 2 - 4, base - h + 10),
              (cx, base - h - 30), (cx - w / 2 + 4, base - h + 10)], ROOF,
         amp=1.8, grain=0.14, alpha=250)
    line(im, [(cx - w / 2 - 26, base - h + 4), (cx - w / 2 + 2, base - h - 42),
              (cx, base - h - 58), (cx + w / 2 - 2, base - h - 42),
              (cx + w / 2 + 26, base - h + 4)], w=2.6, tone=(98, 88, 72))
    # 一扇小窗，灰的
    fill(im, [(cx - 24, base - h + 22), (cx + 20, base - h + 22),
              (cx + 20, base - h + 62), (cx - 24, base - h + 62)],
         (146, 152, 140), amp=1.6, alpha=240)
    line(im, [(cx - 24, base - h + 22), (cx + 20, base - h + 22),
              (cx + 20, base - h + 62), (cx - 24, base - h + 62), (cx - 24, base - h + 22)],
         w=2.0, tone=(108, 102, 84))
    # 红叶：一枝从屋后斜出来，压在屋顶上
    branch(im, [(cx + 58, base - 4), (cx + 76, base - 62), (cx + 96, base - 118)],
           4.6, 1.6, (120, 96, 74), steps=14)
    for k in range(26):
        t = R.random()
        x = cx + 58 + 38 * t + R.uniform(-22, 18)
        y = base - 8 - 112 * t + R.uniform(-24, 18)
        dab(im, [(x, y)], RED if R.random() < .68 else (204, 118, 88), r=5, n=3, alpha=225)
    return im


def pine(im):
    """古松：主干虬曲，三丛松针压在左边。"""
    x, y = 176, 1370
    trunk = [(x, y), (x + 12, y - 96), (x - 8, y - 196), (x + 20, y - 280),
             (x + 6, y - 352)]
    branch(im, trunk, 18, 7, TRUNK, steps=26)
    # 树下影
    fill(im, ell(x + 16, y - 6, 70, 18, 18), (176, 182, 158), amp=2, alpha=150)
    for dx, dy, r in [(-84, -54, 78), (96, -80, 72), (-18, -118, 82), (34, -46, 58)]:
        bx, by = x + dx, y - 320 + dy
        branch(im, [(x + 4, y - 316), (bx * .5 + x * .5, by + 26), (bx, by)],
               5.4, 1.6, TRUNK, steps=14)
        # 松针：先铺一层松绿底，再压针
        fill(im, ell(bx + 4, by + 2, r * .92, r * .5, 26), (92, 118, 88),
             amp=3, grain=0.16, alpha=205)
        for k in range(26):
            sx0 = bx + R.uniform(-r * .95, r * .8); sy0 = by + R.uniform(-6, 16)
            ang = R.uniform(-.55, -.12)
            L = r * R.uniform(.35, .62)
            line(im, [(sx0, sy0), (sx0 + L * math.cos(ang), sy0 + L * math.sin(ang))],
                 w=2.4, tone=(58, 84, 62) if R.random() < .7 else (96, 124, 92),
                 alpha=225, passes=1, jit=2)
    return im


def moss_stone(im):
    """苔石：前景几块圆石，石上点苔。"""
    for cx, cy, rx, ry in [(560, 1690, 90, 46), (700, 1746, 108, 52),
                           (420, 1736, 74, 38), (1230, 1700, 96, 50),
                           (980, 1720, 86, 44), (1080, 1660, 66, 34)]:
        fill(im, ell(cx, cy, rx, ry, 26), STONE, amp=2.4, grain=0.15, alpha=248)
        line(im, ell(cx, cy, rx, ry, 26) + [(cx + rx, cy)], w=2.6, tone=STONE_D)
        for _ in range(14):
            a = R.uniform(0, math.pi * 2); rr = R.uniform(.2, .8)
            px = cx + rx * rr * math.cos(a); py = cy + ry * rr * math.sin(a) - 6
            dab(im, [(px, py)], MOSS, r=R.uniform(3, 6), n=3, alpha=215)
    return im


def thin_trees(im):
    """古木萧萧：远处几根细干，枝上没叶，风一过就响。"""
    for x, h in [(884, 210), (928, 164), (960, 188)]:
        base = 1330
        line(im, [(x, base), (x - 4, base - h * .5), (x + 3, base - h)], w=3.4,
             tone=(124, 112, 90), jit=1.4)
        for k in range(3):
            t = .55 + k * .13
            px = x + (3 if k % 2 else -3); py = base - h * t
            line(im, [(px, py), (px + R.uniform(-26, 26), py - R.uniform(10, 26))],
                 w=1.8, tone=(124, 112, 90), alpha=200, passes=1)
    return im


def scene(im, final=False):
    im = sky(im)
    im = clouds(im)
    im = mountains(im)
    im = water(im)
    im = bank(im)
    im = bank_stone(im)
    im = thin_trees(im)
    im = hut(im)
    im = bridge(im)
    im = steps(im)
    im = gate(im)
    im = pine(im)
    im = walker(im)
    im = moss_stone(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 250], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(185))
    ink = Image.new("RGB", (W, H), (248, 244, 230))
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
    for pts in [[(0, HOR), (1328, HOR)], [(0, 1168), (520, 1172), (1080, 1174)],
                [(0, 1320), (880, 1322), (1328, 1332)]]:
        d.line([(p[0], p[1]) for p in pts], fill=PENCIL + (30,), width=1)
    for _ in range(58):
        x, y = R.uniform(60, 1260), R.uniform(1360, 1720)
        line(im, [(x, y), (x + 26, y + 5)], w=1.3, tone=(118, 126, 138),
             alpha=64, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "天净沙 · 鲁卿庵中", "元 · 张可久", [
            "青苔古木萧萧，",
            "苍云秋水迢迢。",
            "红叶山斋小小。",
            "有谁曾到？",
            "探梅人过溪桥。",
        ], title_xy=(88, 128), ink=(56, 58, 52), sub=(100, 102, 88),
           rule=(176, 128, 84))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第006课-素描.png"),
                        ("color", "第006课-上色.png"),
                        ("final", "第006课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
