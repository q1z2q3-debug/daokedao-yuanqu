# -*- coding: utf-8 -*-
"""元曲卷主图：Pillow 分层作画，1328×1776。人马笔法自宋词卷 horse_brush/rider_brush 移入。"""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

def _a(c, a=255):
    return (c[0], c[1], c[2], a)
def _quad(p0, p1, p2, n=10):
    out = []
    for i in range(n + 1):
        t = i / n
        out.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                    (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))
    return out

def _band(pts, w0, w1):
    """沿折线生成带锥度的封闭多边形（左右各取法向偏移）。"""
    n = len(pts)
    left, right = [], []
    for i, (x, y) in enumerate(pts):
        if i == 0:
            dx, dy = pts[1][0] - x, pts[1][1] - y
        elif i == n - 1:
            dx, dy = x - pts[-2][0], y - pts[-2][1]
        else:
            dx, dy = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = -dy / ln, dx / ln
        w = w0 + (w1 - w0) * i / max(1, n - 1)
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + right[::-1]

def _dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

def _spine(k, x, y, h):
    """以肩高 h 定骨架，返回 (sx, sy) -> 屏坐标函数，x 为肩部地面点。"""
    def P(u, v):
        return (x + k * u * h, y - v * h)
    return P

def _eb(cx, cy, rx, ry):
    return [cx - rx, cy - ry, cx + rx, cy + ry]

def _stroke(d, p0, p1, p2, w0, w1, tone, n=14, cap=True):
    pts = _quad(p0, p1, p2, n)
    d.polygon(_band(pts, w0, w1), fill=_a(tone, 255))
    if cap:
        dense = pts[:3] + pts[-3:]
        for q in (pts[0], pts[-1]):
            r = w0 if q is pts[0] else w1
            d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=_a(tone, 255))

def horse_brush(d, x, y, h, tone=(72, 62, 50), face=1, gallop=False, tack=True):
    """简笔马：以数笔写出，锥度收锋。h 为肩高。"""
    k = face
    P = _spine(k, x, y, h)
    dk = tuple(int(c * 0.76) for c in tone[:3]) + (255,)
    # 背与腹两笔合成躯干
    back = _quad(P(0.30, 0.74), P(-0.02, 0.90), P(-0.38, 0.74), 16)
    belly = _quad(P(0.28, 0.58), P(0.00, 0.44), P(-0.36, 0.58), 16)
    outline = _band(back, h * 0.02, h * 0.02)  # 占位，实际用整块
    poly = [(q[0], q[1]) for q in back] + [(q[0], q[1]) for q in belly[::-1]]
    d.polygon(poly, fill=_a(tone, 255))
    # 胸一笔
    _stroke(d, P(0.30, 0.74), P(0.38, 0.66), P(0.28, 0.56), h * 0.10, h * 0.06, tone)
    # 臀一笔
    _stroke(d, P(-0.38, 0.74), P(-0.50, 0.66), P(-0.36, 0.56), h * 0.11, h * 0.07, tone)
    # 尾两笔
    _stroke(d, P(-0.44, 0.78), P(-0.58, 0.60), P(-0.60, 0.26), h * 0.035, h * 0.006, dk, cap=False)
    _stroke(d, P(-0.46, 0.76), P(-0.62, 0.56), P(-0.66, 0.34), h * 0.022, h * 0.004, tone, cap=False)
    # 四腿：折笔
    for (jx, lean, w) in [(-0.30, -0.18, 0.062), (-0.24, 0.04, 0.056),
                          (0.24, -0.04, 0.058), (0.30, 0.10, 0.064)]:
        if gallop:
            jx += -0.03 if jx < 0 else 0.03
            lean += -0.14 if jx < 0 else 0.16
        top = (jx, 0.62)
        knee = (jx + (0.06 if jx < 0 else -0.01), 0.34)
        foot = (jx + lean, 0.0)
        _stroke(d, P(*top), P(jx + (0.02 if jx < 0 else 0.0), 0.18), P(*foot),
                h * w, h * 0.028, tone, cap=False)
        d.ellipse(_eb(P(*foot)[0], P(0, 0)[1] - h * 0.02, h * 0.030, h * 0.020), fill=_a(dk, 240))
    # 颈一笔（自鬐甲至枕，略 S）
    _stroke(d, P(0.26, 0.84), P(0.42, 1.03), P(0.575, 1.19), h * 0.104, h * 0.052, tone)
    # 头一笔（枕至鼻端）＋下颌
    _stroke(d, P(0.575, 1.19), P(0.685, 1.125), P(0.80, 1.055), h * 0.048, h * 0.020, tone, cap=False)
    _stroke(d, P(0.598, 1.105), P(0.705, 1.058), P(0.785, 1.038), h * 0.016, h * 0.006, dk, cap=False)
    # 耳
    _stroke(d, P(0.588, 1.19), P(0.60, 1.26), P(0.625, 1.19), h * 0.014, h * 0.004, tone, n=6)
    # 鬃三缕
    for j in range(3):
        _stroke(d, P(0.58 - j * 0.03, 1.18 - j * 0.02), P(0.44 - j * 0.03, 1.06 - j * 0.03),
                P(0.28 + j * 0.01, 0.86 - j * 0.03), h * 0.016, h * 0.005,
                dk if j == 0 else tone, n=10, cap=False)
    if tack:
        _stroke(d, P(-0.06, 0.90), P(0.06, 0.905), P(0.16, 0.88), h * 0.030, h * 0.020, dk, n=8)

