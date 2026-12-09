# -*- coding: utf-8 -*-
"""元曲主图 047 满庭芳·渔父词（乔吉）

一图一面目：一整片湖水占下半幅，远岸一线淡山（洞庭），山的影长长地
落到水上，一直落到船底（「洞庭山影落鱼舟」）。船是极简的一只小篷船，
船头搁一只白瓷酒碗，碗面上一道亮痕——湖水在碗里晃（「太湖水光摇酒瓯」）；
船板上摆一尾刚打的鱼。船边斜伸出一竿钓钩，线垂进水里，钩尖不挂东西
（「一竿钓钩，不挂古今愁」）。左边岸边几丛芦苇。画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter, ImageChops

R = random.Random(20260410)
SKY = (236, 226, 206)
SUNH = (240, 206, 168)
FAR = (176, 180, 172)
FAR2 = (150, 154, 146)
WATER = (176, 198, 196)
WATER2 = (146, 174, 174)
WATER3 = (206, 220, 214)
HULL = (112, 92, 70)
HULL2 = (84, 68, 52)
CANOPY = (150, 126, 94)
BOARD = (160, 134, 100)
FISH = (188, 186, 172)
FISH2 = (146, 144, 130)
BOWL = (242, 238, 224)
BOWL2 = (196, 190, 172)
POLE = (128, 104, 74)
REED = (158, 152, 110)
REED2 = (126, 122, 88)
GY = 1008          # 水线


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.2, grain=0.10, alpha=250)
    # 天上淡淡的霞：两道横抹
    fill(im, [(0, 620), (360, 606), (760, 624), (1328, 604), (1328, 664),
              (0, 676)], SUNH, amp=2.6, alpha=110)
    # 远山（洞庭）：肩缓，不起尖
    fill(im, [(0, 966), (180, 918), (380, 946), (620, 900), (860, 940),
              (1110, 902), (1328, 934), (1328, GY), (0, GY)], FAR, amp=2.4,
         alpha=225)
    fill(im, [(420, 942), (620, 900), (860, 940), (900, 966), (420, 966)],
         FAR2, amp=2.2, alpha=170)
    # 水
    fill(im, [(0, GY), (W, GY), (W, H), (0, H)], WATER, amp=3.0, grain=0.10,
         alpha=248)
    line(im, [(0, GY), (W, GY + 6)], w=2.6, tone=(160, 180, 178), alpha=180)
    return im


def reflection(im):
    """山影落在水上：一层压一层，越往下越淡。"""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for k in range(7):
        inset = k * 32
        yy = GY + 22 + k * 54
        d.polygon([(inset * 0.6, yy), (W - inset * 0.6, yy - 10),
                   (W - inset * 1.2, yy + 46), (inset * 1.2, yy + 52)],
                  fill=(118, 140, 142, 62 - k * 6))
    layer = layer.filter(ImageFilter.GaussianBlur(16))
    return Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")


def ripples(im):
    """水纹：横的长线，断续，越近越长。"""
    for k in range(16):
        yy = GY + 34 + k * 46
        x = -60 + R.uniform(0, 120)
        while x < W + 40:
            ln = R.uniform(70, 210) * (0.7 + k * 0.06)
            tone = WATER3 if k % 3 else WATER2
            line(im, [(x, yy + R.uniform(-3, 3)), (x + ln, yy + R.uniform(-3, 3))],
                 w=2.2 if k < 10 else 2.8, tone=tone,
                 alpha=150 if k % 3 else 120, passes=1)
            x += ln + R.uniform(60, 150)
    return im


def boat(im):
    """小篷船：船身一道弧，篷低，船头搁酒碗，船板上一尾鱼。"""
    cx, cy = 748, 1272
    hull = [(cx - 250, cy - 26), (cx - 176, cy + 44), (cx, cy + 62),
            (cx + 182, cy + 40), (cx + 256, cy - 30)]
    fill(im, hull + [(cx + 256, cy - 44), (cx - 250, cy - 40)], HULL, amp=2.8,
         grain=0.12, alpha=246)
    line(im, hull, w=4.0, tone=HULL2, alpha=222)
    # 舷口
    fill(im, [(cx - 244, cy - 34), (cx + 250, cy - 40), (cx + 236, cy - 10),
              (cx - 232, cy - 6)], (138, 114, 88), amp=2.4, alpha=240)
    # 篷：半圆的低篷，竹片纹
    canopy = [(cx - 104 * math.cos(math.radians(a)),
               cy - 46 - 118 * math.sin(math.radians(a)))
              for a in range(0, 181, 7)]
    canopy = [(x, y) for x, y in canopy]
    canopy += [(cx + 104, cy - 42), (cx - 104, cy - 42)]
    fill(im, canopy, CANOPY, amp=2.6, grain=0.14, alpha=244)
    line(im, canopy + [canopy[0]], w=3.2, tone=(104, 86, 62), alpha=210)
    for k in range(5):
        dx = -84 + k * 42
        y0 = cy - 46 - 112 * math.cos(math.radians(dx / 104 * 78))
        line(im, [(cx + dx, y0 + 8), (cx + dx, cy - 50)], w=2.0, tone=(110, 90, 66),
             alpha=168, passes=1)
    # 船板：船头一块
    fill(im, [(cx + 96, cy - 40), (cx + 218, cy - 44), (cx + 208, cy - 16),
              (cx + 100, cy - 12)], BOARD, amp=2.2, alpha=242)
    return im


def bowl(im):
    """船头酒碗：白瓷，碗面一道亮痕（水光）。"""
    cx, cy = 636, 1216
    fill(im, [(cx - 44, cy), (cx - 36, cy + 44), (cx + 36, cy + 44), (cx + 44, cy)],
         BOWL, amp=2.0, alpha=246)
    fill(im, ell(cx, cy, 46, 17, 16), BOWL, amp=1.8, alpha=246)
    fill(im, ell(cx, cy + 2, 36, 12, 14), (196, 202, 190), amp=1.6, alpha=230)
    line(im, ell(cx, cy + 2, 36, 12, 14) + [ell(cx, cy + 2, 36, 12, 14)[0]], w=2.0,
         tone=BOWL2, alpha=180)
    # 碗里那一道晃动的光
    line(im, [(cx - 28, cy + 2), (cx - 4, cy - 3), (cx + 30, cy + 4)], w=3.0,
         tone=(252, 250, 240), alpha=210, passes=1)
    return im


def fish(im):
    """船板上一尾鱼：身子一道弧，尾分叉。"""
    cx, cy = 862, 1252
    body = ell(cx, cy, 64, 24, 20)
    fill(im, body, FISH, amp=2.2, alpha=242)
    line(im, body + [body[0]], w=2.6, tone=FISH2, alpha=190)
    # 尾
    fill(im, [(cx + 58, cy - 2), (cx + 96, cy - 22), (cx + 100, cy + 16)],
         FISH2, amp=2.0, alpha=232)
    # 背鳍
    fill(im, [(cx - 6, cy - 22), (cx + 26, cy - 40), (cx + 40, cy - 18)], FISH2,
         amp=1.8, alpha=218)
    # 眼
    fill(im, ell(cx - 44, cy - 2, 4.0, 4.0, 8), (78, 72, 60), amp=1.0, alpha=240)
    # 鳃线
    line(im, [(cx - 28, cy - 16), (cx - 20, cy + 16)], w=2.0, tone=FISH2,
         alpha=170, passes=1)
    return im


def rod(im):
    """一竿钓钩：竿斜出，线垂入水，钩尖空着。"""
    p0 = (952, 1238)
    p1 = (1196, 968)
    line(im, [p0, (1074, 1096), p1], w=5.0, tone=POLE, alpha=236)
    # 线
    pts = [(p1[0], p1[1])]
    for k in range(1, 7):
        t = k / 6
        pts.append((p1[0] + 8 * math.sin(k * 1.4), p1[1] + 250 * t))
    line(im, pts, w=1.8, tone=(126, 122, 106), alpha=170, passes=1)
    hx, hy = pts[-1]
    # 钩：一小段弯
    line(im, [(hx, hy), (hx - 8, hy + 22), (hx + 8, hy + 30), (hx + 12, hy + 14)],
         w=2.0, tone=(120, 116, 102), alpha=190, passes=1)
    return im


def reeds(im):
    """左边岸边几丛芦苇，梢上一点穗。"""
    for (bx, by, h, n) in ((74, 1152, 250, 8), (150, 1178, 200, 7),
                           (214, 1160, 168, 6)):
        for k in range(n):
            dx = R.uniform(-26, 26)
            hh = h * R.uniform(0.7, 1.0)
            x1 = bx + dx + R.uniform(-16, 10)
            line(im, [(bx + dx, by), (bx + dx + dx * 0.2, by - hh * 0.6),
                      (x1, by - hh)], w=2.4, tone=REED2, alpha=196, passes=1)
            fill(im, ell(x1, by - hh - 6, 5.0, 9.0, 10), REED, amp=1.6, alpha=220)
    return im


def far_detail(im):
    # 远岸上两个极小的帆点
    for (fx, fw) in ((1080, 16), (1160, 12)):
        line(im, [(fx, 962), (fx, 906)], w=2.0, tone=(158, 156, 140), alpha=170,
             passes=1)
        fill(im, [(fx, 908), (fx + fw, 962), (fx, 962)], (222, 218, 200), amp=1.4,
             alpha=190)
    return im


def scene(im, final=False):
    im = bg(im)
    im = reflection(im)
    im = ripples(im)
    im = far_detail(im)
    im = reeds(im)
    im = boat(im)
    im = bowl(im)
    im = fish(im)
    im = rod(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "满庭芳 · 渔父词", "元 · 乔吉", [
            "携鱼换酒，鱼鲜可口，酒热扶头。",
            "盘中不是鲸鲵肉，鲟鲊初熟。",
            "太湖水光摇酒瓯，",
            "洞庭山影落鱼舟。",
            "归来后，一竿钓钩，",
            "不挂古今愁。",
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
    for pts in [[(0, GY), (1328, GY + 6)], [(748, 1270), (748, 1440)],
                [(952, 1238), (1196, 968)]]:
        d.line(pts, fill=PENCIL + (30,), width=1)
    for _ in range(40):
        x, y = R.uniform(60, 1270), R.uniform(1330, 1740)
        line(im, [(x, y), (x + 30, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=72, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第047课-素描.png"),
                        ("color", "第047课-上色.png"),
                        ("final", "第047课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
