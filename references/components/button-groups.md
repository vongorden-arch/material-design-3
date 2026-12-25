---
title: 按钮组
source: ../../raw/official-en/components/button-groups.md
---
# 按钮组

> 原文：[button-groups.md](../../raw/official-en/components/button-groups.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 按钮组是承载**相关按钮或图标按钮**的不可见容器，用间距、形状和动效把一组动作组织起来；组内可有主次动作，用尺寸、颜色或形状区分。
- **Standard button group**：一组可执行、可切换的动作互相“弹跳”响应；选中某按钮会改变自身及相邻按钮的宽度/形状。适合强调一组相关动作，而非连续表单按钮的简单堆叠。
- **Connected button group**：让用户在一组紧密相关的选项中单选、多选、切换视图或排序；只改变被选中/按下按钮自己的形状，不推挤邻居。用于 2–5 个同类选项，太多或太复杂时用 chips。
- M3 Expressive 明确：**connected button group 取代 segmented button**；后者不再推荐。需要旧 segmented button 的体验时先迁移到 connected。
- 同组按钮默认使用相同尺寸和形状；只有 hero moment 才混用多个尺寸，只有选中态、需要附加含义或对比时才用不同形状。

## 变体与配置

| 维度 | Standard | Connected | M3 → Expressive |
| --- | --- | --- | --- |
| 来源 | 新组件 | 新组件，前身为 segmented button | M3 只有 segmented button；Expressive 两者均 Available |
| 尺寸 | XS、S、M、L、XL | 同左 | Expressive 支持全部五档 |
| 默认形状 | Round 或 Square | Round 或 Square | Expressive 新增可选 |
| 选择模式 | 可含普通按钮或 toggle，随内容而定 | Single-select、multi-select、selection-required | 继承并更新 segmented 的选择能力 |
| 适用内容 | 普通 button、icon button、toggle button，可混排 | 以 toggle 为主的单/多选组 | Connected 不应在没有任何按钮可切换时使用 |

- 按钮组自身**没有颜色属性**。子按钮可用 filled、tonal、outlined、elevated 等默认或 toggle 样式；避免用没有容器处理的 standard icon button 或 text button，否则组的结构会失去可见支撑。
- Connected 组内避免混用不同 color style，否则选中与强调关系变得含糊。普通组可混用颜色、宽度来强调重点，但优先保持统一形状与尺寸。

M3 Expressive（2025-05）新加入 standard 与 connected 两类按钮组；两者随按钮尺寸缩放、随按压/选中改变形状，并支持整组单行响应式重排。

## 解剖与规格

- 解剖只有一个 **Container**：它本身不可见、不默认包含任何按钮，只负责子按钮之间的 padding 与形状修整。Standard 容器宽度**包裹内容**；connected 则扩展至所在页面/表面宽度，并增大各段宽度。
- 大窗口中的 connected 组应设最大宽度，避免按钮被拉得过宽。Standard 组内边距随尺寸变化，以维持每个目标的 **48×48dp** 最低触控面积。

| 尺寸 | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| Standard 组内 padding | 18dp | 12dp | 8dp | 8dp | 8dp |
| Connected 内 padding（所有尺寸） | 2dp | 2dp | 2dp | 2dp | 2dp |
| Connected round 外轮廓 | Full | Full | Full | Full | Full |
| Connected round 内层方角圆角 | 4dp | 8dp | 8dp | 16dp | 20dp |
| Connected square 外轮廓圆角 | 4dp | 8dp | 8dp | 16dp | 20dp |

- XS、S 的 connected 组具有 **48dp 目标区与 48dp 最小宽度**；standard 的 XS/S 也用更大内 padding 补足目标，而不是把按钮缩成难以点击。
- 组高随内部按钮高度（含 density 0、-1、-2、-3）一起伸缩；本页未给各按钮的独立高度、图标尺寸或圆角之外的完整尺寸表，交互式 token 表见 `raw/source/dsdb`。
- High contrast 下跟随内部按钮的对比模式；选中态使用白色作区分。

## 状态与行为

- 子按钮仍表达 Enabled、Disabled、Hovered、Focused、Pressed，以及 toggle 的选中/未选中；普通按钮没有“选中”概念。
- **Pressed**：standard 中被按按钮改变宽度和形状，同时改变相邻按钮宽度；connected 只改变当前按钮形状。
- **Selected**：toggle 选中时通常在 round 与 square 间变形并换色；standard 还令相邻按钮移动、短暂改宽，connected 不影响邻居。组内动画不得挤动组外按钮。
- **宽度响应**：按钮或组可设 fixed（在各断点手动指定宽度、尺寸、padding）或 flexible（自动增减宽度，直到所有 flexible 按钮达到最大宽度）。手动拉伸 icon button 时不要超过 wide 档。
- 按钮组必须作为**单行**一起移动，不能折到第二行；多个组可纵向堆叠，但不产生纵向联动。尾端按钮可在小断点收进 overflow menu，放大后再出现。
- 放大断点时保持主次层级：主操作应始终是最大、最宽或最有视觉强调的按钮；普通按钮可大而突出，搭配较小的 icon button。

## 使用规则（Do / Don’t）

- **Do**：standard 用相同尺寸/形状为默认，只靠颜色、宽度与少量重点变化表达关系；connected 保持同一 color style，并保证确实存在可切换选项。
- **Do**：把主操作做得更醒目；在紧凑窗口缩小、收窄按钮或收纳尾部动作，在大窗口才加大加宽以利用空间。
- **Don’t**：不要频繁混用多个尺寸；不要用 connected 承载互不相关的按钮、纯执行动作或不能 toggle 的内容；不要让组换行或竖向互相影响。
- **Don’t**：不要把 XS/S 的较大内 padding 当作可删的空白；不要给按钮组容器另加颜色或形状语义，形状修改属于组内按钮。

## 可访问性

- 每个组内按钮的最小目标为 **48×48dp**；XS/S 组靠更大的内 padding 达标，不要削减 padding。不要默认应用 density；若提供密度选项，调节控件本身也须维持 48×48 CSS px 目标。
- 初始焦点落在**组内第一个按钮**，不是容器；容器不是可聚焦元素。用 `Tab` 进入/离开组，方向键在组内按钮间移动；`Space` 或 `Enter` 激活当前按钮。
- 每个按钮独立命名，标签遵循 button/icon button 的可访问性规则；组容器不必命名。读屏必须能识别每个按钮的 selected 状态，不能只靠颜色或形状变化。
- 高对比度模式跟随子按钮；键盘焦点环需保持清晰，overflow 后的动作仍在键盘/读屏路径中可达。

## Web 实现提示

- 原文可用性表只列出 **Web: Expressive — Unavailable**；两变体都是 Expressive 新增，快照中没有官方 Web baseline 组件。官方 Material Web 库处于维护模式，Expressive 尚未在官方 Web 实现；需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：用 `<div role="group" aria-label="…">`（可选命名）包住原生 `<button>`；不要声称普通 `div` 自动获得方向键和 selected 语义。
- Toggle 子按钮用 `aria-pressed`；若采用 single-select 的 radiogroup 语义，则用 `role="radiogroup"` 和 `role="radio"` + `aria-checked`，不要同时混用两套模型。Connected 多选可用一组 `aria-pressed` 按钮。
- 方向键与 roving `tabindex` 需自行实现；静态布局用 CSS gap 对应上表 padding，选中/按压形变用 `:active`、`[aria-pressed="true"]` 与尺寸 token 驱动，并保留可见 `:focus-visible`。
