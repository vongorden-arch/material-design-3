---
title: 复选框（Checkbox）
source: ../../raw/official-en/components/checkbox.md
---
# 复选框（Checkbox）

> 原文：[Checkbox（官方英文快照）](../../raw/official-en/components/checkbox.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 适合：从列表中选 **一个或多个**选项；呈现带子选项的列表；在桌面环境开启或关闭某一项；把相似选项在视觉上成组。标签应便于扫读，选中项应比未选中项更突出。
- 三种选择控件的分工（原文明确）：**checkbox** 选列表中的多个相关选项；**radio button** 选列表中的单个选项；**switch** 选独立或说明更长的选项（如设置项）。
- 多选列表不要用 switch：checkbox 能暗示各项彼此相关，而且比一排 switch 占用更少空间。

## 变体与配置

- 状态形态：**unselected / selected / indeterminate**。indeterminate 用于父项下只有部分子项被选中的情况。
- M3 相对 M2 的变化：新的颜色映射并支持 dynamic color；新增 indeterminate 状态，以及 unselected、selected、indeterminate 三者各自的 **error** 状态。
- 本快照没有列出独立的尺寸变体，也没有 M3 Expressive 专属改版条目；原文的“配置”主要是上述状态与布局方式。
- 响应式布局：在 expanded 断点，可把 checkbox 放进 side sheet 等受约束区域，集中组织相关筛选控件。

## 解剖与规格

- 解剖两部分：**Container**（容器）与 **Icon**（选中/不确定标记，居中）。

| 属性 | 值 |
| --- | --- |
| Container size | 18dp |
| Container corner shape | 2dp |
| Icon size | 18dp；中心对齐 |
| State-layer size | 40dp |
| Target size | 48dp |

- 颜色：相邻文本标签使用 **on surface**，无论控件或标签处于何种交互状态都不变；状态层与图标通过 token 取色，原文以明暗两套色板图展示，未在正文中逐项命名完整角色表。

## 状态与行为

- 交互状态图列出 **Enabled、Disabled、Hovered、Focused、Pressed**；另有未选中/选中/不确定及对应 error 外观。
- 列表中可同时选中多个 checkbox，某项的选中与否不受同组其他项影响。
- 父—子规则：父项选中 → 所有子项选中；父项取消 → 所有子项取消；**部分而非全部**子项选中 → 父项进入 indeterminate；此时选中不定态父项会选中全部子项。
- 选中后应立即、清晰地反馈状态；若用 checkbox 开关某功能，动作应当 **立即执行**，不等待保存。

## 使用规则（Do / Don’t）

- **Do**：用多选列表、子选项组、桌面即时开关、相似选项筛选；用父项提高批量全选/全取的效率。
- **Do**：父项与子项保持同步，父项的三种状态按上述规则推导。
- **Don’t**：不要用 checkbox 做“只能选一个”的列表，那属于 radio button；也不要在多选列表里改用 switch。
- **Don’t**：不要把勾选后仍需再点“保存”才生效的批量选择伪装成立即生效的设置项；原文要求开/关动作立即执行。
- **Don’t**：不要对用户隐藏父项的不定态：部分选中时必须显示 indeterminate，而不是假装全选或全不选。

## 可访问性

- 辅助技术用户应能定位 checkbox、切换其开/关，并按输入方式获得恰当反馈；**文字标签本身也可点击**来切换，不能只让 18dp 图形可点。
- 标签：单个 checkbox 的无障碍名称通常就是相邻文本标签；文本若正确关联，屏幕阅读器先读界面文本，再读组件角色。
- 密度：不要默认启用 density，否则目标会低于最佳实践的 **48×48 CSS px**；应让用户主动选择更高密度布局或主题，且用于切换密度的控件每个也至少 48×48 CSS px。
- 键盘：原文 Keyboard navigation 表出现的是 chip 文案，疑为模板复用，照录如下，不能据此推断 checkbox 的专属键位。

| Keys（原文表） | Actions（原文表） |
| --- | --- |
| Tab | Moves focus to enabled chip or chip group |
| Space or Enter | Activates, selects, or deselects the focused chip |
| Backspace or Delete | Removes currently focused input chip |
| Arrows | Moves focus between chips |

- 原文可访问性正文只明确了“可定位、可切换、有反馈”与“标签可点选”，没有给出自洽的 checkbox 键位表；工程上应保证焦点可见、键盘可完成切换。

## Web 实现提示

- 以下为工程建议，不是原文规定：优先用原生 `<input type="checkbox">`，配合 `<label for>` 或包裹式 label，天然获得标签点击与空格切换。
- indeterminate 只能用 JS 设置 `input.indeterminate = true`，不是 HTML 属性；若自建三态父项，用 `role="checkbox"` 与 `aria-checked="mixed"`，并同步维护 `indeterminate`。
- 错误态用 `aria-invalid="true"` 并通过 `aria-describedby` 关联错误说明；不要仅靠颜色区分选中、禁用或报错。
- 官方 Web 实现在快照中列为可用，但官方 Web 组件库处于维护模式；M3 Expressive 未在官方 Web 实现。需要 Expressive 风格或精确的 2dp 圆角、error/indeterminate token 时，按本 Skill 的 tokens 自建样式。
