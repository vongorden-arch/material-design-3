---
title: 应用栏（App bars）
source: ../../raw/official-en/components/app-bars.md
---
# 应用栏（App bars）

> 原文：[app-bars.md](../../raw/official-en/components/app-bars.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- App bar 位于页面顶部，用 **headline、页面导航和 1–2 个必要动作**描述当前页面；原名 top app bar，M3 Expressive 起更名为 app bar。可显示 logo/图像、subtitle，并含一个高强调的 trailing filled icon button。
- 页面动作很多时不要把它们全塞进 app bar，改用 toolbar。App bar 的主操作应能改变或退出整个页面（Send、Save、Edit）；只保留一个动作，最多两个，尽量避免在此放 overflow menu。
- 四种推荐变体：**Search app bar** 用于搜索是产品关键的首页，点击应打开 search view；**Small** 用于密集布局或已滚动的页面；**Medium flexible** 显示较大 headline，滚动时可收成 small；**Large flexible** 用于强调页面大标题。
- 旧 **Medium**、**Large** 已不再推荐，分别改用 medium flexible、large flexible；旧 center-aligned 并入 small，用居中文字配置实现。需要多动作、底部上下文控制时找 toolbar；需要单一悬浮主操作时找 FAB。

## 变体与配置

| Variant | M3 | M3 Expressive | 特征/适用 |
| --- | --- | --- | --- |
| Search app bar | — | Available（Expressive 新增） | 用搜索框取代标题；支持搜索框内/外 icon、居中文字，点开 search view |
| Small | Available | Available，新增 subtitle、居中文字、图像与 filled button 等灵活元素 | 最紧凑，适合 dense layout 或滚动后 |
| Medium flexible | — | Available（新增） | 较大标题，可折叠为 small；可 subtitle、两行标题 |
| Large flexible | — | Available，新增 | 用大标题强调页面；同具更灵活的图文与按钮布局 |
| Medium / Large baseline | Available | **Not recommended** | 分别由 medium/large flexible 取代；视觉相近但旧版无多行等新能力 |

- Text alignment：Leading edge（默认）、Centered；所有带 label 的文本（含 supporting text）可选前缘或居中，居中配置合并了旧 center-aligned。
- App bar 在顶部占据整宽；M2 用 shadow 抬高，M3 滚动时改用填充色与内容分隔，无 drop shadow。默认高度比 M2 低，标题字号更大。
- Typography（原文明确）：Search 的 headline 为 **Body large**；Small **Title large**；Medium flexible **Headline medium**；Large flexible **Display small**。Subtitle：Small **Label medium**，Medium flexible **Label large**，Large flexible **Title medium**。

## 解剖与规格

- 标准解剖：**Container、Leading button、Headline、Subtitle（可选）、Trailing icons**。Container 固定方形角并横跨整个窗口，不更改其位置、形状、默认高度或自行缩短。
- Leading button 用于导航：menu icon 打开模态展开的 navigation rail，back arrow 返回上一屏；logo/图像可放前缘，Small 中可完全代替文字，其余变体中位于文字上方，图像须高质量且不妨碍功能。
- Headline 说明当前页面、分区或产品，保持简短；Medium/Large flexible 可换行，**最多两行**，不得截断；Small 不可换行。Subtitle 补充上下文，可随 headline 前对齐或居中。
- Trailing 最多两个 icon button，靠尾对齐，常用动作更靠前（LTR 即更靠左）；优先 filled icon，未选中的 toggle 可用 outlined。把一个 icon 改成 filled/tonal 以突出重点时，只允许一个。
- **Search app bar**：内部为搜索字段，占位文字必须包含 **Search**（可为 Search、Search inbox、Search Photos 等）。搜索容器默认 `surface container`、label 用 `on surface variant`；深色背景可改 `surface bright`，自定义颜色时文字与容器至少 **3:1** 对比。
- Search app bar 可带 logo（装饰、回首页或刷新，但不要用于打开 expanded rail）；移动端在头像之外最多两个 trailing icons，可在搜索框内外；大屏最多四个 trailing icons。超过就放进 toolbar。
- 原文未在正文给出各 app bar 的固定高度、图标尺寸或内 padding 数值（测量图未转成文字表）；交互式 token 表见 `raw/source/dsdb`。唯一的 width 约束：搜索容器填满 leading 与 trailing 元素间 **100%** 空间，直到达到 **312dp**；之后只按该空间的 **50%** 继续增长。
- App bar 默认会随容器变化重新分配宽度并始终占窗口 **100%**；变窄时尾端动作可折叠进 overflow，变大再展开。

## 状态与行为

- 初始容器与页面背景同色；滚动后容器填充为 `surface container`，用颜色区分而非阴影。滚动时可让 app bar 常驻，也可隐藏后重现；若要更突出正文，可滚动时把容器设透明并让带填充容器的 icon buttons 浮在内容上，返回按钮等可用 narrow-width icon button。
- Medium flexible、Large flexible 滚动后可压缩变形为 Small，并保持 small 直到滚回顶部；不要把任何 app bar 变成 Search app bar。选中 search bar 才打开 search view。
- 动作适配：窗口缩小时尾端 actions 可收进 overflow，放大再现；不要把“更多”入口用尾端按钮打开菜单来代替 toolbar。
- **RTL**：容器按 leading/trailing 自动镜像；图标、文字以及需要顺序的布局都随之镜像。
- 子控件（导航、icon button、搜索框）独立承担 hover/focus/pressed、ripple 与焦点环；app bar 自身没有 “disabled” 整体状态。内容滚动后仍须保持导航与关键动作可达。
- **XR（原文独立节）**：XR app bar orbiter 形态接近 small，可 left/center aligned；仅 full space 使用，home space 仍用普通 2D 平面 app bar。通常只保留一个并放 global context（居中锚定 app 顶部），local context 时锚定受控 spatial panel 顶部且仅放只影响该 panel 的动作；与 spatial panel 至少留 **20dp margin**，不重叠；宽度不超出相邻 panel 且保持在人视野内。

## 使用规则（Do / Don’t）

- **Do**：优先一个核心动作（必要时两个）；用 filled/tonal 且可考虑 wide icon button 突出唯一主操作；长标题换到 medium/large flexible 并最多两行；把额外动作放 toolbar。
- **Do**：滚动时加表面填充或透明浮起 filled icon buttons 以保证辨认；Search app bar 把最常用 trailing icon 放前面；变窄时将尾部动作收进 overflow。
- **Don’t**：不要同时放多个 filled/tonal 按钮；不要在 app bar 中放超过两个动作或把 overflow 当默认动作中心；移动 Search app bar 不要超过“two trailing icons + avatar”，也不要三个 icon 加头像。
- **Don’t**：不要缩短默认高度、改圆角、改变容器位置、改变 headline/subtitle 默认字号；不要截断标题；Small 不要换行；不要用 logo 打开 expanded navigation rail。
- **Don’t**：不要给多个 trailing icons 使用强调样式；不要把普通 app bar 改造成搜索栏，需要搜索入口时选 Search app bar。

## 可访问性

- **初始焦点**：落在 leading button（app bar 的首个交互元素）；`Tab` 依次移到下一个交互元素，`Space` 或 `Enter` 激活当前元素。焦点到按钮时显示明确 focus indicator；触屏点击有 ripple，鼠标 hover 有状态提示。
- **读屏**：headline 的可访问标签与可见标题内容一致，必要时补充页面上下文；其角色为 **Title**，屏幕阅读器读 UI 文本后会读角色。图标按钮角色为 **Button**，名称说明动作（如 **View on map、Save**），而非图标外观。
- **搜索对比**：Search app bar 搜索文字/标签与容器至少 **3:1**；默认 `on surface variant` on `surface container`，深色背景可用 `surface bright`，但必须验证对比。
- **滚动/折叠**：即使内容滚动、app bar 隐藏或尾部动作进入 overflow，也必须保持对关键动作的访问；不要只靠自动隐藏把唯一入口移除出焦点顺序。
- **动画与状态**：支持读屏理解当前页面、执行动作或导航、在滚动时仍到达操作；hover/focus/ripple 提供非颜色单一反馈，键盘与切换控制都可用。

## Web 实现提示

- 原文实现状态：**Web — Unavailable，Web Expressive — Unavailable**；Android Views、Compose 与 Flutter 有实现。官方 Material Web 库处于维护模式，M3 Expressive 的 search app bar 与 flexible 变体未在官方 Web 实现；需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：整页顶栏可用 `<header>` 包住标题与导航；标题按页面层级用 `<h1>`（或合适级别），让辅助技术自然读到标题。动作与导航按钮用原生 `<button>` 并提供 `aria-label="Save"` / `aria-label="Back"`，不要依赖 `title`。
- Search app bar 用 `<button>` 或 `<a>` 打开 search view，不要伪装成输入框却不可编辑；若确是输入，提供真实 `<input type="search">` 与可见/可读标签，并保留 “Search” 关键词。不要把空可编辑外观的元素设成可聚焦。
- 用 CSS sticky/fixed 实现滚动表面色变化、透明与压缩；按容器查询或 `ResizeObserver` 把纯展示用尾部动作收进带 `aria-expanded` 的菜单，不要移除仍可键盘到达的唯一动作。用逻辑属性支持 RTL。滚动变形不改变 DOM 顺序与焦点归属。
