# -*- coding: utf-8 -*-
"""元曲主图 017 十二月过尧民歌·别情（王实甫）

一图一面目：一扇月洞窗。窗外三层遥山、一带远水，柳绵与桃花；
窗台上压着一封未拆的信，旁边一只香炉，一缕香风转过窗棂；
暮雨只下在窗外，斜斜几笔。
色只添桃红一味。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, crom, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261217)
CX, CY, CR = 664, 762, 404

BG = (236, 230, 210)
WOOD = (128, 104, 80)
WOOD_D = (96, 76, 56)
SKY = (244, 238, 216)
MT1, MT2, MT3 = (176, 188, 178), (196, 204, 190), (212, 216, 200)
WATER = (168, 188, 190)
PEACH = (226, 168, 164)
CREAM = (246, 240, 220)
SEAL = (176, 66, 56)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], BG, amp=3.4, grain=0.12, alpha=248)
    return im


def window_layer():
    """窗外：天、三层山、一带水、柳、桃、雨，都画在一张圆窗里，最后按圆裁。"""
    lay = paper()
    fill(lay, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=1.8, grain=0.06, alpha=250)
    for k, col in enumerate((MT3, MT2, MT1)):
        base = 690 + k * 62
        pts = [(0, base + 70)]
        x = 0
        while x < W:
            x += 54
            pts.append((x, base + 70 - 96 * abs(math.sin(x * .0052 + k * 1.9)) - R.uniform(0, 30)))
        pts += [(W, base + 70), (W, H), (0, H)]
        fill(lay, pts, col, amp=2.6, grain=0.1, alpha=248)
    fill(lay, [(0, 936), (W, 928), (W, 1000), (0, 1008)], WATER, amp=2.4, grain=0.08, alpha=248)
    for k in range(4):
        y = 948 + k * 10
        line(lay, [(CX - 320 + k * 40, y), (CX + 230 - k * 24, y - 4)], w=1.5,
             tone=(150, 172, 176), alpha=140, passes=1)
    # 柳：窗左，一株进来，柳绵点点
    branch(lay, [(CX - 300, 1030), (CX - 268, 906), (CX - 304, 800), (CX - 268, 706)], 8, 3,
           (122, 136, 114), steps=14)
    for _ in range(26):
        x, y = R.uniform(CX - 360, CX - 160), R.uniform(680, 1000)
        dab(lay, [(x, y)], (250, 246, 226), r=R.uniform(3, 7), n=1, alpha=R.randint(140, 210))
    # 桃：窗右一株，花只绽一朵半
    branch(lay, [(CX + 300, 1036), (CX + 258, 918), (CX + 292, 826)], 7, 3,
           (126, 104, 84), steps=12)
    for _ in range(11):
        x, y = R.uniform(CX + 200, CX + 350), R.uniform(800, 970)
        for k in range(6):
            t = k / 6.0 * 2 * math.pi
            dab(lay, [(x + 9 * math.cos(t), y + 9 * math.sin(t))], PEACH, r=6.2, n=1,
                alpha=R.randint(190, 238))
    # 雨：斜斜几笔
    for _ in range(52):
        x, y = R.uniform(CX - CR, CX + CR), R.uniform(470, 1130)
        line(lay, [(x, y), (x - 9, y + 30)], w=1.4, tone=(148, 158, 152), alpha=115, passes=1)
    return lay


def window(im):
    lay = window_layer()
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([CX - CR, CY - CR, CX + CR, CY + CR], fill=255)
    im.paste(lay, (0, 0), mask)
    # 窗棂：一横一竖，只到圆边
    line(im, [(CX - CR + 8, CY + 8), (CX + CR - 8, CY + 2)], w=3.4, tone=WOOD, alpha=240)
    line(im, [(CX + 4, CY - CR + 8), (CX - 2, CY + CR - 8)], w=3.4, tone=WOOD, alpha=240)
    return im


def frame(im):
    # 窗框：一圈木，圆环用两圆差集
    outer = Image.new("L", (W, H), 0)
    ImageDraw.Draw(outer).ellipse([CX - CR - 26, CY - CR - 26, CX + CR + 26, CY + CR + 26], fill=255)
    inner = Image.new("L", (W, H), 0)
    ImageDraw.Draw(inner).ellipse([CX - CR, CY - CR, CX + CR, CY + CR], fill=255)
    ring_mask = ImageChops.subtract(outer, inner)
    im.paste(Image.new("RGB", (W, H), WOOD), (0, 0), ring_mask.point(lambda v: int(v * .96)))
    # 框里一道细亮
    band = Image.new("L", (W, H), 0)
    ImageDraw.Draw(band).ellipse([CX - CR - 9, CY - CR - 9, CX + CR + 9, CY + CR + 9], fill=255)
    ImageDraw.Draw(band).ellipse([CX - CR - 16, CY - CR - 16, CX + CR + 16, CY + CR + 16], fill=0)
    im.paste(Image.new("RGB", (W, H), (150, 124, 96)), (0, 0), band.point(lambda v: int(v * .5)))
    return im


def sill(im):
    # 窗台
    fill(im, [(56, 1184), (W - 56, 1178), (W - 74, 1276), (70, 1282)], (204, 180, 150),
         amp=3.2, grain=0.12, alpha=250)
    line(im, [(56, 1184), (W - 56, 1178)], w=2.6, tone=(172, 148, 118), alpha=195)
    # 台下一片暗影
    fill(im, [(40, 1276), (W - 40, 1270), (W - 26, H), (20, H)], (178, 160, 138),
         amp=3.4, grain=0.12, alpha=244)
    line(im, [(40, 1276), (W - 40, 1270)], w=2.0, tone=(150, 132, 108), alpha=150)
    return im


def letter(im):
    """一封未拆的信，压在台角。"""
    x0, y0, x1, y1 = 152, 1330, 430, 1444
    fill(im, [(x0, y0), (x1, y0 + 4), (x1 - 6, y1), (x0 - 4, y1 + 2)], CREAM,
         amp=2.2, grain=0.08, alpha=252)
    line(im, [(x0, y0), (x1, y0 + 4)], w=2.2, tone=(196, 184, 158), alpha=195)
    # 封口一道折，信未拆
    line(im, [(x0 + 8, y0 + 6), ((x0 + x1) / 2, y0 + 56), (x1 - 12, y0 + 8)], w=1.8,
         tone=(198, 186, 160), alpha=170)
    line(im, [(294, 1334), (292, 1442)], w=1.6, tone=(204, 192, 166), alpha=140)
    # 朱印：一点红，压住封口
    sx, sy, sr = 286, 1362, 17
    fill(im, ell(sx, sy, sr, sr, 24), SEAL, amp=1.4, alpha=232)
    for k in (-6, 0, 6):
        line(im, [(sx - 9, sy + k), (sx + 9, sy + k)], w=1.0, tone=(250, 244, 226),
             alpha=190, passes=1)
    return im


def censer(im):
    """一只小香炉，一缕香风转过窗棂。"""
    cx, cy = 726, 1396
    body = [(cx - 78, cy - 34), (cx + 78, cy - 34), (cx + 58, cy + 34), (cx - 58, cy + 34)]
    fill(im, body, (140, 152, 146), amp=2.6, grain=0.1, alpha=250)
    fill(im, [(cx - 78, cy - 34), (cx + 78, cy - 34), (cx + 70, cy - 22), (cx - 70, cy - 22)],
         (170, 182, 174), amp=2, alpha=190)
    for dx in (-46, 0, 46):
        line(im, [(cx + dx, cy + 34), (cx + dx * .9, cy + 48)], w=4.0, tone=(112, 124, 118),
             alpha=220, passes=1)
    # 香：三炷细签，三缕烟
    for dx in (-20, 0, 20):
        line(im, [(cx + dx, cy - 34), (cx + dx, cy - 70)], w=1.8, tone=(152, 130, 102),
             alpha=205, passes=1)
    for k, dx in enumerate((-20, 0, 20)):
        pts = [(cx + dx, cy - 70)]
        for i in range(1, 16):
            pts.append((cx + dx + 26 * math.sin(i * .72 + k * 2.1) * (i / 15.0),
                        cy - 70 - i * 24))
        line(im, pts, w=2.4, tone=(206, 206, 198), alpha=155, passes=1)
    return im


def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = frame(im)
    im = sill(im)
    im = letter(im)
    im = censer(im)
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
    md.rectangle([0, 0, W - 1, 2], fill=0)
    md.rectangle([0, H - 3, W - 1, H - 1], fill=0)
    md.rectangle([0, 0, 2, H - 1], fill=0)
    md.rectangle([W - 3, 0, W - 1, H - 1], fill=0)
    return Image.composite(Image.new("RGB", (W, H), PENCIL), im,
                           mask.point(lambda v: int(v * 0.82)))


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    im = scene(paper(), final=(stage == "final"))
    if stage == "final":
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "十二月过尧民歌 · 别情", "元 · 王实甫", [
            "自别后遥山隐隐，",
            "更那堪远水粼粼。",
            "见杨柳飞绵滚滚，",
            "对桃花醉脸醺醺。",
            "透内阁香风阵阵，",
            "掩重门暮雨纷纷。",
            "怕黄昏忽地又黄昏，",
            "不销魂怎地不销魂。",
            "新啼痕压旧啼痕，",
            "断肠人忆断肠人。",
            "今春，香肌瘦几分，",
            "缕带宽三寸。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第017课-素描.png"),
                        ("color", "第017课-上色.png"),
                        ("final", "第017课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
