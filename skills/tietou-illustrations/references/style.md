# 画风

插画默认用手绘淡彩。用户指定画风时，整篇插画沿用该画风，除非单张另有指定。视角按每张图的动作单独选择。把所选画风的英文段落填进模板的 `[STYLE]`。

### 手绘淡彩

```text
Hand-drawn editorial sketch on pure white paper. Thin slightly wobbly black ink lines, flat light watercolor washes, sparse hatching and generous negative space. Keep props and character in the same hand.
```

### 3D 盲盒

```text
Photograph a miniature scene of matte vinyl figures and props on a seamless white studio surface. Use broad soft lighting, subtle contact shadows and a crisp silhouette. Sculpt the charcoal hair and bun as simple solid shapes. Keep the dot eyes printed flat, the stick limbs slender and the small feet directly beneath the head. Use the reference for identity and pose. Render the scene in volume.
```

### 扁平矢量风

```text
Build the character and props from crisp geometric silhouettes on white. Use four solid neutral grey values and a single uniform fill for each plane. Give overlapping shapes distinct values so that small props, handles and the character's delicate limbs read at article width. Use hard edges without gradients, grain, highlights or cast shadows.
```

### 马克笔

```text
Draw the character and props with broad chisel-tip alcohol markers on white layout paper. Group parallel grey strokes along each surface, leaving the squared ends visible. Let overlapping strokes darken the ink and leave the lightest planes as white paper. Follow the sweep of the charcoal hair with individual strokes. Trace selected edges with a fine dark pen and use a small red stroke for the hair band.
```

## 画面

- 纯白背景。
- 留白至少占画面的 35%。章首钩子图至少 45%。
- 一张图只讲一件事。

## 画幅

| 用在哪 | 画幅 | 尺寸 |
| --- | --- | --- |
| 在电脑上读的文章、GitHub 上的 README | 3:2 横图 | 1536×1024 |
| 在手机上读的文章，内容是纵向的 | 2:3 竖图 | 1024×1536 |
| 头像、定妆图 | 1:1 | 1024×1024 |

提示词第一句写明画幅和方向，两者一致。

## 颜色

| 颜色 | 只用在 |
| --- | --- |
| 黑 | 线条、文字、铁头的眼睛和手脚 |
| 灰，淡彩 | 铁头的头和头发，道具和大物件 |
| 红 | 铁头的头绳，和要读者注意的那一处：流向、箭头、重点。两处是同一种红 |

一张图里只有黑、灰和这一种红。

## 图里的字

- 最多 5 处，每处 2 到 8 个字。
- 每一处都逐字来自文章、代码或程序的真实输出。
- 提示词里用一行 `LABELS` 列出全部文字，并写明画面里只出现这些字。
- 字写错了就改提示词重新生成。

## 在 GitHub 上显示

白底的图在 GitHub 深色模式下是一块白色。这是这套画风的已知代价。
