---
title: 开关（Switch）
source: ../../raw/official-en/components/switch.md
---
# 开关（Switch）

> 原文：[Switch（官方英文快照）](../../raw/official-en/components/switch.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Switch 最适合 **调整设置和其他独立选项**，表达二元选择：on/off、true/false；开关状态应当一眼可辨。
- 生效时机：切换后的效果必须 **立即开始**，不需要再保存；用于立即启用或停用某功能。
- 与 radio button：若一组条目可各自独立控制，用 switch 而不是 radio；radio 表示一组选项中只能选一个。
- 与 checkbox：多选相关选项列表、或选完还要点按钮统一保存时用 checkbox，不用 switch。
- 与 connected button group：switch 只能表达“单一选项的开/关”，不能表达互斥的对立选项（如 List view vs Map view），那应使用 connected button group；switch 也不能替代 call-to-action button。

## 变体与配置

- M3 相对 M2：视觉呈现更易访问；新的颜色映射满足非文本对比度要求并支持 dynamic color；handle 内可选图标；track 更高更宽（M2 的圆形 handle 会伸出轨道边缘）。
- 三种配置：① 不带图标；② 仅选中态显示图标；③ 选中与未选中态都显示图标。
- 本快照该页没有单列 M3 Expressive 改版条目，也没有尺寸档位或已弃用变体。
- 颜色：原文列出 **Surface container highest、Outline、Primary、On primary、On primary container** 等角色（明暗色板图共六项，图注中 Outline 重复出现）。相邻主标签用 **on surface** 且不随交互改变；支持性文字可用 **on surface variant**。

## 解剖与规格

- 三个元素：**Track**（轨道）、**Handle**（手柄，原称 “thumb”）、**Icon**（可选，位于 handle 内）。

| 元素 | 属性 | 值 |
| --- | --- | --- |
| Track | 高 × 宽 | 32dp × 52dp |
| Track | Outline width / Shape | 2dp / `md.sys.shape.corner.full` |
| Handle | 未选中 高 × 宽 | 16dp × 16dp |
| Handle | 选中 高 × 宽 | 24dp × 24dp |
| Handle | 带图标 高 × 宽 | 24dp × 24dp |
| Handle | 按下 高 × 宽 | 28dp × 28dp |
| Handle | Shape | `md.sys.shape.corner.full` |
| State layer | Size / Shape | 40dp / full |
| Target | Size | 48dp |
| Icon | Size（选中、未选中） | 16dp |

- 未给出独立的字号/字体样式数值；正文数值以本表和 token 为准。

## 状态与行为

- 交互状态：**Enabled、Hovered、Focused、Pressed、Disabled**；值状态为 on / off。
- 切换成功时，handle 滑到轨道另一端；选中态 handle 更大（24dp），按下时为 28dp，同时对应动作立即生效。
- 触控：轻触或拖动时 handle 变大作为反馈。光标：悬停（无论开或关）时 hover 区域扩大，指针变为手形；点击时 handle 变大。
- 可选图标必须清晰传达开/关，例如未选中用 **X**、选中用对勾；不要用月亮/铅笔这类含义模糊或非二元的图标。
- 标签始终与 switch 成对出现、简短直接，描述“开启时控件做什么”；不要把 “On/Off” 等文字塞进 switch，字号过小不可访问，需要强化时用合适的图标。

## 使用规则（Do / Don’t）

- **Do**：设置页、独立功能开关、立即生效的二元状态；通常纵向堆叠排列，形成清晰的设置列表。
- **Do**：用内联标签说明开启后的效果；用二元图标（对勾/叉）降低误读。
- **Don’t**：不要用 switch 在多个列表中“勾选后再保存”，改用 checkbox；不要用它替代提交/操作按钮。
- **Don’t**：不要用它表示 List/Map 之类的对立视图；用 connected button group。
- **Don’t**：不要把长标签或文字放进轨道/handle，也不要使用需求保存才生效的 switch。

## 可访问性

- 辅助技术用户应能用键盘或 switch input 定位到开关、切换开/关，并按输入方式得到反馈。
- 初始焦点直接落在 **handle**（组件的主要交互部分）。键位：

| Keys | Actions |
| --- | --- |
| Tab | 焦点落到 switch handle |
| Space 或 Enter | 将 handle 开/关切换 |

- 标签：正确实现时无障碍名称取相邻标签文字；屏幕阅读器先读界面文字，再读角色。可见标签含糊时应补充更描述性的无障碍名称，例如可见 “Photo album” 可配 “Photo album access”；更好的做法是直接把可见标签写清，减少两套文字不一致。
- 密度：不要默认启用 density，否则目标会低于最佳实践的 **48×48 CSS px**；提供让用户选择更高密度布局/主题的方式，切换密度的目标也至少 48×48 CSS px。

## Web 实现提示

- 以下为工程建议，不是原文规定：需要严格匹配“Space 或 Enter 都切换”时，用 `<button type="button" role="switch" aria-checked="true|false">` 并关联可见标签（`aria-labelledby` 或包裹文本）；按钮原生同时响应 Space 与 Enter。
- 也可以用原生 `<input type="checkbox" role="switch">` 配合 label；它在浏览器里通常只以 Space 切换，Enter 可能提交表单，采用前需验证是否符合原文键位要求。状态变化应立即提交，不要做“保存后再生效”的表单开关。
- 视觉上保留可见的开/关线索（handle 位移、尺寸变化、对勾/叉图标），不要只靠颜色；焦点环与禁用态要保持可辨。
- 官方 Web 实现在快照中列为可用，但官方 Web 组件库处于维护模式；M3 Expressive 未在官方 Web 实现。需要精确的 32/52dp 轨道、28dp 按下 handle、full 圆角或图标配置时，按本 Skill 的 tokens 自建样式。
