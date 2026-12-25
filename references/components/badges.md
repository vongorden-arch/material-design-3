---
title: 徽标
source: ../../raw/official-en/components/badges.md
---
# 徽标（Badges）

> 原文：[badges.md](../../raw/official-en/components/badges.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Badge 用来表达与某个**导航目的地**相关的通知、条目数量或其他动态信息；通常放在其他组件内的图标上，如 **navigation bar、navigation rail、app bars、tabs**。
- 两变体：**Small badge**（无文字的纯圆点，表示未读通知/有新内容）与 **Large badge**（带标签文字，表达可量化的计数或状态）。
- 空间很紧（如 app bar 的图标按钮）用 small badge，避免撞到屏幕边缘；空间充足且不会碰撞时（如 navigation rail 条目右侧）可用 large badge 显示计数。

## 变体与配置

- Small：仅圆点，无文字，用形状提示状态变化或新通知。
- Large：容器内显示数字或状态标签；**最多 4 个字符**（含表示“更多”的 `+`）；内容变长时只扩展宽度、不增加高度。
- 原文列举 15 种应用情形：inactive（带标签 / 不带标签）、active（带标签 / 不带标签的 navigation bar 图标 / 不带标签的 navigation rail 图标）各配 small、large、large 最大字符数三种。
- 相对 M2：新颜色映射并兼容动态色；原文未列出 M3 Expressive 专项更新。
- **颜色**：容器用 `Error`，标签/文字用 `On error`；必须保留默认颜色映射，避免与标签、图标、导航元素冲突。自定义颜色角色只在必要时使用，并保证至少 **3:1** 对比。

## 解剖与规格

- 组成：Small badge（容器即整体）；Large badge = container + label。
- 位置：badge 容器锚定在**图标边界框内**、图标的**右上（upper trailing）角**；计数增大时宽度向一侧扩展，放置点不变。RTL 语言中改为图标的左侧。
- 原文明确数值：

| 属性 | 值 |
| --- | --- |
| Small badge 形状 | 3dp 圆角 |
| Small badge 尺寸（H×W） | 6×6dp |
| Large badge 形状 | 8dp 圆角 |
| Large badge 一位数字尺寸（H×W） | 16×16dp |
| Large badge 最大字符数尺寸（H×W） | 16×34dp |
| Small：图标右上角到 badge 左下角的距离（H×W） | 6×6dp |
| Large：图标右上角到 badge 左下角的距离（H×W） | 14×12dp |
| Large：badge 与文字容器之间的内边距 | 4dp |

- 其余动态 token（字号、色调等）见原文交互式 token 表。

## 状态与行为

- Badge 随宿主组件（navigation bar/rail、tab、app bar 图标）的 active/inactive、是否带标签、是否选中而呈现不同布局；具体见上节 15 种情形。
- **未读通知类 badge 在对应目的地被选中后隐藏**；navigation bar 中同样在目的地被选中后隐藏 badge。
- 作为图标的一部分随宿主一起移动/过渡，不单独响应点击；位置固定，不随意挪动。

## 使用规则（Do / Don’t）

- 只表达与导航目的地相关的通知、计数或状态，不要当通用标签/装饰使用。
- 标签写计数或状态，**最多 4 个字符（含 `+`）**；超出时截断，例如 4 位数压缩为 3 位数加 `+`；不要让文字溢出容器、被裁切或与别的元素碰撞。
- Badge 必须锚定在图标边界框内的右上角，**不要**随意改位置或直接盖在图标中央。
- RTL 下将 badge 移到图标左侧。
- 当带 badge 的图标后面紧跟文字或其他元素时，large badge 放在 trailing 边缘；若 large badge 会压住尾部元素，改放 trailing 边缘或改用 small badge。
- 使用默认 `Error` / `On error` 配色；不要用自定义色造成对比不足。

## 可访问性

- 辅助技术用户应能理解 badge 传达的动态信息（计数或标签），并能通过选择相应导航目的地来响应 badge 的播报。
- **对比度**：badge 必须使用默认颜色并达到至少 **3:1** 对比；自定义颜色角色若非用不可，容器与文字也须 ≥ 3:1。
- **播报顺序与内容**：badge 的无障碍标签在对应的**导航目的地之后**读出；数值 badge 朗读其数字；非计数 badge 只播报 **“New notification”**。
- 未读通知类 badge 在选中后隐藏，使用户可通过选择目的地消除提示。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Unavailable**；官方 Material Web 库整体处于维护模式，M3 Expressive 未在官方 Web 实现。需按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：badge 不是独立控件，把计数并入宿主控件的可访问名称，例如 `<button aria-label="收件箱，3 条未读">` 或导航链接内 `<span class="badge" aria-hidden="true">3</span>` + 视觉隐藏文本「3 条未读」，避免读屏器把数字读成孤立内容或重复播报。
- 非计数 small badge 用视觉隐藏文本提供 “New notification / 新通知”，数字本身设 `aria-hidden="true"`；选中后从 DOM 移除视觉与文本提示，保证名称同步更新。
- 定位用宿主元素 `position: relative`，badge `position: absolute` 置于图标边界框的右上；RTL 用 `inset-inline-end` 自动翻到左侧。计数容器允许宽度增长，`white-space: nowrap`，超过 4 字符在业务层截断为 `999+` 一类格式（阈值按产品定，原文只规定 4 字符上限）。
- 背景与文字取 tokens 的 error / on-error，实测对图标与周围表面 ≥ 3:1。Badge 本身不加 tabindex、不绑定点击，交互全部由宿主承担。
