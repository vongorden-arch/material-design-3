# 高度、间距与图标

> 原文入口：[`styles/elevation.md`](../raw/official-en/styles/elevation.md)、[`styles/spacing.md`](../raw/official-en/styles/spacing.md)、[`styles/icons.md`](../raw/official-en/styles/icons.md)。机器可读数据：[`elevation.json`](../data/tokens/elevation.json)、[`spacing.json`](../data/tokens/spacing.json)。

## 1. Elevation：Z 轴距离，不是阴影强度

- Elevation 表示表面在 z 轴上与其他表面的距离，单位 dp；用于层叠、空间关系、注意力/模态层级。
- **不直接等于丢阴影**：默认主要用 tonal difference（surface-container 层次）表达；阴影只在需要从复杂背景中保护元素、或鼓励交互时使用。Scrim 用于模态下方，官方常用 32% 不透明度。
- 系统只有 6 个 levels（0–5）；组件有默认 resting elevation，**不要随意改默认值**。交互可在 hover/focus/拖拽时升一级。
- 2026 的 surface roles **不绑定 elevation**；不要再用旧的“level +1 对应 surface tint overlay”思路。surface-container roles 提供背景层次选择，并且同一 layout 区域在所有断点保持同一映射。
- Scrim 颜色 role = `scrim`；在 mode 对话框/导航抽屉/展开菜单下方用。surface tint color 已弃用，改用 elevation level tokens。

### 1.1 Level 对应高度与常见用途

| Level | 高度 | 典型 resting 组件 |
| ---: | ---: | --- |
| 0 | 0dp | 未滚动 app bar、filled/tonal/outlined button、button groups、filled/outlined cards、carousel、chips、全屏 dialog、nav rail 内的 FAB、FAB menu list item、icon button、lists、navigation rail、segmented button、docked side sheet、slider、split button、tabs |
| 1 | 1dp | Elevated button、elevated card、elevated chip、modal bottom sheet、modal navigation drawer、modal side sheet、banner |
| 2 | 3dp | 滚动后的 app bar、menu、navigation bar、rich tooltip、toolbar |
| 3 | 6dp | Date picker、modal dialog、extended FAB、FAB、FAB menu close button、search、time picker |
| 4 | 8dp | 保留给 hover 等交互状态（无默认 resting 组件） |
| 5 | 12dp | 保留给 dragged 等交互（无默认 resting 组件） |

- Starter 的 `--md-sys-elevation-shadow-1..5` 是 Web 阴影近似（灰黑 alpha），不是 Android/iOS 强制值；官方 elevation token 只有 dp 值，阴影/颜色由平台决定。
- 在深色模式中阴影不可见，需靠 surface-container 差异/描边/遮罩保证层次，不能只依赖 box-shadow。

## 2. Spacing：8dp 线性尺度

- `space100 = 8dp` 是基准；系统 token 是线性推荐值，可按倍数扩展自定义 token（如 `space225 = 18dp`）。
- **Padding**：元素内部留白；**Gap**：同组元素之间；**Margin**：元素外部与父容器/屏幕边缘。
- 方向使用 leading/trailing（RTL 自动交换），避免写死 left/right。
- 间距用于分组、引导注意、节奏、邻近性和表达（负空间/焦点）；不是随手加减像素。

### 2.1 系统 spacing token 值

| Token 后缀 | dp / CSS rem | Token 后缀 | dp / CSS rem |
| --- | ---: | --- | ---: |
| space0 | 0 / 0 | space200 | 16 / 1rem |
| space25 | 2 / 0.125rem | space250 | 20 / 1.25rem |
| space50 | 4 / 0.25rem | space300 | 24 / 1.5rem |
| space75 | 6 / 0.375rem | space400 | 32 / 2rem |
| space100 | 8 / 0.5rem | space450 | 36 / 2.25rem |
| space125 | 10 / 0.625rem | space600 | 48 / 3rem |
| space150 | 12 / 0.75rem | space700 | 56 / 3.5rem |
| space175 | 14 / 0.875rem | space800 | 64 / 4rem |
| — | — | space900 | 72 / 4.5rem |

- 官方说明：spacing system token 当前主要用于 Jetpack Compose；Web 可把相同尺度作为布局 token，但组件内部间距仍要遵循各组件规范。
- 文本放大至 200% 时，padding/gap 默认保持（不要按字体比例压缩）；组件应自动增高/换行。
- 自定义间距应保持线性规律或定义模式 token（例如所有 sheet 的横向内容 padding）；不要为每个页面造随机值。

## 3. Icons

### 3.1 图标体系

- 默认库是 **Material Symbols**（可变字体/可变矢量），有三种风格：**Outlined**（线面结合，密度高 UI 清晰）、**Rounded**（圆润、友好）、**Sharp**（硬朗、品牌感）。旧 Material Icons 仍可用但无可变轴。
- 在 [Google Fonts Icons](https://fonts.google.com/icons) 搜索并下载/复制；Web 自托管或通过图标字体加载，务必设置可访问名称或 `aria-hidden`。
- 可调轴：`wght` 字重（100–700）、`FILL`（0–1，用于未选/已选状态切换，如 bookmark/star）、`GRAD`（grade，微调视觉粗细/补偿深浅背景的视觉膨胀；浅底深图标默认约 0，深底浅图标约 -25）、`opsz` 光学尺寸（约 20–48dp，使放大时描边仍保持合适粗细）。

### 3.2 设计规范

- 标准图标 **24×24dp**；另有 20dp（桌面/紧凑布局/小视觉）与 40/48dp（展示/大屏）。在 100% 尺寸校对像素。
- 默认描边约 **2dp** / regular 400；拐角默认半径约 2dp（outlined 的内角可方直；rounded 内外都圆；sharp 内外半径降到 0）。线宽 ≤2dp 的曲线角不要额外圆角。
- 使用 Material Symbols 的 keyline 网格模板设计自绘图标，复杂度要精简、光学修正不能扭曲基础几何；不要混用不同视觉重量的图标集。
- 不同颜色/深浅背景会改变图标“视觉重量”；用 grade 补偿，而不是改尺寸。

### 3.3 使用与可访问性

- 24dp 图标默认可点目标 **48×48dp**；20dp 图标的视觉区域可为 40dp。工具条里图标显示 24dp 但按钮热区仍需 48dp。
- 图标 + 可见文本标签时，图标通常 `aria-hidden="true"`；仅图标按钮必须有可访问名称（`aria-label`），且 Web hover 时显示 tooltip 说明动作。
- **低于 20dp** 的复杂/多部件图标或关键动作图标必须加文字标签；导航目的地始终有标签；抽象图标需更明确标签。
- 图标按钮的填充/描边可用于 toggle：未选 outlined，选中 filled（尤其 bookmark/star/heart 类）。
- 图标的文化含义/颜色可能不同；在目标市场测试，不用仅靠图标表达抽象/关键操作。
- 一个界面中保持同一风格（outlined/rounded/sharp）与相近视觉重量；避免在一排按钮中混杂填充和线框风格而无状态含义。

## 4. 自检

- [ ] 旧代码没有继续用 deprecated `surface-tint` overlay 表达 elevation？
- [ ] 对话框/菜单/底部 sheet/导航的层级与状态是否只靠阴影？深色下是否仍可区分？
- [ ] 触控目标 ≥48px，即使可见图标只有 20/24px？
- [ ] 间距使用 tokens/规律尺度；没有全局硬编码随机 margin？
- [ ] 图标与文本基线/视觉大小协调？仅图标按钮有名称和 tooltip？

