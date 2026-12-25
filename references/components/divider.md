---
title: 分隔线
source: ../../raw/official-en/components/divider.md
---
# 分隔线（Divider）

> 原文：[divider.md](../../raw/official-en/components/divider.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Divider 是一条简单的线，用于视觉上**分组组件、建立层级**，也可暗示父子嵌套关系；应可见但不粗重（visible but not bold）。
- **只有当归组信息无法靠开放间距（open space）表达时才使用 divider**；它的作用是“分组”，不是把每一个条目单独隔开。
- 两种用法：**Full-width** 与 **Inset**；M3 另支持 **Vertical divider**。列表项格式高度重复时可不加 inset divider，仅靠条目间距也可接受。

## 变体与配置

| 类型 | 用途 |
| --- | --- |
| Full-width | 分隔较大的、互不相关的内容区块；可直接放在 surface 上，或用于 card、list 等组件内部；也可分隔“可交互区域”与“非交互区域” |
| Inset | 分隔同一区块内的**相关内容**；默认两侧等量内缩，需与 icon、avatar 等锚定元素配合，并与屏幕 leading 边缘对齐；也可放在布局中部隔开正文与选择 chips |
| Vertical | 大屏上排布内容，如把段落文字与视频/图片隔开 |

- 相对 M2：新颜色映射并兼容动态色；**新增垂直分隔线**。
- 颜色角色：`Outline variant`。
- 原文未列出 M3 Expressive 专项更新。

## 解剖与规格

- 解剖：仅一条线（horizontal 或 vertical），无图标、无文字、无交互。
- 原文明确数值：

| 属性 | 值 |
| --- | --- |
| 厚度 | 1dp；宽度可任意（图示“1dp thickness and flexible width”） |
| Full-width 宽度 | 100% |
| Inset leading 边距 | 16dp |
| Inset trailing 边距 | 0dp |
| Middle-inset leading 边距 | 16dp |
| Middle-inset trailing 边距 | 16dp |
| 与 supporting text 的间距 | 4dp |
| 顶部外边距 | 8dp |
| 底部外边距 | 8dp |

- 注意：原文正文称 inset divider “默认从两侧等量内缩”，而测量表分列 inset（16dp / 0dp）与 middle-inset（16dp / 16dp）两组值；实现时按所选 inset 语义取用，勿把两组混为一个。其余 token 见交互式 token 表。

## 状态与行为

- Divider 是静态、装饰性的视觉元素，原文未定义 hover、focus、pressed、disabled 等交互状态，也不参与点击或拖动。
- 同时使用 full-width 与 inset 时，二者必须强化不同区块的信息层级：**不同种类的内容之间用 full-width；嵌套的相关条目之间用 inset**。
- 用 full-width 分隔更大的不相关区块，并尽量避免每一条内容后都加线；线条过多会让界面显得杂乱（cluttered）。
- Inset 线适合列表中的同类内容（如收件箱邮件、歌单歌曲）；配合头像/图标锚定时与 leading 边缘对齐，让缩进有意义。
- Vertical divider 用于较宽屏幕的双栏内容之间，不用于窄容器内的横向列表。

## 使用规则（Do / Don’t）

- **Do**：先尝试用间距分组；仅在需要明确边界或区分交互区域时加线；用 full-width 划分大区块、用 inset 划分相关内容；用层级一致的组合方式。
- **Don’t**：不要用 divider 分隔每一个独立条目、给每一条内容后面都画线；不要在能用留白解决的地方加线；不要用粗线、重色压过内容；不要在同一屏内让两种 inset 方式表达混乱、矛盾的关系。
- 列表项重复且格式一致时，可以只用间距而不画线；卡片、列表等组件内的 divider 遵循同样规则。

## 可访问性

- 原文明确：**Dividers 是装饰性元素，没有对比度最低要求**（no contrast minimums）。
- 它不承载语义，不应被读屏器朗读；分组语义应由内容结构（标题、列表、分区标记）表达，而不是依赖一条线。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Available**（Material Web 提供 divider）；但官方 Material Web 库整体处于维护模式，M3 Expressive 未在官方 Web 实现，若需要特定 Expressive token 请按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：纯装饰用途用 `<hr>` 并加 `role="presentation"`（或 `aria-hidden="true"`），或直接用 CSS `border`；原文只定义装饰性，不要用 `role="separator"` 给它增加语义焦点。
- Full-width：`<hr>` 默认有浏览器边距，需重置 `margin`（上下按本 Skill token，原文值 8dp），宽 100%，`border: 0; border-top: 1px solid` 取 outline-variant token。
- Inset：逻辑属性 `margin-inline-start: 16px`、`margin-inline-end: 0`；middle-inset 两侧各 16px。RTL 下自动镜像，不要写死 `margin-left`。
- Vertical：用 `border-inline-start` 或独立元素的 `inline-size: 1px; block-size: 100%`，并让父容器使用 flex/grid 并 `align-stretch`；避免用 `<hr>` 的旋转 hack。
- 无需为 divider 设置对比度补偿或焦点样式；若设计系统把它升级为有语义的分隔，再另行评估其可访问性。
