# -*- coding: utf-8 -*-
"""元曲主图 034 阳春曲·知几（白朴）

一图一面目：一张书案，案上摞着三本书、摊开一本，
摊开的书页上斜压一枝小花（「诗书丛里」与「风流」）；
案角一只封了口的小木匣，封条交叉封死（「牢缄口」）；
砚台一方，笔搁在砚边上。
人不在。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260106)
WALL = (232, 224, 206)
WALLD = (200, 190, 170)
WOOD = (176, 148, 112)
WOODD = (134, 108, 78)
PAPERB = (238, 230, 208)
PAPERD = (204, 194, 168)
INKL = (74, 66, 56)
SEAL = (176, 116, 84)
FLOWER = (204, 140, 132)
BRANCH_C = (122, 104, 78)

TOP_Y = 1180


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, TOP_Y), (0, TOP_Y)], WALL, amp=3.2, grain=0.10,
         alpha=250)
    # 墙上竹影（淡）
    for k in range(3):
        x0 = 150 + k * 46
        pts = [(x0, TOP_Y - 20)]
        for i in range(6):
            pts.append((x0 + (i % 2) * 26 + k * 12, TOP_Y - 120 - i * 96))
        line(im, pts, w=3.0, tone=(198, 204, 186), alpha=140, passes=1)
        for i in range(3, 6):
            bx, by = pts[i]
            for d in (-1, 1):
                line(im, [(bx, by), (bx + d * 54, by - 30)], w=2.4,
                     tone=(198, 204, 186), alpha=130, passes=1)
                line(im, [(bx + d * 30, by - 16), (bx + d * 64, by - 6)], w=2.0,
                     tone=(198, 204, 186), alpha=120, passes=1)
    # 案面：一块木板
    fill(im, [(120, TOP_Y), (1208, TOP_Y - 24), (1208, 1580), (120, 1620)], WOOD,
         amp=2.8, grain=0.12, alpha=250)
    line(im, [(120, TOP_Y), (1208, TOP_Y - 24), (1208, 1580), (120, 1620),
              (120, TOP_Y)], w=3.0, tone=WOODD, alpha=190)
    # 案前一段厚
    fill(im, [(120, 1620), (1208, 1580), (1208, 1640), (120, 1682)],
         (156, 128, 96), amp=2.4, alpha=248)
    line(im, [(120, 1620), (1208, 1580)], w=2.6, tone=WOODD, alpha=190)
    # 案上木纹几道
    for k in range(3):
        y = 1330 + k * 90
        line(im, [(150, y), (700, y - 14), (1180, y - 22)], w=1.8, tone=WOODD,
             alpha=90, passes=1)
    return im


def books(im):
    """左边一摞三本。"""
    x, y = 320, 1330
    for k in range(3):
        yy = y - k * 44
        w = 220 - k * 12
        fill(im, [(x - w / 2, yy), (x + w / 2, yy - 10), (x + w / 2, yy - 38),
                  (x - w / 2, yy - 28)], (226, 214, 190), amp=2.2, alpha=250)
        line(im, [(x - w / 2, yy), (x + w / 2, yy - 10), (x + w / 2, yy - 38),
                  (x - w / 2, yy - 28), (x - w / 2, yy)], w=2.0, tone=PAPERD,
             alpha=180)
        # 书脊一道
        line(im, [(x - w / 2, yy - 14), (x + w / 2, yy - 24)], w=2.0, tone=WOODD,
             alpha=120)
    return im


def openbook(im):
    """中间摊开一本。"""
    cx, cy = 760, 1420
    fill(im, [(cx - 230, cy + 26), (cx, cy - 4), (cx + 230, cy + 30),
              (cx + 200, cy + 156), (cx, cy + 150), (cx - 200, cy + 150)],
         PAPERB, amp=2.6, grain=0.08, alpha=252)
    line(im, [(cx - 230, cy + 26), (cx, cy - 4), (cx + 230, cy + 30),
              (cx + 200, cy + 156), (cx, cy + 150), (cx - 200, cy + 150),
              (cx - 230, cy + 26)], w=2.6, tone=PAPERD, alpha=190)
    # 中缝
    line(im, [(cx, cy - 4), (cx, cy + 150)], w=2.4, tone=PAPERD, alpha=190)
    # 两页上淡淡的字行（不写字，只画行）
    for k in range(4):
        yy = cy + 26 + k * 28
        line(im, [(cx - 204, yy), (cx - 34, yy + 2)], w=1.6, tone=(186, 176, 152),
             alpha=110, passes=1)
        line(im, [(cx + 34, yy + 2), (cx + 200, yy + 4)], w=1.6, tone=(186, 176, 152),
             alpha=110, passes=1)
    return im


def branch_flower(im):
    """一枝小花斜压在摊开的书上。"""
    pts = [(1010, 1430), (930, 1400), (860, 1372), (800, 1352), (742, 1340)]
    line(im, pts, w=5.0, tone=BRANCH_C, alpha=242, passes=2)
    for k, (bx, by) in enumerate(((936, 1406), (872, 1378), (806, 1356))):
        line(im, [(bx, by), (bx - 16, by - 34)], w=2.6, tone=BRANCH_C, alpha=220,
             passes=1)
        for j in range(5):
            a = math.radians(90 + j * 72)
            fx, fy = bx - 16 + 26 * math.cos(a), by - 40 + 26 * math.sin(a)
            fill(im, ell(fx, fy, 13, 13, 14), FLOWER, amp=1.4, alpha=238)
        fill(im, ell(bx - 16, by - 40, 7, 7, 12), (216, 186, 120), amp=1.0, alpha=235)
    return im


def casket(im):
    """案角一只封了口的小木匣：封条交叉。"""
    x, y = 986, 1300
    fill(im, [(x - 96, y - 26), (x + 96, y - 40), (x + 96, y + 84), (x - 96, y + 98)],
         (168, 136, 100), amp=2.6, alpha=250)
    line(im, [(x - 96, y - 26), (x + 96, y - 40), (x + 96, y + 84), (x - 96, y + 98),
              (x - 96, y - 26)], w=2.8, tone=(124, 98, 72), alpha=190)
    # 盖
    fill(im, [(x - 104, y - 66), (x + 104, y - 80), (x + 104, y - 24), (x - 104, y - 12)],
         (188, 154, 116), amp=2.4, alpha=250)
    line(im, [(x - 104, y - 66), (x + 104, y - 80), (x + 104, y - 24), (x - 104, y - 12),
              (x - 104, y - 66)], w=2.6, tone=(124, 98, 72), alpha=186)
    # 封条：两道交叉的纸条
    fill(im, [(x - 86, y - 74), (x - 30, y + 92), (x - 2, y + 88), (x - 58, y - 78)],
         (226, 210, 176), amp=1.8, alpha=246)
    fill(im, [(x + 84, y - 78), (x + 32, y + 90), (x + 4, y + 86), (x + 58, y - 82)],
         (226, 210, 176), amp=1.8, alpha=246)
    # 封口一枚朱印（小小）
    fill(im, ell(x, y - 2, 22, 20, 14), SEAL, amp=1.2, alpha=238)
    line(im, [(x - 8, y - 2), (x + 8, y - 4)], w=2.0, tone=(246, 238, 218), alpha=210)
    return im


def inkstone(im):
    x, y = 1096, 1462
    fill(im, ell(x, y, 76, 44, 26), (118, 116, 112), amp=2.4, alpha=250)
    line(im, ell(x, y, 76, 44, 26) + [(x + 76, y)], w=2.4, tone=(74, 74, 70), alpha=190)
    fill(im, ell(x - 20, y + 6, 34, 20, 18), (86, 86, 82), amp=1.8, alpha=240)
    # 笔搁在砚边
    line(im, [(x - 70, y - 40), (x + 44, y - 78)], w=6.0, tone=(150, 126, 92),
         alpha=240, passes=2)
    fill(im, [(x + 40, y - 96), (x + 76, y - 88), (x + 62, y - 52), (x + 34, y - 58)],
         (66, 66, 62), amp=1.6, alpha=246)
    return im


def scene(im, final=False):
    bg(im)
    books(im)
    casket(im)
    openbook(im)
    branch_flower(im)
    inkstone(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (246, 240, 222))
    return Image.composite(im, ink, mask)


def paper_tooth(im):
    n = Image.effect_noise((W, H), 10)
    return ImageChops.add(im, Image.merge("RGB", [n.point(lambda v: int(v * 0.022))] * 3))


def sketch_from(im):
    mask = edge_mask(scene(paper()))
    md = ImageDraw.Draw(mask)
    for box in ((0, 0, W - 1, 2), (0, H - 3, W - 1, H - 1),
                (0, 0, 2, H - 1), (W - 3, 0, W - 1, H - 1)):
        md.rectangle(list(box), fill=0)
    return Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                           mask.point(lambda v: int(v * 0.82)))


def zoom(im):
    """整幅放大 1.15 并上移，让案面占满下半、上方留出题字。"""
    big = im.resize((1527, 2042), Image.LANCZOS)
    return big.crop((100, 266, 1428, 2042)).resize((W, H), Image.LANCZOS)


def build(stage):
    if stage == "sketch":
        return zoom(sketch_from(paper()))
    im = zoom(scene(paper(), final=(stage == "final")))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "阳春曲 · 知几", "元 · 白朴", [
            "知荣知辱牢缄口，谁是谁非暗点头。",
            "诗书丛里且淹留。",
            "闲袖手，贫煞也风流。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第034课-素描.png"),
                        ("color", "第034课-上色.png"),
                        ("final", "第034课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
