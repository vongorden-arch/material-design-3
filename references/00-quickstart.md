# 快速开始：用 M3 新建或重置一个 Web 应用

> 适用快照：`2026-12-17_12-20-16`（官方站点已包含 M3 Expressive、2026 的布局与字体更新）。  
> 本页是工作流入口；精确规则先查同目录主题文档，再查 `raw/official-en/` 的官方英文原文与模块化 token 表。

## 1. 先确定 4 个产品决策

| 决策 | 选择 | 对实现的含义 |
| --- | --- | --- |
| 品牌/主题 | **静态 baseline / 自定义静态品牌 / 动态取色** | 小团队与后台优先静态方案；需要 Android 壁纸取色或用户可调对比度时再用动态色。不要在前端手算主题，使用 Material Color Utilities。 |
| 表现力 | **Standard（克制）/ Expressive（表达性）** | 高频高密度工具优先克制；消费、创意、引导、成功时刻可加入 M3 Expressive 的大字号、弹性、形状变形与鲜明色块。Expressive 是 M3 的演化，不是“M4”，也不要求全站到处用。 |
| Web 技术路线 | **Material Web（官方，基线 M3，维护模式）/ 自建 token + 语义化组件 / 团队现有库** | 官方 Web 库不接收功能更新，且 Expressive 尚未在官方 Web 实现。需要 2026 Expressive 外观时，用本 Skill 的 tokens 和模式自建，或对成熟社区库做 token 映射。 |
| 主题能力 | 仅浅色 / 浅+深 / +动态色 / +三档对比度 | 最小可行版本先做浅+深和 `prefers-color-scheme`；不要把动态色当作默认必选项。 |

## 2. 设计/重构的固定顺序

### Step 1：任务与层级，而不是先画组件

1. 写下产品的 **一个主任务**、2–3 个次任务，以及各屏幕唯一的突出动作。
2. 用可达性、可见性、语义清晰度检查导航结构；把高频入口放在触手可及的位置。
3. 为信息建立层级：主要动作用高强调、次要动作用中强调、可选动作用低强调。
4. 参考 [基础与可用性](01-foundations.md)；避免同时叠加所有表达手段。

### Step 2：窗口与布局骨架

1. 先按 **断点** 决定骨架，而不是按设备品牌：`<600 / 600–839 / 840–1199 / 1200–1599 / ≥1600`。
2. 用 **bars → rails → panes** 搭 scaffold；内容必须在 pane 内，典型 pane 数为 `1 / 1–2 / 2 / 2 / 2–3`。
3. Compact 底部导航 `3–5` 个目的地；Medium 起用导航 rail `3–7` 个目的地 + 可选 FAB；不要同时显示 navigation bar 和 toolbar。
4. 选择一种 canonical layout：Feed、List-detail 或 Supporting pane。小屏到单栏详情时保留返回入口；大屏时列表和详情并排。
5. 详细数值、margin、pane 宽度与 RTL 见 [布局与自适应](07-layout-adaptive.md)。

### Step 3：接入设计令牌，不直接写 hex / 字号

1. 复制 [`starter/css/tokens.css`](../starter/css/tokens.css) 或用 [`scripts/build_tokens.py`](../scripts/build_tokens.py) 重新生成。
2. 组件只消费语义系统令牌，例如 `var(--md-sys-color-primary)`、`var(--md-sys-color-on-primary)`、`var(--md-sys-color-surface-container)`、`var(--md-sys-color-outline-variant)`。
3. 品牌换肤只改 seed / 重新生成 role 值，不改组件 CSS；文字/图标永远用它对应背景的 `on-*` 角色。
4. 需要品牌动态色时，在构建期或客户端用 MCU 生成一整套 scheme，再把它写入同样的 `--md-sys-color-*`。完整基线色值、26+ 角色与常见错误见 [颜色系统](04-color.md)。

### Step 4：选定排版、形状、深度、节奏

1. 先只用少量 type role：页面标题 `headline-large/medium`、区块 `title-large/medium`、正文 `body-large/medium`、按钮 `label-large`、说明 `body-small` 或 `label-medium`。15 个 baseline 样式是按需取用的工具，不是必须全部出现。
2. 需要强调时才切换到同尺寸的 `md-emphasized-*`（字重更高）。可读长文使用普通字重，展示标题才用品牌字体。
3. 形状通常保持同一套尺度：卡片常用 medium/large，按钮通常 full，弹层用 extra-large；需要“选中/按下”的情绪反馈时可对形状做 morph。不要给形状强加字面语义。
4. 页面一般保持 0–3 级静态高度；hover/focus 多在原层级 +1 或只加状态层。优先用 tonal surface，不要到处堆重阴影。
5. 间距用 8dp 基准的 spacing token；组件内边距常见 `8/12/16/24`，布局边距 compact 16、其余 24。详见 [形状、动效与深度](06-shape-motion.md) 与 [间距、图标与高度](08-elevation-spacing-icons.md)。

### Step 5：按“动作层级”选组件

