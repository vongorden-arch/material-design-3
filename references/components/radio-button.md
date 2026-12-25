---
title: 单选按钮（Radio button）
source: ../../raw/official-en/components/radio-button.md
---
# 单选按钮（Radio button）

> 原文：[Radio button（官方英文快照）](../../raw/official-en/components/radio-button.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Radio button 是从一组选项中做 **单一选择**的推荐控件：一次只能选中一个，选中一个会自动取消此前选中的那个；用它可以一次展示全部可用选项。
- 与 checkbox 的区别：radio **单选**，checkbox **多选**；与 switch 的区别：只有一项可从列表中选出时用 radio，不用 switch。多项独立设置用 switch，多项可同时勾选的列表用 checkbox。
- 选项数量：原文建议 **五个或更少**时使用 radio button；需要节省屏幕空间时可考虑 drop-down menu，但它会增加点击次数与认知负担。
- 标签应便于扫读，选中项应比未选中项更突出；每个选项都必须有自己的相邻标签，说明它选中的是什么。

## 变体与配置

- 只有选中/未选中两种取值形态，没有尺寸变体；本快照没有 M3 Expressive 专属改版条目。
- M3 相对 M2 的变化（What’s new）：新的颜色映射，并兼容 dynamic color。
- 颜色：选中与未选中的图形使用 **Primary、On surface variant** 两类角色；相邻文本标签使用 **on surface**，无论选中、未选中还是与控件交互都保持不变。
- 状态图：Enabled、Hover、Focus、Pressed、Disabled。选中与否是值状态，与上述交互状态叠加。

## 解剖与规格

- 三个元素：**Selected icon、Unselected icon、Adjacent label text**；标签描述该选项选的是什么。

| 属性 | 值 |
| --- | --- |
| Icon size | 20dp |
| State layer size | 40dp（Target 内的状态层） |
| Target size | 48dp |

- 原文正文只给出以上三项数值；选中环、内圆点的更细尺寸与描边宽度由 token 表/图定义，本页不推测。

## 状态与行为

- 点击或轻触 **图标或标签** 都能完成选择；选中新项时自动取消同组旧项。
- 生效时机：通常应立即生效（如切换主题）；原文限定，若位于需要点击保存的 dialog 或页面中，则随该容器一起提交。
- 初始值：Guidelines 要求纵向排列并“始终有一个选项处于选中状态”；可访问性章节同时说明，radio group 可以一开始已选中一项，也可以一项都未选中，需要从两者中按场景取舍。
- 一经选中，整组不能通过再次点击当前项来取消；若要允许“都不选”，应额外提供 **Not applicable** 或 **No option** 这样的 radio，或提供单独的 **Clear selection**。

## 使用规则（Do / Don’t）

- **Do**：用于一组互斥选项、排序/筛选/语言等需要一次看全所有选择的场景；选项默认值明确时预选推荐项。
- **Do**：纵向堆叠列出（stacked layouts 是常见形态），每个选项紧邻自己的清晰标签。
- **Don’t**：不要嵌套 radio button；原文明确 Avoid nesting radio buttons。
- **Don’t**：不要让多个 radio 同时选中；需要多选时改用 checkbox。
- **Don’t**：避免横向并排的 radio 列表；也不要把它做成可随意反选的开关。

## 可访问性

- 辅助技术用户应能定位到 radio、选择它，并按输入方式得到反馈；标签与图标都可点选。
- 焦点与键位（原文表格）：

| Keys | Actions |
| --- | --- |
| Tab | 进入组内，聚焦已选中的 radio；若都未选，聚焦第一个 |
| Shift + Tab | 进入组内，聚焦已选中的 radio；若都未选，聚焦最后一个 |
| Arrows | 在组内移焦点并选中上一个/下一个；首尾循环 |
| Space | 选中当前聚焦的 radio；已选中则无动作 |

- 组内方向键 **同时移动焦点并改变选择**，不是只移动焦点；未选中组用方向键进入时也会选中相应项。
- 密度：不要默认启用 density，否则目标低于 Material 推荐的 **48×48 CSS px**；提供让用户主动选择高密度的方式，切换密度的控件也至少 48×48 CSS px。
- 标注：组的无障碍名称通常取自组标题，角色为 **Radio group**；单个 radio 的无障碍名称通常等于其相邻文本。正确关联时，屏幕阅读器先读界面文本，再读角色。

## Web 实现提示

- 以下为工程建议，不是原文规定：用 `<fieldset>` + `<legend>` 提供组名，或 `role="radiogroup"` 配合 `aria-labelledby`；组内用同名 `<input type="radio" name="...">` 与各自的 `<label>`，由原生语义保证互斥和方向键切换。
- 不要给每个 radio 额外绑定 `aria-checked` 又叠加原生状态；让原生 checked 状态映射给辅助技术。若要“清空选择”，按原文额外给出单独按钮或“不适用”选项，而不是让当前项可取消。
- 官方 Web 实现在快照中列为可用，但官方 Web 组件库处于维护模式；M3 Expressive 未在官方 Web 实现。需要 Expressive 外观或精确的 20/40/48dp 规格时，按本 Skill 的 tokens 自建样式。