def rider_brush(d, x, y, h, tone=(64, 54, 44), face=1, bow=False, hat=True, gallop=False, cloak=False):
    """简笔骑者：马一笔笔立形，人亦以数笔。"""
    horse_brush(d, x, y, h, tone=tone, face=face, gallop=gallop)
    k = face
    P = _spine(k, x, y, h)
    dk = tuple(int(c * 0.82) for c in tone[:3]) + (255,)
    # 躯干：坐骨至肩，前倾
    _stroke(d, P(0.02, 0.90), P(0.09, 1.07), P(0.13, 1.24), h * 0.052, h * 0.038, tone)
    # 大腿贴腹、胫垂
    _stroke(d, P(0.05, 0.90), P(0.13, 0.90), P(0.15, 0.82), h * 0.040, h * 0.026, tone)
    _stroke(d, P(0.13, 0.84), P(0.10, 0.72), P(0.09, 0.60), h * 0.026, h * 0.018, tone)
    # 靴
    _stroke(d, P(0.075, 0.60), P(0.10, 0.585), P(0.125, 0.575), h * 0.018, h * 0.010, dk, n=6)
    # 臂与手（执辔）
    _stroke(d, P(0.115, 1.21), P(0.16, 1.10), P(0.225, 1.045), h * 0.028, h * 0.016, tone)
    _stroke(d, P(0.225, 1.045), P(0.33, 1.07), P(0.44, 1.10), h * 0.010, h * 0.004,
            (122, 106, 86), n=10, cap=False)
    # 头
    c = P(0.115, 1.285)
    d.ellipse(_eb(c[0], c[1], h * 0.042, h * 0.042), fill=_a(tone, 255))
    if hat:
        _stroke(d, P(0.045, 1.30), P(0.115, 1.40), P(0.19, 1.295), h * 0.016, h * 0.016, dk, n=8)
        _stroke(d, P(0.035, 1.298), P(0.115, 1.288), P(0.20, 1.298), h * 0.010, h * 0.010, dk, n=8)
    if cloak:
        _stroke(d, P(0.05, 1.22), P(-0.06, 1.02), P(-0.16, 0.84), h * 0.030, h * 0.012, dk, cap=False)

def canvas(bg=(243,236,220)):
    im = Image.new("RGB", (1328, 1776), bg)
    return im, ImageDraw.Draw(im)
