# 铁头配图

用固定角色「铁头」给文章配图的 Agent Skill。说「用铁头配图」默认出手绘淡彩，也可以说「用铁头配图，插画用马克笔」。可选画风有手绘淡彩、3D 盲盒、扁平矢量风和马克笔，每种都支持正面、侧面和背面。

铁头是一颗长了手脚的小脑袋，一个机灵的小姑娘：浅灰色的圆脑袋，中分刘海，头顶一个小圆髻，扎一根红头绳。她一眼看出门道，凑近了看，拆开看，伸手戳一下。

<img src="skills/tietou-illustrations/assets/anchor.png" alt="铁头的定妆图：浅灰色圆脑袋，中分刘海，头顶圆髻扎着红头绳，细线手脚直接长在头上" width="280">

![铁头的正面、侧面、斜后方和正背面](skills/tietou-illustrations/assets/turnaround.png)

![铁头做四个动作：凑近看纸箱、伸手按按钮、举着木板走、坐着托腮想](skills/tietou-illustrations/assets/poses.png)

## 画出来是什么样

![一台标着「模型」的巨大打印机吐出纸带，上面分段写着「文件。」「来读一下」「你好，我」，铁头侧身举着纸带读，撕线顶端的短划和头绳同为红色](examples/01-answer-in-chunks.png)

这张图讲「模型的回答是一截一截到的」。提示词在 [`examples/01-answer-in-chunks.prompt.md`](examples/01-answer-in-chunks.prompt.md)。

![3D 盲盒画风的铁头侧身拉开抽屉，里面装着另一只小柜子](examples/03-drawer-3d.png)

[查看这张 3D 盲盒样图的提示词](examples/03-drawer-3d.prompt.md)。

同一个「抽屉里还有一只文件柜」的场景，扁平矢量风用明暗色块分开内外两层，马克笔用叠笔画出柜子的侧面。两张插画都是 PNG。

| 扁平矢量风 | 马克笔 |
| --- | --- |
| ![铁头侧身拉开大抽屉，浅灰色的小柜子从深灰色抽屉里露出来](examples/04-drawer-flat.png) | ![铁头探头看抽屉里的小柜子，大柜子侧面可见一排灰色马克笔笔触](examples/05-drawer-marker.png) |
| [扁平矢量风提示词](examples/04-drawer-flat.prompt.md) | [马克笔提示词](examples/05-drawer-marker.prompt.md) |

## 它做什么

你给它一篇文章，说「用铁头配图」，它会：

1. 逐节判断哪里值得配图，不配的也说明理由。
2. 把清单给你确认。
3. 为每张图写提示词，图里的字逐字取自原文。
4. 按铁头的视线和动作选镜头，用对应的参考图出图。
5. 对照检查清单看每一张，不合格的重新生成。
6. 把图存到文章旁边，并在文章里插好引用。

它画两种图：

- **插画**讲直觉：为什么需要这个东西，它像什么，哪里容易踩坑。铁头把这件事演出来，由出图模型画。
- **示意图**讲细节：要和代码、输出逐行逐字对上的内容。字由 [`scripts/sketch.py`](skills/tietou-illustrations/scripts/sketch.py) 写进 SVG，铁头站在旁边。

两种图只有黑、灰和头绳的那一种红。

![示意图：参数 {"path":"notes.txt"} 被切成五段，前四段到的时候都解析不了，第五段到了才成功，铁头在右上角发愣](examples/02-half-json.svg)

这张示意图的源文件是 [`examples/02-half-json.py`](examples/02-half-json.py)。

## 安装

skill 在 `skills/tietou-illustrations/` 目录。

用 [APM](https://github.com/microsoft/apm) 管理 skill 的，在 `apm.yml` 里加：

```yaml
dependencies:
  apm:
    - git: NoSugarCoffee/tietou-illustrations
      ref: <提交号>
      skills:
        - tietou-illustrations
```

手动安装：

```bash
git clone https://github.com/NoSugarCoffee/tietou-illustrations.git
cp -R tietou-illustrations/skills/tietou-illustrations ~/.claude/skills/
```

Codex 用户把同一个目录复制到 `~/.codex/skills/`。

## 出图需要什么

默认用 [Codex CLI](https://github.com/openai/codex) 的内置出图，需要已登录的 ChatGPT 付费订阅，不需要 API key。命令在 [`references/prompt-template.md`](skills/tietou-illustrations/references/prompt-template.md) 里。

没有 Codex 时，skill 会把每张图的提示词列出来。把提示词和选好的参考图（正面用 `assets/anchor.png`，侧面或背面用 `assets/turnaround.png`）一起贴到 ChatGPT 网页版就能生成。

## 目录

```
skills/tietou-illustrations/
  SKILL.md                  流程
  references/
    character.md            铁头的外形、性格、表情，提示词里的角色段
    style.md                画风、画幅、颜色、图里的字
    prompt-template.md      三种图的提示词模板，出图命令
    qa-checklist.md         出图后的检查清单
  assets/
    anchor.png              正面定妆图
    turnaround.png          四视角转面图，侧面和背面出图用
    poses.png               四个动作，对照用
examples/                   示例图和提示词
docs/design.md              这个仓库为什么这样设计
```

## 换成你自己的角色

方法是 MIT 许可，可以直接拿去用。把 `references/character.md` 和 `assets/` 里的角色图换成你自己的角色，其余文件不用动。角色怎样设计才画得稳，见 [`docs/design.md`](docs/design.md)。

## 许可

- 方法、流程、文档：MIT，见 [`LICENSE`](LICENSE)。
- 铁头这个角色和仓库里的所有图片：版权归作者所有，不在 MIT 之内，见 [`NOTICE.md`](NOTICE.md)。

## 致谢

流程来自 [小黑](https://github.com/helloianneo/ian-xiaohei-illustrations) 和 [小互 IP Studio](https://github.com/xiaohuailabs/xiaohu-ip-studio)。角色是独立设计的。详见 [`NOTICE.md`](NOTICE.md)。
