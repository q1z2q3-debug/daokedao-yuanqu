# -*- coding: utf-8 -*-
"""元曲主图 076 水仙子·寻梅（乔吉）

一图一面目：雪上两行脚印，一直走到梅枝下。
远：一座孤峰独耸，峰上一片梅树只露枝干（树头树底孤山上）；峰后一轮淡黄小月与昏黄雾（淡月昏黄）。
中：一道溪横过，两岸霜白（溪北溪南两履霜）。
下：雪地上一行脚印，从画面下缘折着上来，到溪边停住（两履霜）。
右：一枝老梅从右缘横探进来，开三四朵白梅，枝上垂一条白绢（忽相逢缟袂绡裳）。
石上：一只倾倒的空酒盏（酒醒寒惊梦）、一支横搁的笛（笛凄春断肠）。
空中：几道斜风线，风里几粒花点（冷风来何处香）。
画里没有人。
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scenepaint as sp
from scene_childstyle import (W, H, paper, line, fill, dab, branch, ell,
                              edge_mask, PENCIL, paper_tooth, vignette)
from PIL import Image, ImageDraw, ImageFilter

R = random.Random(20261219)
SKY = (233, 230, 219)
SNOW = (238, 238, 232)
SNOW2 = (220, 222, 218)
PEAK = (176, 178, 168)
PEAK2 = (156, 158, 150)
STREAM = (198, 206, 208)
BRANCH = (110, 92, 74)
BRANCH2 = (86, 72, 58)
BLOSSOM = (246, 244, 234)
BLOSSOM2 = (226, 222, 208)
SILK = (248, 247, 240)
MOON = (232, 216, 168)
CUP = (196, 190, 174)
BAMBOO2 = (170, 156, 120)
HAZE = (230, 220, 198)


def bg(im):
    fill(im, [(0, 0), (W, 0), (W, H), (0, H)], SKY, amp=3.0, grain=0.10, alpha=252)
    return im


def haze(im):
    """昏黄薄雾，压在下半幅。"""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for (cy, a) in ((980, 120), (1120, 100), (1280, 80)):
        d.rectangle([0, cy - 60, W, cy + 60], fill=HAZE + (a,))
    lay = lay.filter(ImageFilter.GaussianBlur(46))
    return Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")


def moon(im):
    cx, cy, r = 1030, 392, 74
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - r - 28, cy - r - 28, cx + r + 28, cy + r + 28],
              fill=MOON + (86,))
    lay = lay.filter(ImageFilter.GaussianBlur(34))
    im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
    fill(im, ell(cx, cy, r, r, 30), MOON, amp=2.4, alpha=216)
    fill(im, ell(cx - 8, cy - 6, r - 18, r - 20, 24), (240, 228, 190), amp=2.0,
         alpha=180)
    return im


def peak(im):
    """孤峰：三块崖面拼成，峰顶斜挑，不加雪顶（淡月昏黄，雪已融在坡上）。"""
    fill(im, [(360, 1120), (452, 1050), (620, 1024), (782, 1046), (872, 1120),
              (874, 1162), (356, 1164)], SNOW2, amp=2.6, alpha=232)
    # 主崖（左）与侧崖（右），各带斜脊
    fill(im, [(496, 1046), (528, 918), (566, 838), (612, 792), (648, 846),
              (660, 1048)], PEAK, amp=3.4, alpha=242)
    fill(im, [(648, 846), (692, 806), (736, 852), (768, 938), (782, 1052),
              (656, 1050)], PEAK2, amp=3.2, alpha=232)
    # 脊线两道
    line(im, [(566, 838), (612, 792), (648, 846)], w=3.0, tone=(150, 152, 144),
         alpha=200, passes=2)
    line(im, [(648, 846), (692, 806), (736, 852)], w=3.0, tone=(156, 158, 150),
         alpha=190, passes=2)
    # 崖壁短折纹
    for k in range(5):
        y = 1000 - k * 30
        line(im, [(520 + k * 4, y), (656, y - 8)], w=2.0, tone=(142, 144, 136),
             alpha=140, passes=1)
    for k in range(4):
        y = 1004 - k * 32
        line(im, [(672, y), (768, y - 14)], w=2.0, tone=(132, 134, 126), alpha=140,
             passes=1)
    # 峰上三株梅：枝干虬曲，几朵早花
    def bloom(cx, cy, r):
        for j in range(5):
            a = -1.57 + j * 2 * math.pi / 5
            fill(im, ell(cx + r * 0.58 * math.cos(a), cy + r * 0.58 * math.sin(a),
                         r * 0.46, r * 0.46, 12), BLOSSOM, amp=1.8, alpha=244)
        fill(im, ell(cx, cy, r * 0.24, r * 0.24, 8), (214, 196, 150), amp=1.4,
             alpha=218)
    for (x, y, h, lean) in ((560, 872, 96, -18), (636, 856, 118, 12), (712, 884, 84, -10)):
        branch(im, [(x, y), (x + lean, y + h * 0.5), (x + lean * 0.3, y + h)], 8, 3,
               BRANCH)
        for k in range(2):
            b0 = (x + lean * 0.5, y + h * 0.45)
            branch(im, [b0, (b0[0] - 30 + k * 40, b0[1] - 26),
                        (b0[0] - 44 + k * 44, b0[1] - 46)], 5, 2, BRANCH2)
        for k in range(3):
            bloom(x + R.uniform(-26, 26), y + R.uniform(-14, 26), R.uniform(9, 13))
    return im


def stream(im):
    """一道溪横过，两岸霜白。"""
    top = [(0, 1136)]
    for x in range(0, W + 1, 40):
        top.append((x, 1130 + int(9 * math.sin(x / 150.0 + 1.4))))
    bot = [(W, 1206)]
    for x in range(W, -1, -40):
        bot.append((x, 1200 + int(8 * math.sin(x / 130.0 + 2.1))))
    fill(im, top + bot, STREAM, amp=2.4, alpha=240)
    for k in range(4):
        y = 1146 + k * 14
        for xx in range(0, 1328, 120):
            line(im, [(xx, y + (xx // 120 % 2) * 3), (xx + 78, y + 2)], w=2.0,
                 tone=(228, 234, 234), alpha=160, passes=1)
    # 两岸霜白
    line(im, top, w=7.0, tone=(250, 250, 246), alpha=200, passes=2)
    line(im, bot, w=7.0, tone=(250, 250, 246), alpha=200, passes=2)
    return im


def snowground(im):
    fill(im, [(0, 1200), (W, 1194), (W, H), (0, H)], SNOW, amp=2.8, alpha=246)
    for k in range(5):
        line(im, [(0, 1290 + k * 88), (W, 1284 + k * 88)], w=2.0,
             tone=(226, 228, 224), alpha=110, passes=1)
    return im


def footprints(im):
    """雪地一双靴印，左右交替，一脚一脚折上来，到溪边停住（两履霜）。"""
    pts = [(452, 1696), (512, 1622), (572, 1570), (636, 1540), (700, 1506),
           (756, 1462), (804, 1412), (846, 1360), (872, 1308)]
    for k, (x, y) in enumerate(pts):
        if k + 1 < len(pts):
            nx, ny = pts[k + 1]
        else:
            nx, ny = x, y - 40
        dx, dy = nx - x, ny - y
        L = math.hypot(dx, dy) or 1
        px, py = -dy / L, dx / L
        side = 13 if k % 2 == 0 else -13
        cx, cy = x + px * side, y + py * side
        # 掌：前宽后窄，脚尖朝路
        ux, uy = dx / L, dy / L
        tipx, tipy = cx + ux * 20, cy + uy * 20
        fill(im, [(tipx, tipy), (cx + px * 13, cy + py * 13),
                  (cx + px * 10 - ux * 14, cy + py * 10 - uy * 14),
                  (cx - px * 10 - ux * 14, cy - py * 10 - uy * 14),
                  (cx - px * 13, cy - py * 13)], (180, 186, 182), amp=1.8, alpha=238)
        # 跟
        fill(im, ell(cx - ux * 20, cy - uy * 20, 8, 6, 10), (168, 174, 170), amp=1.4,
             alpha=226)
        # 亮边
        line(im, [(cx + px * 13, cy + py * 13), (cx - px * 13, cy - py * 13)], w=2.0,
             tone=(240, 242, 238), alpha=170, passes=1)
    return im


def plum(im):
    """右缘一枝老梅横探进来，开三四朵，枝上垂一条白绢。"""
    pts = [(1328, 878), (1236, 902), (1150, 940), (1086, 994), (1048, 1064)]
    branch(im, pts, 22, 8, BRANCH)
    # 副枝两道
    branch(im, [(1150, 940), (1112, 872), (1100, 806)], 10, 4, BRANCH2)
    branch(im, [(1086, 994), (1010, 1006), (940, 1050)], 8, 3, BRANCH2)
    # 白梅：五瓣团，三朵开、两朵半开
    def bloom(cx, cy, r, open_):
        n = 5
        for j in range(n):
            a = -1.57 + j * 2 * math.pi / n
            fill(im, ell(cx + r * 0.56 * math.cos(a), cy + r * 0.56 * math.sin(a),
                         r * 0.48, r * 0.48, 12), BLOSSOM if open_ else BLOSSOM2,
                 amp=1.8, alpha=246)
        fill(im, ell(cx, cy, r * 0.26, r * 0.26, 8), (214, 196, 150), amp=1.4,
             alpha=220)
        for j in range(4):
            a = -1.57 + j * math.pi / 2 + 0.3
            line(im, [(cx, cy), (cx + r * 0.4 * math.cos(a), cy + r * 0.4 * math.sin(a))],
                 w=1.4, tone=(196, 176, 130), alpha=180, passes=1)
    for (x, y, r, o) in ((1100, 796, 26, 1), (1052, 1048, 23, 1), (1216, 900, 20, 0),
                         (956, 1048, 18, 0), (1160, 940, 19, 1), (1246, 962, 16, 0)):
        bloom(x, y, r, o)
    # 白绢：从枝上垂下来的一条（缟袂绡裳）
    fill(im, [(1188, 916), (1250, 922), (1244, 1096), (1204, 1108), (1174, 986)],
         SILK, amp=2.2, alpha=248)
    line(im, [(1188, 916), (1250, 922)], w=4.0, tone=BRANCH2, alpha=210)
    for k in range(3):
        line(im, [(1204 + k * 12, 950), (1200 + k * 12, 1092)], w=1.8,
             tone=(230, 230, 222), alpha=170, passes=1)
    return im


def stone(im):
    """石上：一只倾倒的空酒盏；石旁雪里横搁一支笛。"""
    fill(im, [(238, 1584), (268, 1490), (452, 1486), (482, 1582)], (198, 198, 188),
         amp=2.4, alpha=244)
    fill(im, [(268, 1490), (452, 1486), (446, 1512), (274, 1516)], (174, 176, 168),
         amp=2.0, alpha=226)
    # 酒盏：倾侧
    cx, cy = 330, 1470
    ring = ell(cx, cy, 38, 16, 20)
    fill(im, ring, CUP, amp=1.8, alpha=246)
    line(im, ring + [ring[0]], w=3.0, tone=(146, 142, 128), alpha=214)
    inner = ell(cx, cy - 5, 27, 10, 16)
    fill(im, inner, (166, 160, 144), amp=1.6, alpha=214)
    line(im, inner + [inner[0]], w=2.0, tone=(138, 134, 120), alpha=190)
    fill(im, ell(cx + 10, cy + 4, 14, 5, 10), (188, 174, 138), amp=1.4, alpha=190)
    # 笛：横搁在石前，一根细管六个孔
    x0, x1, y0 = 512, 700, 1572

    def dy(x):
        return int(y0 - (x - x0) * 0.08)
    fill(im, [(x0, dy(x0) - 8), (x1, dy(x1) - 8), (x1, dy(x1) + 12), (x0, dy(x0) + 12)],
         (166, 150, 112), amp=1.8, alpha=250)
    line(im, [(x0, dy(x0) - 6), (x1, dy(x1) - 6)], w=2.0, tone=(140, 126, 94),
         alpha=210)
    for k in range(6):
        x = x0 + 26 + k * 24
        fill(im, ell(x, dy(x) + 1, 3.4, 2.4, 8), (120, 106, 80), amp=1.2, alpha=220)
    for dx in (0, 4):
        line(im, [(x1 - 30 + dx, dy(x1) - 6), (x1 - 30 + dx, dy(x1) + 9)], w=1.8,
             tone=(140, 126, 94), alpha=200)
    return im


def wind(im):
    """几道斜风线，风里几粒花点。"""
    for k in range(4):
        y = 900 + k * 60
        pts = [(30 + k * 20, y), (300 + k * 20, y - 24), (600 + k * 20, y - 40)]
        line(im, pts, w=2.0, tone=(206, 208, 202), alpha=150, passes=1)
    for k in range(9):
        x, y = R.uniform(240, 760), R.uniform(880, 1120)
        fill(im, ell(x, y, 3.4, 3.4, 8), (208, 200, 176), amp=1.2, alpha=170)
    return im


def scene(im, final=False):
    im = bg(im)
    im = haze(im)
    im = moon(im)
    im = peak(im)
    im = stream(im)
    im = snowground(im)
    im = footprints(im)
    im = plum(im)
    im = stone(im)
    im = wind(im)
    if final:
        im = vignette(im)
        sp.caption(ImageDraw.Draw(im), "水仙子 · 寻梅", "元 · 乔吉", [
            "冬前冬后几村庄，",
            "溪北溪南两履霜，",
            "树头树底孤山上。",
            "冷风来何处香？",
            "忽相逢缟袂绡裳。",
            "酒醒寒惊梦，",
            "笛凄春断肠，",
            "淡月昏黄。",
        ], title_xy=(70, 112), ink=(46, 44, 40), sub=(104, 96, 84),
           rule=(186, 152, 92))
        return paper_tooth(im)
    return im


def sketch_from(im):
    col = scene(paper())
    mask = edge_mask(col)
    md = ImageDraw.Draw(mask)
    for box in ((0, 0, W - 1, 2), (0, H - 3, W - 1, H - 1), (0, 0, 2, H - 1),
                (W - 3, 0, W - 1, H - 1)):
        md.rectangle(box, fill=0)
    ink = Image.new("RGB", (W, H), PENCIL)
    im = Image.composite(ink, im, mask.point(lambda v: int(v * 0.88)))
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(462, 1120), (598, 800), (662, 780), (786, 1124)],
           fill=PENCIL + (140,), width=2)
    d.line([(0, 1136), (1328, 1130)], fill=PENCIL + (110,), width=2)
    d.line([(1328, 878), (1150, 940), (1086, 994)], fill=PENCIL + (140,), width=2)
    d.ellipse([956, 340, 1104, 444], outline=PENCIL + (110,), width=2)
    d.line([(258, 1490), (420, 1486), (448, 1564)], fill=PENCIL + (120,), width=2)
    for _ in range(12):
        x, y = R.uniform(240, 840), R.uniform(1320, 1700)
        line(im, [(x, y), (x + 26, y + 4)], w=1.4, tone=(118, 124, 138),
             alpha=50, passes=1, jit=1)
    return im


def build(stage):
    if stage == "sketch":
        return sketch_from(paper())
    if stage == "color":
        return scene(paper())
    return scene(paper(), final=True)


def main():
    for stage, name in [("sketch", "第076课-素描.png"),
                        ("color", "第076课-上色.png"),
                        ("final", "第076课.png")]:
        build(stage).save(f"图/{name}")
        print("ok", name)


if __name__ == "__main__":
    main()
