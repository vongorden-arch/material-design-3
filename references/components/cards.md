---
title: 卡片
source: ../../raw/official-en/components/cards.md
---
# 卡片

> 原文：[cards.md](../../raw/official-en/components/cards.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 卡片用于在**单一主题**上展示内容与操作，应便于扫读、快速找到相关信息或可操作项；文字与图片的摆放要清楚体现层级。
- 可作为进入更深层详情或导航的入口，例如音乐专辑、即将到来的旅行详情。
- 多张卡片可组成集合，以 grid、垂直 list 或 carousel 展示；默认共面（coplanar），静止时共享同一 elevation，被拿起或拖动时除外。
- **不要**在间距、标题或 divider 就能形成更简单层级时，把内容硬塞进卡片。compact 断点可考虑用 list 替代卡片，以更紧凑地展示图文，但须保留控件与操作。

## 变体与配置

| 变体 | 容器角色 | 特征 |
| --- | --- | --- |
| Elevated | `surface-container-low`、shadow 色 `shadow`、elevation `md.sys.elevation.level1` | 带投影，与背景的分离度高于 filled、低于 outlined |
| Filled | `surface-container-highest` | 与背景有细微区分，强调程度最低 |
| Outlined | `surface` + `outline variant` | 容器四周有描边边界，强调程度可高于其余两者 |

- 三者可读性与功能完全相同，**选型只看风格**。
- 相对 M2：新颜色映射并兼容动态色；默认 elevation 更低且**默认无阴影**；正式变体收敛为上述三种。
- 原文未列出 M3 Expressive 专项更新。
- 交互状态（各变体均列出）：Hovered、Focused、Pressed、Dragged、Disabled。

## 解剖与规格

- **容器是唯一必需元素**，尺寸由内容决定，elevation 由容器表达；其余元素均可选：图片/缩略图/视频、subhead、headline、supporting text、divider、按钮、icon button、选择控件（chips、sliders、checkboxes 等）、文本链接、overflow menu。
- 内容按块（content blocks）分组，可赋予不同视觉强调；icon button 可放在右上或右下角。
- 原文明确的布局数值：

| 属性 | 值 |
| --- | --- |
| 形状 | 12dp 圆角 |
| 左/右内边距 | 16dp |
| 卡片之间的间距 | 最大 8dp |
| 标签文字对齐 | Start-aligned |

- 具体颜色/排版 token 见原文交互式 token 表；此处不补推数值。

## 状态与行为

- **展开**：可用 container transform 揭示更多内容，仅留给值得表达（expressive）的 hero 时刻；不要在卡片内部滚动来展示信息。
- **导航**：可用 forward/backward 过渡模式在相邻层级页面间跳转；动效比 container transform 简单，适合常规导航。
- **Swipe**：一次只对一张卡、可在卡上任意位置执行；用于关闭卡片或改变状态（标记、归档）。卡片内**不应**含可滑动的图片轮播/分页，滑动也不应让局部脱离卡片。
- **Pick up & move**：用于移动和重排集合中的卡片；被拿起时 elevation 升高、出现在所有元素之前（app bar 与 navigation 除外），**不要**把其他元素顶开。
- **Scrolling**：移动端超过最大卡片高度的内容被截断、不内部滚动，可增高卡片展开；卡片可超出屏幕高度，此时在屏幕内滚动。**桌面端**内容可在卡片内部展开并滚动。
- 直接可操作的卡片有 hover 态与点击 ripple；非可操作卡片没有 hover 态、不产生 ripple。

## 使用规则（Do / Don’t）

- 直接可操作卡片**不应**再放按钮/链接；非可操作卡片只承载操作元素——避免可操作元素嵌套堆叠。
- 文字或图标尽量不叠在图片上；必须叠放时保证对比度，必要时加半透明 scrim 或包围形状（bounding shape）。
- Divider：可展开内容用全宽 divider；同一卡片内区分相关内容用 inset divider。
- 卡片集合的筛选/排序选项应放在集合**外部**；可筛选时筛选必须作用于集合内每一张卡。
- 大屏：随断点调整位置与对齐，遵循 ergonomics；用多列、横向行或 carousel 组织相关卡片，避免元素横跨整屏；compact 可换 list。
- 卡片内操作区可含多个操作区（按钮、链接、控件），但不要与整卡操作叠加。

## 可访问性

- **键盘**：`Tab` 在可操作元素间移动——直接可操作卡片落到下一张卡容器；非可操作卡片则落到卡内下一个可操作元素。`Space`/`Enter` 确认主操作或打开次级动作（如 menu）；菜单内用方向键移动、`Space`/`Enter` 选择、`Tab` 退出。
- **焦点**：直接可操作的卡片本身是 tab stop；非可操作卡片本身不是 tab stop，但其中每个可操作元素都必须是，且在焦点离开本卡前依次全部经过。所有交互元素都需可见 focus indicator。
- **屏幕阅读器**：导航到卡片时朗读其信息性内容；纯装饰图片对屏幕阅读器隐藏；所有可操作元素须同时获得屏幕阅读器与键盘焦点。
- **角色**：直接可操作卡片按用途设为 `button` 或 `link`；非可操作卡片纯为容器，无需角色。
- **替代输入**：拖动、滑动交互必须提供单指针替代，如点击/长按打开菜单来重排或删除；拖动状态下不建议把菜单压在卡片上，若必须则确保交互可完成。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Unavailable**；官方 Material Web 库整体处于维护模式，且 M3 Expressive 尚未在官方 Web 实现。如需跨端一致请按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：非可操作卡片用普通 `<article>`/`<li>`；整卡可点用 `<a href>`（导航）或 `<button>`（动作），**不要**在 `<button>` 内再嵌按钮/链接。若整卡可点但视觉复杂，可保留一个真实链接作为主操作并用伪元素扩展点击热区。
- 卡的标题按层级用 `<h2>`–`<h4>`；图片 `alt=""` 仅用于装饰，信息图给描述；overflow menu 按钮需 `aria-haspopup="menu"`、`aria-expanded`，菜单项用 `role="menuitem"`。
- 不重新造 ripple：用 `:hover`、`:focus-visible`、`:active` 状态层叠加；禁用态用 `aria-disabled="true"` 并阻止操作而非只调透明度。
- 滑动删除必须有菜单/按钮替代，不要只依赖手势；键盘顺序遵循 DOM 顺序，即视觉上的标题→图片→正文→主按钮→次按钮。
