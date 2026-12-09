# -*- coding: utf-8 -*-
"""元曲主图 020 凭阑人·寄征衣（姚燧）

一图一面目：俯看案头。一件叠好的冬衣，针还别在襟上，一根红线拖出半个弯；
旁边一把剪刀，剪口没合；天上一行雁斜过去。
「寄与不寄间」——就在这根线上。
色只添线红一味。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261220)
DESK = (206, 184, 152)
DESKD = (176, 154, 124)
COAT = (150, 162, 164)
COATD = (118, 130, 132)
COATL = (178, 188, 188)
THREAD = (176, 70, 58)
STEEL = (142, 148, 148)
INKB = (96, 96, 90)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], DESK, amp=3.4, grain=0.13, alpha=248)
    # 案面纹理：几道长木纹
    for k in range(5):
        y = 340 + k * 300
        line(im, [(0, y), (W, y + R.uniform(-14, 14))], w=2.2, tone=DESKD, alpha=95, passes=1)
    return im


def geese(im):
    for k in range(5):
        x = 660 + k * 96
        y = 236 + k * 26
        s = 1.0 - k * 0.06
        line(im, [(x - 28 * s, y + 4), (x, y - 16 * s), (x + 28 * s, y + 4)], w=3.0,
             tone=INKB, alpha=200, passes=1)
    for k in range(3):
        x = 880 + k * 86
        y = 420 + k * 30
        line(im, [(x - 22, y + 3), (x, y - 12), (x + 22, y + 3)], w=2.4, tone=INKB,
             alpha=150, passes=1)
    return im


def coat(im):
    """一件叠好的冬衣：三层折叠，压在案中央。"""
    x0, y0, x1, y1 = 178, 700, 940, 1330
    fill(im, [(x0 + 18, y0), (x1, y0 + 10), (x1 - 22, y1), (x0 - 4, y1 - 12)], COAT,
         amp=3.2, grain=0.12, alpha=250)
    # 折叠的三道：越往上越亮
    for k in range(3):
        dy = 250 + k * 108
        fill(im, [(x0 + 4 - k * 6, y0 + dy), (x1 - 10 + k * 6, y0 + dy + 8),
                  (x1 - 22 - k * 6, y0 + dy + 74), (x0 - 2 + k * 6, y0 + dy + 66)],
             COATL if k == 2 else COAT, amp=2.8, alpha=238)
        line(im, [(x0 + 4 - k * 6, y0 + dy), (x1 - 10 + k * 6, y0 + dy + 8)], w=2.6,
             tone=COATD, alpha=200)
    # 袖口：右侧翻出一道
    fill(im, [(x1 - 120, y0 + 300), (x1 - 8, y0 + 306), (x1 - 30, y0 + 372),
              (x1 - 136, y0 + 366)], COATD, amp=2.6, alpha=230)
    line(im, [(x1 - 120, y0 + 300), (x1 - 136, y0 + 366)], w=2.2, tone=(96, 108, 110),
         alpha=190)
    # 大襟一道斜线
    line(im, [(x0 + 120, y0 + 30), (x0 + 236, y0 + 300), (x0 + 208, y0 + 430)], w=2.6,
         tone=COATD, alpha=190)
    # 衣上的补丁：一小方，针脚几道
    px, py = 620, 1050
    fill(im, [(px, py), (px + 128, py + 6), (px + 120, py + 112), (px - 6, py + 106)],
         (162, 172, 172), amp=2.4, alpha=240)
    line(im, [(px, py), (px + 128, py + 6)], w=2.0, tone=(112, 124, 126), alpha=190)
    for k in range(5):
        line(im, [(px + 18 + k * 22, py + 10), (px + 16 + k * 22, py + 26)], w=1.6,
             tone=(120, 130, 132), alpha=160, passes=1)
    return im


def needle(im):
    """针别在襟上，一根红线拖出半个弯，还在犹豫。"""
    nx, ny = 470, 760
    # 针身
    line(im, [(nx, ny), (nx + 126, ny + 50)], w=5.0, tone=(120, 126, 128), alpha=250, passes=1)
    line(im, [(nx, ny), (nx + 126, ny + 50)], w=2.0, tone=(230, 234, 234), alpha=200, passes=1)
    fill(im, [(nx + 108, ny + 40), (nx + 128, ny + 52), (nx + 112, ny + 58)],
         STEEL, amp=2, alpha=240)
    # 针鼻
    loop = ell(nx + 8, ny + 6, 12, 9, 18)
    line(im, loop + [loop[0]], w=2.2, tone=STEEL, alpha=235)
    # 红线：从针鼻拖出来，绕半个弯，回到衣上
    pts = [(nx + 4, ny - 4)]
    for k in range(1, 26):
        t = k / 25.0
        pts.append((nx + 4 - 190 * t, ny - 4 - 96 * math.sin(t * math.pi) + 44 * t))
    pts += [(268, 900), (300, 1010), (372, 1080)]
    line(im, pts, w=2.6, tone=THREAD, alpha=225)
    line(im, pts[-6:], w=1.6, tone=THREAD, alpha=170, passes=1)
    # 线头一寸
    line(im, [(372, 1080), (404, 1124)], w=2.2, tone=THREAD, alpha=210, passes=1)
    return im


def scissors(im):
    """一把剪刀：两刃在轴上交，两环在手里张着 —— 剪口未合。"""
    px, py = 1050, 1096          # 轴
    ax1, ay1 = px - 132, py + 150
    ax2, ay2 = px + 132, py + 150
    for (hx, hy) in ((ax1, ay1), (ax2, ay2)):
        # 刃：一片三角
        dx, dy = (px - hx), (py - hy)
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        tipx, tipy = px + ux * 14, py + uy * 14
        fill(im, [(hx + nx * 4, hy + ny * 4), (tipx + nx * 3, tipy + ny * 3),
                  (tipx - nx * 7, tipy - ny * 7), (hx - nx * 7, hy - ny * 7)],
             (196, 200, 200), amp=2.6, alpha=245)
        line(im, [(hx, hy), (tipx, tipy)], w=2.4, tone=(132, 138, 138), alpha=210)
        # 环
        rx, ry = hx + ux * 46, hy + uy * 46
        loop = ell(rx, ry, 40, 30, 26)
        line(im, loop + [loop[0]], w=7.0, tone=(166, 142, 114), alpha=245)
        line(im, [(hx, hy), (rx - ux * 22, ry - uy * 16)], w=6.0,
             tone=(150, 128, 102), alpha=240)
    fill(im, ell(px, py, 12, 12, 18), (136, 130, 120), amp=2, alpha=240)
    return im


def scene(im, final=False):
    im = bg(im)
    im = geese(im)
    im = coat(im)
    im = needle(im)
    im = scissors(im)
    return im


def vignette(im):
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-280, -320, W + 280, H + 240], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(180))
    ink = Image.new("RGB", (W, H), (244, 238, 220))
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
        sp.caption(ImageDraw.Draw(im), "凭阑人 · 寄征衣", "元 · 姚燧", [
            "欲寄君衣君不还，",
            "不寄君衣君又寒。",
            "寄与不寄间，",
            "妾身千万难。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第020课-素描.png"),
                        ("color", "第020课-上色.png"),
                        ("final", "第020课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
