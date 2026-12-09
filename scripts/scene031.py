# -*- coding: utf-8 -*-
"""元曲主图 031 寄生草·饮（白朴）

一图一面目：一只大陶瓮蹲在画心下方，瓮口里插着三样东西——
一块写着空字的木牌（功名）、一卷书（兴亡事）、一道彩虹（虹霓志）；
彩虹从瓮口斜斜弯向天上，半截已没在瓮里。
瓮边一只空碗、一把酒勺。人不入画，只见瓮在冒气。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260103)
SKY = (244, 238, 224)
FLOOR = (216, 204, 184)
FLOORD = (184, 172, 152)
POT = (176, 118, 84)
POTD = (132, 86, 60)
POTH = (206, 158, 120)
WOOD = (172, 146, 112)
INKL = (74, 66, 56)
RAIN = [(206, 116, 108), (226, 166, 106), (232, 210, 120),
        (140, 186, 140), (124, 150, 200), (150, 124, 180)]

CX, CTOP, CBOT = 706, 980, 1452      # 瓮心、瓮口、瓮底


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, 1150), (0, 1150)], SKY, amp=3.2, grain=0.10,
         alpha=250)
    fill(im, [(0, 1150), (W, 1150), (W, H), (0, H)], FLOOR, amp=3.0, grain=0.12,
         alpha=248)
    line(im, [(0, 1150), (W, 1162)], w=2.6, tone=FLOORD, alpha=180)
    # 地上几道影
    for x in (300, 1130):
        fill(im, ell(x, 1290, 320, 62, 24), FLOORD, amp=2.0, alpha=170)
    return im


def rainbow(im):
    """六道弧，从瓮口斜斜弯向天上，半截没在瓮里。"""
    base = [(CX - 8, CTOP + 40), (CX - 210, 800), (470, 590),
            (250, 512), (150, 486)]
    for k, col in enumerate(RAIN):
        dx, dy = -k * 15 * 0.72, -k * 15 * 0.72
        pts = [(x + dx, y + dy) for x, y in base]
        # Catmull-Rom 加密
        path = []
        for i in range(len(pts) - 1):
            p0 = pts[max(i - 1, 0)]
            p1, p2 = pts[i], pts[i + 1]
            p3 = pts[min(i + 2, len(pts) - 1)]
            for t in [j / 10.0 for j in range(10)]:
                t2, t3 = t * t, t * t * t
                path.append((
                    0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t
                           + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2
                           + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
                    0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t
                           + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2
                           + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)))
        path.append(pts[-1])
        line(im, path, w=17, tone=col, alpha=228, passes=1)
    return im


def pot(im):
    # 瓮身：上窄下鼓
    body = [(CX - 108, CTOP + 30), (CX - 214, 1180), (CX - 198, 1370),
            (CX - 106, CBOT), (CX + 106, CBOT), (CX + 198, 1370), (CX + 214, 1180),
            (CX + 108, CTOP + 30)]
    fill(im, body, POT, amp=3.0, grain=0.14, alpha=252)
    line(im, body + [body[0]], w=3.0, tone=POTD, alpha=190)
    # 高光
    line(im, [(CX - 120, 1130), (CX - 138, 1300), (CX - 120, 1420)], w=14,
         tone=(222, 176, 138), alpha=150, passes=2)
    # 口沿
    fill(im, ell(CX, CTOP + 22, 118, 38, 24), POTH, amp=2.0, alpha=250)
    line(im, ell(CX, CTOP + 22, 118, 38, 24) + [(CX + 118, CTOP + 22)], w=2.6,
         tone=POTD, alpha=190)
    fill(im, ell(CX, CTOP + 26, 88, 25, 20), (92, 74, 60), amp=1.6, alpha=246)
    # 瓮腹两道弦纹
    for y, r in ((1230, 190), (1330, 180)):
        line(im, ell(CX, y, r, 26, 26) + [(CX + r, y)], w=2.2, tone=POTD, alpha=150)
    # 冒出的气：三缕
    for k in range(3):
        pts = [(CX - 40 + k * 34, CTOP - 6)]
        for i in range(5):
            pts.append((CX - 40 + k * 34 + R.uniform(-26, 26),
                        CTOP - 40 - i * 46))
        line(im, pts, w=9, tone=(246, 246, 240), alpha=140, passes=2)
    return im


def tablet(im):
    """插在瓮口左侧的木牌，一块空白的名牌。"""
    x0, y0 = CX + 104, CTOP - 208
    fill(im, [(x0, y0 + 20), (x0 + 118, y0 + 62), (x0 + 88, y0 + 250), (x0 - 28, y0 + 208)],
         WOOD, amp=2.2, alpha=250)
    line(im, [(x0, y0 + 20), (x0 + 118, y0 + 62), (x0 + 88, y0 + 250), (x0 - 28, y0 + 208),
              (x0, y0 + 20)], w=2.6, tone=(132, 108, 82), alpha=190)
    # 牌面一道横杠（空着不写字）
    line(im, [(x0 + 6, y0 + 106), (x0 + 90, y0 + 122)], w=2.0, tone=(140, 116, 88),
         alpha=150)
    return im


def scroll(im):
    """插在瓮口右侧的书卷：一卷，卷口朝上。"""
    x, y = CX - 132, CTOP - 54
    fill(im, ell(x, y, 62, 76, 26), (226, 216, 190), amp=2.2, alpha=250)
    line(im, ell(x, y, 62, 76, 26) + [(x + 62, y)], w=2.2, tone=(176, 162, 132),
         alpha=190)
    for k in range(3):
        line(im, ell(x, y, 62 - k * 7, 76 - k * 7, 26), w=1.6, tone=(186, 172, 142),
             alpha=130)
    # 卷心
    fill(im, ell(x, y, 24, 28, 16), (196, 182, 152), amp=1.4, alpha=240)
    # 卷尾一张纸，垂进瓮口
    fill(im, [(x - 12, y + 62), (x + 34, y + 62), (x + 46, y + 130),
              (x + 4, y + 138)], (230, 220, 196), amp=2.0, alpha=248)
    line(im, [(x - 12, y + 62), (x + 34, y + 62), (x + 46, y + 130),
              (x + 4, y + 138), (x - 12, y + 62)], w=1.8, tone=(178, 164, 136),
         alpha=170)
    return im


def bowl(im):
    x, y = 306, 1400
    fill(im, [(x - 96, y), (x + 96, y), (x + 62, y + 96), (x - 62, y + 96)],
         (226, 218, 196), amp=2.2, alpha=250)
    line(im, [(x - 96, y), (x + 96, y), (x + 62, y + 96), (x - 62, y + 96),
              (x - 96, y)], w=2.4, tone=(176, 166, 144), alpha=190)
    fill(im, ell(x, y, 96, 24, 22), (238, 232, 214), amp=1.6, alpha=250)
    line(im, ell(x, y, 96, 24, 22) + [(x + 96, y)], w=2.0, tone=(178, 168, 146),
         alpha=170)
    # 碗底一圈影
    fill(im, ell(x, y + 108, 70, 18, 20), FLOORD, amp=1.6, alpha=150)
    # 酒勺
    line(im, [(x + 130, y + 60), (x + 216, y - 26)], w=6.0, tone=WOOD, alpha=240,
         passes=2)
    fill(im, ell(x + 126, y + 66, 30, 26, 20), WOOD, amp=1.6, alpha=246)
    return im


def scene(im, final=False):
    bg(im)
    rainbow(im)
    pot(im)
    tablet(im)
    scroll(im)
    bowl(im)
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


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "寄生草 · 饮", "元 · 白朴", [
            "长醉后方何碍，不醒时有甚思。",
            "糟腌两个功名字，醅渰千古兴亡事，",
            "曲埋万丈虹霓志。",
        ], title_xy=(74, 116), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第031课-素描.png"),
                        ("color", "第031课-上色.png"),
                        ("final", "第031课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
