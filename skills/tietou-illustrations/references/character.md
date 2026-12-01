# 铁头

铁头是一颗长了手脚的小脑袋，一个机灵的小姑娘。她出现在每一张图里，读者靠她认出这是同一个作者的内容。

`assets/anchor.png` 是她的定妆图，正面或略微转头时用。侧面、斜后方或正背面以 `assets/turnaround.png` 为准。`assets/poses.png` 是她做四个动作的样子，用来对照。

## 外形

这些是锁定的。每张图里都一样，没写在这里的部件不出现。

| 部件 | 锁定成什么 |
| --- | --- |
| 头 | 一个圆润的浅灰色形状，略宽于高，像一块光滑的鹅卵石。表面哑光 |
| 头发 | 头顶一片深炭灰色的头发，刘海中分，从额头正中向左右两边对称地垂下 |
| 发髻 | 头顶正中一个小圆髻，根部扎一根红头绳 |
| 强调色 | 红头绳是她身上唯一的鲜艳颜色 |
| 眼睛 | 两颗黑色小圆点，分得略开 |
| 嘴 | 一条短线，只有一边向上翘 |
| 手 | 两条黑色细线，从头的左右两侧长出来，末端是三根手指的小手 |
| 脚 | 两条黑色细线，从头的正下方长出来，末端是深色的椭圆小脚 |
| 身体 | 没有。头下面只有两条腿 |

她没有鼻子、眉毛、耳朵、睫毛、腮红、脖子、衣服。

## 性格

机灵，好奇，爱动手。她一眼看出门道：凑近了看，拆开看，伸手戳一下，然后发现哪里不对。

她在图里承担核心动作。把她擦掉，图要讲的事就讲不成。

适合她的动作：凑近看、戳、拆、接、举、拉、堵、量、数、把两样东西对到一起。

## 表情

正面露出两颗点眼和嘴，侧面只露近处的一颗点眼。斜后方露一弯浅灰侧脸，正背面能看到后发际线下留出的一条浅灰色。两个背面视角都看不到眼睛和嘴，靠手脚和头的朝向传达情绪。

| 情绪 | 嘴 | 配合的动作 |
| --- | --- | --- |
| 平常 | 一边翘 | 站着，或者正在动手 |
| 发现问题 | 一个小圆圈 | 一只手指着问题 |
| 在想 | 一条平线 | 一只手托着脸 |
| 搞定了 | 一边翘得更高 | 双手叉在头的两侧 |

## 她在画面里多大

| 图的种类 | 提示词里写 | 画出来她占画面高度 |
| --- | --- | --- |
| 章首钩子图：她很小，面对一个很大的东西 | 12% | 20% 到 30% |
| 隐喻图：她在一个装置里干活 | 15% | 25% 到 40% |
| 头像、封面：她是主体 | 60% | 50% 到 70% |

出图模型把小角色画得比提示词里写的大一倍左右。提示词里的数字照模板写，检查时看右边一列。

## 提示词里的角色段

原样放进每一条提示词，一个词都不改。

```text
Draw the same girl once, at the angle specified in the scene. Use the reference for her proportions and hair shape: the character is JUST A HEAD with limbs, a little girl reduced to her head. One soft rounded light-grey head, slightly wider than tall, matte surface. A cap of dark charcoal hair across the top with a CENTRE-PARTED fringe: the parting is in the middle of the forehead and the hair sweeps down symmetrically to the left and to the right. On top one small round hair bun tied at its base with a small RED hair band. From the front she has two black dot eyes and a short mouth curled up on ONE side only. Thin black stick arms attached at the sides of the head, thin black stick legs attached directly under the head, small dark oval feet. Keep the scene black, grey and white. The red hair band is the only saturated color on the character. Use that same red for any emphasis marks.

HARD RULES for the character:
- There is NO torso, NO body, NO neck, NO clothes. Nothing exists below the head except the two stick legs.
- The fringe parts at the middle of her forehead. Its visible shape changes with perspective.
- In profile show only the near dot eye. From behind, hide eyes and mouth. The charcoal hair ends in a shallow arc above a light-grey band along the bottom of the head. In rear three-quarter view a sliver of cheek is visible.
- Exactly two arms and two legs. Limbs occluded by the chosen view need not be visible. The character is a solid OPAQUE shape; background lines stop at its outline.
```

## 已经见过的走样

出图后先查这三处。

- **坐下时多出一截身体。** 让她坐着的时候，在画面描述里写明「头的底部直接落在地上，两条腿向前伸」。
- **刘海变成侧分。** 头歪着或者转向一边时最容易出现。
- **一边翘的嘴变成普通的微笑。** 她在画面里很小的时候会这样。很小的时候可以接受，其他时候重新生成。
