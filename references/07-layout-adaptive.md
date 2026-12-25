# 布局与自适应：Breakpoints、Scaffold 与 Canonical layouts

> 原文入口：[`foundations/layout/breakpoints.md`](../raw/official-en/foundations/layout/breakpoints.md)、[`layout-overview.md`](../raw/official-en/foundations/layout/layout-overview.md)、[`scaffold.md`](../raw/official-en/foundations/layout/scaffold.md)、[`grids-spacing.md`](../raw/official-en/foundations/layout/grids-spacing.md)、[`canonical-examples.md`](../raw/official-en/foundations/layout/canonical-examples.md)、[`bidirectionality-rtl.md`](../raw/official-en/foundations/layout/bidirectionality-rtl.md)。  
> 2026 更新：官方把 **window size class** 重命名为 **breakpoints**；旧文档中两种说法同义。

## 1. 五档断点（按可用窗口宽度，不是设备型号）

| 断点 | 宽度范围（dp/CSS px） | 典型设备 | 推荐 pane 数 | 导航 |
| --- | --- | --- | --- | --- |
| **Compact** | `<600` | 手机竖屏 | 1 | Navigation bar 或 modal expanded navigation rail |
| **Medium** | `600–839` | 平板竖屏、展开折叠屏竖屏 | 1（推荐）或 2（低密度） | 单栏：navigation rail；双栏：navigation bar；或 modal expanded rail |
| **Expanded** | `840–1199` | 手机横屏、平板横屏、桌面小窗 | 1 或 2（推荐） | Collapsed 或 expanded navigation rail（standard 或 modal） |
| **Large** | `1200–1599` | 桌面/笔电 | 1 或 2（推荐） | Collapsed/expanded navigation rail |
| **Extra-large** | `≥1600` | 大显示器/超宽 | 2（推荐），可 1 或 3 | Expanded rail；可加 standard side sheet 作为第三 pane |

- 宽度是**窗口**的可用宽度，随多窗口、旋转、折叠状态变化；不能用 `screen.width` 或 user-agent 判断一次就写死。
- 大屏不是把小屏等比放大：依次问 **Reveal（显露什么）/ Divide（如何分栏）/ Resize（什么变大）/ Reposition（锚点变哪里）/ Swap（换成什么相似组件）**。

## 2. Layout scaffold：Bars → Rails → Panes

### Bars

- 包围屏幕边缘，容纳 app bar、navigation bar 等；可以跨一个 pane 或整窗。
- Navigation bar 用于 compact/medium，承载 **3–5** 个同等重要的主目的地；label 持续可见，目的地不要随页面变化。
- App bar 描述当前页面，保留 1–2 个主要动作；**页面级 actions 更多时用 toolbar**，不要把所有按钮塞进 app bar。app bar 与 toolbar 的职责不同。

### Rails

- 位于 panes 周围的 perimeter 区域，容纳 navigation rail、toolbar、chat input、FAB 等主要控件。
- 小屏只有 top/bottom rail 区域；大屏增加左右 side rail。leading side 常放 navigation rail；trailing side 可放支持/操作面板。
- Navigation rail 用于 medium 及以上，承载 **3–7** 个目的地 + 可选 FAB；位置在各屏幕保持一致，RTL 自动镜像到右侧。

### Panes

- 所有内容必须在 pane 内；一屏 1–3 个可见 pane，至少一个 flexible pane。
- **固定 + 弹性**：expanded 的固定 pane 默认 **360dp**；large/extra-large 默认 **412dp**；另一 pane 占据剩余。固定 pane 可折叠/展开（拖拽 handle）。
- **Split pane**：两个 flexible pane，spacer 视觉居中；有 rail/drawer 时只压缩其中一个 pane，另一个保持窗口的约 50%。
- **三 pane**：extra-large 允许 standard side sheet 作为第三 pane；不要超过 3 个。
- Pane 形态：co-planar（并排）、floating（浮于主内容上方，默认带可选 scrim；临时任务保持 floating）、docked（贴边停靠如 bottom sheet）。
- 拖拽调整：支持持久化宽度偏好的布局记住用户折叠/宽度；supporting pane 这类不常调整的可用临时调整，重开回到默认。
- 模态 floating pane 焦点进入并在关闭后返回；非模态 pane 需可自由进出、阅读顺序合理。

### Margins & spacing

| 断点 | 窗口左右 margin | Pane 间 spacer |
| --- | ---: | ---: |
| Compact | 16dp | — |
| Medium | 24dp | 24dp |
| Expanded | 24dp | 24dp |
| Large | 24dp | 24dp |
| Extra-large | 24dp | 24dp |

- 内容 padding 按 4dp 增量；官方 spacing 系统基准 `space100 = 8dp`（详见间距文档）。
- 文本行宽控制在约 **40–60 字符**；宽屏用 `max-width: 60–65ch` 或分栏，不要正文铺满 1600px。

