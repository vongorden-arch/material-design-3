---
title: 搜索（Search）
source: ../../raw/official-en/components/search.md
---
# 搜索（Search）

> 原文：[Search（官方英文快照）](../../raw/official-en/components/search.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 用查询帮助人们快速定位信息，适合文件、消息、邮件等条目很多、需要管理的内容；偏好可包含 leading 搜索图标、hinted search text（提示文案），以及可选 trailing 图标。
- 入口按需要选择：**Search bar** 搜索当前特定视图的内容（如 “Search your messages”）；**Search app bar** 当搜索是首要、全局功能时使用的常驻强化入口，嵌入 app bar；**search icon button** 当搜索是次要动作、不是主焦点时使用。
- Search bar 通常放在屏幕/内容顶部、靠近可搜索内容；搜索是主要动作时，focused search 也可以是导航栏到达的独立目的地。它显示搜索建议或结果列表，两者默认由 **list** 组件承载。

## 变体与配置

- **M3 Expressive（2025-02）**：search bar 与 search view 统称为 **search**；新增视觉样式、动效（聚焦时搜索栏变宽）与更灵活的 trailing 图标。基线 M3 有 search bar、search view 两种组件；M2 时称 open search bar，方形且有抬升阴影，M3 改为圆角、tonal surface、低 elevation 且默认无阴影、支持 dynamic color。
- 样式：**Contained**（推荐）有持久的填充容器，把搜索栏与建议/结果列表分开，带圆角与 Expressive 动效；**Divided** 仅基线，没有最新视觉、动效与灵活性，用分隔线分开栏与列表，Expressive 中 **不推荐**。
- 布局：**Docked** 在栏下方打开列表并用 scrim 覆盖主内容，适合 medium/expanded 窗口；**Full-screen** 填满屏幕，是 compact 断点默认。两种布局在 M3 与 Expressive 均可用；窗口变大时从 full-screen 切到 docked。 
- 可用性（快照）：Jetpack Compose Expressive 与基线可用；Android Views 基线可用、Expressive 不可用；Flutter 有 `SearchBar`；Figma 可用；**官方 Web 的 Expressive 与基线均不可用**。
- Token 组织：**search bar** 集只含未聚焦搜索栏；**search view** 集包含交互时其余全部 token，覆盖所有样式与布局。

## 解剖与规格

- 六个元素：**Search bar container、Leading icon、hinted/supporting text、Trailing icon / avatar（可选）、Input text、搜索建议或结果的容器**。建议容器默认空白，用 list 组件填内容；divided 另有分隔线。示例配置：仅头像；一个 trailing 按钮；两个 trailing 按钮；一个 trailing 按钮加头像。
- Leading 侧应放一个导航图标按钮（menu/arrow）或一个 **无功能的搜索图标**。Trailing 应有 **一到两个**图标/按钮，可表示语音搜索、当前位置/个人资料等高层次动作、overflow menu 或装饰性搜索图标；头像最多再搭配 **一个**其他 trailing 图标按钮。聚焦时可选 clear 图标清除输入。
- 文本：hinted text 用简短描述说明可搜什么（如 “Search replies”）；用户开始输入后，由 input text 替换它。

| 元素 / 状态 | 属性 | 值 |
| --- | --- | --- |
| 未聚焦栏 | 宽 / 高 | min 360dp、max 720dp / 56dp |
| 未聚焦栏 | 外 margins / 左右内边距 | 24dp / 24dp；leading、trailing 同 |
| 未聚焦栏 | 标签对齐；图标与标签间距（自点击目标起） | start；leading 图标与标签 4dp，标签与 trailing 图标 4dp |
| 头像 | Size | 30dp |
| 聚焦栏（通用） | 高；标签 | 56dp；start-aligned |
| 聚焦栏（Contained） | 外 margins；左右内边距；图标/标签间距 | 12dp；16dp；4dp |
| Full-screen 容器（Contained） | 宽 / 高 | Full width / Full height |
| Docked 容器（Contained） | 宽 / 高 | min 360dp、max 720dp / min 240dp、max 2/3 屏高 |

- Focused 的 Divided 尺寸原文只有图示，无数值表，查 token 表。颜色：栏使用 **surface container high**，在白色或 tonal surface 背景上保持清晰对比；避免把 surface container high 放在 surface container 背景上，surface container 角色至少相差一级。色板另列 full-screen 的 **Surface container low**、docked 的 **Surface container high** 等角色，逐元素映射以 token 表为准。

## 状态与行为

- 搜索栏状态：**Enabled、Hovered、Focused、Pressed（ripple）**；建议/结果条目同样有这四态。focused 时各内嵌元素保持各自交互状态。
- 聚焦：点选搜索栏后进入 focused search，可在输入前显示历史建议，可在输入时显示建议/结果，也可等执行查询后再显示；**back 图标**退出焦点、关闭建议/结果，并把栏恢复原状。
- 执行：输入查询后按 **Enter**，或直接选一条建议/结果而无需再次查询。结果出现在栏下方列表，并在栏下方滚动；查询后输入文本仍保持可见，但 **不再持有焦点**。focused search 需要清晰的状态提示表明正在搜内容（如搜索图标或 **Results** 标签）。
- 滚动：搜索栏可随内容滚走、用户开始向上滚动时重新出现，或固定在屏幕顶部。Android 支持 predictive back：全屏搜索左右滑动时，搜索面从屏幕边缘分离以预示最小化，并预览上一屏。

## 使用规则（Do / Don’t）

- **Do**：给建议/结果补充上下文：相关的前导图标、分类标签（Recent、Contacts、Suggestions）、头像或其他高优先级项、用于缩小结果的 filter chips；用 **gaps** 把列表项分成不同组。
- **Do**：Contained 搜索栏在聚焦前后保持相同容器形状与持久圆角；仅改变规定的外边距（24dp→12dp）与内边距，不要随意改变容器行为。
- **Don’t**：Expressive 中不要使用 Divided；不要在同一栏堆超过两个 trailing 图标（带头像时最多再加一个按钮）；不要把有实际功能的图标按钮做成无标签装饰。
- **Don’t**：不要把搜索栏放得远离可搜索内容；在大窗口中它应留在所在 pane、随宽度缩放，内部元素随父容器缩放锚定左右两边。
- **Don’t**：不建议在 surface container 背景上使用 surface container high 的栏，容易融进背景、难以找到。

## 可访问性

- 辅助技术用户应能定位并聚焦搜索栏、读到 hinted text 或常驻标签、输入并完成搜索、操作建议/结果列表、清除输入文本。
- **自动建议**：建议或结果出现时，屏幕阅读器必须播报变化，让用户知道列表项已可选择。结果与建议使用 list 组件，屏幕阅读器会自动按列表播报，标签遵循 list 可访问性指南。
- 初始焦点落在第一个可交互元素：通常是 leading 图标按钮或文本字段；leading 按钮一般直接激活搜索或打开导航；没有 leading 图标时焦点落在文本字段。
- 键盘：**Tab / Shift+Tab** 在可交互元素间移动；**Space 或 Enter** 激活搜索文本字段以输入；**Arrows** 在搜索结果项之间移动。清除输入文本也应是可访问动作。
- 输入字段的提示文案（hinted search text）应作为描述搜索栏的无障碍标签；原文给出的角色：**Android 为 Text field，iOS 为 Search field**。未规定 Web 角色，Web 映射作为实现建议见下。
- leading/trailing 图标按钮按 icon button 可访问性指南标注，名称说明动作；头像等也要有相应替代文本或名称。
- 原文未单列搜索栏的对比度数值或密度规则；配色使用上面的 surface container 层级与 token，确保栏和背景可比，不凭外观自加未列出的阈值。

## Web 实现提示

- 官方快照中搜索没有任何可用 Web 实现（Expressive 与基线均为 Unavailable）；官方 Web 组件库处于维护模式，M3 Expressive 也未在官方 Web 实现。因此 Web 端需按本 Skill 的 tokens 自建，并自行补齐语义与键盘。
- 以下为工程建议，不是原文规定：用 `<form role="search">` 包住 `<input type="search">`，提供可见或 `aria-label` 标签，其文本与 hinted text 一致；`placeholder` 只能作视觉提示，不能替代可访问名称。Clear 用真实按钮并命名为 “Clear search”。
- 建议/结果采用 **combobox + listbox** 模式：输入设 `role="combobox"`、`aria-expanded`、`aria-controls`、`aria-activedescendant`，列表与选项用 `role="listbox"`/`option` 并支持 ↑/↓ 与 Enter 选择；用 live region 播报结果数量与列表更新，Enter 执行查询后保持文本可见但结束输入焦点，back/Escape 退出聚焦并关闭列表。
- 视觉按 token 实现：栏高 56px、min 360px/max 720px、未聚焦外边距 24px、聚焦 12px（Contained 内边距 16px）、圆角容器与 surface container high；Docked 列表配 scrim，紧凑断点默认 Full-screen，较大断点用 Docked。
