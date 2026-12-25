---
title: 工具栏（Toolbars）
source: ../../raw/official-en/components/toolbars.md
---
# 工具栏（Toolbars）

> 原文：[toolbars.md](../../raw/official-en/components/toolbars.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Toolbar 承载与**当前页面相关的动作**，可作为一排放 buttons、icon buttons、images、text fields 或自定义控件的灵活槽位（slots），并能随窗口增大展示更多动作。
- **Docked toolbar** 横跨窗口全宽，放跨多个页面保持不变的全局动作；**Floating toolbar** 浮在正文之上，放只与当前正文/页面相关的 contextual actions。需要强调某个动作时可用 vibrant 而非新增按钮。
- **Bottom app bar 已不再推荐**，其角色由更矮、更灵活的 docked toolbar 接替；floating toolbar 是 Expressive 新变体，为更多动作、更多摆位和更大灵活性而设。
- toolbar 与 navigation bar 都常驻底部，**不能同时显示**：主导航页面用 navigation bar，有上下文动作的后续页面用 toolbar。不要在同一视图叠加两套导航控制。
- 动作放不下时收进菜单/overflow menu；不要硬塞到拥挤。多个无关动作、短文本编辑场景才更可能选 button group；主操作更单一且需浮于内容上时用 FAB。

## 变体与配置

| 维度 | Docked toolbar | Floating toolbar |
| --- | --- | --- |
| 位置 | 仅底部，全宽，贴底 | 浮于正文，可水平或垂直，可离边留白 |
| 典型用途 | 跨页一致的全局控制 | 当前页/正文的上下文控制，也可做页内二级导航 |
| 形状 | 默认方角、全宽，仿佛固定底座 | 容器全圆角；方角 icon button 与之冲突 |
| 布局配置 | 无 orientation 配置 | Horizontal（默认）、Vertical |
| Color | Standard（默认）、Vibrant | Standard（默认）、Vibrant |
| FAB 搭配 | 基线 bottom app bar 支持容器内 FAB；Expressive docked 可在容器内嵌主操作 | 可与 FAB 并排，为最高优先级动作提供强调；Compose 完整支持，其他平台需分开组合 |
| M3 状态 | Expressive 新增，替代 bottom app bar | Expressive 新增，M3 无 |

**Color**：Standard 是低强调方案，让注意力留在正文；Vibrant 是高强调方案，用于突出控件或表示页面行为临时变化（如进入编辑模式）。Standard 浮动栏容器用 `surface container`；Vibrant 用 `primary container`；对应 icon、filled、tonal、standard 控件各有配套角色。可试验其他角色，但需保持层级清楚。

## 解剖与规格

- **Container + Placed components**。Toolbar 本身不响应交互，所有点击、焦点与状态属于内部控件。图标按钮默认形成均匀层级，混入单个 filled icon button 或配 FAB 可强调一个动作。
- 默认所有 toolbar：高 **64dp**、内容垂直居中、项目间等距、外部最小 padding **16dp**。Docked 默认项目间 **32dp**，但只要求 leading/trailing 至少 16dp，内部排布可自定义；紧凑/大屏的 padding 可调。
- Docked toolbar 应占 **100%** 屏宽；所有内部元素最小目标 **48×48dp**。不要把元素堆到令人不知所措，也不要在紧凑断点缩到无法使用。
- Floating toolbar 水平摆放时距窗口边缘至少 **16dp**；垂直摆放时至少 **24dp**。容器只需包住所需 items，接近 margin 上限就收进 trailing overflow；不能超出窗口或窗格边缘。
- Floating 默认有 elevation；下方内容本身视觉区分明显时可去掉。Docked 不用圆角以免暗示可展开，但原文在 web/大屏允许例外地使用圆角并配合 dividers 组织大量项目，仅在垂直空间紧张时减小高度、使用 XS icon buttons。
- XR 另有 **toolbar orbiter**：与 floating toolbar 接近，可水平/垂直，仅 full space 使用；padding **12dp**，相对 spatial panel 推荐 offset **20dp** 或 inset **12dp**，不能以超过 12dp 的 inset 覆盖面板内容。常规 toolbar 的具体颜色/尺寸 token 见 `raw/source/dsdb`。

## 状态与行为

- 容器默认无 hover/pressed；内部按钮按自身规范显示状态层。触摸/点击 icon button 出现 ripple；鼠标 hover 给出可交互提示，点击（含当前非激活态）有 ripple。键盘焦点显示 focus indicator。
- **滚动**：docked 可常驻或滚出屏；floating 可常驻、滚出屏，或在滚动时收成一个高强调动作（Compose 可收成 FAB 或 key action）。不要一边收缩成单动作一边滚出屏，两种动画二选一。
- **强调**：一次只强调一个动作，用不同 icon button color style、单个动作的主/次色、wide/narrow 尺寸或 FAB；不要一个 filled action 再加一个同样抢眼的 FAB。Docked 可以使用 square icon button，floating 不可。
- **定位**：docked 只在底部，不能与其他底部元素（如 navigation bar）并用。Floating horizontal 可用在 compact；vertical 在大断点更合适，应放 navigation rail 对侧；同时显示两者时 navigation rail 用居中配置。Vertical toolbar 在 compact 通常不推荐，只适合简单页面或控件很少时。
- **RTL**：镜像需要方向的图标与文字；动作顺序有意义时整体反转，使“下一项”仍位于 trailing 边。

## 使用规则（Do / Don’t）

- **Do**：用 docked 放跨页全局操作，用 floating 放当前页上下文操作；在 compact 只用一个 toolbar 容纳所有动作；大屏才可按用途拆成多个 floating toolbar（如 undo/redo 一组、绘图工具一组）并保持风格有区分。
- **Do**：默认保留 16dp 外距、48dp 目标；内容超出时把 trailing 动作收进 overflow，并随断点展开；用至多一个 primary/filled 动作引路。
- **Don’t**：不要让 toolbar 与 navigation bar 同时出现；不要在 floating toolbar 用方角 filled icon button；不要混用太多不同控制设计；不要无节制增加控件或重复主强调。
- **Don’t**：不要给默认 docked container 加圆角；不要让 floating toolbar 越出窗口或留出与内容不匹配的多余 padding；不要在 compact 并排多个 toolbar；vertical 不要用 wide icon button。

## 可访问性

- 所有 toolbar 内的可交互元素最小目标 **48×48dp**；不通过压缩目标来塞入更多动作。滚动/折叠后原先可见的控制仍须可达，不能因折叠丢失功能。
- 初始焦点落在第一个可交互元素；`Tab` 或方向键在控件间移动；`Space` 或 `Enter` 激活当前获得焦点的元素。每个动作遵循各自按钮、icon button 或 text field 的可访问性规则。
- 可访问名称说明动作而不是形状或图标名；有 tooltip 时内容一致。支持读屏完成导航、选择菜单目的地、激活返回按钮，并保持对 toolbar 控件的访问。
- **Web 语义**：toolbar 容器应使用 `role="toolbar"`（原文明确要求）；移动端可是普通容器。容器不抢焦点，初始焦点由第一个 action 接收；确保 hover/focus/ripple 对触屏、鼠标、键盘都可见。

## Web 实现提示

- 原文实现状态：**Web — Unavailable**，也没有 Web: Expressive 实现；Android Views（Expressive docked/floating）、Compose 的 docked/Floating toolbar 与 bottom app bar、Flutter bottom app bar、Figma 才有对应资源。官方 Material Web 库处于维护模式，需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：容器用 `<div role="toolbar" aria-label="Formatting" aria-orientation="horizontal|vertical">`，内部真实 `<button>`；实现 roving `tabindex`，仅当前项 `tabindex="0"`，方向键移动并支持 Tab 离开，匹配原文“Tab 或方向键”的导航目标。
- 过渡标签不要替代可访问标签；纯图标按钮用 `aria-label` 写动作（如 Undo），tooltip 用 `aria-describedby`。overflow 触发器应有 `aria-haspopup="menu"`、`aria-expanded` 并暴露被收起到的动作。
- 用 CSS `gap`、inline padding、固定 min-height 64px 与 48px 命中区落实规格；floating 用圆角容器与 elevation token，docked 用 square 全宽 flex。移动端小宽度只保留一个 toolbar，避免绝对定位叠到 navigation bar。
- XR orbiter 不属于普通 Web toolbar 的响应式分支；若需要 XR 行为，按平台 XR 文档与专门组件处理，不要用 CSS 3D 宣称实现 Material XR。
