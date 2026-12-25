---
title: 进度指示器
source: ../../raw/official-en/components/progress-indicators.md
---
# 进度指示器（Progress indicators）

> 原文：[progress-indicators.md](../../raw/official-en/components/progress-indicators.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 用于展示**进行中的过程**状态，如加载应用、提交表单、保存更新；通过动效吸引注意。两个变体：**Linear（线性）**与 **Circular（圆形）**。
- **Linear** 最适合贴着加载容器的边缘放置（容器变形时放在发生动画的边缘，也可放中部）；**Circular** 最适合居中放在正在加载的元素上（按钮、卡片、页面）。
- 同一过程在产品内应始终使用**同一种变体**（例如刷新在一处用圆形，就处处用圆形）。
- 多个条目一起加载时，用**一个**指示器表示整组进度；不要给每个活动各加一个，除非它们各自独立触发。
- 按等待时长：即时（< 200ms）不显示；短时（200ms–5s）用 **loading indicator**；长时（> 5s）用 progress indicator，并考虑允许用户离开页面等待完成。

## 变体与配置

| 类别 | 配置 | M3 | M3 Expressive |
| --- | --- | --- | --- |
| Variant | Linear / Circular progress indicator | Available | Available |
| Behavior | Determinate（默认）、Indeterminate | Available | Available |
| Track thickness | Fixed 4dp | Available | Available |
| Track thickness | Configurable | -- | Available |
| Shape | Flat（默认） | Available | Available |
| Shape | Wavy | -- | Available |

- **M3 Expressive（Aug 2024）**：可配置轨道高度（thickness），新增 wavy 形状；提供更圆润、多彩的样式，按产品气质选择。
- 沿革：**Dec 2023 NTC** 增加 end stop indicator 以提升可访问性、提高 track 与 active indicator 对比、更新动效、改圆角；M2→M3（Jul 2022）为新颜色映射与动态色兼容。
- **颜色**：active indicator 与 stop indicator 为 `Primary`，track 为 `Secondary container`。
- **不再推荐**：circular 与 linear 原先各自独立的 baseline token 集已标注为 no longer recommended；现在使用共用/按变体组织的当前 token 集。

## 解剖与规格

- 三元素：**Active indicator**、**Track**、**Stop indicator**。
  - Active indicator：显示已完成进度；不确定型在轨道上反复伸长缩短。进度刚开始时即出现，在百分比很低、空间有限时显示为**圆点**（原文示例为 1%）。Linear 从 leading 流向 trailing；Circular 默认从顶部顺时针动画。
  - 形状：**flat** 与 **wavy**；wavy 适合较长流程与更表达性的风格，会增加组件整体高度，尺寸很小时波浪可能不明显。
  - **Stop indicator**：**4dp 的圆**，标记 linear determinate 的终点；不确定型与 circular **不使用**。当 track 与容器或容器背后 surface 的对比度低于 3:1 时**必须**显示。
- 波浪参数：**amplitude** 为静止中心到波峰中心的距离；**wavelength** 为相邻两波峰的距离；**height** 是整个容器高度。
- 尺寸：默认/固定轨道厚度 **4dp**（Expressive 可调）；linear 两端内缩至少 **4dp**（可修改，原文图示屏幕左右各 4dp），宽度自适应所在窗口/元素，但**不用于小于 40dp 的元素**；circular 可在 **24dp–240dp** 间变化，避免超出范围。其余数值见原文 token 表。

## 状态与行为

- **Determinate**：进度与等待时间已知；指示器必须**准确反映**所度量的真实进度，从 0% 填充到 100%。
- **Indeterminate**：进度与等待时间未知；表明过程正在发生，active indicator 沿固定轨道反复变大变小。
- 随着对过程的信息增多，指示器应从 indeterminate **过渡为 determinate**。
- 动效方向：linear 自 leading 向 trailing；circular 默认自顶部顺时针。带凹槽/端点的布局遵循上述 stop indicator 规则。

## 使用规则（Do / Don’t）

- 不要用多个进度条分别表示同组中每个条目的进度；页面顶部一个 linear 表示整页加载，挂在卡片上的一个表示仅卡片内容加载。
- 已激活的条目独立加载时，才给每个按钮/条目单独的指示器；避免列表每个按钮都挂一个，造成杂乱。
- 按钮内：circular 可表示按钮动作进行中；*很小的按钮*用 **flat** 形状（wavy 不明显）；为满足 3:1 对比，active indicator 改用与按钮图标或标签文字相同的颜色，并**移除 track**。
- 页面加载更多条目时，把 circular 放在新内容将出现的空白处，不覆盖已有内容；若加载很快，考虑改用 loading indicator。
- RTL：linear 水平镜像（从右向左流动）；circular 无需镜像。
- 大屏：非常巨大的指示器只用于 large、extra-large 窗口；circular 放大时波形/比例随之缩放以保持视觉一致。

## 可访问性

- Active indicator 与大多数背景色之间至少 **3:1** 对比；嵌入按钮等其他组件时，active indicator 与该组件也至少 3:1（用标签/图标同色并去掉 track）。
- Linear 的 **stop indicator** 在 track 对容器或其后 surface 的对比度低于 3:1 时必需；只有周围容器与表面都达到至少 3:1 时才可移除——轨道末端必须容易辨认。
- 进度指示器是视觉线索，需要无障碍标签描述**种类与进度量**；使用 **progress bar** 角色。标签必须包含过程（如 “loading”）与受影响内容（page、article、episode），例如 “Loading news article”“Refreshing page”。
- 辅助技术用户应能导航到指示器并理解其传达的进度。
- 注：原文 Accessibility 未单列 reduced-motion 条款；Web 侧的处理见下节工程建议。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）**基线版本 Available**，但 **Web Expressive 为 Unavailable**；官方 Material Web 库整体处于维护模式，M3 Expressive 的可调厚度与 wavy 形状未在官方 Web 实现，需要时按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：确定型优先用原生 `<progress max value>`；不确定型用 `role="progressbar"` 且不设 `aria-valuenow`。自定义样式时给确定型补 `aria-valuemin="0"`、`aria-valuemax="100"`、`aria-valuenow`，并用 `aria-label` 写清过程与对象（如“加载新闻文章”）。按钮内进度可同时设 `aria-busy="true"`，保留按钮可读名称。
- 线性指示器宽度撑满所在元素，两端留出至少 4dp；移动端注意安全区。RTL 下用逻辑方向让填充从右向左；圆形顺时针在 RTL 不镜像。
- `@media (prefers-reduced-motion: reduce)` 下取消 indeterminate 的循环扫动与波纹动画，可改为静态指示；确定型仍随 `value` 更新。不要把动画放进无限背景任务之外造成纯装饰。
- 按钮内嵌入时移除 track、让 active indicator 继承按钮文字/图标颜色，并用对比度工具验证 ≥ 3:1。
