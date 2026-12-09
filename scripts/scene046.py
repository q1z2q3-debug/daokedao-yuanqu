# -*- coding: utf-8 -*-
"""元曲主图 046 折桂令·丙子游越怀古（乔吉）

一图一面目：越地一片旧墟。天上一团一团压着的苍云，云下一株老树，枝干枯着、
只剩几根横出的枝（蓬莱老树苍云）。地里几丛禾黍高低不齐、穗子还没黄透
（禾黍高低）；田埂上蹲着一只小兔子（孤兔纷纭）。左边一截碑从半腰折断、
斜倚在地上，碑面空白（半折残碑）。中景一道低低的夯土台基，断断续续
（空馀故址），底下压着一层土黄的尘（总是黄尘）。远处地平压一条灰白的
海气（海气长昏）。全画没有春色：草是枯的，天是沉的。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260305)
SKY = (226, 222, 202)
CLOUD = (138, 142, 128)
CLOUD2 = (104, 110, 98)
SEA = (196, 198, 186)
FAR = (176, 176, 156)
GROUND = (200, 192, 164)
GRND = (160, 150, 124)
DUST = (206, 194, 160)
SOIL = (176, 160, 128)
SOIL2 = (138, 124, 96)
MILLET = (176, 168, 116)
MILLET2 = (146, 138, 92)
TREE = (86, 78, 62)
TREE2 = (60, 54, 44)
STONE = (198, 188, 162)
STONE2 = (144, 138, 120)
RAB = (176, 168, 150)
RAB2 = (140, 132, 116)
GRASS = (146, 146, 110)
GY = 1214


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    # 海气：地平上一道灰白的宽带
    fill(im, [(0, 946), (300, 936), (700, 952), (1050, 934), (1328, 946),
              (1328, 1012), (0, 1014)], SEA, amp=2.6, alpha=190)
    fill(im, [(0, 984), (340, 976), (720, 990), (1080, 974), (1328, 984),
              (1328, 1020), (0, 1022)], (214, 214, 200), amp=2.4, alpha=140)
    # 远岸一线
    fill(im, [(0, 1014), (240, 1000), (520, 1016), (820, 1000), (1120, 1014),
              (1328, 1002), (1328, 1044), (0, 1046)], FAR, amp=2.2, alpha=180)
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], GROUND, amp=3.0, grain=0.12, alpha=246)
    line(im, [(0, GY), (W, GY + 10)], w=2.6, tone=GRND, alpha=170)
    return im


def clouds(im):
    """苍云：一团一团压着，边沿虚。"""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    blobs = [(320, 686, 208, 92, 116), (600, 650, 240, 104, 130),
             (916, 682, 216, 96, 118), (1180, 656, 172, 84, 102),
             (176, 754, 156, 74, 90), (742, 754, 196, 76, 94),
             (1068, 770, 166, 68, 84)]
    for cx, cy, rx, ry, al in blobs:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                  fill=(CLOUD[0], CLOUD[1], CLOUD[2], al))
    layer = layer.filter(ImageFilter.GaussianBlur(26))
    im = Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")
    # 云头几笔实的弧
    for (cx, cy, rx) in ((330, 736, 140), (640, 708, 176), (960, 740, 148)):
        pts = [(cx + rx * math.cos(math.radians(a)),
                cy + rx * 0.34 * math.sin(math.radians(a)))
               for a in range(196, 345, 8)]
        line(im, pts, w=2.6, tone=CLOUD2, alpha=150, passes=1)
    return im


def old_tree(im):
    """老树：干粗、偏斜，只剩几根横枝，没有叶。"""
    bx, by = 1096, GY + 10
    branch(im, [(bx + 6, by), (bx + 2, 1080), (bx - 6, 984)] +
           [(bx - 14, 916)] + [(bx - 22, 862)],
           w0=32, w1=7, color=TREE, alpha=238, steps=26)
    limbs = ((-160, 1030, 126, 7), (-38, 986, 118, 6), (-146, 928, 84, 5),
             (-28, 900, 92, 5), (-128, 872, 58, 4), (-46, 858, 54, 4))
    for (ang, sy, L, w) in limbs:
        sx = bx - 8
        branch(im, [(sx, sy),
                    (sx + L * math.cos(math.radians(ang)),
                     sy + L * math.sin(math.radians(ang)))],
               w0=w, w1=2, color=TREE2, alpha=232, steps=16)
        # 梢上再分一小叉
        ex = sx + L * math.cos(math.radians(ang))
        ey = sy + L * math.sin(math.radians(ang))
        branch(im, [(ex, ey), (ex + 26 * math.cos(math.radians(ang - 24)),
                              ey + 26 * math.sin(math.radians(ang - 24)))],
               w0=2.6, w1=1, color=TREE2, alpha=210, steps=8)
    # 树根处的土包
    fill(im, [(bx - 76, by + 8), (bx - 40, by - 18), (bx + 44, by - 14),
              (bx + 82, by + 8)], SOIL, amp=2.4, alpha=240)
    return im


def platform(im):
    """故址：一道低低的夯土台基，断成三截。"""
    for (x0, x1, h) in ((562, 800, 54), (820, 968, 38), (486, 540, 26)):
        pts = [(x0, GY + 12), (x0 + 14, GY + 12 - h), (x1 - 10, GY + 10 - h + 6),
               (x1, GY + 12)]
        fill(im, pts, SOIL, amp=2.6, grain=0.14, alpha=244)
        line(im, pts, w=2.6, tone=SOIL2, alpha=180)
    # 基上几个柱础（圆圈）
    for cx in (640, 726, 906):
        fill(im, ell(cx, GY - 34, 22, 10, 14), (178, 172, 154), amp=1.8, alpha=236)
    # 贴地的黄尘：一层薄薄的横带
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for k in range(9):
        yy = GY + 34 + k * 9
        d.ellipse([200 + k * 20, yy - 26, 1180 - k * 16, yy + 26],
                  fill=(DUST[0], DUST[1], DUST[2], 54))
    layer = layer.filter(ImageFilter.GaussianBlur(18))
    return Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")


def steles(im):
    """半折残碑：从半腰断，上截斜倚在地上。"""
    x, y = 452, GY + 22
    # 下截还站着
    fill(im, [(x - 46, y), (x - 44, y - 128), (x + 30, y - 122), (x + 40, y)],
         STONE, amp=2.4, alpha=246)
    line(im, [(x - 46, y), (x - 44, y - 128), (x + 30, y - 122), (x + 40, y)],
         w=2.8, tone=STONE2, alpha=200)
    # 断口：参差
    line(im, [(x - 44, y - 128), (x - 20, y - 118), (x + 4, y - 132),
              (x + 30, y - 122)], w=2.6, tone=STONE2, alpha=210)
    # 上截：斜躺在地上
    fill(im, [(x - 150, y + 46), (x - 40, y + 6), (x - 16, y + 34),
              (x - 126, y + 74)], STONE, amp=2.4, alpha=244)
    line(im, [(x - 150, y + 46), (x - 40, y + 6), (x - 16, y + 34),
              (x - 126, y + 74), (x - 150, y + 46)], w=2.8, tone=STONE2, alpha=196)
    # 碑座
    fill(im, [(x - 62, y - 4), (x + 56, y - 4), (x + 50, y + 26), (x - 56, y + 26)],
         (166, 158, 136), amp=2.2, alpha=240)
    # 裂：两道斜下的细纹；面上一片剥落的浅痕
    line(im, [(x - 34, y - 116), (x - 12, y - 70), (x - 24, y - 18)], w=2.0,
         tone=STONE2, alpha=176, passes=1)
    line(im, [(x + 8, y - 108), (x + 18, y - 56)], w=1.6, tone=STONE2, alpha=150,
         passes=1)
    fill(im, [(x - 34, y - 96), (x + 12, y - 92), (x + 20, y - 60), (x - 28, y - 66)],
         (216, 208, 184), amp=2.0, alpha=190)
    return im


def millet(im):
    """禾黍：几丛高低不齐，穗子垂着。"""
    for (gx, gy, h, n) in ((158, GY + 210, 152, 7), (238, GY + 246, 118, 6),
                           (300, GY + 200, 168, 7), (900, GY + 232, 132, 7),
                           (978, GY + 268, 106, 5), (1040, GY + 216, 146, 6)):
        for k in range(n):
            dx = R.uniform(-34, 34)
            hh = h * R.uniform(0.72, 1.0)
            x1 = gx + dx + R.uniform(-14, 14)
            line(im, [(gx + dx, gy), (gx + dx + dx * 0.12, gy - hh * 0.62),
                      (x1, gy - hh)], w=2.8, tone=MILLET2, alpha=220, passes=1)
            # 穗：一串小点，顶上略垂
            for m in range(5):
                px = x1 + R.uniform(-5, 5)
                py = gy - hh + 10 + m * 12
                fill(im, ell(px, py, 4.6, 6.6, 10), MILLET, amp=1.6, alpha=224)
    return im


def rabbit(im):
    """孤兔：蜷在田埂上，耳朵立着。"""
    cx, cy = 700, GY + 258
    # 身子：前低后高，略斜
    body = ell(cx + 10, cy, 66, 40, 22, squash_bottom=1.0)
    body = [(x, y - (x - cx) * 0.10) for x, y in body]
    fill(im, body, RAB, amp=2.4, alpha=246)
    line(im, body + [body[0]], w=2.4, tone=RAB2, alpha=176)
    # 头
    fill(im, ell(cx - 62, cy - 34, 27, 23, 18), (188, 180, 162), amp=2.0, alpha=246)
    line(im, ell(cx - 62, cy - 34, 27, 23, 18) + [ell(cx - 62, cy - 34, 27, 23,
                                                    18)[0]], w=2.2, tone=RAB2,
         alpha=170)
    # 两耳
    line(im, [(cx - 72, cy - 42), (cx - 86, cy - 116)], w=8.0, tone=RAB, alpha=238,
         passes=1)
    line(im, [(cx - 54, cy - 44), (cx - 46, cy - 120)], w=7.4, tone=RAB2, alpha=228,
         passes=1)
    # 尾
    # 后腿：一道弧
    line(im, [(cx + 26, cy + 34), (cx + 58, cy + 30), (cx + 66, cy + 4)], w=2.0,
         tone=RAB2, alpha=150, passes=1)
    # 小尾
    fill(im, ell(cx + 70, cy + 22, 11, 10, 10), (224, 218, 204), amp=1.4, alpha=238)
    # 前脚
    line(im, [(cx - 30, cy + 38), (cx - 22, cy + 44)], w=3.0, tone=RAB2, alpha=170,
         passes=1)
    # 眼、须
    fill(im, ell(cx - 70, cy - 28, 4.6, 4.6, 8), (72, 64, 52), amp=1.0, alpha=240)
    line(im, [(cx - 80, cy - 16), (cx - 112, cy - 10)], w=1.8, tone=RAB2, alpha=180,
         passes=1)
    line(im, [(cx - 80, cy - 8), (cx - 110, cy - 2)], w=1.6, tone=RAB2, alpha=160,
         passes=1)
    return im


def ground_detail(im):
    for (gx, gy) in ((120, 1560), (392, 1620), (742, 1700), (1180, 1580),
                     (1256, 1700)):
        for k in range(4):
            dx = R.uniform(-16, 16)
            line(im, [(gx + dx, gy), (gx + dx * 1.6, gy - R.uniform(18, 38))], w=2.0,
                 tone=GRASS, alpha=188, passes=1)
    for (sx, sy, r) in ((520, 1690, 15), (880, 1660, 12), (1120, 1740, 17)):
        fill(im, ell(sx, sy, r, r * 0.7, 12), (166, 158, 136), amp=1.8, alpha=228)
    # 两三道风过的痕迹
    for k in range(2):
        yy = GY + 300 + k * 120
        line(im, [(240, yy), (700, yy - 12), (1120, yy + 6)], w=2.0,
             tone=(198, 188, 158), alpha=120, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = clouds(im)
    im = platform(im)
    im = old_tree(im)
    im = steles(im)
    im = millet(im)
    im = rabbit(im)
    im = ground_detail(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "折桂令 · 丙子游越怀古", "元 · 乔吉", [
            "蓬莱老树苍云，禾黍高低，孤兔纷纭。",
            "半折残碑。",
            "空馀故址，总是黄尘。",
            "东晋亡也再难寻个右军，",
            "西施去也绝不见甚佳人。",
            "海气长昏，啼鳺声干，天地无春。",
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
    for pts in [[(0, GY), (1328, GY + 8)], [(1086, 940), (1086, GY)],
                [(0, 978), (1328, 966)]]:
        d.line(pts, fill=PENCIL + (30,), width=1)
    for _ in range(44):
        x, y = R.uniform(80, 1240), R.uniform(1300, 1720)
        line(im, [(x, y), (x + 26, y + 5)], w=1.4, tone=(118, 124, 138),
             alpha=74, passes=1, jit=1)
    for _ in range(20):
        x, y = R.uniform(20, 1300), R.uniform(1226, 1266)
        line(im, [(x, y), (x + 24, y + 4)], w=1.3, tone=(118, 124, 138),
             alpha=48, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第046课-素描.png"),
                        ("color", "第046课-上色.png"),
                        ("final", "第046课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
