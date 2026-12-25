# 基础：Material 3 的设计观与 Token 架构

> 原文入口：[`foundations/`](../raw/official-en/foundations/) ｜ 重点参考：`overview.md`、`usability.md`、`design-tokens.md`、`customization.md`。

## 1. Material 3 与 M3 Expressive

- **Material 3（M3）** 是 Google 的开源设计系统，覆盖 Android、Web、Flutter 等；核心是动态色彩、更大的形状与排版自由、由 token 驱动的主题。
- **M3 Expressive** 是 M3 的一次演化（2025 年 5 月发布），不是 M4，也不废弃 M3。官方研究覆盖 46 项研究、18,000+ 名参与者；目标是在保持可用性的同时，让界面更有情感、更个性化、更能突出关键时刻。
- Expressive 的六个抓手：**鲜艳配色、富有表现力的字体、弹性运动、灵活的形状、对比强烈的形状、更多尺寸与更新的组件**。对 Web 而言，官方 Material Web 与 Android Views 处于维护模式，Expressive 尚未由官方 Web 库实现，因此需用 token/CSS 自建或映射现有库。

## 2. 可用性优先于表达性

官方把可用性拆成五个结果：可学习、可记忆、效率、低错误、满意度。M3 的可执行策略：

1. **一个页面一个主任务**：用尺寸、颜色、位置、容器和留白把注意力导向主要动作；次要动作明确降级。
2. **建立清晰视觉层级**：大而可达的主按钮、克制的次级控件；不要所有按钮都高强调。
3. **善用 containment（容器/分组）**：卡片、surface container 和留白让相似信息成组，不同任务分开。
4. **用尺寸与位置提高效率**：高频或关键动作用更大的点击区域；移动端主操作放在拇指易达区域。
5. **表达性要有节奏**：先做清楚、克制的结构，再在 1–2 个 hero moment（启动、呼吸练习、成功、空状态）使用大字号、形状 morph、鲜明色块。太多 Expressive 手法会互相抢戏。
6. **测试再优化**：用真实用户和真实上下文验证；官方 Aura 案例从“设置项抢戏”的 v1 收敛为“主按钮/呼吸动画唯一焦点”的 v2。

### 可迁移的 Do / Don’t

| Do | Don’t |
| --- | --- |
| 用一个最高强调动作结束页面流程 | 同时放两个 filled 主按钮或 FAB + 高强调 toolbar 争夺注意力 |
| 先保证文字可读、触控可达、焦点可见 | 为了“酷”牺牲对比度、标签或可操作性 |
| 用留白和容器分组内容 | 用大量分割线、重阴影、不同颜色切碎界面 |
| 用强调样式标记真正的高亮时刻 | 所有标题都加粗、所有图表都上高饱和渐变 |
| 改变一个 seed 或 token，观察整站一致更新 | 在各组件里复制粘贴色值导致主题漂移 |

## 3. 设计令牌：三层结构与上下文

Token 是命名的设计决策，名称表达用途，值可被替换：

| 层 | 前缀 | 作用 | 例子 |
| --- | --- | --- | --- |
| Reference（引用） | `md.ref` | 提供全部允许的原始值或调色板 tone | `md.ref.palette.primary40`；字重、字体、原始尺寸 |
| System（系统） | `md.sys` | 表达语义与主题；按上下文（light/dark、对比度、平台）映射到 ref | `md.sys.color.primary` → 亮色指向 `primary40`；暗色指向 `primary80` |
| Component（组件） | `md.comp` | 组件局部样式；应指向 sys/ref，不硬编码 hex | 按钮容器、标签、状态层、focus ring 等映射 |

**Web 实践**：组件 CSS 消费 system token（`--md-sys-color-*`）或用 component token 包装 system token；换肤只重映射 system token。颜色命名示例见 [`data/tokens/color-baseline.json`](../data/tokens/color-baseline.json)。

### 上下文（context）

Token 值可带上下文标签，如 `3P`、`Light/Dark`、`Medium/High contrast`、`Expressive/Standard`、`Mobile/Desktop`、语言文字高度。前端解析顺序为“更具体的上下文覆盖默认值”。官方交互式 token 表保留全部上下文；本 Skill 为保证 Web 可用，把 **3P 的默认 light/dark** 解析为静态 CSS，并把完整上下文表存入 `raw/source/dsdb/`。

## 4. 主题与自定义层级

### 4.1 静态 vs 动态

| 方案 | 适用 | 限制 |
| --- | --- | --- |
| Baseline static | 快速起步、后台/企业工具、iOS 或维护旧版 M3 风格 | 不做用户取色、不提供用户可控对比度 |
| Custom brand static | 品牌一致性优先、希望控制每个主色 | 团队需维护 seed 与导出的 scheme |
| User-generated dynamic | Android 壁纸/系统取色、需要个性化 | 强依赖平台；Web 需自行提供 seed 或从用户设置读取 |
| Content-based dynamic | 音乐/媒体/商品等，可由专辑封面/海报生成局部主题 | 需控制作用域；不要把语义红/绿替换成任意内容色 |

