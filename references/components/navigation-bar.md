---
title: 底部导航栏（Navigation bar）
source: ../../raw/official-en/components/navigation-bar.md
---
# 底部导航栏（Navigation bar）
> 原文：[官方英文快照 · Navigation bar](../../raw/official-en/components/navigation-bar.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Navigation bar 固定在窗口底部，为 **3–5 个同等重要的顶层目的地**提供持续访问；每个目的地都有图标与文字，**始终有一个 active**。
- 仅用于 **compact 与 medium** 断点（手机、平板等较小设备），不为桌面布局设计。目的地是产品主页面；不要拿它访问“查看一封邮件”这类单一任务。
- **Compact**：用 navigation bar，或 modal navigation rail；bar 内用 vertical items。**Medium**：可选用 bar 或 navigation rail，依据横向还是纵向空间更宝贵来定；选 bar 时用 horizontal items。
- **Expanded / extra-large**：改用 navigation rail，不用 navigation bar。不要同时出现 rail 和 bar；全产品只保留一个 primary navigation。
- **少于 3 个**目的地：不要用 bar，改用 tabs。**多于 5 个**：不要硬塞；可考虑页面内 tabs，或通过 menu icon 打开 modal expanded navigation rail。
- 区别于 tabs：bar 用于不同顶层页面；tabs 用于同一页面内的相关内容。目的地在各屏幕保持固定、顺序不变，不要滚动目的地或改位置。

## 变体与配置

| 类别 | Baseline / 旧称 | M3 Expressive（推荐） |
| --- | --- | --- |
| 名称 | Bottom navigation 在 M3 已更名 navigation bar | 新增 **flexible navigation bar** |
| 高度 | 旧的 baseline 较高 | flexible 更矮 |
| 布局 | vertical items | vertical（compact）或 horizontal（medium） |
| 推荐度 | Baseline bar 不再推荐 | 新设计使用 flexible，替换 baseline |

- Expressive 更新在 **2025-05**：active label 颜色由 `on-surface-variant` 改为 `secondary`；flexible 支持 medium 窗口的横向导航项。
- Vertical item：图标在上，文字与指示器在下，最适合 compact；宽度动态变化以**等分**容器。Horizontal item：图标与文字并排、一起放在 indicator 内，固定宽度，最适合 medium。
- 中大型窗口的 horizontal items 保持居中，目的地间距/宽度不变；有额外空间时加在 bar 两端，仅 padding 随断点变化。
- 颜色用 `Surface container`、`Secondary`、`Secondary container`、`On-secondary container`、`On-surface variant` 等 token（badge 另见 badge specs）。M3 无投影，靠 surface 色与内容分层。
- 可选 small badge、large badge 与 large badge label，位于目标图标的右上角；horizontal 与 vertical 都重叠在图标上，不用改变布局逻辑。

## 解剖与规格

- 解剖：container、icon、label text、active indicator、可选 small badge、可选 large badge、large badge label。Container 全窗宽、带色填充，与其他内容区隔。
- **原文正文未单列 bar 高度、item 圆角/宽度等固定 dp 数值**；尺寸、边距和形状见交互式 token 表。Flexible 只明确比 baseline 更矮，horizontal item 为固定宽度。
- Bar 始终占窗口宽度 **100%**，位于底部；vertical items 动态等分，horizontal items 居中并保留外边距。FAB 放 bar **上方且右对齐**，不能压住 bar。
- 状态层明确值：enabled；hovered **8%**；focused **10%**；pressed **10%**。选中时图标变 filled，active indicator 从图标中心扩展。
- Label 每个目的地都必须有，通常 **1–2 个词**；active 用 bold label + filled icon，inactive 用 medium label + outlined icon。图标无 filled 版时，active 用 **semibold** 或更粗更重的版本。
- Active/inactive 图标与容器的对比度均至少 **3:1**；badge、indicator 用各自 token，勿以低对比多色替代状态。

## 状态与行为

- 点选或键盘激活某目的地会导航到该屏幕，采用 **top level transition**；图标 outlined→filled、变色，indicator 在选中/点击处出现或从中心扩展。Hover 时 indicator 以缩小状态作为可交互提示。
- Indicator 切换动画只在一个轴上，暗示所有目的地处在同一平面；只有当前页可有 indicator，不能多个同时 active。
- 切换目的地可选择两种状态策略：**preserve state** 回到该目的地之前的滚动位置、当前 tab、in-line search 状态；或 **reset state** 清空这些交互。频繁跨区切换的产品更适合保留。
- 再次点击当前 active 目的地，应把页面滚动位置重置到顶部。**不支持左右滑动切换目的地**；滑动留给 carousel、归档列表项等相关内容/动作。
- 页面向下滚可让 bar 隐藏、向上滚再出现；不要遮挡/裁切得到处无法返回。检测到 **screen reader active** 时，不要因滚动隐藏 bar。
- Bar 可被 dialog、bottom sheet、navigation drawer、软键盘等临时覆盖，以完成当前流程；但任何屏幕都不能永久遮挡它。

## 使用规则（Do / Don’t）

- **Do**：用于 3–5 个主要且等重要的页面；保持图标语义贴合页面、filled/outlined 成对使用，标签简短清楚。
- **Do**：compact 用 vertical，medium 用 horizontal；medium 若纵向空间更关键可选 rail。内容适配由 bar 变为 rail，而非在桌面横向拉长 bar。
- **Do**：把 FAB 放在 bar 右上方；允许 dialog、sheet、键盘、drawer 临时盖住它。
- **Don’t**：不要少于 3 项（改用 tabs）、多于 5 项（改 tabs 或 modal expanded rail）、或删掉所有文字标签。
- **Don’t**：不要用 7 个目的地硬塞 compact；不要让 horizontal items 在 compact 溢出；不要滚动或重排 destinations。
- **Don’t**：不要用多个低对比/多色方案，导致难以分辨 active；不要省略/截断 label，或把长文案缩到很小的字号。
- **Don’t**：不要用 swipe 作为 bar 的切换手势，不要把 bar 作桌面导航；不要用 outline icon 表示选中。

## 可访问性

- 辅助技术需能在目的地间移动、从集合中选中一个，并获得匹配输入方式的反馈；触摸有 ripple，hover 有缩小 indicator，选中图标变 filled、颜色改变。
- 初始焦点直接落在**第一个 navigation item**；`Tab` 在导航项之间移动，`Space`/`Enter` 选择当前项。不要要求用户靠记忆或仅靠颜色辨状态。
- 无障碍名称通常等于目的地名称，并吸收相邻可见文字；当文字含混时写得更具体，例如可见 **Library** 可标为 **Music library**。
- Android Views（MDC-Android）存在限制：不能设置更具描述性的无障碍名称，且 role 不会被播报；实现时要把这个平台差异纳入测试。
- Active/inactive icon 对容器至少 **3:1**；默认用 token 色。选中用 filled + bold label，未选用 outlined + medium label，无 filled 时用更重字重。
- **文字缩放**：用户放大字体时，bar 应纵向增高以容纳 label，同时保留默认 padding；允许缩放后的 label 在项内换行。字号 **最高 2×** 时必须完整可见，超过 2× 才可截断。默认字号下不要 wrap/truncate，也不要缩小字号来适配。

## Web 实现提示

- **原文状态**：Web 通用版与 Web Expressive **均为 Unavailable**；Android Views/Compose 有 Expressive，Web 没有。官方 Material Web 库处于**维护模式**，且 **Expressive 尚未在官方 Web 实现**；本组件只能按本 Skill 的 tokens 自建。
- 语义建议（非原文 API）：用 `<nav aria-label="主导航">` 包 `<ul>` 与链接/按钮；当前目的地在链接上用 `aria-current="page"`，仅视觉加 active 不够。图标可标 `aria-hidden="true"`，名称由可见 label 提供。
- 自建 responsive：compact 用纵向 CSS 布局，medium 切换为横向居中布局，expanded 起切换/改用 rail；目的地的顺序与宽度规则按上表落实，别用横向滚动解决超量。
- 键盘保持原生链接/按钮语义即可获得 `Tab`、`Enter`；若自建 `Space` 行为，需阻止页面滚动并仅激活焦点项。滚动隐藏时监听读屏/减少动态等偏好，不要模仿“无限隐藏”。
- 视觉自建时实装 active pill、filled/semibold 图标、仅一轴扩展动画与 3:1 对比；文本放大到 2× 时验证 bar 自动增高而非裁掉 label。
