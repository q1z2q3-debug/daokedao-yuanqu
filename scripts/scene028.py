# -*- coding: utf-8 -*-
"""元曲主图 028 醉太平·讥贪小利者（无名氏）

一图一面目：一张木桌面，四样小东西一字排开——
燕子衔着一星泥、针尖上挑着一粒铁屑、小泥佛脸上一道刮过的金痕、一只蚊子肚子被剖开滴着油；
最前面放一枚铜钱，做尺子：四样东西都比铜钱还小。
全画只添泥褐、铁青、金粉、油黄四色，都在铜钱大小之内。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261228)
WALL = (228, 220, 202)
WALLD = (198, 188, 168)
TABLE = (196, 172, 138)
TABLED = (162, 138, 106)
MUD = (150, 128, 100)
IRON = (128, 134, 138)
IROND = (96, 102, 108)
GOLD = (214, 176, 96)
OIL = (224, 196, 112)
BIRD = (120, 112, 104)
BUDDHA = (206, 190, 164)
COIN = (186, 162, 112)
COIND = (150, 126, 82)
INK = (44, 40, 36)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.4, grain=0.12, alpha=248)
    # 桌面：自 900 起，斜一点
    fill(im, [(0, 792), (W, 764), (W, H), (0, H)], TABLE, amp=3.4, grain=0.13,
         alpha=250)
    line(im, [(0, 792), (W, 764)], w=3.0, tone=TABLED, alpha=200)
    # 木纹几道
    for k in range(4):
        y = 900 + k * 210
        line(im, [(0, y + R.uniform(-8, 8)), (W, y - 30 + R.uniform(-10, 10))],
             w=1.6, tone=TABLED, alpha=95, passes=1)
    return im


def tray(im):
    """一只浅木盘，四样东西都摆在盘里。"""
    cx, cy = 664, 1112
    fill(im, ell(cx, cy, 566, 196, 44), (182, 158, 124), amp=3.2, grain=0.12,
         alpha=248)
    fill(im, ell(cx, cy - 14, 540, 172, 44), (204, 182, 148), amp=3.0, grain=0.12,
         alpha=248)
    line(im, ell(cx, cy, 566, 196, 44) + [(cx + 566, cy)], w=2.6, tone=TABLED,
         alpha=200)
    line(im, ell(cx, cy - 14, 540, 172, 44) + [(cx + 540, cy - 14)], w=2.0,
         tone=(174, 152, 120), alpha=170)
    return im


def swallow(im):
    """左一：燕子衔着一星泥。"""
    cx, cy = 336, 1054
    # 身
    fill(im, ell(cx, cy, 84, 46, 24), BIRD, amp=2.4, alpha=250)
    # 尾：两叉
    fill(im, [(cx + 74, cy - 10), (cx + 186, cy - 62), (cx + 174, cy + 6),
              (cx + 80, cy + 22)], BIRD, amp=2.2, alpha=246)
    # 头与喙
    fill(im, ell(cx - 74, cy - 24, 40, 34, 20), BIRD, amp=2.0, alpha=250)
    fill(im, [(cx - 110, cy - 30), (cx - 138, cy - 20), (cx - 110, cy - 8)],
         (206, 176, 118), amp=1.4, alpha=240)
    # 翅
    fill(im, [(cx - 8, cy - 34), (cx + 40, cy - 70), (cx + 54, cy + 6),
              (cx - 6, cy + 16)], (150, 142, 132), amp=2.2, alpha=240)
    # 眼里一点
    fill(im, ell(cx - 84, cy - 30, 5, 5, 12), INK, amp=0.8, alpha=230)
    # 喙里那一星泥
    fill(im, ell(cx - 150, cy - 20, 18, 15, 14), MUD, amp=1.6, alpha=245)
    line(im, [(cx - 138, cy - 22), (cx - 132, cy - 20)], w=1.6, tone=TABLED,
         alpha=170, passes=1)
    return im


def needle(im):
    """二三之间：一根针，尖上挑着一粒铁屑。"""
    x0, y0 = 452, 1136
    x1, y1 = 716, 1016
    line(im, [(x0, y0), (x1, y1)], w=4.0, tone=IRON, alpha=246, passes=2)
    line(im, [(x1, y1), (x1 + 26, y1 - 14)], w=1.6, tone=IROND, alpha=200, passes=1)
    # 尾孔的线
    line(im, [(x0 - 4, y0 - 2), (x0 + 22, y0 - 12)], w=3.0, tone=(166, 148, 118),
         alpha=180, passes=1)
    # 尖上那粒铁屑
    fill(im, ell(x1 + 34, y1 - 18, 15, 10, 12), IROND, amp=1.4, alpha=245)
    dab(im, [(x1 + 34, y1 - 18)], (150, 156, 160), r=4, n=2, alpha=200)
    return im


def buddha(im):
    """第三：小泥佛一尊，脸上一道刮过的金痕。"""
    cx, cy = 936, 1048
    # 莲座
    fill(im, ell(cx, cy + 168, 120, 32, 22), (188, 172, 146), amp=2.2, alpha=246)
    # 身：一件通肩的袈裟
    body = [(cx - 84, cy + 156), (cx - 62, cy - 6), (cx - 26, cy - 48),
            (cx + 26, cy - 48), (cx + 62, cy - 6), (cx + 84, cy + 156)]
    fill(im, body, BUDDHA, amp=2.4, alpha=250)
    line(im, body + [body[0]], w=2.2, tone=(166, 148, 120), alpha=190)
    # 头：肉髻
    fill(im, ell(cx, cy - 88, 52, 54, 22), BUDDHA, amp=2.0, alpha=250)
    fill(im, ell(cx, cy - 138, 28, 20, 18), BUDDHA, amp=1.8, alpha=246)
    # 脸：只画闭着的两道眼与嘴，不画五官细节
    line(im, [(cx - 28, cy - 94), (cx - 8, cy - 94)], w=2.4, tone=(150, 132, 106),
         alpha=190, passes=1)
    line(im, [(cx + 8, cy - 94), (cx + 28, cy - 94)], w=2.4, tone=(150, 132, 106),
         alpha=190, passes=1)
    line(im, [(cx - 12, cy - 62), (cx + 12, cy - 62)], w=2.0, tone=(150, 132, 106),
         alpha=170, passes=1)
    # 金痕：脸右颊一道刮过的刮痕，露底
    # 刮痕：一道很窄的凹，两头尖
    fill(im, [(cx + 18, cy - 106), (cx + 28, cy - 98), (cx + 44, cy - 72),
              (cx + 40, cy - 70), (cx + 22, cy - 96), (cx + 14, cy - 102)],
         (170, 152, 126), amp=1.2, alpha=246)
    line(im, [(cx + 18, cy - 106), (cx + 44, cy - 72)], w=1.6, tone=(136, 118, 94),
         alpha=190, passes=1)
    # 凹边一线金：刮剩的边
    line(im, [(cx + 48, cy - 70), (cx + 30, cy - 96)], w=2.0, tone=GOLD,
         alpha=200, passes=1)
    # 刮下来的金粉：身前一撮
    for k in range(7):
        dab(im, [(cx + 62 + R.uniform(-22, 22), cy + 96 + R.uniform(-14, 14))], GOLD,
            r=R.uniform(4, 8), n=2, alpha=210)
    return im


def lobe(cx, cy, rx, ry, rot, n=20):
    out = []
    for k in range(n):
        a = 2 * math.pi * k / n
        x = rx * math.cos(a)
        y = ry * math.sin(a)
        out.append((cx + x * math.cos(rot) - y * math.sin(rot),
                    cy + x * math.sin(rot) + y * math.cos(rot)))
    return out


def mosquito(im):
    """右一：一只蚊子，肚子被剖开，滴着一滴油。"""
    cx, cy = 1058, 1010
    # 翅
    for sgn in (-1, 1):
        wpts = lobe(cx + 16, cy - 40 + sgn * 10, 34, 13, sgn * 0.45)
        fill(im, wpts, (226, 222, 206), amp=1.4, alpha=140)
        line(im, wpts + [wpts[0]], w=1.4, tone=(186, 180, 164), alpha=130, passes=1)
    # 身：细长，尾端翘
    body = [(cx - 52, cy + 6), (cx + 6, cy - 6), (cx + 54, cy - 26),
            (cx + 58, cy - 14), (cx + 6, cy + 12), (cx - 50, cy + 22)]
    fill(im, body, (146, 132, 116), amp=2.0, alpha=250)
    line(im, body + [body[0]], w=1.8, tone=(112, 100, 86), alpha=190)
    # 头与口器
    fill(im, ell(cx - 62, cy + 8, 16, 14, 14), (146, 132, 116), amp=1.4, alpha=246)
    line(im, [(cx - 74, cy + 6), (cx - 118, cy + 20)], w=2.0, tone=(112, 100, 86),
         alpha=200, passes=1)
    # 腿三道
    for k in range(3):
        line(im, [(cx - 20 + k * 22, cy + 18), (cx - 34 + k * 30, cy + 60)],
             w=1.6, tone=(112, 100, 86), alpha=170, passes=1)
    # 剖开的那一截：一点缝，油从缝里出来
    line(im, [(cx + 10, cy + 2), (cx + 46, cy - 12)], w=2.2, tone=(96, 84, 70),
         alpha=200, passes=1)
    fill(im, [(cx + 16, cy + 2), (cx + 44, cy - 10), (cx + 42, cy + 4),
              (cx + 18, cy + 10)], OIL, amp=1.4, alpha=230)
    # 滴：悬在下头
    fill(im, ell(cx + 34, cy + 46, 10, 14, 16), OIL, amp=1.4, alpha=235)
    line(im, [(cx + 36, cy + 8), (cx + 35, cy + 32)], w=2.6, tone=(196, 168, 92),
         alpha=200, passes=1)
    return im


def coin(im):
    """前景一枚铜钱：做尺子。"""
    cx, cy = 690, 1560
    fill(im, ell(cx, cy, 132, 132, 40), COIN, amp=2.6, grain=0.1, alpha=250)
    line(im, ell(cx, cy, 132, 132, 40) + [(cx + 132, cy)], w=2.6, tone=COIND,
         alpha=200)
    fill(im, ell(cx, cy, 128, 128, 40), (200, 176, 124), amp=2.4, alpha=240)
    line(im, ell(cx, cy, 128, 128, 40) + [(cx + 128, cy)], w=2.0, tone=COIND,
         alpha=160)
    # 中间的方孔
    fill(im, [(cx - 30, cy - 30), (cx + 30, cy - 30), (cx + 30, cy + 30),
              (cx - 30, cy + 30)], (214, 200, 172), amp=1.8, alpha=250)
    line(im, [(cx - 30, cy - 30), (cx + 30, cy - 30), (cx + 30, cy + 30),
              (cx - 30, cy + 30), (cx - 30, cy - 30)], w=2.4, tone=COIND, alpha=200)
    # 钱上一圈细纹
    line(im, ell(cx, cy, 112, 112, 40) + [(cx + 112, cy)], w=1.6, tone=COIND,
         alpha=120, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = tray(im)
    im = swallow(im)
    im = needle(im)
    im = buddha(im)
    im = mosquito(im)
    im = coin(im)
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
        sp.caption(ImageDraw.Draw(im), "醉太平 · 讥贪小利者", "元 · 无名氏", [
            "夺泥燕口，削铁针头，刮金佛面细搜求。",
            "鹌鹑嗉里寻豌豆，鹭鸶腿上劈精肉，",
            "蚊子腹内刳脂油。亏老先生下手！",
        ], title_xy=(74, 118), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第028课-素描.png"),
                        ("color", "第028课-上色.png"),
                        ("final", "第028课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