## 3. 三种 Canonical layout

### 3.1 Feed

- 用于可滚动、同质或半同质的内容流（新闻、社交、媒体发现）。
- Compact：单列纵向卡片，每项撑满 pane 宽。
- Medium：可开始多列/不同宽度卡片；Expanded+：通常增加列数或使用更复杂 grid。具体列数取决于内容密度，不照搬固定 12 栏。
- 用统一间距/对齐建立节奏；不要让不同卡片宽度导致扫描路径混乱。

### 3.2 List-detail

| 断点 | 可见 pane |
| --- | --- |
| Compact | 1：列表；点击后进入详情（返回按钮出现） |
| Medium | 1（推荐）或 2（低信息密度/浏览集合）；双栏时用 navigation bar 或 modal rail 以腾出宽度 |
| Expanded+ | 2：列表 + 详情并排 |

- 两栏时：选中态只在列表项；未选中时详情 pane 显示占位而非空白/自动选第一项（除非产品需要）。
- 单→双栏：已选中的项详情同时可见。双→单栏：通常展示当前详情，带返回按钮；返回时回到列表并保持之前状态。
- 切换/返回应保留滚动位置、筛选、选中项和输入状态，避免用户丢失上下文。

### 3.3 Supporting pane

- 次要内容只在关联主要 content 时有意义（评论、属性、预览、辅助工具）。
- Compact/Medium：supporting pane 位于 focus pane **下方**（可折叠/转为 bottom sheet）；Expanded：在 leading/trailing 侧，固定宽度约 **360dp**；其占主内容约 2/3，剩余为支持区。
- 大屏也可改为 docked/floating，保持与触发它的内容邻近。

## 4. 自适应策略

1. **Show/hide**：空间变化时 pane 出现/隐藏，例如列表详情从并排变单栏。
2. **Levitate**：docked bottom sheet 在更大断点变为 floating 或 co-planar；floating 是默认，大屏考虑 co-planar。
3. **Reflow**：无空间时横向排列变纵向；supporting pane 可从侧边移到底部。
4. **Swap**：nav bar ↔ rail，FAB ↔ extended FAB，dialog ↔ bottom sheet 等按断点/可用空间替换，而非简单缩放。

## 5. 密度与可达性

- 高密度适合表格、长列表、对比信息；增加信息量通常通过减少垂直 padding/高度（如 -4dp）。
- **不要按断点自动增密** 除非用户主动切换密度；桌面用户偏好密度不代表移动用户也如此。
- 无论如何增密，交互目标不得小于 **48×48dp**；不要把组件视觉缩小等同于可点区域缩小。
- dp 定义：160dpi 屏上 1dp=1px；`dp = px * 160 / dpi`；Web 中 1 CSS px 大致按 1dp 使用。

## 6. RTL 与双向布局

- `dir="rtl"` 时布局镜像：导航、文本起始边、leading/trailing 图标、返回方向、关闭/菜单定位等翻转。
- 用逻辑 CSS 属性：`margin-inline-start/end`、`padding-inline`、`inset-inline-start/end`、`border-start-start-radius` 等；不要写死 left/right。
- 镜像方向性图标（例如箭头、发送、返回、列表缩进）；**不要镜像**时钟、媒体播放（视平台约定）、数字、图标中的文字/品牌 mark。
- 时间线/进度条方向、表单对齐、动画平移方向需按书写方向调整；测试真正的 RTL 语言（阿拉伯语/希伯来语），不要仅翻转 CSS。
- 数字/电话/代码保持 LTR 段；用 `<bdi>` 或 `unicode-bidi: isolate` 防止双向文本串位。

## 7. Web 实现建议

- 布局用 CSS Grid + `minmax(0, 1fr)`；断点用 `@media (min-width:600px/840px/1200px/1600px)` 或更好用组件级 **container queries** 做自适应 pane。
- 先移动布局语义顺序（DOM 顺序）正确，再用 Grid areas 调整大屏并排；不要为了视觉并排改变 tab 顺序与阅读顺序。
- 导航栏在窄屏底部用 `position: sticky/fixed` 时给内容留出安全区；使用 `env(safe-area-inset-bottom)`。
- 避免 JS 根据 user-agent 强行切桌面/移动版；用 CSS 响应式为主，JS 只处理无法 CSS 完成的行为（如拖拽 pane、焦点管理）。
- 宽屏最大宽度：内容区可 `max-width: 1440px` 居中，但 scaffold 的 rail/nav 可全宽；不要所有元素都无限拉伸。
- 检查 320px 极窄、200% 文本缩放、横竖屏、窗口从 1600 拖到 500 的连续性；拖动时 pane/rail 切换不应丢失焦点和输入。

