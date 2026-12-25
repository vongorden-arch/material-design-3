---
title: 图标按钮（Icon buttons）
source: ../../raw/official-en/components/icon-buttons.md
---
# 图标按钮（Icon buttons）

> 原文：[icon-buttons.md](../../raw/official-en/components/icon-buttons.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Icon button 用系统或通用图标执行**常见、易理解的动作**；可直接放在背景上，也可进入 cards、app bars、toolbars 等容器。默认动作型可打开菜单、搜索等；toggle 型只表达可开关的二元状态（favorite、bookmark）。
- 只使用少量、含义明确的 icon button；密集布局可把常用动作收进 toolbar 或 standard button group。若动作不够常见或图标会含糊，应改用带文字的按钮。
- 默认型 icon button 使用 **filled icon**；不要为不会保持选中态的动作使用 toggle（例如 overflow 菜单触发器）。Toggle 未选中用 outlined icon、选中用 filled icon，无 filled 时加粗，始终让选中态至少有两种视觉线索，而非只换颜色。
- 需要 icon + 文字或宽标签时用普通 button；需要同等强调的多个选择用 connected button group；需要单一主操作时用 FAB，不把普通 icon button 无限放大。

## 变体与配置

| 维度 | 选项 | 说明 |
| --- | --- | --- |
| Variant | Default、Toggle（选中/未选中） | M2 曾把这类控件称 toggle buttons；M3 区分默认与 toggle |
| Color（按强调由高到低） | Filled（默认）、Tonal、Outlined、Standard | 默认/切换各有不同颜色角色；standard 无始终可见容器 |
| Size | Extra small **32dp**、Small **40dp（默认）**、Medium **56dp**、Large **96dp**、Extra large **136dp** | Expressive 新增 XS/M/L/XL，small 保留为默认 |
| Shape | Round（默认）、Square | Square 与三种宽度为 Expressive 新增 |
| Width | Narrow、Default、Wide | 用于调整 icon button 的横向占比与强调；vertical toolbar 不用 wide |

颜色角色摘要（容器 / 图标）：Filled 默认 `Primary / On primary`，toggle 未选中 `Surface container / On surface variant`，选中 `Primary / On primary`；Tonal 默认与未选中 `Secondary container / On secondary container`，选中 `Secondary / On secondary`；Outlined 默认与未选中 `Outline variant / On surface variant`，选中 `Inverse surface / Inverse on surface`；Standard 默认与未选中 `On surface variant`，选中 `Primary`。也可换其他角色，但容器与文本/图标需达 **3:1**（原文示例 `tertiary / on tertiary`）。

M3 Expressive（2025-05）加入五档尺寸中的四档新增值、round/square 两种形状、narrow/default/wide 三档宽度，按压缩形、选中变形；进入 standard button group 后，按下的图标按钮会带起相邻按钮响应。

## 解剖与规格

- **Icon + Container**。容器用于与背景或相邻元素建立对比和层级；standard 的容器静止不可见，施加 state layer 时才显现。图标本身须清楚、无歧义。
- 图标按钮的尺寸与强调应与层级匹配；多数按钮同等重要时保持同尺寸；主操作用更大或更强调的颜色，次要动作较小。不要有多个同等醒目的主按钮。
- 焦点/状态层数值（填充、tonal、outlined、standard 的图示）：Disabled **10%**、Hovered **8%**、Focused **10%**、Pressed **10%**。

| 形状/状态 | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| Round | Full | Full | Full | Full | Full |
| Square | 12dp | 12dp | 16dp | 28dp | 28dp |
| Pressed state | 8dp | 8dp | 12dp | 16dp | 16dp |

- **目标尺寸**：XS 与 S icon button 的可点击范围至少为 **48×48dp**；即使嵌在 app bar 等组件内，每个 icon button 目标也要至少 48dp。原文图示的按压缩形圆角随尺寸变化，完整圆角测量图未在正文列成表；其余 token 见 `raw/source/dsdb`。
- Baseline tokens：旧的 filled、tonal、outlined icon button token set 已标为 deprecated，改用新的 token sets；standard 等其余 token 仍列在顶部模块。

## 状态与行为

- Enabled、Disabled、Hovered、Focused、Pressed 均有对应状态层；Disabled 使用不同 base colors 并叠加 10% state layer，Hovered 8%，Focused/Pressed 10%。Standard 的容器只在交互时可见。
- **按压**：所有形状按下时都可收紧成更方的轮廓，round 与 square 按下的圆角目标相同；圆角值取决于尺寸。
- **选中**：toggle 默认在未选中 round、选中 square 之间切换；若未选中为 square，则选中应为 round。图标同步从 outlined 切到 filled；没有 filled 时先 semibold，若变化仍不够明显再 bold。此双线索要求只适用于 toggle，不适用于普通默认按钮。
- **Hover**：Web 悬停显示 tooltip，说明**动作**而非图标名称（心形图标显示 Add to favorites，而不是 Heart）。Tooltip 文字须清楚简洁，并与可访问标签一致。
- **分组**：多个 icon button 可放入 standard button group，按压时与相邻按钮产生宽度/形状互动；toggle 在组内可让选中按钮更突出。不要将没有 selected 状态的动作做成 toggle。

## 使用规则（Do / Don’t）

- **Do**：优先 filled 作高强调、关键动作但节制使用；tonal 作 filled 与 outlined 之间的次要动作；outlined 用于中等强调的浏览/翻页；standard 用于低强调或彩色表面。
- **Do**：需要从背景分离时加容器；图标放在最常用的 app bar、toolbar、cards 中；用宽/窄与尺寸表达主次，用 filled/tonal/outlined/standard 表达强调。
- **Don’t**：不要在单个屏幕铺满 filled icon button；不要用含义不清的图标；不要让多个按钮同时争当主操作；不要把默认按钮的图标做成 outlined 却在未选中/选中之间摇摆。
- **Don’t**：不要默认施加 density 将目标压到 **48×48 CSS px** 以下；不要通过缩窄热区来让 toolbar 更紧凑。

## 可访问性

- 图标与所在 surface/background 至少 **3:1** 对比；不要仅靠颜色区分选中，toggle 还须改变填充或字重。容器存在的样式同时保证容器与背景可辨。
- `Tab` 聚焦非禁用的 icon button，`Space` 或 `Enter` 激活。读屏标签描述动作：**Add to favorites、Bookmark、Send message**；不要朗读无意义的图标名或仅读“button”。
- Web 悬停显示带 accessibility label 的 tooltip；可访问名称与 tooltip 含义一致。必要时用 `aria-label` 提供动作名，同时让装饰性 SVG 不重复朗读。
- 所有目标至少 **48dp**；即使嵌套在 app bar、toolbar、cards 中也一样。不要默认启用 density；提供 density 选项时，控制密度的控件也要保持至少 **48×48 CSS px**。

## Web 实现提示

- 原文实现状态：官方 Material Web 普通实现 **Available**，**Web: Expressive Unavailable**；Expressive 的五档尺寸、两种形状、三种宽度和按压形变没有官方 Web 实现。官方 Material Web 库处于维护模式，需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：普通动作用 `<button type="button" aria-label="Add to favorites">`；toggle 用 `aria-pressed="true|false"`，并同步切换 SVG 的填充/轮廓。纯图标按钮必须提供可访问名称，不要靠空 `title` 充数。
- 可见 tooltip 可用 `aria-describedby` 关联并在 hover/focus 显示，内容写动作；`aria-label` 与 tooltip 不必逐字相同但语义一致。图标 SVG 设 `aria-hidden="true"`、`focusable="false"`。
- 用真实按钮尺寸加透明外扩热区或最小宽高实现 48px 目标；不要用 CSS `transform: scale()` 缩小热区。`:focus-visible`、hover、pressed、disabled 的对比与状态层独立处理，且不使用颜色作为 toggle 的唯一线索。
