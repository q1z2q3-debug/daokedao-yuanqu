# -*- coding: utf-8 -*-
"""元曲主图逐课画：001 天净沙·秋思。"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import paint_yuanqu as PY
import scenepaint as sp

W, H = 1328, 1776


def curve(d, pts, fill=None, width=1, steps=40):
    """Catmull-Rom 平滑曲线。"""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in [j / steps for j in range(steps)]:
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    return out if fill is None else d.line(out, fill=fill, width=width, joint="curve")


def taper(d, pts, w0, w1, tone):
    """带锥度的笔道：沿折线法向偏移生成多边形。"""
    poly = []
    n = len(pts)
    for i, q in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = w0 + (w1 - w0) * i / (n - 1)
        poly.append((q[0] + nx * w, q[1] + ny * w))
    for i in range(n - 1, -1, -1):
        q = pts[i]
        a = pts[max(0, i - 1)]
        b = pts[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = w0 + (w1 - w0) * i / (n - 1)
        poly.append((q[0] - nx * w, q[1] - ny * w))
    d.polygon(poly, fill=tone)


def old_tree(d, x, y, s=1.0, tone=(62, 52, 44)):
    """枯藤老树：主干扭转，三枝向右上，藤蔓垂落。"""
    trunk = [(x, y), (x - 10 * s, y - 120 * s), (x + 18 * s, y - 240 * s),
             (x - 6 * s, y - 360 * s), (x + 14 * s, y - 470 * s)]
    P = [(px, py) for px, py in trunk]
    taper(d, curve(None, P, steps=30), 36 * s, 9 * s, PY._a(tone))
    branches = [
        [(x + 10 * s, y - 430 * s), (x + 150 * s, y - 470 * s), (x + 250 * s, y - 430 * s), (x + 300 * s, y - 470 * s)],
        [(x + 2 * s, y - 330 * s), (x + 120 * s, y - 330 * s), (x + 210 * s, y - 380 * s)],
        [(x - 6 * s, y - 250 * s), (x - 120 * s, y - 290 * s), (x - 180 * s, y - 250 * s)],
    ]
    for i, br in enumerate(branches):
        taper(d, curve(None, br, steps=26), (15 - i * 3) * s, 3 * s, PY._a(tone))
    # 藤蔓：细而垂
    vines = [((x + 300, y - 470), (x + 320, y - 300)), ((x + 250, y - 435), (x + 268, y - 250)),
             ((x + 210, y - 380), (x + 200, y - 230)), ((x - 180, y - 250), (x - 190, y - 120)),
             ((x + 120, y - 335), (x + 140, y - 190))]
    for a, b in vines:
        pts = [(a[0] + math.sin(i / 6) * 6 * s, a[1] + (b[1] - a[1]) * i / 18) for i in range(19)]
        d.line(pts, fill=PY._a((92, 78, 62), 190), width=max(1, int(2 * s)), joint="curve")


def crow(d, x, y, s=1.0, tone=(38, 32, 28)):
    d.line([(x - 22 * s, y - 8 * s), (x, y), (x + 22 * s, y - 10 * s)], fill=PY._a(tone), width=max(2, int(4 * s)), joint="curve")
    d.ellipse([x - 7 * s, y - 2 * s, x + 2 * s, y + 8 * s], fill=PY._a(tone))


def bridge(d, x0, x1, y, up=46):
    """小桥：拱桥，栏板一道。"""
    ink = PY._a((120, 104, 82), 230)
    for k in range(3):
        d.arc([x0, y - up * 2, x1, y + up * 0.6], 180, 360, fill=PY._a((148, 132, 108), 235), width=10 - k * 2)
    d.line([(x0, y - up), (x1, y - up)], fill=ink, width=4)
    for i in range(4):
        xx = x0 + (x1 - x0) * (i + 0.5) / 4
        d.line([(xx, y - up), (xx, y - up + 22)], fill=ink, width=2)
    d.line([(x0, y - up + 22), (x1, y - up + 22)], fill=ink, width=2)


def house(d, cx, base, w, h, roof_tone=(92, 78, 62), wall=(206, 192, 168)):
    d.polygon([(cx - w / 2, base - h), (cx + w / 2, base - h), (cx + w / 2, base), (cx - w / 2, base)], fill=PY._a(wall))
    d.polygon([(cx - w / 2 - 14, base - h), (cx + w / 2 + 14, base - h), (cx, base - h - 40)], fill=PY._a(roof_tone))
    d.line([(cx - w / 2 + 8, base - h), (cx + w / 2 - 8, base - h)], fill=PY._a((70, 58, 46)), width=3)


def main():
    im, d = sp.canvas((243, 236, 220))
    for yy in range(0, 1200):
        t = yy / 1200
        d.line([(0, yy), (W, yy)], fill=(int(214 - 8 * t), int(208 - 30 * t), int(194 - 44 * t)))
    # 远山
    for i, pts in enumerate([((0, 1000), (300, 890), (620, 950), (930, 880), (1328, 968)),
                             ((0, 1105), (320, 1020), (660, 1070), (1000, 1000), (1328, 1078))]):
        d.polygon(curve(None, list(pts), steps=20) + [(1328, 1210), (0, 1210)],
                  fill=PY._a((168, 160, 144) if i == 0 else (180, 170, 152), 240))
    # 夕阳：在山之上、天之下
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([972, 960, 1152, 1140], fill=110)
    glow = glow.filter(ImageFilter.GaussianBlur(34))
    im = Image.composite(Image.new("RGB", (W, H), (248, 230, 190)), im, glow)
    d = ImageDraw.Draw(im)
    d.ellipse([1026, 1014, 1096, 1084], fill=(252, 244, 222))
    # 荒地
    d.rectangle([0, 1160, W, H], fill=(204, 190, 164))
    for k in range(30):
        yy = 1180 + k * 18
        d.line([(0, yy), (W, yy + 5)], fill=PY._a((192, 178, 152), 26))
    # 溪与小桥、人家
    d.polygon([(960, 1286), (1328, 1274), (1328, 1368), (960, 1372)], fill=(198, 202, 192))
    for k in range(5):
        d.line([(990 + k * 8, 1300 + k * 12), (1300, 1296 + k * 12)], fill=PY._a((216, 218, 208), 110), width=2)
    bridge(d, 1000, 1160, 1296)
    house(d, 1210, 1330, 78, 62)
    
    # 古道：细带，自右下向左上
    d.polygon([(1328, 1524), (1328, 1508), (620, 1440), (600, 1454)], fill=(188, 172, 148))
    d.line([(660, 1462), (1296, 1512)], fill=PY._a((172, 156, 132), 110), width=3)
    # 枯藤老树（三枝、藤垂）
    old_tree(d, 286, 1428, s=1.18)
    for (cx, cy, s) in [(556, 916, 0.95), (628, 968, 0.85), (486, 986, 0.7)]:
        crow(d, cx, cy, s)
    # 瘦马与人：西风里往天涯去
    PY.rider_brush(d, 790, 1556, 178, tone=(72, 62, 48), face=-1, hat=True, cloak=True)
    d.line([(700, 1568), (900, 1562)], fill=PY._a((152, 138, 116), 70), width=8)
    sp.caption(d, "天净沙 · 秋思", "元 · 马致远", [
        "枯藤老树昏鸦，小桥流水人家，古道西风瘦马。",
        "夕阳西下，断肠人在天涯。"], ink=(44, 38, 32), sub=(96, 86, 72), rule=(150, 104, 52), note="越调 · 二十八字")
    im.save("图/第001课.png")
    print("ok")


if __name__ == "__main__":
    main()
