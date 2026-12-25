---
title: 纸片（Chips）
source: ../../raw/official-en/components/chips.md
---
# 纸片（Chips）

> 原文：[Chips（官方英文快照）](../../raw/official-en/components/chips.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Chips 帮助用户输入信息、做出选择或筛选内容，让当前任务更快更顺手；它们是 **次要选择**（细化结果、提供附加选项），开始/结束任务等主要选择用 buttons。
- 按用途分：操作用 assist chip；筛选结果用 filter chip；产品生成的内容用 suggestion chip；人输入/生成的内容用 input chip。
- **M3 Expressive 重要变更**：只保留 **filter** 与 **input** 两种推荐变体（它们都是 multi-action，功能无法由按钮替代）；**assist** 与 **suggestion** 不再推荐，迁移为 **XS button**（方形外观，outlined 或 elevated）。Expressive 在 Compose 代码中亦称 “vibrant”。
- 相邻控件：filter chips 可替代 button group、多选 button group 或 checkbox 来做列表/搜索结果筛选；input chips 常与文本输入框或搜索配对；基线 assist 代表跨 app 的智能/自动上下文动作，基线 suggestion 代表动态生成的建议。

## 变体与配置

| 变体 | M3 | M3 Expressive |
| --- | --- | --- |
| Filter chip | Available | Available，新形状与颜色 |
| Input chip | Available | Available，新形状与颜色 |
| Assist chip | Available | 不推荐，改用 XS button；仅基线有 |
| Suggestion chip | Available | 不推荐，改用 XS button；仅基线有 |

- 配置：filter 有 **elevated / outlined**；input 有 **default / avatar**。avatar 配置会加大圆角并加前置图像，用于 **people chips**（人物信息与动作的最小表示，选中与未选中均完全圆角）。两种 style、两种 input shape 在 M3 与 Expressive 都可用。
- Expressive 样式（2026-08）：未选中圆角 **12dp**，选中态 **fully rounded**；filter、assist、suggestion 的图标色改用 **on surface variant**（替代 primary）；assist、suggestion 的标签色改用 **on surface variant**（替代 on surface）。基线变体仍可用，但没有最新颜色与圆角。
- 历史：2024-08 描边由 **outline** 改为 **outline variant**；M2→M3 基线改为圆角矩形、action chips 拆为 assist/suggestion、choice chips 归入 filter chips 的子集。

## 解剖与规格

- Expressive filter/input 四元素：**Container、Label text、Trailing icon、Leading icon**。基线 assist/suggestion 三元素：Container、Label text、Leading icon。
- 前导图标 **18dp**，前导圆形图像/头像 **24dp**。Expressive filter/input 的高度、完整内边距未在正文表格单列，仅见图示与交互式 token 表；以下为正文明确给出的对比：

| 属性 | Baseline | M3 Expressive |
| --- | --- | --- |
| Filter：元素间距、带图标时左右内边距 | 8dp、8dp | 4dp、4dp |
| Filter：未选中圆角 | 8dp | 12dp（选中全圆角） |
| Input：头像右内边距、元素间距 | 8dp、8dp | 4dp、4dp |
| Input：圆角 | 8dp（people chips 全圆角） | 12dp（选中与 people 全圆角） |

- 基线 assist 与 suggestion 共用：高 **32dp**、圆角 **8dp**、图标 **18dp**；标签垂直居中、水平 start 对齐；无图标左右内边距 **16dp**，带图标 **8dp**，元素间距 **8dp**。
- 多动作：filter/input 每个动作的点击目标至少 **48×48dp**；filter 左目标选中、右目标打开更多筛选菜单；input 左目标选中并准备编辑或移动、右目标（**Remove** 图标）删除。带动作的 chip 最小宽度 **88dp**，以容纳两个 48dp 目标；trailing icon 必须有 48×48dp 目标且不干扰主操作（选中、编辑、拖动）。
- 颜色（Expressive filter/input）：**Outline variant、On surface variant、Secondary container、On secondary container、Surface container low**（outlined 时可选）。基线色板另含 On surface、Primary 等：assist 用 on surface / outline variant / primary；suggestion 以 outline variant、on surface variant 为主；精确元素映射以 token 表为准。

## 状态与行为

- Filter 与 input 均区分 selected / unselected，各自有 **Enabled、Disabled、Hovered、Focused、Pressed、Dragged** 六种交互状态；基线 assist/suggestion 也展示这六种。assist/suggestion 是单动作，**不可切换、没有选中态**。
- Filter：点击 chip 切换选中，可同时选中/取消多个；整套 chips 应统一为 **single-select 或 multi-select**，同一页面不要混用行为。与菜单组合时打开一小组可选值；紧凑窗口中应让 **整枚 chip** 都能打开菜单，否则目标过小不可访问。
- Input：由用户文本转换而来，选中后可编辑；Backspace 在光标位于 chip 前时先选中整枚 chip，再按一次 Backspace 删除。同一字段可放多枚，可重排或移到别的字段；可通过 container transform 展开显示更多信息；也可作为自定义 filter chips。
- 基线 assist：动态、按上下文出现，可触发动作、显示进度/确认，文案随状态变化（如 Save → Saved）；放在主要内容之后（卡片下方或屏幕底部常驻）。基线 suggestion：根据意图动态给出回复/搜索词，随上下文用名词或短句。

## 使用规则（Do / Don’t）

- **Do**：用 filter 细化列表或搜索结果，标签写要 **包含** 的分类名词，避免 “Exclude images” 这类否定短语；可选前置对勾强化选中。
- **Do**：使用多枚选项；太高时集合可横向滚动，否则换行，标签放不下时截断。Chip 之间保持 **8dp** 间距与 48×48dp 目标；标签尽量 **≤20 字符**，可省略冠词等语法成分。
- **Do**：直接放在页面/表面时用 outlined；位于图片或动态背景上时用 elevated。按下反馈用 ripple，不用 elevation 变化表示。
- **Don’t**：不要只用一枚 filter chip 呈现唯一选项；不要在同一页面混用单选与多选 chip set；Expressive 中不要再用 assist/suggestion chip，改用 XS button；不要把 chips 用作主要行动按钮。
- **Don’t**：input chip 的 trailing Remove 图标是必需的，不能省；固定宽度不足时不要省略删除动作。RTL 下 trailing icon 仍贴末端（LTR 为右，RTL 为左）。

## 可访问性

- Chip 标签与背景至少 **3:1** 对比；需用次级线索表明可交互，任选其一：在组前加引导标签（如 **Select type**）；提供页面语境（如 **Filter results**）；用 **outline** 替代 outline variant 使描边达 3:1；或使用带动作性的标签（如 **Turn on lights**）/前导图标。
- 溢出与回流：一行放不下时提供一次看全的方式，避免只能滚动。**Reflow**：前置 “Show all” 按钮把集合重排并撑开，整体下移下方内容腾出空间；**Menu**：前置按钮在菜单中预览全部分类，不移动下方内容。
- 密度：不要默认启用 density，否则目标低于标准 **48×48 CSS px**；提供高密度选项，用于切换的控制目标也保持至少 48×48 CSS px。
- 键盘：**Tab** 移到可用 chip 或 chip set；**Space / Enter** 激活、选中或取消聚焦的 chip；**Backspace / Delete** 删除当前聚焦的 input chip；**Arrows** 在 chips 间移动焦点。多选集合中可同时选中多个，但焦点一次只在一枚上，逐个聚焦并选中。
- 标注与角色：chip 无障碍名称即其标签文本，附加动作（如 **Remove**）单独标注；角色一般为 **Button**，**single-select chips** 例外用 **Radio button**。删除 input chip 两种方式：聚焦并激活尾部关闭按钮，或按 **Delete** 删除整枚。

## Web 实现提示

- 以下为工程建议，不是原文规定：多选 filter 用 `<button type="button" aria-pressed>`，整组加可见组名；单选 filter 用 `role="radio"` + `aria-checked` 置于 `role="radiogroup"` 容器；input chip 以列表呈现，右侧 Remove 用独立 `<button aria-label="Remove …">`，同时监听 Backspace/Delete。
- Assist/suggestion 在 Expressive 中直接用按钮语义；不要把已废弃的 chip 外观包在按钮里当按钮用。确保按钮可聚焦、有可见焦点，命中区至少 48×48px，多动作 chip 容器最小宽 88px。
- 官方 Web 在快照中仅列基线 chips 实现可用，M3 Expressive 在官方 Web 不可用，且官方 Web 组件库处于维护模式。Expressive 的 12dp→全圆角、选中/未选中颜色重映射、people chips 与 XS button 迁移，需要按本 Skill 的 tokens 自建或使用已支持 Expressive 的平台实现。
