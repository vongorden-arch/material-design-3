# 可访问性与交互：状态、键盘、焦点和输入

> 原文入口：[`foundations/overview.md`](../raw/official-en/foundations/overview.md)、[`foundations/designing.md`](../raw/official-en/foundations/designing.md)、[`foundations/interaction/`](../raw/official-en/foundations/interaction/)、[`foundations/building-for-all.md`](../raw/official-en/foundations/building-for-all.md)。

## 1. 设计原则

- **Accessibility by default**：Material 的无障碍目标分散在各组件规范中，应内建而非事后补丁。
- **先学习再定义**：在设计前了解不同能力、文化、年龄、语言、技术熟练度用户的需求；让被忽略的群体持续参与测试与共设计。
- **个体可调整**：在默认体验中预留个性化/调整空间（字号、对比度、动效、输入方式）。
- **要求是起点**：WCAG 与平台规范是底线，不是可选项。

## 2. 可感知、可操作

### 2.1 对比度与颜色

- 小号正文文本至少 **4.5:1**；大号文本至少 **3:1**；非文本的关键图形/控件边界一般至少 **3:1**。
- 优先用系统内保证配对的 `on-*` 角色（如 `on-primary` 配 `primary`、`on-surface-variant` 配 `surface`）；任意选两个颜色不保证合格。
- 颜色不能是唯一信息载体：错误/成功/选中同时给图标、文字、形状或状态。
- 支持用户对比度偏好（若平台/产品提供）：标准、中、高三档；自定义主题可按 MCU 的对比方案生成。

### 2.2 目标尺寸与布局

- 触摸/指针目标至少 **48×48 CSS px**（约 9mm）。可见图标通常 24dp，但状态层/热区可 40dp、目标应扩至 48dp。
- 相邻目标建议至少 **8dp** 间距；不要为了密度把可点击区域缩到 48dp 以下。
- 文本放大至 **200%** 时，页面仍应可完成任务；避免固定高度导致文字被裁剪。容器应允许换行、增高或滚动。
- 表单标签、帮助文本、错误信息应与输入建立程序化关联（`label for` / `aria-describedby`）。

## 3. 语义结构与读屏

### 3.1 Web 地标与标题

- 使用语义地标：`header`、`nav`、`main`、`aside`、`footer`、`section`（带可访问名称时）、`form` 等。
- 一个页面推荐只有一个 `h1`；按内容层级使用 `h2–h6`，不跳级。
- 标题文字应表达内容，而不是“Section 1”；若视觉设计要求短标签，可用视觉隐藏文本补足语义名称。

### 3.2 可访问名称

| 元素 | 名称来源 |
| --- | --- |
| 普通文本按钮 | 可见文本即可；若多个按钮都叫 “Save”，补充上下文名称 |
| 仅图标按钮 | `aria-label="Add to favorites"`；Web hover 时给 tooltip 描述动作 |
| 图标 + 文本按钮 | 可见标签通常足够；如标签较短可补充上下文 |
| 装饰图像/图标 | `alt=""` / `aria-hidden="true"`，避免读屏重复噪声 |
| 有意义的图像、图表、交互图片 | 简短 alt 描述用途/结论；复杂图表另给数据表或长描述 |
| 表单控件 | `label` 关联；placeholder 不是 label 的替代品 |

标签应描述目的/行为，不要把元素角色写进名称（避免 “button button to save” 这类冗余）。原生元素已提供角色时尽量不重复覆盖 `role`。

## 4. 焦点与键盘

### 4.1 焦点顺序与可见性

- 焦点顺序应匹配视觉/阅读顺序；避免正数 `tabindex`，一般只用 `0` 与 `-1`。
- 每个可交互控件必须能通过键盘到达；非禁用控件都要有可见 `:focus-visible` 状态。聚焦环应清晰且不被 `overflow:hidden` 裁切。
- 当打开对话框、菜单或 sheet：
  - 将焦点移到该浮层中的合理首项（对话框通常标题或首个输入/按钮）。
  - 将 Tab 限制在模态浮层内（焦点陷阱），Esc 关闭可取消浮层。
  - 关闭后把焦点还给触发元素。
- 非模态浮层/辅助面板：允许焦点进出，并保持逻辑阅读顺序。

### 4.2 常见键位

| 键 | 典型行为 |
| --- | --- |
| Tab / Shift+Tab | 在可交互元素间前进/后退 |
| Enter | 激活按钮/链接；提交表单；选择项 |
| Space | 激活按钮；切换 checkbox/switch；选择 radio；滚动页面（非控件焦点） |
| 方向键 | 在 menu、tabs、radio group、slider 等复合组件内移动；具体见各组件 |
| Home / End | 移到列表/菜单/tab 首尾、slider 最小/最大 |
| Escape | 关闭菜单/对话框/可取消浮层，或清除选择 |
- 键盘快捷键默认用 2 个以上键组合；提供快捷键列表/帮助；单键快捷键要有可重映射、仅在相关组件聚焦时生效或可关闭的机制。