### 4.2 自定义的三条边界

- **优先重新映射颜色角色**，不要直接换组件内部 hex：例如把卡片背景从 `surface` 映射到 `surface-container`。
- **仅在需要时定义新颜色**：先尝试 static custom color（输入参考色生成 main/on-main/container/on-container）；仍不够才定义新 role。语义状态色（error、success）保持稳定，不要随内容图变色。
- **通过 Material Color Utilities（MCU）生成动态 scheme**；不要用 HSL 近似 HCT。需要更贴近 seed 时启用 color fidelity；需要让品牌色与动态主色协调时可 harmonize，但品牌色必须严格一致时不要 harmonize。

### 4.3 动态色的使用位置

- 一个屏幕最多混用 **两种来源类型的 scheme**（例如 baseline + 一个内容取色区域）。
- 内容取色应限制在与其来源相邻或相关的封闭区域；若来源图片不在屏幕上，要谨慎使用，避免用户不知颜色从何而来。
- 全屏沉浸式内容主题只用于内容驱动的时刻（媒体控制、商品介绍）；错误、警告、成功等语义色不要被替换。

## 5. M3 Expressive 的 6 个可执行变量

| 变量 | 改什么 | 初学者安全用法 |
| --- | --- | --- |
| Color | 更鲜活的配色、三档对比度、更多 accent 角色 | 换一个 seed，让 MCU 生成整组 scheme；少用纯色大面积铺满 |
| Typography | 15 baseline + 15 emphasized；可变字体 | 默认正文用 baseline；标题或关键数字可用 emphasized 或加大 |
| Motion | 弹簧物理；spatial 可过冲、effects 不弹 | 小控件 fast、常规 default、全屏 slow；按官方 Web 转换表写 CSS 曲线 |
| Shape | 10 级圆角、35 个装饰形状、形状变形 | 容器圆角随尺寸成比例；强调选中时 morph；正文密集区域别用极端装饰形状 |
| Components | 按钮 5 尺寸/2 形状、toolbar、FAB menu、loading indicator 等新形态 | 先掌握基线组件，再替换 1–2 个高价值组件 |
| Layout | 按断点自适应；新命名“breakpoints”（旧称 window size classes） | 用 rail + pane 骨架做响应式，不按设备型号写死 |

## 6. 选择技术路线

### 6.1 Material Web

- 官方 [`@material/web`](https://github.com/material-components/material-web) 是跨框架的 Web Components 库，适合 **基线 M3**；截至快照处于维护模式，不计划加入 Expressive。
- 适合：已有 Web 项目、想快速获取可靠语义与交互、接受基线 M3 外观、能自行补主题 CSS。
- 注意：若项目要求“完整 Expressive 外观”，不要承诺 Material Web 已内置；需基于本 Skill 的 tokens 自建或采用活跃社区实现并验证版本。

### 6.2 自建 token + 原生语义组件

- 最适合本 Skill 的 starter kit：现代 CSS（自定义属性、`:focus-visible`、`color-mix()`、容器查询可按需）、少量渐进增强 JS（菜单、对话框、tab、snackbar、sheet、主题切换）。
- 优先用原生元素：`button`、`a`、`input type=checkbox/radio/range`、`dialog`、`details`、`select` 等。只有原生无法满足外观/行为时才用 `role` 自建。
- 需要完整键盘模式（combobox、menu、grid、slider 双滑块）时，优先引入成熟的可访问性 primitive（如 Radix、Ark、Headless UI）再套 M3 外观，不手写不完整的 ARIA。

### 6.3 现有 UI 框架（React/Vue/Angular）

- 映射关系：把框架的颜色系统指向 M3 semantic tokens；不要让两套 token 源并行。
- 保留框架的路由/表单/状态管理；逐组件重皮，比整站大爆炸重写风险低。
- 对不同库的组件默认值（例如 Vuetify 的材料风格、MUI 的 M2 继承值）不要直接当 M3；按本 Skill 的 variant/规格重新映射。

## 7. 常见错误

- 把“Material”理解为加阴影和圆角 → 忽略层级、可用性、语义 tokens 与动效一致性。
- 全站使用 Expressive 的大标题/形状/弹簧 → 用户疲劳、层级崩塌。
- 混用 M2 与 M3 的组件规格（例如旧 36dp 按钮、旧 surface tint/elevation 映射）→ 不可预测。
- 直接从主题图 `snapshot` 复制某个 role 的 hex 到组件 → 深色/对比度/动态主题失效。
- 以内容色覆盖 error/warning → 用户无法识别风险。
- 把设计 tokens 当作“可任意增删的 CSS 变量” → 新 token 必须明确语义、归属层和降级规则。

> 完整原文：`foundations/usability.md`（含 *Applying M3 Expressive*）、`design-tokens.md`、`customization.md`、`styles/color/*`。
