---
title: 菜单（Menus）
source: ../../raw/official-en/components/menus.md
---
# 菜单（Menus）
> 原文：[官方英文快照 · Menus](../../raw/official-en/components/menus.md) ｜ 需逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Menu 是**临时出现的动作集合**，浮在所有常驻 UI 前面；需要动作一直在屏幕上可见时改用 **toolbar**。
- 入口很多：icon button、split button、button、text field、filter chip、选中文本等；**context menu** 针对图片、链接、选中文字等特定元素，通常由右键、触控板双指轻点等 secondary click 打开，触屏也可 press-and-hold。
- 常用形态包括 overflow menu、文本框 dropdown、select menu、context menu。它比一排 radio button 或 chips 省空间。
- Compact 小屏可改为 **bottom sheet**，容纳更多项与更长标签；medium/expanded 上菜单最能在上下文里显示，大屏还可显示更多项并用 submenu 组织复杂选项。
- Menu 承担轻量动作/选项选择，不应当作持续可见的工具栏或整页导航；后者使用 toolbar、navigation rail 等对应组件。

## 变体与配置

- **M3 Expressive（2025-11）新增 vertical menus，推荐新设计使用**：圆角、新形状/配色、选中态与更精细的 submenu motion；Android 可用 gap 做弹性分组。Baseline menu 仍可用，但少了最新形状、色彩、选择态与动效。
- 色彩映射：**Standard** 基于 surface、视觉强调较低；**Vibrant** 基于 tertiary、更醒目。两者都可与 dynamic color 配合，vibrant 应**克制使用**。
- 布局：Expressive vertical menu 可分 **standard / grouped**，grouped 用 gap 或 divider 分组。Baseline 为方角、标准色。
- 平台差异：Android Views 的 Expressive 列 Unavailable；Compose/Flutter 有通用实现，Compose Expressive 可用；**Web 通用 menu 可用、Web Expressive 不可用**。Gaps 不在 Web 提供，Jetpack Compose 当前不支持 submenu；Web 可开 submenus。
- 可选 anatomy：label text、leading icon、trailing icon、badge、trailing text、container、supporting text、gap、divider等；复杂内容可占 swappable slot，但保持菜单项 padding 与行为规则。
- Web 专属 density 等级 **0 到 −3**：增大 density 会减少上下 padding，压缩菜单；这是 Web 的 spacing 配置。

## 解剖与规格

- 菜单项由文本、leading/trailing icon、键盘命令等组成；**仅在不满足条件时显示 disabled，不要删除该项**，让用户知道动作存在但暂不可用。
- **Expressive vertical menu 的 padding、尺寸、形状未在正文列数字**，以交互式 token 表为准；baseline 的明确数值如下表，不可混作 expressive 规格。

| Baseline 属性 | 值 |
| --- | --- |
| Container width | 最小 112dp，最大 280dp |
| Corner radius | 4dp |
| Label alignment | 垂直居中、水平 start |
| 左右 padding（有无 icon） | 均 12dp |
| List item height | 48dp |
| 元素间 padding | 12dp |
| Leading/trailing icon | 24dp |
| Divider | 高 1dp、宽动态、上下 padding 8dp |

- **Gaps vs dividers**：gap 更能表达分组且更具 Expressive 形状；一类菜单限 **1–2 个 gap**，不要改其尺寸，**scrollable menu 不用 gap**。Divider 更克制，用于可滚菜单、文本框 dropdown 等不适合 grouped 的场景；**Web 以 divider 分隔**。
- Slots 适合图像、进度指示、色样等简单内容；每个嵌套元素只做一个动作，保持同样 padding，target 至少 **48×48dp**。不要把 button、switch 或其他直接动作塞进菜单项。

## 状态与行为

- 菜单项可 Enabled、Disabled、Hovered、Focused、Pressed；Expressive 还有 Active（主菜单揭示 submenu）。Selected 时形状与颜色改变，默认选中/未选对比 **3:1**，建议再加 checkmark 等第二线索。
- Focus 跟当前 hovered/focused submenu；多项 submenu 间移动时，聚焦的 submenu 圆角更圆、失焦的更方，表达当前焦点。
- **打开**：点按触发行，或右键/长按等明确动作；菜单位于窗口边缘相对处，一般出现在触发器下方、旁边或前方。若会被裁切，自动改为在触发器的左、右或上方出现；顶部触发向下展开，底部触发向上展开。
- Motion：enter/exit transition 建立菜单与触发器的关系；展开时触发器呈 pressed；触摸选中项有 ripple。桌面等密集产品可 instant open 以减少动效。
- Submenu 应开在父项**旁边且不覆盖父项**，大屏最适合；指针从父项到子菜单时 Web 有 **magic triangle** 保持展开。Compose 无 submenu，不跨平台承诺。
- Scrolling：不能一次显示完时可滚，并显示**持续可见的 scrollbar**；此时不用 gap。支持与文本框组合成 combo box/autocomplete，输入时高亮最近匹配或过滤匹配项。
- 打开后触发按钮/icon button 视觉不变，只加 pressed，即使由快捷键打开亦然；选择菜单项后也不会把 overflow 图标替换为所选值。
- **Single-select**：一次一个，选新项自动取消前项。**Multi-select**：多个项可同时选中，菜单保持打开直至用户主动 dismiss。
- 退出预期：选中某选项、点 `Escape`/菜单外部、系统 back。关闭后焦点去向由 app 流程决定。