## 5. 交互状态与状态层

### 5.1 状态分类

| 状态 | 含义 | 行为/视觉 |
| --- | --- | --- |
| Enabled | 可交互 | 基准外观 |
| Disabled | 不可交互 | 降低不透明度/对比度；不可聚焦、点击、拖动，不响应 hover/press |
| Hover | 指针悬停 | 仅在支持悬停的设备；每次布局最多一个 hover 目标 |
| Focused | 键盘/语音等聚焦 | 必须有清晰键盘焦点环；可与 hover/selected/pressed 叠加 |
| Activated / Selected | 当前项/选项 | 用容器/内容颜色或指示器直接变化，不是叠加层 |
| Pressed | 点击/触摸/键盘按下瞬间 | 状态层/涟漪；一次最多一个 pressed |
| Dragged | 拖动手势中 | 状态层 + 位置/阴影反馈 |

### 5.2 State layer 数值

状态层是覆盖在组件上的半透明内容色（通常是内容的 on 色或强调色）：

| 状态 | Opacity |
| --- | ---: |
| Hover | **8%** |
| Focus | **10%** |
| Pressed | **10%** |
| Dragged | **16%** |
| Disabled（作为禁用状态表达的一部分） | **38%** |

- 同一元素同时处于多个状态时，同一时刻只呈现一个状态层；通常 pressed > dragged? 实际按组件规范取优先状态：hover 与 pressed 叠加时不应机械相加，组件规范定义的 activated/selected 颜色变化与环境状态层配合。
- 状态层常态大小可在 40dp，但交互目标 48dp；圆/方/覆盖整个组件取决于组件形态。
- Focus 还必须有 **3dp 厚的焦点环**（系统 token：外偏移 2dp、内偏移 -3dp；Web 可简化为 `outline: 3px solid` + `outline-offset: 2px`）。仅加 10% 状态层不够。
- Disabled 不只改透明度，还要移除交互和可聚焦性；不能只加 `opacity` 后仍可 Tab/点击。

## 6. 输入方式

- **触摸**：支持 tap、double tap、long press、scroll/pan、swipe、drag、pinch、compound gestures；响应应实时，避免对每个 hover 依赖。
- **鼠标/触控板**：左键主操作；右键唤起上下文菜单；hover 给可交互反馈；文本用 I-beam；滚轮/双指滚动；trackpad pinch 缩放。
- **物理键盘**：应当能完成虚拟键盘的可执行操作；Tab 逻辑顺序；Enter 触发常用动作；Esc 关闭/清除；外接键盘时按需显示/隐藏屏幕键盘。
- **辅助技术**：读屏、开关输入、语音、盲文等依赖正确角色、名称、状态、实时提示（如 `aria-live`）；不要用 div 模拟语义控件。
- **手势备选**：只用滑动/拖拽完成的动作，应提供按钮/菜单/键盘等价路径（WCAG 2.5.1 Pointer Gestures）；拖动排序提供上移/下移操作。

## 7. 各组件的常见无障碍检查

| 组件 | 必查项 |
| --- | --- |
| Button / Icon button | 可访问名称、Enter/Space、disabled 真正不可用、焦点环、图标按钮 tooltip |
| Checkbox / Radio / Switch | 可见 label、状态可读、焦点可见、Space 切换、radio 方向键组内移动 |
| Text field | 持久 label、错误 `aria-invalid`/关联描述、键盘输入、复制粘贴、自动完成语义 |
| Tabs | `role=tablist/tab/tabpanel`、方向键、` aria-selected`、tab 与 panel 关联 |
| Menu | 打开后聚焦首项、方向键、Home/End、Esc、选择后关闭并返回焦点、分隔符语义 |
| Dialog | `role=dialog`/原生 dialog、标题关联、焦点陷阱与返回、Esc、背景不可交互 |
| Tabs / Navigation | 当前目的地 `aria-current`/selected，图标与文字标签清晰，数量在规范范围 |
| Slider | `min/max/value` 可读、方向键/Home/End 可调、输出值可见或可读、双滑块有各自 label |
| Snackbar / Live feedback | 不打断键盘焦点；紧急信息用 `role=alert`/合适 live region；持续足够阅读时间 |
| Loading / Progress | `role=progressbar`、aria-valuenow（确定时）、加载状态文字；不只靠动画 |

## 8. 动效与包容性

- 遵从 `prefers-reduced-motion`；关闭/减弱视差、形状 morph、强烈缩放和装饰性循环动画。可用淡入淡出替代大幅滑动。
- 自动播放动画/视频通常应可暂停；不闪烁（避免快速频率变化导致光敏风险）。
- 动效不能是唯一的状态/错误提示。

