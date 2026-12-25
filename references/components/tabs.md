---
title: 标签页（Tabs）
source: ../../raw/official-en/components/tabs.md
---
# 标签页（Tabs）
> 原文：[官方英文快照 · Tabs](../../raw/official-en/components/tabs.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Tabs 把**相关、同一层级**的内容分组，用一行并列的 peers 快速切换；每个 tab 对应其下方受控的 UI 区域。
- **不要用 tabs 表示必须按顺序阅读的内容**（如 Chapter 1→4）；那应通过字体层级、留白等建立文档结构。
- **Primary tabs**：通常位于 app bar 下、content pane 顶部，展示主要内容目的地；只需一组 tabs 时使用。
- **Secondary tabs**：位于内容区内部，进一步分隔相关内容、建立第二层；屏幕需要多级 tabs 时使用，且始终放在 primary tabs 下方。
- 与全局导航的边界：导航栏负责不同顶层页面；页面内的相关内容用 tabs。Tabs 也可与 app bars 相接、嵌入区域或放在 card/sheet 中。

## 变体与配置

| 变体 | 解剖 | 适用 |
| --- | --- | --- |
| Primary tabs | container、可选 badge/icon、label、divider、active indicator | 主要内容目的地；可仅文本，也可图标 + 文本 |
| Secondary tabs | container、可选 badge、label、divider、active indicator | 二级分类；图标不在此变体解剖中，功能与 primary 相同 |

- 容器内容可分为 **fixed**（一次显示全部，适合快速切换）与 **scrollable**（放不下时使用，可容纳更多 tabs 和更长标题，最适合触控浏览）；这不是两套样式，行为与布局不同。
- 图标可帮助表达内容类型，应简单、可识别；**仅有图标时语义不清的风险更高**。同一组要么都用图标+文本，要么都不用，不能混用。
- Badge 可放 primary 或 secondary，用来提示该 tab 的更新；内容最多 **4 个字符（含 `+`）**。用户看过后应更新数值或移除 badge；大小 badge 均可用于 tabs。
- 颜色通过 token：primary 使用 `Primary`、`On surface variant`、`Outline variant` 等；secondary 使用 `On surface`、`On surface variant`、`Outline variant`、`Primary` 等，避免写死。
- M2→M3：颜色映射更新并支持动态色；图标与文字在容器内**垂直居中**。本快照原文**未列 M3 Expressive 专节或额外 tabs 变体**，不要自行补造 Expressive API。

## 解剖与规格

| 项目 | 明确值 |
| --- | --- |
| Container 高度（仅文字） | 47dp |
| Container 高度（图标 + 文字） | 63dp |
| 图标 | 24dp |
| Divider | 1dp，计入容器高度且位于容器内部 |
| Primary active indicator | 高 3dp；每侧内缩 2dp；最小长 24dp |
| Secondary active indicator | 高 2dp；同表列最小长 24dp |
| Active indicator shape | 表中记作 `3, 3, 0, 0`；原图注对 primary 称 fully rounded |
| 间距 | inline icon 与文本 8dp；inline 文本与 badge 4dp；stacked icon 上 badge 重叠 6dp |

- 容器承载一组选项卡，底部 divider 将其与下方内容分开；内容可以滚到容器下方。容器应占满窗口宽度。
- **Fixed**：各 tab 等宽、等分容器；compact 下最大宽度由最宽 tab 决定，整组使用 fluid margin，并对齐 body 的居中或 leading edge。
- **Scrollable**：tab 宽度由文本长度决定，第一个可见 tab 应从设备左侧偏移 **52dp**（Web 与移动端均如此），提示还有更多内容；不要给各 tab 加不一致的 padding。
- 标签只占一行；必要时可换到第二行并截断，scrollable 的较长标题可留空间。不要无故截断，也不要缩小字号硬塞。

## 状态与行为

- 默认继承 enabled，且一组中只有 **一个 active**；active 与 inactive 都可叠加 hover、focus、pressed。Active 由下划线指示器和文字/图标颜色变化共同标识。
- 触摸选中时 indicator 变为 active 并滑到正确位置；触摸有 ripple；点击 active 或 inactive 都应反馈并更新 active tab。
- **Fixed tabs**：点选单个 tab，或在内容区域左右滑动切换；若内容含地图、可滑动列表等横向手势控件要谨慎，避免手势冲突。
- **Scrollable tabs**：左右滑动整组浏览；可用方向键/Tab 在项间移动；点选或 `Space`/`Enter` 选择。不要做无限循环滚动，以免线性读屏用户被困。
- 内容纵向滚动时，tabs 可固定在顶部，或随内容滚出屏幕并在向上滚时返回。不要滚到 app bar **背后**；tabs 附着组件时应作为一个整体出现和移动。
- Secondary 的位置固定逻辑在 primary 下方；tab 改变的是下方内容区域，而不是把一组 peers 当成步骤条。

## 使用规则（Do / Don’t）

- **Do**：把同一主题下的相关内容归类，标签短而明确；每组 tabs 与上方标题有清晰关系，文本不足时可用具辨识度的图标辅助。
- **Do**：固定 tabs 在 compact 下尽量不超过 **4 个**；达到 **5 个及以上**会拥挤，应改 scrollable，或先重新组织内容。
- **Don’t**：不用 tabs 表达顺序步骤或线性阅读；不在一部分 tab 上放图标而另一部分不放；不混用不一致的 padding。
- **Don’t**：不无故截断长标签；scrollable 可用更长标题和更多 tabs，但宽度仍由文案定义，而非随意拉伸。
- **Don’t**：不要把 badges 当持久装饰；查看对应内容后要更新或消失，也不要超过 4 字符。

## 可访问性

- 辅助技术应能执行/导航到新目的地、从屏幕外的 tab 选择目的地，并在内容滚动后仍能访问主要操作。
- 触摸有 ripple；hover 显示状态，点击后 indicator 移动。`Tab`/方向键让焦点可见；在 tab menu 中可用 `Arrow` 或 `Tab` 移动，`Space`/`Enter` 只用于完成“激活当前目的地”，不应用来移动 tabs。
- 初始焦点落在第一个交互元素，指示器随之反馈选中；`Arrow` 可到下一个可用目的地并继续遍历菜单项。`Space`/`Enter` 激活当前焦点；仅图标时无障碍名称需说明意图，如摄像机图标可读作 “Video format media content”。
- 不要把低密度做成默认：默认 density 会缩小目标，可能低于 **48×48 CSS px** 最佳实践；若允许更高密度，应由用户主动选择，且用于恢复/调整的控件自身也至少 48×48 CSS px。
- Scrollable tabs 横向滚动是必要的无障碍例外：为完整标签留宽，不能以截断代替浏览；但仍禁止无限 loop。

## Web 实现提示

- **原文状态**：Web 通用 Tabs 列为 Available；本快照无 tabs 的 Expressive 条目或更新说明。官方 Material Web 库处于**维护模式**，且 **Expressive 尚未在官方 Web 实现**；若设计稿加入 expressive 外观，按本 Skill 的 tokens 自建并验证。
- 语义建议（非原文 API）：用 `role=tablist` 包一组 `role=tab`，每个 tab 用 `aria-selected`、`aria-controls` 指向内容，面板用 `role=tabpanel` 与 `hidden` 切换；标签优先用真实 `<button>`，不要用可点击 `div` 冒充。
- 键盘按原文落实 `Arrow` 移动焦点、`Space`/`Enter` 激活；建议采用 roving `tabindex`，只有 active/焦点 tab 进入顺序，`Tab` 从 active tab 进入对应面板。
- Fixed 用 grid/flex 等分；scrollable 用横向 overflow，保留首项 52dp 偏移、文本自然宽度和可见焦点。不要用自动轮播或循环滚动破坏线性键盘/读屏顺序。
- 仅图标的 tab 必须提供可理解的 accessible name；视觉 truncated 时可保留完整无障碍名称，但不要依赖 `title` 作为唯一标签。
