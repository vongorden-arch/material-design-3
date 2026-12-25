# 形状与动效：圆角尺度、Shape morph 与 Motion physics

> 原文入口：[`styles/shape.md`](../raw/official-en/styles/shape.md)、[`styles/motion/overview.md`](../raw/official-en/styles/motion/overview.md)、[`styles/motion/easing-and-duration.md`](../raw/official-en/styles/motion/easing-and-duration.md)、[`styles/motion/transitions.md`](../raw/official-en/styles/motion/transitions.md)。数值已写入 [`starter/css/tokens.css`](../starter/css/tokens.css)。

## 1. 形状系统

### 1.1 十个圆角尺度

| 名称 | CSS token | 数值（dp≈CSS px） |
| --- | --- | ---: |
| None | `--md-sys-shape-corner-none` | 0 |
| Extra small | `--md-sys-shape-corner-extra-small` | 4 |
| Small | `--md-sys-shape-corner-small` | 8 |
| Medium | `--md-sys-shape-corner-medium` | 12 |
| Large | `--md-sys-shape-corner-large` | 16 |
| Large increased | `--md-sys-shape-corner-large-increased` | 20 |
| Extra large | `--md-sys-shape-corner-extra-large` | 28 |
| Extra large increased | `--md-sys-shape-corner-extra-large-increased` | 32 |
| Extra extra large | `--md-sys-shape-corner-extra-extra-large` | 48 |
| Full | `--md-sys-shape-corner-full` | 9999px / 胶囊或圆形 |

- **Full** 现在是独立 token（完全圆角），不再按组件尺寸 50% 描述；用于胶囊/圆形。
- **Large increased / XL increased / XXL** 与 **full** 是 M3 Expressive 更新的尺度。
- 形状**不是语义符号**：不要规定“圆=确认、方=取消”。同一种形状可表达多种情绪/状态。
- **对称与不对称**：对称组件四角同值；菜单、split button 等成组控件使用不同的 **inner corners**。同一尺度也用于不对称形状。
- **定制层级**：可改某个 shape style 的半径（影响所有映射到它的组件），也可只改某组件的映射；还可把 rounded 换为 cut（切角）。大 cut 会切入内容，信息密集组件需额外内边距。
- **光学圆角**：嵌套圆角容器避免内外同半径；计算 `outer radius - padding = inner radius`（例：48dp - 14dp = 34dp）。

### 1.2 Expressive 的形状原则

1. **形状与文字和谐**：让容器的圆角/切角与字体的曲线、比例、性格相呼应，形成统一风格。
2. **用 morph 连接功能与感受**：形状应响应交互（按下/选中）、进行中的动作（加载、输入中）或环境变化（声音、温度、时间）。可以 tap、swipe、scroll、release、long press 触发。
3. **敢于制造张力**：在同一画面中使用对比形状（圆+尖、规则+有机、常规+非常规）能创造记忆点和注意力；但只在有意义的地方用。
4. **克制抽象形状**：装饰图形用于图像遮罩、头像、背景/英雄图形；不要用于长文/高密度容器，别让形状降低清晰度。
5. **可用 2.5D**：相同形状叠层、不同层使用不同速度/幅度的运动产生深度错觉。

### 1.3 Shape library 与 shape morph

- M3 Expressive 提供 **35 个附加形状**（如花瓣、波浪、旋涡、太阳等）；官方描述为装饰性强、可带 morph 运动。形状库适合 hero、头像/图片遮罩、成功/空状态，不适合正文容器。
- Shape morph 应帮助理解状态变化或增加片刻愉悦，不应成为持续干扰。常见 morph：按钮 pressed 时圆角稍收紧、选中时形状改变、loading 波浪/旋转、FAB 展开为 sheet。
- Web 实现：圆角过渡用 `border-radius` 动画 + CSS `clip-path` 或 SVG path 做自定义形状；只在 `transform/opacity/border-radius/clip-path` 上做动画，避免触发布局抖动。`border-radius` 的 morph 在几何变化时可读性较稳，复杂形状用 SVG path interpolation 或 clip-path polygon。保持可点击区域为矩形/不变，避免形状改变导致热区跳变。
- 用 `prefers-reduced-motion` 时，保留最终形状但不做 morph 动画。

