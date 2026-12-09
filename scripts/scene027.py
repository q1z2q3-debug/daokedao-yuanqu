# -*- coding: utf-8 -*-
"""元曲主图 027 一半儿·题情（王和卿）

一图一面目：只画一件挂在衣桁上的衣裳——一根横杆横过画面上方，
一件衫子自上垂下，袖口垂到画心；袖口一半儿干、一半儿湿，湿的那半颜色深，
底下还悬着一滴没落。人不在，镜子也不画，泪只在袖上。
全画只添衫青、桁木的黄褐、湿痕的深青三处颜色。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20261227)
WALL = (226, 218, 200)
WALLD = (196, 186, 166)
FLOOR = (214, 200, 172)
FLOORD = (186, 170, 142)
WOOD = (152, 126, 94)
WOODD = (118, 94, 70)
ROBE = (208, 210, 202)
SLEEVE = (194, 197, 190)
ROBED = (172, 176, 168)
WET = (162, 176, 176)
WETD = (126, 144, 146)
INK = (44, 40, 36)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], WALL, amp=3.4, grain=0.12, alpha=248)
    # 地：只到画面最下，一道斜线
    fill(im, [(0, 1520), (W, 1544), (W, H), (0, H)], FLOOR, amp=3.2, grain=0.12,
         alpha=248)
    line(im, [(0, 1520), (W, 1544)], w=2.6, tone=FLOORD, alpha=180)
    # 墙上一线极淡的影：光从右上进来
    fill(im, [(900, 0), (W, 0), (W, 1520), (960, 1500)], (232, 226, 208), amp=3.0,
         alpha=150)
    return im


def rack(im):
    """衣桁：一根横杆，两只脚。"""
    line(im, [(150, 520), (1200, 496)], w=16.0, tone=WOOD, alpha=250, passes=2)
    line(im, [(150, 514), (1200, 490)], w=4.0, tone=WOODD, alpha=170, passes=1)
    for x, y in ((196, 522), (1156, 500)):
        line(im, [(x, y), (x + 6, y + 220)], w=10.0, tone=WOOD, alpha=240)
        line(im, [(x + 6, y + 216), (x + 52, y + 236)], w=8.0, tone=WOOD, alpha=230)
    # 两端出头
    line(im, [(150, 520), (118, 524)], w=10.0, tone=WOODD, alpha=220)
    line(im, [(1200, 496), (1236, 492)], w=10.0, tone=WOODD, alpha=220)
    # 挂钩两只
    for x in (520, 820):
        line(im, [(x, 512), (x + 4, 556)], w=4.0, tone=WOODD, alpha=200)
    return im


def robe(im):
    """长衫：交领、直身、两袖长垂到膝下。"""
    body = [(516, 556), (824, 550), (888, 700), (884, 1420), (824, 1478),
            (700, 1494), (556, 1476), (500, 1418), (512, 700)]
    fill(im, body, ROBE, amp=3.2, grain=0.1, alpha=250)
    line(im, body + [body[0]], w=2.6, tone=ROBED, alpha=190)
    # 领：交领
    line(im, [(656, 560), (700, 744)], w=7.0, tone=ROBED, alpha=215)
    line(im, [(786, 556), (700, 744)], w=7.0, tone=ROBED, alpha=215)
    line(im, [(700, 744), (808, 838)], w=6.0, tone=ROBED, alpha=205)
    line(im, [(660, 566), (702, 742)], w=2.2, tone=(150, 154, 146), alpha=160, passes=1)
    # 前襟中线
    line(im, [(702, 842), (706, 1486)], w=2.4, tone=ROBED, alpha=165)
    # 两袖：从肩垂下，长到膝，底端圆弧
    sl = [(512, 586), (414, 638), (392, 880), (400, 1186), (430, 1306),
          (488, 1324), (508, 1186), (512, 786)]
    fill(im, sl, SLEEVE, amp=3.0, grain=0.1, alpha=250)
    line(im, sl + [sl[0]], w=2.6, tone=(158, 162, 154), alpha=200)
    sr = [(884, 584), (974, 636), (998, 880), (990, 1190), (958, 1308),
          (900, 1326), (884, 1186)]
    fill(im, sr, SLEEVE, amp=3.0, grain=0.1, alpha=250)
    line(im, sr + [sr[0]], w=2.6, tone=(158, 162, 154), alpha=200)
    return im


def cuff(im):
    """右袖下端：上半干、下半湿，湿处还悬一滴。"""
    # 干湿那道分界：一弯斜线，从袖内侧斜向外
    top = [(890, 1156), (930, 1170), (970, 1162), (996, 1178)]
    # 湿的一截：整幅袖子的下半
    wet = [(890, 1156), (930, 1170), (970, 1162), (996, 1178), (990, 1190),
           (958, 1308), (900, 1326)]
    fill(im, wet, WET, amp=2.6, alpha=240)
    line(im, top, w=2.0, tone=WETD, alpha=150, passes=1)
    line(im, wet + [wet[0]], w=1.8, tone=WETD, alpha=140)
    # 干处往湿处洇的几点
    for k in range(8):
        dab(im, [(912 + R.uniform(-10, 60), 1146 + R.uniform(-8, 18))], WET,
            r=R.uniform(5, 12), n=2, alpha=80)
    # 悬着的一滴
    fill(im, ell(946, 1356, 9, 14, 16), WET, amp=1.6, alpha=235)
    line(im, [(946, 1334), (946, 1344)], w=3.0, tone=WETD, alpha=180, passes=1)
    # 左袖底：只干，一线褶
    line(im, [(432, 1298), (486, 1316)], w=2.0, tone=ROBED, alpha=160, passes=1)
    return im


def hem(im):
    """衣摆：一折一折，底下压着地。"""
    for k in range(5):
        x = 566 + k * 62
        line(im, [(x, 1470 + R.uniform(-6, 6)), (x + 8, 1516)], w=1.8,
             tone=ROBED, alpha=130, passes=1)
    line(im, [(556, 1494), (700, 1516), (846, 1500)], w=2.4, tone=ROBED, alpha=170)
    # 地上一线影
    fill(im, ell(700, 1546, 240, 22, 30), (196, 182, 156), amp=2.6, alpha=120)
    return im


def window(im):
    """右上半扇窗：四格，光从这里来。"""
    x0, y0, x1, y1 = 940, 120, 1216, 440
    fill(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (240, 234, 216), amp=2.4,
         alpha=248)
    line(im, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w=5.0,
         tone=(176, 158, 128), alpha=230)
    line(im, [(x0 + 138, y0), (x0 + 138, y1)], w=4.0, tone=(176, 158, 128), alpha=210)
    line(im, [(x0, y0 + 160), (x1, y0 + 160)], w=4.0, tone=(176, 158, 128), alpha=210)
    return im


def scene(im, final=False):
    im = bg(im)
    im = window(im)
    im = rack(im)
    im = robe(im)
    im = cuff(im)
    im = hem(im)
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
        sp.caption(ImageDraw.Draw(im), "一半儿 · 题情", "元 · 王和卿", [
            "别来宽褪缕金衣，",
            "粉悴烟憔减玉肌。",
            "泪点儿只除衫袖知。",
            "盼佳期，一半儿才干一半儿湿。",
        ], title_xy=(86, 146), ink=(48, 44, 40), sub=(96, 92, 84),
           rule=(198, 164, 96))
    return paper_tooth(im)


def main():
    for stage, name in [("sketch", "第027课-素描.png"),
                        ("color", "第027课-上色.png"),
                        ("final", "第027课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