## 使用规则（Do / Don’t）

- **Do**：用菜单承载临时附加动作；优先通过 overflow、dropdown、select、context menu 等熟悉模式触发；将同类动作分组。
- **Do**：Expressive 菜单用 gap 或（必要时）divider 组块；Vibrant 只在需要更高强调时使用；Standard 足够时保持克制。
- **Do**：动作暂时不可用就 disabled；slot 用图/色样/进度等简单内容；触发器与菜单项的文字保持清楚、语义一致。
- **Don’t**：不要把动作栏常驻内容藏进 menu 代替 toolbar；不要在 scrollable menu 用 gap；不要放 3 个以上 gap 或随意改 gap 大小。
- **Don’t**：不要在菜单项内嵌 button、switch 等独立可操作控件，也不要给一个嵌套项多个动作；可能破坏键盘与读屏。
- **Don’t**：不要让 submenu 盖住父项；不要默认在手机小屏展开多级 desktop 式菜单，应评估 bottom sheet 等替代。
- **Don’t**：不要把 disabled 项直接隐藏；不要用无 scrollbar 的滚动画法，或在 Web 假装有 gap 分组。

## 可访问性

- 辅助技术应能导航到菜单、打开/关闭、在项间移动并选择。打开时**初始焦点在第一项**；`Tab` 进入菜单，之后以方向键为主。
- 键盘：`Space`/`Enter` 对关闭菜单打开它/子菜单，对打开菜单选择项；`Up`/`Down` 对关闭菜单可打开，对打开菜单移到上/下一项；`Left`/`Right` 开/关子菜单；按字母跳到下一个以该字母开头的项；`Escape` 关闭。
- 退出可用选择项、`Escape`、点外面或系统返回；关闭后恢复或转移焦点要符合 app 的任务流。
- **Disabled 项可接焦点但不可选**；**divider 与 gap 不可接焦点**。键盘/读屏仍需能听到禁用的原因或知道它存在。
- 选中不能只靠颜色：Expressive 默认形变+颜色并有 **3:1** 对比，仍推荐 checkmark；多选与单选的状态要能由辅助技术读出。
- 标签：无障碍名称通常等于菜单项文本。原文 role 表：Web 为 **menu item**，Android Views/Jetpack Compose 为 generic actionable element。带文本的 icon 标为 **decorative**，避免重复念图标信息。
- Slots 的 target 至少 **48×48dp**，沿用相同 padding；不要加入嵌套直接动作。Magic triangle 仅 Web 鼠标探索行为，不能成为键盘或触屏的唯一可达方式。

## Web 实现提示

- **原文状态**：Web 通用 Menu 为 Available；**Web Expressive 为 Unavailable**，且原文明确指出 **gaps not currently available on web**。官方 Material Web 库处于**维护模式**，**Expressive 尚未在官方 Web 实现**；vertical/vibrant/grouped 外观按本 Skill 的 tokens 自建。
- 语义建议（非原文 API）：overflow 触发器用 `<button aria-haspopup="menu" aria-expanded aria-controls>`；浮层可用 `role=menu`，项为 `menuitem`（可勾选状态用相应 `menuitemcheckbox`/`menuitemradio`，属实现建议），分隔线 `role=separator`。
- 按原文实现首项焦点、`Up/Down`、字母跳转、`Left/Right` 子菜单、`Escape` 关闭；把焦点限制在浮层内，关闭后将焦点还给触发器。纯文本+图标时 icon `aria-hidden=true`，accessible name 对齐可见文本。
- Web 用 divider，不用 gap；滚动时保留可见 scrollbar，避免用隐藏滚动条造成“不可滚”的错觉。Density 通过减小上下 padding 实现，但别压到不可操作。
- Submenu 用相邻定位与足够 hover 桥接区域（magic triangle）；触屏应有显式点击路径。Context menu 的自定义替代不能抹掉浏览器/系统原有键盘与辅助访问方式。