## 2. Motion physics（Expressive 之后的首选）

### 2.1 为什么用弹簧

- M3 Expressive 引入 **motion physics system**，取代/更新旧的 easing-duration 动画，主要用于组件交互与过渡；更容易实现、定制、可中断、可重定向。
- 弹簧由三个参数定义：**stiffness（刚度）**、**damping（阻尼）**、**initial velocity（初速度）**。一个 spring 可服务多种交互，使产品运动语言一致。
- 两套预置 **motion schemes**：
  - **Expressive**：更有弹性、更生动，用于多数情况、hero moments、关键交互。
  - **Standard**：功能导向、几乎不过冲，用于工具型/高密度产品。
- 选择应在产品级统一；高级用法才按元素覆盖 scheme（例如整体 Expressive，但某些严谨操作切 Standard）。

### 2.2 Spatial vs Effects

| 类型 | 动什么属性 | 是否过冲 |
| --- | --- | --- |
| **Spatial** | 屏幕上的位置/旋转/尺寸/圆角等空间变化 | 是，会轻微 overshoot 再回弹到位 |
| **Effects** | 颜色、透明度等非空间属性 | 否，不应 overshoot |

每种分 **fast / default / slow**：

- **fast**：小元素（switch、button、颜色变化）。
- **default**：大多数运动（bottom sheet、部分遮挡屏幕、expanded navigation rail）。
- **slow**：大元素/全屏动画、全屏内容刷新。
- 不同设备（手机、平板、手表）的具体 stiffness/damping 可不同，但相对速度顺序不变。Web 优先用真实 spring 库（如 Motion One/Spring/Framer Motion 的 spring，或自己集成物理）处理可中断的手势；不可中断的简单过渡用官方转换曲线。

### 2.3 官方 Web 转换表（直接可写入 CSS）

| Token 语义 | cubic-bezier | Duration |
| --- | --- | ---: |
| Expressive fast spatial | `cubic-bezier(0.42, 1.67, 0.21, 0.90)` | 350ms |
| Expressive default spatial | `cubic-bezier(0.38, 1.21, 0.22, 1.00)` | 500ms |
| Expressive slow spatial | `cubic-bezier(0.39, 1.29, 0.35, 0.98)` | 650ms |
| Expressive fast effects | `cubic-bezier(0.31, 0.94, 0.34, 1.00)` | 150ms |
| Expressive default effects | `cubic-bezier(0.34, 0.80, 0.34, 1.00)` | 200ms |
| Expressive slow effects | `cubic-bezier(0.34, 0.88, 0.34, 1.00)` | 300ms |
| Standard fast spatial | `cubic-bezier(0.27, 1.06, 0.18, 1.00)` | 350ms |
| Standard default spatial | `cubic-bezier(0.27, 1.06, 0.18, 1.00)` | 500ms |
| Standard slow spatial | `cubic-bezier(0.27, 1.06, 0.18, 1.00)` | 750ms |
| Standard fast effects | `cubic-bezier(0.31, 0.94, 0.34, 1.00)` | 150ms |
| Standard default effects | `cubic-bezier(0.34, 0.80, 0.34, 1.00)` | 200ms |
| Standard slow effects | `cubic-bezier(0.34, 0.88, 0.34, 1.00)` | 300ms |

Starter 已提供 `--md-sys-motion-expressive-fast-spatial` 等完整 transition 值。

### 2.4 Spring 原始 token 的读取提示

官方 token 名形如 `md.sys.motion.spring.<fast|default|slow>.<spatial|effects>`，复合 token 引用 `.damping` 与 `.stiffness` 两项。原始值随上下文/方案变化，且 Web 并不直接支持该 token；**Web 实现请优先用上表转换曲线，或通过物理 spring 库按官方 Android/Compose 参数移植**，不要从未解析的 JSON 中随便取第一个数值当唯一标准。

## 3. 旧 easing & duration（仍用于转场/回退）

