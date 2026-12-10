# -*- coding: utf-8 -*-
"""元曲主图 059 朝天子·小娃琵琶（乔吉）

一图一面目：一把大琵琶斜靠在矮凳上，琵琶几乎比凳子还宽、还高（娇怯煞琵琶重）。
后面是一扇小帘栊：竹帘半垂，帘钩上一只小黄莺（雏莺声在小帘栊）。
地上摆着一双很小的绣鞋，鞋边还搁着一只小小的拨子——人和琵琶一比，人大、人小，
全在这两样东西上。画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw

R = random.Random(20260809)
WALL = (236, 224, 206)
FLOOR = (204, 190, 170)
PAUL = (176, 118, 86)
PAUL2 = (140, 88, 62)
PAUL3 = (208, 158, 118)
STRING = (232, 226, 208)
WOOD = (150, 116, 86)
WOOD2 = (116, 88, 64)
CURT = (222, 208, 180)
BIRD = (228, 196, 108)
BIRD2 = (186, 150, 74)
SHOE = (168, 92, 96)

def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.0, grain=0.10, alpha=252)
    fill(im, [(0, 1400), (W, 1416), (W, H), (0, H)], FLOOR, amp=3.0, grain=0.12,
         alpha=246)
    return im


def window(im):
    """小帘栊：格子窗 + 半垂竹帘 + 帘钩。"""
    x0, y0, x1, y1 = 760, 520, 1240, 1180
    fill(im, [(x0 - 16, y0 - 16), (x1 + 16, y0 - 16), (x1 + 16, y1 + 16),
              (x0 - 16, y1 + 16)], (158, 134, 108), amp=2.6, alpha=240)
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (226, 220, 204), amp=2.4,
         alpha=248)
    for k in range(3):
        yy = y0 + (y1 - y0) * (k + 1) / 4
        line(im, [(x0, yy), (x1, yy)], w=4.2, tone=(158, 134, 108), alpha=210, passes=1)
    for k in range(2):
        xx = x0 + (x1 - x0) * (k + 1) / 3
        line(im, [(xx, y0), (xx, y1)], w=4.2, tone=(158, 134, 108), alpha=210, passes=1)
    # 竹帘：从上垂到六成
    fill(im, [(x0 + 20, y0 + 20), (x1 - 20, y0 + 20), (x1 - 26, y0 + 400),
              (x0 + 26, y0 + 404)], CURT, amp=2.6, alpha=240)
    for k in range(9):
        yy = y0 + 46 + k * 40
        line(im, [(x0 + 26, yy), (x1 - 26, yy)], w=2.0, tone=(184, 168, 138),
             alpha=170, passes=1)
    line(im, [(x0 + 26, y0 + 404), (x1 - 26, y0 + 400)], w=3.0,
         tone=(180, 164, 134), alpha=200)
    # 帘钩
    line(im, [(x0 + 20, y0 + 30), (x0 - 26, y0 + 96), (x0 - 60, y0 + 80)], w=4.4,
         tone=(176, 158, 122), alpha=222, passes=1)
    return im


def bird(im):
    """小黄莺：蹲在帘钩上。"""
    cx, cy = 790, 620
    fill(im, ell(cx, cy, 30, 22, 16), BIRD, amp=2.0, alpha=238)
    fill(im, ell(cx + 20, cy - 14, 15, 13, 12), BIRD, amp=1.8, alpha=236)
    fill(im, [(cx + 32, cy - 15), (cx + 48, cy - 8), (cx + 32, cy - 5)], BIRD2,
         amp=1.6, alpha=230)
    fill(im, ell(cx + 22, cy - 18, 4, 4, 8), (70, 62, 54), amp=1.2, alpha=230)
    line(im, [(cx - 24, cy + 8), (cx - 44, cy + 22)], w=3.0, tone=BIRD2, alpha=200,
         passes=1)
    # 两只小爪
    for dx in (-4, 8):
        line(im, [(cx + dx, cy + 20), (cx + dx, cy + 30)], w=2.2, tone=BIRD2,
             alpha=180, passes=1)
    return im


def stool(im):
    """矮凳：琵琶靠着它。"""
    fill(im, [(700, 1130), (960, 1120), (966, 1178), (700, 1188)], WOOD,
         amp=2.4, alpha=244)
    for (lx, ly) in ((730, 1184), (930, 1172)):
        fill(im, [(lx - 14, ly), (lx + 14, ly), (lx + 14, ly + 150), (lx - 14, ly + 150)],
             WOOD2, amp=2.2, alpha=238)
    for k in range(2):
        line(im, [(740, 1220 + k * 66), (936, 1210 + k * 66)], w=3.0,
             tone=WOOD2, alpha=200, passes=1)
    return im


def pipa(im):
    """大琵琶：斜倚在凳上，几乎比凳还高。"""
    cx, cy = 580, 940
    # 音箱（下半，梨形）
    fill(im, ell(cx, cy + 210, 150, 190, 46), PAUL, amp=2.8, alpha=246)
    fill(im, ell(cx, cy + 214, 118, 156, 40), PAUL3, amp=2.6, alpha=150)
    # 颈（上半，细长）
    fill(im, [(cx - 56, cy + 60), (cx + 56, cy + 60), (cx + 34, cy - 250),
              (cx - 34, cy - 250)], PAUL2, amp=2.6, alpha=240)
    # 头（琵琶头，向一侧弯）
    fill(im, [(cx - 40, cy - 252), (cx + 46, cy - 258), (cx + 66, cy - 330),
              (cx - 10, cy - 336), (cx - 52, cy - 302)], PAUL2, amp=2.4, alpha=240)
    for k in range(4):
        line(im, [(cx - 26 + k * 24, cy - 320), (cx - 22 + k * 24, cy - 262)], w=3.0,
             tone=(112, 70, 48), alpha=190, passes=1)
    # 弦轴四个
    for k in range(4):
        fill(im, ell(cx - 60 + k * 30, cy - 300 + (k % 2) * 26, 10, 8, 8),
             (206, 176, 132), amp=1.4, alpha=232)
    # 弦：四根，从颈头垂到音箱下
    for k in range(4):
        x1 = cx - 21 + k * 14
        line(im, [(x1, cy - 250), (x1 - 6 + k * 4, cy + 396)], w=1.6, tone=STRING,
             alpha=200, passes=1)
    # 弦槽与覆手
    fill(im, [(cx - 46, cy + 360), (cx + 46, cy + 356), (cx + 42, cy + 386),
              (cx - 42, cy + 390)], (150, 100, 70), amp=2.0, alpha=230)
    # 琴面下一道云纹：一道弧加两点，不做人脸
    line(im, [(cx - 96, cy + 300), (cx - 40, cy + 268), (cx + 20, cy + 296),
              (cx + 84, cy + 262)], w=2.6, tone=(226, 186, 148), alpha=190,
         passes=1)
    return im


def pick(im):
    """拨子：一小片，象牙色，搁在鞋边。"""
    fill(im, [(430, 1600), (486, 1592), (492, 1620), (436, 1628)], (238, 230, 208),
         amp=2.0, alpha=238)
    return im


def shoes(im):
    """一双小绣鞋：并排，鞋头翘起。"""
    for (cx, cy) in ((340, 1640), (452, 1652)):
        fill(im, ell(cx, cy, 58, 20, 20), SHOE, amp=2.2, alpha=242)
        fill(im, ell(cx + 22, cy - 20, 26, 14, 12), SHOE, amp=2.0, alpha=238)
        # 翘起的鞋头
        fill(im, [(cx + 42, cy - 26), (cx + 56, cy - 44), (cx + 60, cy - 22)], SHOE,
             amp=1.8, alpha=236)
        # 底
        line(im, [(cx - 50, cy + 12), (cx + 44, cy + 8)], w=3.0, tone=(120, 62, 66),
             alpha=200, passes=1)
        # 鞋面一小点花
        fill(im, ell(cx + 6, cy - 12, 10, 8, 10), (232, 206, 190), amp=1.4, alpha=210)
    return im


def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = bird(im)
    im = stool(im)
    im = pipa(im)
    im = pick(im)
    im = shoes(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "朝天子 · 小娃琵琶", "元 · 乔吉", [
            "暖烘，醉容，逼匝的芳心动。",
            "雏莺声在小帘栊，",
            "唤醒花前梦。",
            "指甲纤柔，眉儿轻纵，",
            "和相思曲未终。",
            "玉葱，翠峰，娇怯煞琵琶重。",
        ], title_xy=(74, 112), ink=(48, 42, 38), sub=(104, 92, 82),
           rule=(188, 154, 94))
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
    for pts in [[(560, 1196), (862, 1186)], [(0, 1400), (1328, 1416)]]:
        d.line(pts, fill=PENCIL + (26,), width=1)
    for _ in range(24):
        x, y = R.uniform(80, 1260), R.uniform(1440, 1720)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=56, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第059课-素描.png"),
                        ("color", "第059课-上色.png"),
                        ("final", "第059课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
