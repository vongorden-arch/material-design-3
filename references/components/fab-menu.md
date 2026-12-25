---
title: 悬浮操作按钮菜单（FAB menu）
source: ../../raw/official-en/components/fab-menu.md
---
# 悬浮操作按钮菜单（FAB menu）

> 原文：[fab-menu.md](../../raw/official-en/components/fab-menu.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- FAB menu 从 FAB 展开，显示 **2–6 个同一主题下的相关动作**（如 Share 下的多个目标），让动作即刻可达，同时收起时保持界面整洁。
- M3 Expressive 新组件，明确用来**替代 speed dial 以及任何用 stacked small FAB 模拟展开菜单的旧做法**；与 M2 speed dial 相比，条目更大、颜色对比更强并支持动态色。
- 只能从普通 FAB 打开，不能从 extended FAB 或其他组件打开；只有一个动作时不要用菜单，应直接执行；动作彼此无关时也不要硬塞进同一菜单。
- 当 FAB 已与 floating toolbar、navigation rail 等其他组件搭配时，不再使用 FAB menu，以免认知负担与界面拥挤；需要高强调的多个相关动作才选它，否则用普通菜单、toolbar 或按钮。

## 变体与配置

| 维度 | 配置 | 说明 |
| --- | --- | --- |
| Variant | 仅一种 FAB menu | 与所有尺寸的 FAB 搭配的是同一个菜单尺寸，不随 FAB 尺寸分档 |
| Color set | Primary、Secondary、Tertiary | 三套颜色，每套分别定义 close button 与 list items 的 token |
| 匹配规则 | Primary 配 `primary` 或 `primary container` FAB；Secondary 配 `secondary` / `secondary container`；Tertiary 配 `tertiary` / `tertiary container` | 根据 FAB 的 color style 选择对应菜单套色 |
| 能力 | 动态色、对比鲜明的 close button 与菜单项 | 兼容任一 FAB color style；菜单本身不提供尺寸变体 |

原文可用性：**Jetpack Compose: Expressive — Available**；Android Views（MDC）Expressive 与 Web Expressive 均为 **Unavailable**；Figma 有设计套件。M3 baseline 没有此组件。

## 解剖与规格

- **Close button + Menu item**。FAB 被选中后自身变为 close button；每个 menu item 是“圆角容器 + 图标 + 文本 label”。label 必须保留，icon 除非确有必要不要移除；条目宽度贴合各自内容、padding 一致，不设固定宽度、不截断，也不改成方形。
- Menu item 沿用 **medium button specs**；close button 始终 **56dp**；FAB 默认外边距 **16dp**，菜单与 FAB 共用 top-trailing corner 作为锚点。
- 从 FAB 展开时的底部定位：常规 FAB 展开后 close button 延续 16dp 外边距；medium FAB 展开后 close button 距屏底 **40dp**；large FAB 展开后距屏底 **56dp**，以对齐原 FAB 顶部。更大 FAB 会把菜单整体放得略高。
- Web 上菜单继承 baseline menu 的状态与规格；菜单与 FAB 的间隙可变化，推荐 **4dp**。large/extra large 窗口下，FAB 与菜单的外边距从 16dp 增至 **24dp**。
- 每个元素最小目标 **48×48dp**；最小宽度 48dp，默认间距已足够。其余 padding、圆角、图标像素值原文未列于正文，交互式 token 表见 `raw/source/dsdb`。

## 状态与行为

- Close button 与 menu item 都定义 Enabled、Hovered、Focused、Pressed（原文未列 disabled 样式）；状态层与颜色 token 成套使用，深色主题同样适用。
- **打开**：FAB 变成 close button，菜单条目用 enter/exit transition 出现；动画从 FAB 的某个 trailing corner 发起，优先从顶部角落。菜单保持打开前 FAB 的位置，对齐窗口尾边缘；RTL 镜像为左边缘，图标与文字同时镜像。
- **滚动**：窗口高度不足（如手机横屏）时，条目可滚动，并必须**滚到 close button 后面**；close button 始终易找、无遮挡。
- **条目展开**：选中任一条目可用 container transform 扩为任意形状，包括页面结构的一部分或整屏。
- **Web**：Web 指引描述为“FAB + menu 组件”的组合，采用桌面菜单体验；FAB 触发菜单，其状态与规格继承 baseline menu，而不是把移动端的大条目布局直接搬上桌面。
- **自适应**：菜单可配任意尺寸 FAB，但应选适合窗口尺寸的 FAB（大窗口用较大 FAB）；无论窗口如何变化，菜单锚定的边或角不随意跳换。

## 使用规则（Do / Don’t）

- **Do**：把 2–6 个动作归到用户能理解的一个上位动作下；始终从 FAB 原位打开；用与 FAB 同色系的菜单套色；保留所有 item 的图标和文本。
- **Do**：让每个条目按文字自然宽度显示、padding 一致且外形圆润；大屏增大边距并选更合适的 FAB；高度不足时只滚动条目。
- **Don’t**：不要在 extended FAB、toolbar、navigation rail 等其他组件上开 FAB menu；不要做只有一项的菜单；不要把无关动作拼在一起。
- **Don’t**：不要移除条目文本、随意删图标、固定等宽、截断文字、改方形；不要改变整套圆角语言；不要覆盖可操作元素及其焦点环。

## 可访问性

- 所有 FAB menu 元素达到至少 **48dp** 的最小目标；菜单可滚动时 close button 必须始终无遮挡，条目在其后滚动。
- 打开后初始焦点**留在取代原 FAB 的 close button** 上；随后可按顺序从顶部条目移到底部，不跳过 close button。`Tab` 到下一个交互元素，`Space` 或 `Enter` 激活当前按钮/条目。
- Android 语义：close button 的 label 为 **Toggle menu**、role 为 **Button**、state 为 **Expanded 或 Collapsed**；menu item 的 label 与界面文字一致（如 **Reply all**）、role 为 **Button**。
- Web 语义：整体是 FAB 与 menu 的组合，打开菜单的 FAB 应按 FAB 与 menu 两套可访问性规则实现；FAB 的可访问名称应说明它将打开的菜单，而不是只说“＋”或图标名。
- Web 上键盘用户可能停在被菜单遮挡的控件：不得完全遮住其焦点指示；部分覆盖但焦点环仍可见才可接受。

## Web 实现提示

- 原文实现状态只列 **Web: Expressive — Unavailable**；Web 测量图虽标注为 menu 继承 baseline，但组件条目本身没有官方 Web 可用实现。官方 Material Web 库处于维护模式，Expressive 尚未在官方 Web 实现；需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：触发按钮用 `<button aria-haspopup="menu" aria-expanded="false" aria-controls="…">`，展开后更新 `aria-expanded="true"` 与图标旋转；菜单用 `role="menu"`，条目 `role="menuitem"`，但本组件语义上更接近一组动作按钮，须保持可访问名称与可见文字一致。
- 建议打开时把焦点置于 close button，关闭后回触发按钮；在菜单内提供标准方向键移动、Escape 关闭与焦点回退。原文只直接列出 Tab 与 Space/Enter，其余属于自建菜单工程建议。
- 桌面端可用 popover + 菜单项实现 4dp 间隙；移动端保留大条目与 48px 目标。动画从顶尾角缩放/淡入，滚动容器给 close button 更高层叠上下文，避免出现“条目盖住关闭键”。
