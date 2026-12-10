# 润泽说 道可道之元曲

八十课正编＋附册套数四支，一课一支，分十五辑。体例承《道可道之宋词》：行书书法栏、拼音声调线谱接田字格、儿童版／家长版双页对读、一课一主图、一课一朗诵。

- 站点：https://q1z2q3-debug.github.io/daokedao-yuanqu/
- 书名不带篇名，推文标题细到篇名，一章一用。
- 选目见 `book/选目.md`。

## 结构

```
docs/            站点（Pages 走 main:/docs）
  lesson001.html …  index.html  mulu.html  fulu.html
  img/    lessonNNN.jpg（主图）shufaNNN.svg（书法栏）
  audio/  lessonNNN.mp3  fuluNN.mp3（稳定名，页内以 ?v=<VER> 破缓存）
scripts/         build_songci.py（课页与首页）、build_toc.py、embed_fonts.py、
                 calligraphy_svg.py、scene_yuanqu.py（主图）、paint_yuanqu.py（人马笔法）
book/            选目、母本
音频/            朗诵成片源
图/              主图 PNG 与书法 SVG 源件
```

## 构建

```bash
python3 scripts/calligraphy_svg.py 001        # 书法栏 → docs/img/shufa001.svg
python3 scripts/scene_childstyle.py           # 主图：素描／上色／成片 三段 → 图/第001课-*.png、图/第001课.png
python3 -c "from PIL import Image; Image.open('图/第001课.png').convert('RGB').save('docs/img/lesson001.jpg',quality=88,optimize=True)"
python3 scripts/build_songci.py               # 课页与首页
python3 scripts/build_toc.py                  # 目录
python3 scripts/embed_fonts.py                # 字形子集
```

次序铁律：先定音轨与主图，再 `build_songci.py`，最后 `build_toc.py` → `embed_fonts.py`；改过 `build_toc.py` 之后必须再跑一次 `embed_fonts.py`。

## 进度

- 0.1.0：001 天净沙·秋思（页＋主图＋书法栏）；骨架、选目八十课定稿。
- 0.1.1：001 主图改仿儿童简约画法，出素描、上色、成片三联（`scene_childstyle.py`）。
- 0.1.2：主图收干净（树／马），画法落成 `book/画法-主图-示例.md`，后续照此推进。

## 安卓离线包

`docs/dl/daokedao-yuanqu-v0.1.94.apk`（约 42 MB，零权限、断网可读）。

包内是整站复制：八十课课页、附册四支、八十四段朗诵、一百六十张主图与八十条书法栏、两枚字体，全部在 `assets/`，WebView 只读本地，不联网、不要任何系统权限。安装包用系列统一证书签名（SHA-256 `ab46bead…f4ea`），校验值见 `docs/dl/SHA256SUMS.txt`。出包工程在 `dist/apk-yuanqu/`（不入库），图标由 `scripts/mkicon.py` 绘制。

## 许可

- 正文、课页、选目、释义文字、主图与书法栏：CC BY-NC-SA 4.0
- `scripts/` 代码：MIT
- 字体不随本库再授权，见 `assets/fonts/` 各原许可；详见 `LICENSE`。

## 引用

见 `CITATION.cff`（cff-version 1.2.0）。引用请注明「润泽说 道可道之元曲」、作者与版本。
