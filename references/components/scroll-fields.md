---
title: 滚动字段（Scroll fields）
source: ../../raw/official-en/components/scroll-fields.md
---
# 滚动字段（Scroll fields）

> 原文：[Scroll fields（官方英文快照）](../../raw/official-en/components/scroll-fields.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- **M3 Expressive 新引入**的组件，提供两种输入模式：**scroll**（滚动/滑动选择）与 **input**（直接输入）；用于从一组值中做富有表现力的选择，最适合数字，也可定制到其他用途。
- 可表达时间以及距离、重量、温度等计量单位；多个 scroll fields 可并排组合成多值或复合测量（如时/分/秒、盎司/升）。
- 关于时间的取舍：原文既举例用于时间与闹钟，也在 Guidelines 写明 **若用 scroll fields 选择时间，应改用 time picker**；其滚动时间选择器内建“切换文本输入”按钮。完整时间选择优先官方 time picker，专门数值/单位调节可用滚动字段。
- 不适用于精确或很长的取值：需要精确输入时改用 text field；也不要让用户滚动非常长的列表。它可与 button group 等并用，设置更具体的筛选或补充选项。

## 变体与配置

- 规模按位数分三档（原文 Recommended sizes）：**Small 1–2 位、Medium 3 位、Large 4 位**。可有限，也可无限循环；同一表单中的多个字段可组合不同计量单位。
- Expressive 可用性（快照）：Figma 设计套件可用；Jetpack Compose Expressive 可用；Android Views Expressive 不可用；Wiz Expressive 不可用；官方 Web 无实现条目。
- 尺寸自适应：字段默认 **hug contents**，只能缩到各档最小宽/高；在较大窗口可改为填满容器或指定固定尺寸。更大屏幕可考虑同时增加高与宽，使字段更舒适地填满所在容器。
- 可定制为固定大小或随可用空间自适应；为保持可用性，要 **视觉裁切 inactive values** 暗示还能滚动，且 **圆角半径不得小于 16dp**。

## 解剖与规格

- 六个元素：**Scroll field container、Inactive number、Active number、Selected scroll field container、Selected active number、Cursor**（滚动模式下 active/inactive 数值区分；直接输入时出现选中容器高亮与光标）。

| 尺寸档 | 推荐位数 | 最小宽度 |
| --- | --- | --- |
| Small | 1–2 digits | 100dp |
| Medium | 3 digits | 144dp |
| Large | 4 digits | 186dp |

- 材料建议最多用 **4 位**；确有需要可加更多位。各档最小高度只在测量图/token 中给出，正文未列出数值，见交互式 token 表。
- 颜色（明暗两套色板）：**Surface container lowest、Outline、On surface、Primary** 等六个标注，图注中 Primary 重复三次；精确元素映射查 token 表。
- 高对比度（High contrast）模式有专门适配，图例同时展示滚动输入与直接输入两种状态。

## 状态与行为

- 状态图列出 **8 种**：inactive 与 active 各四态——**Enabled、Hovered、Focused、Disabled**。
- 滚动：**滑动字段**，或 **点按 active 数值上方/下方的 inactive 数值** 来切换；松手后项目吸附并始终垂直居中；active 值颜色更深、字号增大。
- 直接输入：选中文本输入后，用 **numeric 或 standard 键盘** 输入/选择值；对字符串，选择项会根据输入的首字符 **自动补全**。此时焦点所在的 scroll field 会切换成 text field。
- 输入错误显示在滚动字段 **下方**，并把错误值高亮出来。
- 键盘：**Tab** 聚焦到 scroll field；**Space / Enter** 激活；**Up / Down** 选择列表中上方/下方的选项。

## 使用规则（Do / Don’t）

- **Do**：尽可能 **inline** 放在内容旁，便于看到周边信息；仅在无法内联时放进 popup container（优先 **non-modal dialog**）；只有界面过于拥挤、非模态不够用时才用 **modal dialog**。
- **Do**：多个并排且各跟踪不同值时，逐个清楚标注（如 hours、minutes、seconds）；自定义尺寸时保留裁切线索与 ≥16dp 圆角。
- **Don’t**：避免连续数字、**5 位及以上** 这类长列表，滚动耗时过长；应加大取值间隔，或改用 text field 等精确输入组件。
- **Don’t**：不要只提供滑动/点选而删掉键盘文本输入路径；字段旁应提供按钮切换到文本输入，或另配一个独立文本字段。Material 的 scroll time picker 内建该切换按钮，可借鉴。

## 可访问性

- 辅助技术用户应能选择或输入数值与计量单位，并能通过输入字段 **手动录入** 测量结果；因此任何 scroll field 都必须同时支持滑动与文本输入两种方式。
- 文本输入切换：在字段附近放切换按钮（如键盘图标），或提供单独文本输入框；原文强调这对键盘用户是必需的。
- 目标：所有显示的 **inactive values 点击目标最小高度 48dp**，默认延伸到容器外部（stretches outside the container by default），不要额外裁掉可点击范围。
- 键位：Tab 聚焦、Space/Enter 激活、上/下方向键选前后项；文本模式下用键盘直接输入。高对比度模式通过限制色板提升可读性，需保留其可用性。

## Web 实现提示

- 官方快照未列出任何 Web 实现；官方 Web 组件库整体处于维护模式，M3 Expressive 也未在官方 Web 实现。本组件属于 Expressive 新组件，Web 端应按本 Skill 的 tokens 自建。
- 以下为工程建议，不是原文规定：滑动模式可用可聚焦容器 + `role="listbox"`/`role="option"` 与 `aria-activedescendant` 表达当前项，或滚动选择器配 `role="spinbutton"` 与 `aria-valuenow/min/max/text`；确保 Tab、Space/Enter、↑/↓ 键位与原文一致，并保留焦点可见。
- 文本输入模式用 `<input>` 搭配 `inputmode="decimal"` 或合适的 `type`，关联可见标签；切换按钮要有明确名称。错误提示以 `aria-describedby` 关联并以 live region 通报，同时视觉高亮错误值；保留 48px 最小目标高度，不要移除可见的裁切线索。
