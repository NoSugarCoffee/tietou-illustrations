# 示意图

示意图讲**机制**：结构、顺序、随时间变化的状态。它是用 `scripts/sketch.py` 画出来的 SVG，不经过出图模型，所以图里的字和代码逐字一致，改一个字只改一行。

它沿用手绘淡彩风格：白纸，黑色墨线，灰色淡彩，一种红色，铁头也在图里。

## 怎么画

一张示意图是一个 Python 脚本：建一张 `Sheet`，往上画，存成 SVG。

```python
from sketch import Sheet

sheet = Sheet(1010, 300, title='参数 {"path":"notes.txt"} 被切成五段', subtitle="拼完之前解析不了")
sheet.box(210, 96, 92, 40, kind="accent")
sheet.code(256, 121, '{"pa', anchor="middle", bold=True)
sheet.mark(690, 117, "cross")
sheet.label(708, 121, "解析失败")
sheet.tietou(840, 80, 110, pose="puzzled")
sheet.save("diagram/half-json.svg")
```

运行时把 `scripts/` 加进 `PYTHONPATH`：

```bash
PYTHONPATH=<skill>/scripts python3 <脚本>
```

所有形状和文字都经过这个库，所以纸、线、淡彩、字体每张图都一样。库里有的部件：

| 方法 | 画什么 |
| --- | --- |
| `box(x, y, w, h, kind)` | 一个格子。`plain` 只有线，`wash` 灰色淡彩，`accent` 红色淡彩加粗线，`todo` 虚线 |
| `line(...)`、`arrow(...)`、`bracket(...)` | 线、带箭头的线、方括号 |
| `mark(x, y, what)` | 红色的叉、勾、圆点 |
| `tietou(x, y, height, pose)` | 铁头本人，`pose` 是 `assets/cutouts/` 里的一个姿势 |
| `label(...)` | 作者写的话，手写体 |
| `code(...)` | 从代码或程序输出里逐字抄来的字符串，等宽字体 |

`label` 和 `code` 的文字可以是一个字符串，也可以是 `[(文字, 色调, 是否加粗), ...]`，用来在一行里只强调一段。

缺一种部件时，在 `sketch.py` 里加一个方法，写法照已有的：抖动用 `_rng` 取种子，颜色只用模块顶部的常量。

## 颜色只有这几种

| 名字 | 用在 |
| --- | --- |
| 墨 `ink` | 线，主要的字 |
| 灰 `grey` | 次要的字 |
| 铅笔 `pencil` | 虚线框、分隔线、划掉的东西 |
| 淡彩 `wash` | 已经在那儿的东西 |
| 红 `accent` | 这张图要读者看的那一处。和铁头的头绳是同一种红 |

- 一张图的红色只标一件事。在脚本开头的说明里写明它标的是什么。
- 类别用位置、标签、括号、线的粗细、有没有淡彩、虚线和实线来区分。

## 铁头在图里

每张示意图里有一个铁头，高度是纸高的五分之一左右。她放在空白处，指着或者看着红色标的那一处，旁边可以配一句手写的话。

| 姿势 | 什么时候用 |
| --- | --- |
| `pointing-left`、`pointing-right` | 指着要看的那一处 |
| `puzzled` | 图讲的是一个坑、一次失败 |
| `done` | 图讲的是一件事做成了 |

缺一个姿势时，用 `prompt-template.md` 的头像模板生成一张她单独站在白纸上的图，画面里不要道具和地面，按 `qa-checklist.md` 的「是不是她」检查，然后裁出来：

```bash
uv run <skill>/scripts/cut_pose.py <生成的图.png> <skill>/assets/cutouts/<姿势>.png
```

## 字

- 图里每一处来自代码或输出的字，从源文件或真实输出里复制，用 `code` 写。
- 标题一行，副标题一行。图只讲一件事。
- 字离纸边至少 20。超出时 `save()` 会报错，把纸加宽或者把字挪开。

## 画完要看

把 SVG 渲染成图片打开看：

```bash
qlmanage -t -s 2000 -o <临时目录> <文件.svg>
```

按 `qa-checklist.md` 的「示意图」一节逐条过。

## 已知的代价

- SVG 用读者电脑里的字体。手写体用的是楷体，macOS 和 Windows 自带，别的系统会换成默认字体。
- 铁头是一张位图，嵌在 SVG 里，每张图因此大 100 KB 左右。