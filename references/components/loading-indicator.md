---
title: 加载指示器
source: ../../raw/official-en/components/loading-indicator.md
---
# 加载指示器（Loading indicator）

> 原文：[loading-indicator.md](../../raw/official-en/components/loading-indicator.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- **M3 Expressive 新增组件**（原文标注 May 2025 加入组件目录），通过形状与动效吸引注意，表达**正在进行、进度不可知**的短时加载。
- 设计目标是为 **5 秒以内**的加载展示进度，**推荐替代大多数不确定型圆形进度指示器（indeterminate circular progress indicator）**。
- 也用于 **pull-to-refresh**；始终反映真实的进行中过程，**绝不只作装饰**。
- 不用于会从不确定（indeterminate）转为确定（determinate）的流程；这类流程应在对应的 progress indicators 之间切换，而不是 loading indicator → progress indicator。
- 按等待时长选型：即时（< 200ms）不显示；短时（200ms–5s）用本组件；长时（> 5s）用 progress indicator。

## 变体与配置

| 分类 | 配置 | M3 | M3 Expressive |
| --- | --- | --- | --- |
| 组件 | Loading indicator | -- | Available |
| Containment | Default（无容器） | -- | Available |
| Containment | Contained（带圆形底容器） | -- | Available |

- Loading indicators **只有一个 token 集合**。
- 平台状态：Android Views（MDC）Expressive 可用、Jetpack Compose Expressive 可用、Figma 可用；**Web Expressive 不可用**；原文未列 Flutter。
- Color：**Default** 的 active indicator 用 `Primary`；**Contained** 使用 `On primary container` 与 `Primary container`；原文 Anatomy 另说明——容器可见时 active indicator 由 `primary` 改为 `on-primary-container`。容器为圆形，帮助其从背后内容中突出。
- 相对 M3 基线：无旧版本；这是新增组件。原文未列出被废弃的用法，唯一明确的替代关系是取代大多数不确定型 circular progress。

## 解剖与规格

- **Active indicator**（必需）：由 **7 个不同的 Material 3 形状**组成的循环 morph 序列，通过不断变形抓住注意力。
- **Container**（可选）：圆形底。放在其他内容之上时应显示容器以增强对比；直接置于 surface 上时不需要；**pull-to-refresh 应搭配容器使用**。
- 尺寸（原文明确数值）：默认 **48dp**；此时形状容器为 **38dp**，留出足够边距；可在 **24dp–240dp** 间灵活缩放，视放置位置与断点而定，不得超出最小/最大值。缩放时容器与 active indicator 的比例保持不变。
- 大窗口：随窗格/窗口增大按比例放大，使其与周围空白相称，但不超过 240dp；很大的尺寸只用于 large、extra-large 窗口（如桌面）。其余 token 见原文交互式 token 表。

## 状态与行为

- 加载页面或容器时，指示器**居中放在正在加载的元素上**；在已有内容的页面加载更多条目时，放在新内容将出现的空白处，避免覆盖已有内容。
- 可嵌入其他组件，如按钮内（表单校验、检查更新）或标签页的图标位置，只要过程持续数秒。
- **Pull-to-refresh**：原文说明该行为仅在 **Jetpack Compose** 上使用此指示器；是 Android 系统特性，用于列表、网格列表、卡片集合的起始处（最新内容出现的位置）；最适合会频繁更新的动态内容。
- **阈值**：用户必须把下拉手势拉过阈值才会触发刷新；在越过阈值后反向手势可取消刷新。
- 刷新期间指示器持续可见，直到刷新完成且新内容可见，或用户离开正在刷新的内容；**不要随内容滚动移出屏幕**，否则会隐藏刷新状态，还可能让人误以为它只属于某张卡片而非整屏。

## 使用规则（Do / Don’t）

- 即时响应直接显示内容，不加指示器；短于 5 秒的等待用 loading indicator；超过 5 秒改用 progress indicator，并考虑允许用户离开页面。
- 不要用它表达确定性进度，也不要把它过渡成 determinate 进度条/圆环；需要这种过渡时改用对应的 progress indicators。
- 不要把 loading indicator 仅作装饰；没有进行中的过程就不显示。
- 不要超出 24dp–240dp；不要在已经复杂的按钮或列表中滥用。
- Pull-to-refresh 不要滚动掉指示器；不要让它暗示只对应某个局部组件。

## 可访问性

- **对比度**：active indicator 与大多数容器/surface 颜色之间至少 **3:1**；指示器本身与背景须达 3:1，而容器不要求达到该对比度。嵌入其他组件（如按钮）时，active indicator 与该组件也须至少 3:1。
- **替代操作**：pull-to-refresh 不能只靠滑动手势完成；须提供单指针替代来刷新，例如菜单中的刷新按钮、紧邻内容的刷新按钮或 app bar 中的刷新操作。
- 辅助技术用户应能：导航到加载指示器、理解它传达的进度含义、在不依赖手势的情况下发起内容刷新。
- **标注**：它是纯视觉线索，需要无障碍标签；使用 **progress bar** 角色，标签说明加载目的与对象，例如 “loading news article”“refreshing page”。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）**Expressive 为 Unavailable**；官方 Material Web 库整体处于维护模式，M3 Expressive 未在官方 Web 实现。要实现 7 形状 morph 需按本 Skill 的 tokens 自建矢量形状动画（如 SVG path/CSS 动画），没有官方 Web 组件可直接调用。
- 以下为与原文区分的工程建议：根元素 `role="progressbar"`、`aria-label="正在加载新闻文章"`；不确定型**不要**设 `aria-valuenow`，避免读屏器报出虚假的百分比。若指示器与按钮内文案同时存在，按钮可设 `aria-busy="true"` 并保留可读标签。
- 纯装饰的容器圆不进入无障碍树（`aria-hidden="true"` 或 CSS 背景）。动画只作用于图形，不闪烁、不频闪；`@media (prefers-reduced-motion: reduce)` 下停止形状 morph，保留静态图形或极轻的透明度变化，并确保加载状态仍有文字说明。
- 实现刷新请提供真实 `<button>` 作为下拉手势的替代；下拉时达到阈值才触发、反向可取消是原文行为要求，需在自建逻辑中体现。加载更多内容时把指示器放进结果列表末尾的占位区域，不覆盖已有条目。
- 颜色取本 Skill tokens 中的 primary / on-primary-container / primary-container，并实测指示器对背景 ≥ 3:1。
