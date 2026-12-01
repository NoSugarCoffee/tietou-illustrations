# 提示词模板

每张图一份提示词，单独生成。`{...}` 是要替换的地方。`[CHARACTER]` 换成 `character.md` 里「提示词里的角色段」的全文。

## 章首钩子图

她很小，面对一个很大的东西。用在一节的开头，给读者一个直觉。

```text
Generate one standalone 3:2 horizontal Chinese article illustration. Landscape canvas, 1536x1024.

A clean minimal hand-drawn line illustration on a PURE WHITE background with LOTS of empty white space. Thin slightly wobbly black ink lines, light watercolor wash, a single red accent color, the same red as her hair band. New Yorker restraint, big negative space. Not a slide, not vector, not a mascot poster. No title in the top-left corner.

[CHARACTER]

VIEW: {她看向哪里，读者从哪个方向看她}.

Dramatic SCALE CONTRAST: {一个巨大的物件，占画面的哪一边，上面写着什么，它正在发生什么}.

The character is TINY (about 12% of the canvas height), {她在哪里，正在对这个物件做什么}. The feeling comes from the SIZE CONTRAST, not from a face.

One short grey handwritten caption in the lower right corner, written exactly as given with NO full stop or other punctuation after it: {一句话，不带句号}

LABELS (exact text, nothing else may be written in the image):
{标注1} / {标注2} / {标注3}

CONSTRAINTS: One image, one idea: {这张图要讲的那一件事}. Keep at least 45% blank white space. Do not render color names or hex values as text.
```

## 隐喻图

她在一个装置里干活。用来讲一个机制的直觉，或者一个容易踩的坑。

```text
Generate one standalone 3:2 horizontal Chinese article illustration. Landscape canvas, 1536x1024.

STYLE: hand-drawn sketch, thin slightly wobbly black ink lines, light watercolor wash, pure white background, lots of empty white space. Red only for her hair band and for flow arrows, the same red in both. Not a slide, not vector, not a mascot poster. No title in the top-left corner.

[CHARACTER]

VIEW: {她看向哪里，读者从哪个方向看她}.

The character is a SMALL WORKING PART of the scene, about 15% of the canvas height, drawn in the same thin ink line as everything else.

SCENE, left to right:
- LEFT: {东西从哪里来}
- MIDDLE: {她站在哪里，手上正在做什么。她的身体在装置里面，不在旁边}
- RIGHT: {结果去哪里，或者被什么挡住}

LABELS (exact text, nothing else may be written in the image):
{标注1} / {标注2} / {标注3} / {标注4}

CONSTRAINTS: One image explains one idea: {这张图要讲的那一件事}. Keep at least 35% blank white space. At most one prop per hand. Props, arrows and notes share the character's exact line treatment. Do not render color names or hex values as text.
```

## 头像和封面

```text
Generate one standalone 1:1 square illustration. 1024x1024. PURE WHITE background. Hand-drawn sketch style: thin slightly wobbly black ink outline, light watercolor wash. NOT 3D, NOT vector. No text.

[CHARACTER]

VIEW: {她看向哪里，读者从哪个方向看她}.

The character fills about 60% of the canvas height, centered. Pose: {姿势}. Mood: {character.md 表情表里的一行；背面视角只用手脚动作表达}.
```

## 怎么写画面描述

1. 把文章里那个抽象的点换成一个物理动作：卡住、漏掉、接上、堵住、称一称、拆开。
2. 把系统换成一个低科技的物件：打印机、传送带、闸门、漏斗、抽屉、水管、秤。一张图用一到两个。
3. 按她关注的东西选视角。拉开抽屉往里看，用侧脸，一只手还握着把手。拿着纸条等门里的人读完，用斜后方，双脚停在门槛外。
4. 为这篇文章新想一个画面。`examples/` 里的图用来校准线条和留白。

## 交给 Codex 出图

把下面这段放在提示词前面，存成 `task.txt`：

```text
Use your built-in image generation tool to generate exactly ONE image from the prompt below, using the attached image as the character reference. Do not write code, do not draw it with SVG or Python. After the image is generated, copy the generated PNG file into the current directory as out.png and reply with only the path. Do not read any other files.
```

在一个空的临时目录里运行，`<skill>` 是这个 skill 的目录。正面或略微转头时选 `anchor.png`，侧面、斜后方或正背面选 `turnaround.png`。

```bash
reference="<skill>/assets/anchor.png"  # 侧面、斜后方或正背面改用同目录的 turnaround.png
codex exec --ignore-user-config --skip-git-repo-check --ephemeral \
  -s workspace-write -C "$PWD" \
  -i "$reference" - < task.txt
```

图在当前目录的 `out.png`。几张图可以同时发起，每张一个目录。