- Expressive 后组件与运动推荐迁移到 springs；**旧的 easing/duration 系统仍用于 transitions，且不再维护**。Material Web 当前也仍基于此。
- 官方 CSS easing：
  - Standard：`cubic-bezier(0.2, 0, 0, 1)`；decelerate：`cubic-bezier(0, 0, 0, 1)`；accelerate：`cubic-bezier(0.3, 0, 1, 1)`。
  - Emphasized decelerate：`cubic-bezier(0.05, 0.7, 0.1, 1.0)`；Emphasized accelerate：`cubic-bezier(0.3, 0, 0.8, 0.15)`。Emphasized 标准曲线在 Web 上官方给的是 N/A，建议用 standard 回退；要表达性可改用上表 Expressive curves。
- 推荐成对：

| 场景 | Easing | Duration |
| --- | --- | ---: |
| 在屏内开始并结束 | Emphasized | 500ms |
| 进入屏幕 | Emphasized decelerate | 400ms |
| 永久退出屏幕 | Emphasized accelerate | 200ms |
| 屏幕内移动/状态变化 | Standard | 300ms |
| 简单进入 | Standard decelerate | 250ms |
| 简单退出 | Standard accelerate | 200ms |

- Duration token：short1–4 = 50/100/150/200ms；medium1–4 = 250/300/350/400ms；long1–4 = 450/500/550/600ms；extra-long1–4 = 700/800/900/1000ms（extra-long 只用于不涉及用户输入的 ambient 转场）。
- 选时长：小面积/小元素短，大面积/大元素长；进入/持续显示更长，退出/收起更短。

## 4. 六种转场模式

| 模式 | 连接什么 | 常用组件 | 关键做法 |
| --- | --- | --- | --- |
| Container transform | 同一元素从容器变为详情/全屏（卡片→详情、FAB→sheet） | Cards、lists、image gallery、search、sheets、FAB、chips | 保持连续的容器/hero；Expressive 感最强 |
| Forward / backward | 相邻层级的页面前进/后退（inbox→thread） | Lists、cards、buttons、links | Android 横移+fade，iOS 横移+视差；Web 可用 View Transitions API 做 `same-document` 过渡 |
| Lateral | 同级内容间切换（tabs、carousel、相册） | Tabs、carousels、galleries | 元素成组同向滑动，无 fade/parallax；暗示可滑动；移动端支持手势时注意不过度动画 |
| Top-level | 应用顶级目的地切换（nav bar/rail/drawer） | Navigation bar/rail/drawer | 旧屏快速淡出、新屏淡入；不强行共享元素，因为内容不必然相关 |
| Enter / exit | 组件进入/离开屏幕或视口（FAB、dialog、menu、snackbar、tooltip） | 见左 | 从靠近其触发/屏幕边缘的方向展开；退出更快；Android 用 X/Y 扩展/收缩，iOS 统一缩放；Web 可用 clip-path/scale/translate + opacity |
| Skeleton loaders | 临时加载 → 内容就绪 | 列表/feed/卡片骨架 | 轻微脉动从左上到右下；加载后内容快速 fade 覆盖骨架；不要用永久 spinner 取代可感知的结构反馈 |

### 转场通用规则

- 跟随平台/用户设置；`prefers-reduced-motion` 时用 subtle fade，关闭视差、形状 morph、强烈缩放/滑动。
- 尊重手势速度与方向；动画应可中断/反向（spring 的 retargeting 优势）。不要把过渡做成阻止操作的阻塞式过场。
- 转场的方向要帮助建立空间模型：通知从顶入、nav drawer 从侧入、bottom sheet 和键盘从底入。
- 控制同时运动的元素数量；优先 transform/opacity 合成层，不要 mix `top/left/width/height` 逐帧动画。

## 5. Starter 中的用法

- FAB 按下：`transform: scale(.96)` + effects curve；按钮 hover 用 state layer 而非整块变色。
- 选中 chip/button：以 `--md-sys-motion-expressive-fast-effects` 过渡背景/字色；选择指示器可用 `--md-sys-motion-expressive-fast-spatial`。
- 对话框/菜单/底部 sheet：进入用 `expressive-fast-spatial`（不要做无意义的夸张弹跳），退出用更短的 `expressive-fast-effects`；容器状态变化大时用 default spatial。
- 没有 JS 的静态页面时，所有核心内容与状态仍必须可见；动画只是渐进增强。

