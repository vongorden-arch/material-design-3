---
title: 分裂按钮（Split button）
source: ../../raw/official-en/components/split-button.md
---
# 分裂按钮（Split button）

> 原文：[split-button.md](../../raw/official-en/components/split-button.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Split button 把**一个主操作**与**一组相关动作的菜单入口**并排放在一起：用户可执行默认动作，也可从尾端展开更多选项；隐藏的额外选项让界面更简洁。
- 适合主操作含义明确、同时存在少数相关替代或变体的场景（如选择筛选条件、改变播放速度、查看可用操作）。可单独使用，也可与普通按钮、icon button、button group 并列。
- 只有需要“主操作 + 相关菜单”时才用；单纯执行一个动作选 button，多个同等权重动作选 button group，整组选项互斥且需持续展开可见时选 connected button group，FAB 只承载单一最高优先级动作。
- 属于 **M3 Expressive 新组件**，没有 M3 baseline 版本。默认尺寸为小号；可放大 split button 以适配大断点，或在紧凑窗口中做主强调。

## 变体与配置

| 维度 | 选项 | 说明 |
| --- | --- | --- |
| Variant | 仅一种 Split button | 两个并排子按钮组成一个组合控件 |
| Size | Extra small、Small（默认）、Medium、Large、Extra large | 与按钮、图标按钮一致的 XS–XL 五档体系，可并排 |
| Color | Elevated、Filled、Tonal、Outlined | 使用与普通按钮相同的颜色方案，但**没有 text、没有 toggle 选中换色** |
| 强调方式 | 尺寸、颜色 | 主按钮更突出、辅助控件更小较常见；可与更弱化的 icon buttons 并列 |

原文可用性仅列 Expressive 实现：Android Views（MDC）Expressive、Jetpack Compose Expressive 为 Available，**Web Expressive 为 Unavailable**；Figma 有设计套件。与 M2/M3 baseline 无关，不应从旧版找 split-button API。

## 解剖与规格

- 四要素：**Leading button、Icon、Label text、Trailing button**。Leading button 可有 icon、label 或两者；label 保持 1–2 个词、简短，icon 与动作匹配。Trailing button **始终保留 expand/collapse（菜单）图标**，菜单打开/关闭时旋转，不应换图标。
- **方向**：LTR 下前按钮在左、后按钮在右；RTL 下整体元素顺序镜像。后按钮属于菜单入口，不是第二个主操作。
- 颜色沿用 ordinary buttons 的 token 与 state layer；被选中时**不改变基础颜色**，只叠加状态层。Leading button 在 hover/focus/pressed 时改变内圆角；trailing button 同样改变内圆角，选中时菜单 icon 居中。

| 尺寸 | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| 两按钮之间间距（固定） | 2dp | 2dp | 2dp | 2dp | 2dp |
| 内圆角（内侧角） | 4dp | 4dp | 4dp | 8dp | 12dp |
| 未选中时菜单 icon 相对中心偏移 | -1dp | -1dp | -2dp | -3dp | -6dp |

- 两半不对称时文字和图标做光学居中，对称时正常居中；原文的 padding 与总宽/高在图中标注，正文未给出每档的 dp 表，交互式 token 表见 `raw/source/dsdb`。不要仅凭对普通按钮高度的记忆填值。
- **目标**：split button 的每个子按钮至少 **48×48dp** 可点击区域；XS 与 S 的可见高度不足 48dp，所以必须扩大透明目标区到至少 48dp 高。

## 状态与行为

- 两半按钮各自的 Enabled、Disabled、Hovered、Focused、Pressed 及 pressed-with-focus 均定义；trailing 另有 Selected / selected-with-focus。颜色与 state layers 沿用 buttons/icon buttons。
- **菜单旋转**：使用 **standard motion scheme**（不是 expressive motion scheme）；菜单打开和关闭时，trailing icon 都向内旋转 **180°**。折叠态通常箭头向下，打开后旋转朝上并叠加状态层。
- **选中**：只有 trailing 的选中态表示菜单已打开，不是值选择或切换；trailing 选中时增加 **10% state layer**，icon 居中，自身及相邻半的形变遵循状态图。
- **菜单对齐**：有足够空间时，优先让菜单前缘与 trailing button 的前缘对齐；放不下时对齐按钮的侧边，或出现在周围的 top/bottom、left/right 对齐位置。无论断点与滚动位置如何，菜单都应尽量与 split button 的某一边对齐，并与其保持 **4dp** 间距。
- **展开范围**：典型是打开 menu，也可定制为 cards 等其他组件；不要修改菜单成不规则形状或异常选中样式，破坏组件一致性。

## 使用规则（Do / Don’t）

- **Do**：让 main action 简短清楚，trailing button 永远表达“更多相关选择”；用尺寸和颜色建立主次，需要时让 split button 比页面次要控件更大。
- **Do**：菜单与 trailing button 对齐，保持 4dp 间距；在 RTL 中镜像整体顺序；在 XS/S 时扩大热区而非缩小字号。
- **Don’t**：不要把 split button 当 segmented button 使用，不要让 trailing 承担主操作，也不要换成 refresh 等无关 icon；不要用长标签。
- **Don’t**：不要给 trailing icon 自定义非展开图标；不要把菜单改成异形；不要在窄空间仍强行对齐 trailing 按钮导致裁切；不要用 text style（原文未列）。

## 可访问性

- 每个子按钮都要有至少 **48×48dp** 的目标；原文明确指出 XS、S split button 比 48dp 矮，必须向周围扩大点击区域，且两半不能合并成一个热点。
- 初始焦点先到 **leading button**，再到 **trailing button**（原文注明可随操作系统设置变化）；`Tab` 在两个按钮间移动，`Space` 或 `Enter` 激活当前聚焦按钮。焦点顺序与视觉顺序在 RTL 下同样成立。
- Leading button 的可访问名称同普通按钮，与可见 label 一致；trailing button 的标签需说明“还有与主操作相关的更多选项”，如主按钮为 **Watch later**，次按钮可命名 **More watch options**，并可附加展开/折叠状态。
- 打开的菜单按其可访问性指南标注；菜单关闭后焦点回 trailing button（工程实现应有行为），并保持 visible focus indicator。读屏须能知道菜单入口当前 expanded/collapsed。

## Web 实现提示

- 原文实现状态只有 Expressive 行：Android Views、Jetpack Compose 可用，**Web（Expressive）Unavailable**；这是新组件，快照中没有官方 Web 实现。官方 Material Web 库处于维护模式，需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：不要用一个 `<button>` 内嵌另一个 `<button>`（不合法）；用两个相邻原生按钮组成 `role="group" aria-label="…"`，第一按钮执行默认动作，第二按钮 `aria-haspopup="menu"`、`aria-expanded`、`aria-controls` 指向弹出菜单。
- Trailing 的 accessible name 写明 “More watch options”，不要只叫 “arrow dropdown”；图标旋转用标准时长/曲线的 CSS transform，`aria-expanded` 才是语义状态。菜单建议用 `role="menu"` / `role="menuitem"`，实现方向键移动、Escape 关闭并把焦点还给 trailing button。
- 用共享组布局保证中间只有 2px 间距；内侧圆角、光学居中与 48px 最小热区通过 padding 扩大而不是放大图标。RTL 用逻辑属性（`margin-inline-start`、`border-start-start-radius` 等）镜像。
