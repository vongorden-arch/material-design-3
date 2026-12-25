# 设备扩展：桌面、手表与 XR

> 原文入口：[`foundations/desktop.md`](../raw/official-en/foundations/desktop.md)、[`foundations/watches.md`](../raw/official-en/foundations/watches.md)、[`foundations/xr/design.md`](../raw/official-en/foundations/xr/design.md)、[`foundations/xr/components.md`](../raw/official-en/foundations/xr/components.md)。这些页面同时覆盖 Android 平台实现；Web 项目按原则迁移。

## 1. Desktop / 大屏

### 1.1 设计目标

- 桌面不是拉长的手机界面：应用通常从 medium/large 起，可扩到 extra-large；对信息密度、空间利用、输入方式要求更高。
- 用宽屏同时展示更多信息与并排 pane；若保留单栏，限制并居中内容宽度，避免出现超长正文/空荡拉伸。
- 鼠标、触控板、物理键盘、触摸同等重要；用户会在它们之间切换。
- 优先效率同时保持清晰：常用控件可见、可键盘操作、有 hover/focus 状态。

### 1.2 布局与组件替换

| 手机模式 | 桌面/大屏替换 |
| --- | --- |
| Navigation bar | Navigation rail（collapsed/expanded），把垂直空间还给内容 |
| Modal bottom sheet | Context menu / side sheet / dialog，视任务而定 |
| Modal drawer | Expanded navigation rail 或标准 side sheet |
| 整屏全宽按钮/输入框 | 保持合理默认宽度与 padding，不无限拉伸到整 pane |
| 只有触摸滑动的 carousel | 暴露 hover/focus 的前后按钮、鼠标滚轮/Shift 横滚、触控板双指、可点的单项目标 |

- 复杂工具/配置面板：用无 scrim 的 standard side sheet，在主内容旁常驻，不打断工作。
- 需用户决策的模态任务：优先 dialog，因桌面注意力常集中在屏幕中上部/高处，底部 sheet 可能被忽略。
- 布局选型仍用 [07-layout-adaptive.md](07-layout-adaptive.md) 的 Feed / List-detail / Supporting pane。

### 1.3 桌面交互

- 单次点击/键盘操作即可完成核心任务，不要依赖 hover 才出现的唯一入口（hover 只能增强）。
- 提供快捷键与可发现入口；拖动、缩放、刷新需支持键盘/菜单备选。
- 鼠标右键用于上下文菜单；光标形态（pointer/hand/I-beam/resize）符合预期；hover 与 focus 状态都清晰。
- 拖放必须有上移/下移/选择目标等单指针/键盘备选；菜单与侧栏需正确焦点返回。
- 多窗口/窗格缩放到 compact 时，自适应规则仍生效；桌面端不能用固定最小宽度产生横向滚动条作为默认方案。

## 2. Wear OS / 手表

### 2.1 设计约束

- **圆屏优先**：布局/形状考虑圆形裁切、弧线与屏幕边缘；使用 Wear OS 的 Material 适配与形状系统，不把手机方形布局硬裁。
- **一次 1–2 个任务**：短时、可一瞥完成；适合查看状态、快速响应、计时、运动、支付等；不适合把完整智能手机应用塞进手表。
- **省电**：交互短；支持 always-on/ambient 显示时减少动态、颜色亮度；手表可能离线工作并与手机协同完成不同步骤。
- **移动中可用**：在运动中测试可读性/点击准确性；关键信息大、对比强、无需精细指针。

### 2.2 Expressive on Wear OS

- 支持圆屏和谐的形状/动画/颜色/字体、弹性动效与 shape morph。
- 新增手表专用 type role：**Arc**（沿弧线排布标题文字）与 **Numeral**（更大、更风格化的数字/时间），不要直接把手机 type scale 等比缩小。
- 输入面包括触摸、旋转表冠/物理按钮、语音等；提供多种交互面并在运动场景测试。
- 需要复杂配置时交给手机/其他设备，不强迫手表承载所有步骤。

## 3. XR / 沉浸式空间

### 3.1 核心原则

- 用深度与扩展空间构建可信的环境；把 gaze、手势映射到物理世界直觉。
- 把 UI 分组在浮动的 **spatial panels** 上；为舒适度设计（避免晕动、身体疲劳、长时间抬手）。空间 UI 超出当前视野时应重排而不是缩到难读。
- 通过空间音频、触觉、视觉反馈确认交互动效；多模态输入（手/眼/语音/键鼠/手柄）按能力提供，不要只绑一种。
- 在 **Home space** 沿用手机/大屏二维应用；**Full space** 才支持 spatial components/orbiters。不要假设所有 XR 运行模式具备相同能力。
- **Passthrough** 是物理环境+虚拟内容的混合现实；UI 面板需清晰边界/容器色，避免融入真实背景后难辨认。

### 3.2 交互与组件

- 近距离可直接触摸/抓取/推虚拟对象；远距离用 ray（手掌射线+pinch 选取）；支持 gaze/dwell 时要有明确悬浮/停留反馈，避免误触。
- 系统导航（返回、launcher、recents）与 Android 手机一致；手眼输入、语音、键鼠/controller 都应作为可选路径。
- 主要 XR 适配组件：**App bars、Dialogs、Navigation bar、Navigation rail、Toolbars**；它们可变为 floating **orbiters**，放在 3D 空间控制 spatial panel。
- XR app bar orbiter 多放全局顶部居中，距 panel 可 20dp offset 或 12dp inset（不遮内容）；宽度不得超出自然视野，可随 panel 宽度适配；每个 spatial panel 仍需明确容器/边界。
- XR dialog：靠 color roles + spatial elevation 表达层级；可用 `surface-container-high` 或 `surface-container-highest` 作 dialog 表面；放在最前景并有 scrim，scrim 下其他内容不可选，完成后焦点回到触发处。部分参数在 Compose 仍需手动实现，查最新 SDK。
- 设计空间布局时用景深、层叠与透视，不要用过多 Z 层造成眩晕/遮挡；文字/点击目标需按观看距离放大并在真实头显中测试。

## 4. Web 项目是否要实现这些？

- **桌面**：是。哪怕只做“响应式网页”，大屏布局/键鼠/hover/焦点仍是必测范围。
- **手表**：Web 产品通常只做“大屏/小屏适配”不必专门做 Wear OS 布局，除非业务明确运行在可穿戴设备。PWA 在手表上的浏览器支持有限，需查目标设备。
- **XR**：一般 Web 项目可先支持 2D 窗口、键鼠与触摸；若业务需要 WebXR，需单独设计空间输入、性能预算与舒适度，不要假设 HTML UI 可直接获得 Android XR orbiters 的全部系统行为。

