# -*- coding: utf-8 -*-
"""元曲主图 023 四块玉·闲适（关汉卿）

一图一面目：檐下一角。上面是一道斜檐与几排瓦当；
土墙上挂着一双草鞋、一顶斗笠；檐柱上吊着一只酒葫芦；
地上铺着一张竹席，席角掀着，人不在，席上只有一个压出来的窝。
全画只添竹黄与葫芦棕两处颜色。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261223)
WALL = (208, 192, 166)
WALLD = (178, 162, 136)
GROUD = (186, 172, 146)
MAT = (224, 208, 168)
MATD = (190, 172, 132)
STRAW = (198, 172, 124)
STRAWD = (164, 138, 96)
TILE = (108, 108, 100)
TILED = (82, 82, 76)
GOURD = (190, 152, 100)
WOOD = (126, 102, 80)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.4, grain=0.13, alpha=248)
    # 地面：下半，斜着
    fill(im, [(0, 1290), (W, 1270), (W, H), (0, H)], GROUD, amp=3.4, grain=0.12, alpha=248)
    line(im, [(0, 1290), (W, 1270)], w=2.6, tone=WALLD, alpha=180)
    # 墙面极淡的斑
    for _ in range(6):
        dab(im, [(R.uniform(0, W), R.uniform(1200, 1270))], WALLD, r=R.uniform(30, 60), n=1,
            alpha=45)
    return im


def eaves(im):
    """斜檐一道，上面几排瓦当，檐下投一道影。"""
    edge = [(0, 640), (W, 576)]
    fill(im, [(0, 576), (W, 512), (W, 576), (0, 640)], TILE, amp=2.6, alpha=246)
    line(im, edge, w=4.0, tone=TILED, alpha=230)
    # 瓦当：一排半圆
    for k in range(11):
        x = 60 + k * 118
        fill(im, ell(x, 572 - k * 6, 40, 18, 22), (120, 120, 112), amp=2.2, alpha=240)
        line(im, ell(x, 572 - k * 6, 40, 18, 22) + [(x + 40, 572 - k * 6)], w=1.8,
             tone=TILED, alpha=180)
    # 檐影
    fill(im, [(0, 640), (W, 576), (W, 770), (0, 850)], (196, 180, 154), amp=3, alpha=140)
    return im


def straw_shoes(im):
    """一双草鞋挂在墙上。"""
    cx, cy = 396, 900
    for k in range(2):
        ox = -66 + k * 132
        base = [(cx + ox - 60, cy + 66), (cx + ox + 52, cy + 50), (cx + ox + 74, cy - 54),
                (cx + ox + 14, cy - 84), (cx + ox - 46, cy - 32)]
        fill(im, base, STRAW, amp=2.8, grain=0.12, alpha=250)
        line(im, base + [base[0]], w=2.2, tone=STRAWD, alpha=200)
        # 编绳：横几道
        for j in range(5):
            line(im, [(cx + ox - 56, cy + 46 - j * 22), (cx + ox + 52, cy + 34 - j * 22)],
                 w=1.8, tone=STRAWD, alpha=150, passes=1)
        # 鞋襻
        line(im, [(cx + ox - 14, cy - 82), (cx + ox + 6, cy - 118)], w=3.2, tone=STRAWD,
             alpha=210, passes=1)
    # 挂钉
    for ox in (-66, 66):
        line(im, [(cx + ox - 4, cy - 118), (cx + ox - 6, cy - 156)], w=2.0,
             tone=(140, 118, 92), alpha=200, passes=1)
        dab(im, [(cx + ox - 6, cy - 160)], (96, 80, 64), r=7, n=2, alpha=220)
    return im


def hat(im):
    """斗笠挂在墙上：一顶尖，一圈宽檐。"""
    cx, cy = 902, 960
    top = (cx, cy - 118)
    fill(im, [(cx - 132, cy), top, (cx + 132, cy)], (214, 190, 146), amp=2.8, grain=0.1,
         alpha=250)
    fill(im, ell(cx, cy, 132, 30, 44), (224, 202, 158), amp=2.4, alpha=248)
    # 篾纹：从顶向檐的几道
    for k in range(9):
        t = (k - 4) / 4.0
        line(im, [top, (cx + 128 * t, cy + 2)], w=1.6, tone=(182, 156, 114), alpha=140,
             passes=1)
    line(im, ell(cx, cy, 132, 30, 44) + [(cx + 132, cy)], w=2.4, tone=(176, 150, 108),
         alpha=200)
    # 笠顶的纽与挂绳
    fill(im, ell(cx, cy - 120, 12, 10, 14), (150, 126, 92), amp=2, alpha=240)
    line(im, [(cx, cy - 130), (cx, cy - 158)], w=2.6, tone=(146, 122, 90), alpha=200)
    dab(im, [(cx, cy - 162)], (96, 80, 64), r=7, n=2, alpha=220)
    return im


def gourd(im):
    """檐柱上吊一只酒葫芦。"""
    cx, cy = 1112, 1056
    # 吊绳
    line(im, [(cx - 6, 860), (cx, cy - 96)], w=2.2, tone=(150, 126, 96), alpha=190)
    # 葫芦：上下两球
    fill(im, ell(cx, cy - 26, 58, 50, 32), GOURD, amp=2.8, grain=0.1, alpha=250)
    fill(im, ell(cx, cy + 58, 86, 66, 34), (196, 158, 106), amp=2.8, alpha=250)
    line(im, [(cx - 26, cy + 2), (cx + 26, cy + 2)], w=2.2, tone=(150, 116, 80), alpha=190)
    # 口与塞
    fill(im, [(cx - 16, cy - 78), (cx + 16, cy - 78), (cx + 20, cy - 60), (cx - 20, cy - 60)],
         (158, 120, 84), amp=2.2, alpha=246)
    # 瓶颈一道绳，绳头垂着
    line(im, [(cx - 30, cy - 44), (cx + 30, cy - 44)], w=2.4, tone=(206, 184, 148), alpha=200)
    line(im, [(cx + 30, cy - 44), (cx + 44, cy + 10), (cx + 34, cy + 40)], w=1.8,
         tone=(206, 184, 148), alpha=170, passes=1)
    return im


def mat(im):
    """竹席：铺在地上，一角掀起来，中间一个压出来的窝。"""
    q = [(196, 1330), (1252, 1306), (1288, 1776), (168, 1776)]
    fill(im, q, MAT, amp=3.2, grain=0.12, alpha=250)
    # 竹纹：竖几道
    for k in range(11):
        t = k / 10.0
        x0 = 214 + t * 1010
        line(im, [(x0, 1326 - t * 6), (x0 + 18 - t * 20, 1776)], w=2.0, tone=MATD,
             alpha=120, passes=1)
    # 边缘一道深
    line(im, [(196, 1330), (1252, 1306)], w=2.6, tone=MATD, alpha=180)
    # 掀角：靠右，斜斜的一小片
    fill(im, [(1252, 1306), (1288, 1776), (1150, 1690), (1152, 1392)], (238, 226, 194),
         amp=2.6, alpha=246)
    line(im, [(1252, 1306), (1152, 1392), (1150, 1690)], w=2.2, tone=MATD, alpha=170)
    # 压出来的窝：一圈软影
    fill(im, ell(660, 1524, 250, 104, 40), (204, 188, 150), amp=3, alpha=118)
    line(im, ell(660, 1524, 250, 104, 40) + [(660 + 250, 1524)], w=1.8,
         tone=(196, 178, 140), alpha=95)
    # 席边一双鞋印似的痕：不画
    return im


def scene(im, final=False):
    im = bg(im)
    im = eaves(im)
    im = straw_shoes(im)
    im = hat(im)
    im = gourd(im)
    im = mat(im)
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
        sp.caption(ImageDraw.Draw(im), "四块玉 · 闲适", "元 · 关汉卿", [
            "适意行，安心坐。",
            "渴时饮，饥时餐，醉时歌。",
            "困来时就向莎茵卧。",
            "日月长，天地阔，闲快活。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第023课-素描.png"),
                        ("color", "第023课-上色.png"),
                        ("final", "第023课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