| 需求 | 首选 | 关键约束 |
| --- | --- | --- |
| 页面唯一主操作 | Filled button；极少数屏幕主角才用 FAB | 一个屏幕只保留一个最突出的动作；FAB 只承载最常见/最重要且图标含义清楚的单个动作 |
| 重要的次操作 | Tonal / Outlined / Elevated button | Elevated 只在需要从复杂背景中分离时用，不能仅因“想加阴影” |
| 低强调或辅助动作 | Text button / Icon button | Icon button 需要可访问名称；Web hover 显示 tooltip |
| 一组相关操作 | Standard / Connected button group、Split button | Connected 已替代 Segmented button；Split 的主按钮与下拉菜单是两种动作 |
| 筛选/输入标签 | Filter / Input chip | 选择项复杂或超过 5 个时优先菜单/对话框，不用按钮堆砌 |
| 选择控件 | Checkbox（多个）、Radio（一个且 ≤5 项）、Switch（独立设置立即生效） | 不要把 switch 当作表单提交项；选择器必须立即可见 |
| 容器 | Filled / Elevated / Outlined card；List；Bottom/Side sheet | 卡片承载相关内容而非整页布局；sheet 承载辅助内容，不承载产品主体 |
| 反馈 | Snackbar（非阻断、短暂）、Dialog（必须处理、阻断） | 能自动恢复的用 Snackbar；Snackbar 不应承载关键不可逆决定 |
| 导航 | Navigation bar（compact/medium）→ rail（medium+）；Tabs 仅同级内容分类 | Navigation drawer 在 Expressive 中不再推荐，优先 expanded navigation rail |

完整组件索引与细节见下方，不要凭旧 M2 记忆使用组件。

### Step 6：把状态、动效和可访问性做进组件

- 每个交互元素都有 `default / hover / focus / active(selected) / pressed / disabled` 中适用的状态；Web 必须保留可见 `:focus-visible` 指示环。
- State layer 用内容色叠加：hover 8%、focus 10%、pressed 10%、dragged 16%；disabled 组件 38% 且不可聚焦。不要只靠颜色变化表示状态。
- 优先使用 M3 2026 的 motion physics 曲线（见 tokens 中的 `--md-sys-motion-expressive-*` / `standard-*`）；手势、可中断动画在支持时用真实弹簧。尊重 `prefers-reduced-motion`。
- 触控目标最小 **48×48 CSS px**；可见图标可 24dp/20dp，但可点区域不可缩水。图标按钮、对话框关闭、菜单项、选择控件尤其容易违规。
- 无障碍语义优先：原生 `button/a/input/dialog` 可解决大部分键盘、焦点、读屏问题；自定义组件补全角色、名称、状态与键盘模式。详见 [可访问性与交互](02-accessibility-interaction.md)。

### Step 7：验收（每次改 UI 都做）

- [ ] 320–375px、600px、840px、1200px、1600px 宽度下没有不可用的布局；文本放大到 200% 不丢操作入口。
- [ ] Tab 顺序等于视觉/阅读顺序；菜单/对话框打开后焦点进入，关闭后回到触发元素；Esc 可关闭可撤销的浮层。
- [ ] 主操作唯一且醒目；没有同时使用相互竞争的高强调样式（如一个屏多个 filled 主按钮、FAB 加 toolbar 抢戏）。
- [ ] Light/Dark 都只用配对的 role，不出现白底白字、纯黑无层次或 hard-coded hex。
- [ ] 触控目标 ≥48×48；键盘焦点可见；仅图标控件有 `aria-label`；装饰图片 `alt=""`。
- [ ] 动效可中断、不卡顿、关闭动画后仍能完成任务；错误不只靠颜色表达。
- [ ] 用真实数据测试空、加载、错误、长文本、极端数量和 RTL（若产品需要）。

## 3. 知识地图

| 文件 | 何时阅读 |
| --- | --- |
| [01-foundations.md](01-foundations.md) | 理解 M3/M3 Expressive 的设计原则、可用性、tokens 分层 |
| [02-accessibility-interaction.md](02-accessibility-interaction.md) | 无障碍、键盘、焦点、状态层、输入方式 |
| [03-content-writing.md](03-content-writing.md) | UI 文案、错误、通知、Alt Text、全球化与写作风格 |
| [04-color.md](04-color.md) | 全部 color roles、静态/动态、自定义和基准色值 |
| [05-typography.md](05-typography.md) | 15+15 样式、字号换算、字体选择、编辑化排版 |
| [06-shape-motion.md](06-shape-motion.md) | 圆角尺度、shape morph、springs、easing/duration、转场 |
| [07-layout-adaptive.md](07-layout-adaptive.md) | 断点、scaffold、panes、canonical layouts、density、RTL |
| [08-elevation-spacing-icons.md](08-elevation-spacing-icons.md) | 高度层级、间距 tokens、图标设计与使用 |
| [09-web-implementation.md](09-web-implementation.md) | 落地到 HTML/CSS/React/Vue 的策略与陷阱 |
| [10-devices-and-beyond.md](10-devices-and-beyond.md) | Desktop、Wear OS、XR 的额外规则 |
| [components/](components/) | 逐组件的中文参考；原文在 [`raw/official-en/components/`](../raw/official-en/components/) |
| [`../starter/index.html`](../starter/index.html) | 可运行、可复制的 M3 Expressive 风格起始界面与组件样式 |
| [`../data/tokens/`](../data/tokens/) | 机器可读的 baseline colors、type scale、shape、spacing 等 |

## 4. “重置应用”时的最短路径

1. **冻结旧主题实现**：找出所有硬编码颜色/字号/圆角/阴影，不再新增。
2. **先换主题层**：用本 Skill 的 `tokens.css` 替换变量，保留业务组件 API，观察 light/dark 下变化。
3. **再换骨架**：按断点把旧 sidebar+固定宽度改为 rail + flexible pane；保留路由与状态管理。
4. **逐类替换控件**：优先按钮、表单、导航、对话框，之后才是装饰；每替换一类就过状态与键盘验收。
5. **最后引入 Expressive 时刻**：只选 1–2 个 hero moment（大标题、形状 morph、成功反馈）；其余继续克制。
6. **不要**把旧组件整体披上新皮肤就算完成；层级、容器语义、动效与可达性同样是系统的一部分。

