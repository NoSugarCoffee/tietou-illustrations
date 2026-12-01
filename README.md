# 铁头配图

一个给文章配图的 Agent Skill。铁头是一颗长了手脚的小脑袋，中分刘海，头顶的小圆髻扎着红头绳。讲「工具参数分几次到达」，就让她把画着同一把钥匙的碎纸一片片拼起来。

> 用铁头给这篇文章配图。插画用马克笔，先给我看每张图打算画什么。

你确认配图清单后，助手会生成图片，把提示词存到文章旁边，并在正文插好配图。

[安装](#安装) · [看四种画风](#画出来是什么样)

## 画出来是什么样

插画默认用**手绘淡彩**。可以给整篇文章选一种画风，也可以只指定一张，例如「封面用 3D 盲盒，正文用手绘淡彩」。四种画风都输出 PNG，视角随动作选择。

下面四张图各取《Agent from Zero》的一节。点「原文」可以对照图里讲的机制，点「提示词」可以看这张图怎么画。

| 手绘淡彩 · 拼回工具参数 | 3D 盲盒 · 给循环接上扩展 |
| --- | --- |
| ![铁头拼接纸片，让断开的钥匙图案连起来](examples/06-argument-fragments.png) | ![侧面的铁头把扩展盒的插头接到圆形机器的外壳上](examples/07-extension-socket.png) |
| 工具参数会分片到达。铁头对齐碎纸的接缝，钥匙的形状才完整。[第 2 章原文](https://nosugarcoffee.github.io/agent-from-zero/02-real-model/) · [提示词](examples/06-argument-fragments.prompt.md) | 循环留好钩子，扩展就能从外面接进来。铁头插上小盒子，机器的盖子一直合着。[第 9 章原文](https://nosugarcoffee.github.io/agent-from-zero/09-extensions/) · [提示词](examples/07-extension-socket.prompt.md) |

| 扁平矢量风 · 从旧消息另开分支 | 马克笔 · 工具结果要送回去 |
| --- | --- |
| ![灰色消息线继续向前，铁头把新卡片夹在分出的红线上](examples/08-session-fork.png) | ![背对读者的铁头举着结果信封，面前的窗口已经关了](examples/09-result-at-the-window.png) |
| 从较早的消息接着聊，原来的会话分支也留着。顺着红线，就能找到这次新接上的消息。[第 8 章原文](https://nosugarcoffee.github.io/agent-from-zero/08-sessions/) · [提示词](examples/08-session-fork.prompt.md) | 工具已经跑完，结果还在铁头手里。只有把结果放进下一次请求，模型才能据此作答。[第 4 章原文](https://nosugarcoffee.github.io/agent-from-zero/04-agent-loop/) · [提示词](examples/09-result-at-the-window.prompt.md) |

<details>
<summary>展开看铁头的定妆图、四个视角和动作参考</summary>

<img src="skills/tietou-illustrations/assets/anchor.png" alt="正面的铁头，浅灰圆脑袋、中分刘海、红头绳和细线手脚" width="240">

![铁头的正面、侧面、斜后方和正背面](skills/tietou-illustrations/assets/turnaround.png)

![铁头凑近看纸箱、伸手按按钮、举着木板走、坐着托腮想](skills/tietou-illustrations/assets/poses.png)

</details>

## 安装

手动安装到 Codex，在终端运行下面的命令。Claude Code 用户把最后两行的目标目录换成 `~/.claude/skills/`。

```bash
git clone https://github.com/NoSugarCoffee/tietou-illustrations.git
cd tietou-illustrations
mkdir -p ~/.codex/skills/
cp -R skills/tietou-illustrations ~/.codex/skills/
```

用 APM 管理项目依赖时，将下面这项加入项目的 `apm.yml`。示例固定到包含四种画风的提交。[APM](https://github.com/microsoft/apm)

```yaml
dependencies:
  apm:
    - git: NoSugarCoffee/tietou-illustrations
      ref: d3835d651d03220204ec7f3868fe4d5a5ba2f478
      skills:
        - tietou-illustrations
```

## 出图需要什么

自动出图使用已登录 ChatGPT 且可使用内置出图工具的 Codex CLI。安装后，在文章所在项目里说「用铁头配图」，并指明文章文件即可。[出图命令与提示词模板](skills/tietou-illustrations/references/prompt-template.md)

没有 Codex 时，skill 会列出插画提示词和参考图。把两者一起交给支持出图的 ChatGPT 即可。正面或略微转头用定妆图，侧面、斜后方或正背面用四视角转面图。[定妆图](skills/tietou-illustrations/assets/anchor.png) · [转面图](skills/tietou-illustrations/assets/turnaround.png)

## 目录

| 想了解什么 | 从哪里看 |
| --- | --- |
| 从选配图点到插入正文的完整流程 | [Skill 入口](skills/tietou-illustrations/SKILL.md) |
| 怎样保持角色一致、选择画风、检查成图 | [角色设定](skills/tietou-illustrations/references/character.md) · [画风](skills/tietou-illustrations/references/style.md) · [检查清单](skills/tietou-illustrations/references/qa-checklist.md) |
| 怎样复现样图 | [示例图、提示词和脚本](examples/) |

## 换成你自己的角色

在角色设定里写下新角色的轮廓、表情和动作，换上自己的定妆图、转面图和动作图。如果也画机制示意图，记得一起替换透明底的姿势素材。[角色设定](skills/tietou-illustrations/references/character.md) · [角色素材](skills/tietou-illustrations/assets/) · [设计说明](docs/design.md)

## 许可

方法、流程、提示词模板和文档采用 MIT 许可。铁头的角色设计、角色描述和仓库图片由作者保留全部权利。[MIT 许可](LICENSE) · [角色使用说明](NOTICE.md)

## 致谢

配图流程参考了小黑和小互 IP Studio，铁头为独立设计的角色。[小黑](https://github.com/helloianneo/ian-xiaohei-illustrations) · [小互 IP Studio](https://github.com/xiaohuailabs/xiaohu-ip-studio) · [完整致谢](NOTICE.md)
