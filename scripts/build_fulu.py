# -*- coding: utf-8 -*-
"""生成 docs/fulu.html：附册 · 套数四支。可重复运行。

体例：套数篇幅长、衬字多，不作逐句注，只列「宫调与套数结构」＋「选段」＋
「一句解说」＋「怎么读给孩子」。凡涉风月、俚俗过甚者不录，页上明注。
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "docs", "fulu.html")

ITEMS = [
    dict(
        no="01", pai="双调·夜行船", ti="秋思", author="马致远", diao="双调",
        zhi=7, qu=["夜行船", "乔木查", "庆宣和", "落梅风", "风入松", "拨不断", "离亭宴煞"],
        seg=[
            ("夜行船", ["百岁光阴一梦蝶，重回首往事堪嗟。",
                       "今日春来，明朝花谢，急罚盏夜阑灯灭。"]),
            ("拨不断", ["名利竭，是非绝。",
                       "红尘不向门前惹，绿树偏宜屋角遮，",
                       "青山正补墙头缺，竹篱茅舍。"]),
            ("离亭宴煞", ["和露摘黄花，带霜烹紫蟹，煮酒烧红叶。",
                         "想人生有限杯，浑几个重阳节？"]),
        ],
        why="一支写人活一世像做一场梦，一支写把名利断干净、留住一篱一屋，末一支只写摘花、烹蟹、烧叶。三支连起来，是从「看破」走到「安顿」。",
        read="先读「今日春来，明朝花谢」两句，让孩子听出「快」；再读「绿树偏宜屋角遮，青山正补墙头缺」，让孩子看树怎么遮屋角、山怎么补墙缺——元人写景，爱写「补」与「遮」。",
        note="全套七支，此录三支。「看钱奴」「葫芦提」等语涉讥世，不录。",
    ),
    dict(
        no="02", pai="南吕·一枝花", ti="不伏老", author="关汉卿", diao="南吕",
        zhi=4, qu=["一枝花", "梁州", "隔尾", "尾"],
        seg=[
            ("梁州", ["我是个普天下郎君领袖，盖世界浪子班头。"]),
            ("隔尾", ["恰不道「人到中年万事休」，我怎肯虚度了春秋。"]),
            ("尾", ["我是个蒸不烂、煮不熟、捶不匾、炒不爆、响珰珰一粒铜豌豆。"]),
        ],
        why="这一套是关汉卿的自画像，最出名的是末句「铜豌豆」：捶不扁、炒不爆、煮不熟。给孩子读，只取这一股「不肯服软」的劲。",
        read="「蒸不烂、煮不熟、捶不匾、炒不爆」四句要一口气读下去，一句比一句快，最后落到「响珰珰一粒铜豌豆」——让孩子跟着数这四个「不」。",
        note="全套四支，此录三处警句。原套多风月语（「眠花卧柳」等），三至六岁读本不录，只留「不伏老」的骨气。",
    ),
    dict(
        no="03", pai="般涉调·哨遍", ti="高祖还乡", author="睢景臣", diao="般涉调",
        zhi=8, qu=["哨遍", "耍孩儿", "五煞", "四", "三", "二", "一", "尾"],
        seg=[
            ("哨遍", ["社长排门告示，但有的差使无推故。",
                     "这差使不寻俗：一壁厢纳草也根，一边又要差夫，索应付。"]),
            ("耍孩儿", ["一面旗白胡阑套住个迎霜兔，",
                       "一面旗红曲连打着个毕月乌。",
                       "一面旗鸡学舞，一面旗狗生双翅，一面旗蛇缠葫芦。"]),
        ],
        why="这套最有名的地方，是把皇帝的仪仗从乡下人眼里写出来：旗上的日、月、龙、虎，他一个也不认得，只说「兔」「乌」「鸡学舞」「狗生双翅」「蛇缠葫芦」。",
        read="读「鸡学舞」「狗生双翅」「蛇缠葫芦」三句时，让孩子猜一猜：这三面旗上画的其实是什么？（答案：凤、虎、蟠龙。）猜对了，这套曲的趣味就到手了。",
        note="全套八支，此录二支。原套后半骂刘邦「你本身做亭长耽几盏酒」，语近詈骂，不录。",
    ),
    dict(
        no="04", pai="般涉调·耍孩儿", ti="庄家不识勾阑", author="杜仁杰", diao="般涉调",
        zhi=10, qu=["耍孩儿", "六煞", "五煞", "四煞", "三煞", "二煞", "一煞", "尾"],
        seg=[
            ("耍孩儿", ["风调雨顺民安乐，都不似俺庄家快活。",
                       "桑蚕五谷十分收，官司无甚差科。"]),
            ("五煞", ["要了二百钱放过咱，入得门上个木坡。",
                     "见层层叠叠团圞坐，抬头觑是个钟楼模样，",
                     "往下觑却是人旋窝。"]),
        ],
        why="这是元代的「看戏记」：一个庄户人第一次进城进戏棚，把戏台看成钟楼、把看客看成旋窝，把戏子的黑头巾和满脸白粉一一照实说。",
        read="读「抬头觑是个钟楼模样，往下觑却是人旋窝」时，让孩子把头抬一下、再低一下，体会「抬头」「往下」两个方向看到的两样东西。",
        note="全套十支，此录二支。原套述戏中科诨，语多俚亵，不录。",
    ),
]

CSS = """
.fulu{max-width:760px;margin:0 auto;padding:34px 22px 96px}
.fulu h1{font-family:"RunzeKai",serif;font-size:clamp(22px,4.4vw,30px);letter-spacing:.18em;
margin:16px 0 6px;text-align:center;font-weight:400;color:#22231f}
.subt{text-align:center;color:#6b6358;font-size:12.5px;letter-spacing:.16em}
.rule{width:70px;height:2px;background:#9b2d20;margin:16px auto 8px}
.lead{color:#5c564c;font-size:14px;line-height:2.0;letter-spacing:.03em;margin:16px 0 6px}
.lead b{font-weight:600;color:#a6362c}
.item{margin:44px 0 0;padding-top:22px;border-top:1px solid #e2dbcb}
.head{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-bottom:6px}
.no{font-family:"RunzePinyin",serif;font-size:12px;letter-spacing:.1em;color:#a29889}
.ti{font-family:"RunzeKai",serif;font-size:21px;letter-spacing:.1em;color:#1f201d}
.au{font-size:13px;color:#7a7268}
.meta{font-size:12.5px;color:#8a8277;letter-spacing:.06em;margin-bottom:14px}
.qu{font-family:"RunzeKai",serif;color:#a6362c;font-size:13px;letter-spacing:.1em;
margin:14px 0 4px}
.seg{font-family:"RunzeKai",serif;font-size:17.5px;line-height:2.1;letter-spacing:.05em;
color:#23241f;margin:0 0 4px}
.q{color:#9b9285;font-size:12px;letter-spacing:.14em;margin-right:.5em;
font-family:"RunzePinyin",serif}
.p{display:block;margin-bottom:8px}
.block{margin:14px 0 0;padding:12px 16px;background:#fbf7ee;border-left:2px solid #d8c9a6}
.block h3{font-size:12.5px;letter-spacing:.16em;color:#8a8277;font-weight:400;margin:0 0 6px;font-family:"RunzeKai",serif}
.block p{margin:0;font-size:13.5px;line-height:1.95;color:#4a453c}
.note{font-size:12.5px;color:#8a8277;line-height:1.9;margin-top:10px}
.foot{margin-top:44px;padding-top:14px;border-top:1px solid #e2dbcb;display:flex;
justify-content:space-between;color:#8a8277;font-size:12px;letter-spacing:.1em}
a{color:#8f3b2c;text-decoration:none;border-bottom:1px dotted #d6bfae}
"""

def render():
    body = []
    for it in ITEMS:
        seg = []
        for (q, lines) in it["seg"]:
            for i, ln in enumerate(lines):
                tag = f'<span class="q">{q}</span>' if i == 0 else ""
                seg.append(f'<span class="p">{tag}{ln}</span>')
        qu = " · ".join(it["qu"])
        body.append(f'''
<section class="item" id="fu{it["no"]}">
  <div class="head"><span class="no">附{it["no"]}</span>
    <span class="ti">{it["pai"]} · {it["ti"]}</span>
    <span class="au">元 · {it["author"]}</span></div>
  <div class="meta">宫调 {it["diao"]}　套数 {it["zhi"]} 支　曲牌次第：{qu}</div>
  <div class="seg">{"".join(seg)}</div>
  <div class="block"><h3>一句解说</h3><p>{it["why"]}</p></div>
  <div class="block"><h3>怎么读给孩子</h3><p>{it["read"]}</p></div>
  <div class="note">存疑与不录：{it["note"]}</div>
</section>''')

    html = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="seal.svg" type="image/svg+xml">
<title>附册 · 套数四支 · 润泽说 道可道之元曲</title>
<meta name="description" content="元曲套数四支选段：马致远夜行船·秋思、关汉卿一枝花·不伏老、睢景臣哨遍·高祖还乡、杜仁杰耍孩儿·庄家不识勾阑。">
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="theme.css">
<style>{CSS}</style>
</head><body>
<div class="fulu">
  <h1>附　册 · 套　数</h1>
  <div class="subt">润泽说 道可道之元曲 · 蒙学</div>
  <div class="rule"></div>
  <p class="lead">正编八十课，一课一支小令。小令一韵到底、五七句即完，宜给孩子一句一句跟。
  套数不然：一支套数由数支曲牌连缀而成，短者四支，长者十支，衬字又多，整支读下来要一口气撑住。
  所以<b>套数单行，不入正编</b>：只取其中最见性情的一二支，附在这里。</p>
  <p class="lead">体例同正编：只标宫调、套数支数与曲牌次第，不作逐句注；凡涉风月、俚亵、詈骂处一律不录，注明于每则之末。</p>
{"".join(body)}
  <div class="foot">
    <span><a href="mulu.html">← 回目录</a>　<a href="index.html">回首页</a></span>
    <span>附册四则 · v0.1.83</span>
  </div>
</div>
</body></html>
'''
    open(OUT, "w", encoding="utf-8").write(html)
    print("ok fulu.html", len(ITEMS), "则")

if __name__ == "__main__":
    render()
