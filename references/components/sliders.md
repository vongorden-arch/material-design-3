---
title: 滑块（Sliders）
source: ../../raw/official-en/components/sliders.md
---
# 滑块（Sliders）

> 原文：[Sliders（官方英文快照）](../../raw/official-en/components/sliders.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 用于沿轨道选择数值；适合调节音量、亮度或图像滤镜强度等，一般应能呈现可用值的 **完整范围**，可用图标或标签表示数值/相对刻度。
- 值的变化必须 **立即生效**，让人在拖动手柄时就能感知选择效果。
- 三种形态选型：**Standard** 从最小值（通常是零或序列起点）选一个值；**Centered** 用于正负范围、零或默认值位于中间的情况；**Range** 用两个手柄选择最小与最大值。

## 变体与配置

- M3 Expressive（2025-05）更新：`continuous` 改称 **standard**，`discrete` 改为 **stops** 配置；新增 orientation、可选 inset icon（仅 standard）以及 XS/S/M/L/XL 尺寸。已在 Android Views 与 Jetpack Compose 更新。
- 变体可用性：Standard（M3 中称 continuous）、Centered（M3 仅 Web 有）、Range、Discrete（Expressive 中为 stops 配置）在基线中均可用；SDK 与设计稿的可用范围见下。
- 配置矩阵（原文）：水平为默认并始终可用，**垂直**仅 Expressive；默认尺寸 **XS**，**S/M/L/XL** 为 Expressive；在 Android Views（MDC-Android）有预设，其他平台以 tokens 提供，没有代码预设，需把默认 `md.comp.slider.xsmall.[...]` 换成目标尺寸的 token。
- 可选件：inset icon 默认无、Expressive 起可用；stop indicators 默认无；value indicator 默认无、可选。2023-12 的刷新已加入 centered、range、新轨道/手柄形状与动效：手柄按下时变窄，轨道滑到边缘时改变形状。

## 解剖与规格

- 六个元素：**Value indicator**（可选）、**Stop indicators**（可选）、**Active track**、**Handle**、**Inactive track**、**Inset icon**（可选）。
- 轨道表达完整可选范围：active 为最小值到手柄（range 为两手柄之间），inactive 为手柄到最大值（range 为两手柄外侧）。LTR 数值从左到右增大，RTL 反过来；垂直滑块零值在底部。
- 手柄可沿轨道拖动，选值时改形；range 用两个手柄分别选最小/最大值。原文形态图注：手柄是一条竖线，选中/按下时 **宽度收窄**。

| 属性 | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| Track height | 16dp | 24dp | 40dp | 56dp | 96dp |
| Handle height | 44dp | 44dp | 52dp | 68dp | 108dp |
| Track shape | 8dp | 8dp | 12dp | 16dp | 28dp |
| Inset icon size | — | — | 24dp | 24dp | 32dp |

- 全尺寸共用：Handle width **4dp**；Value indicator 的 label container 高 **44dp**、宽 **48dp**。尺寸图按 XS–XL 展示 padding，正文未逐项列出，查交互式 token 表。

## 状态与行为

- 交互状态：**Enabled、Disabled、Hovered、Focused、Pressed**（以及拖动过程）。原文列 9 个明暗颜色角色，含 Inverse surface、Inverse on surface、Primary、On primary、Secondary container、On secondary container 等；图注有重复项，精确映射以 token 表为准。
- 拖动：标准滑块平滑移动；带 stops 时吸附到最近档位。点选：点击轨道部位可跳到该值，有 stops 时落到最近档位。
- 值指示：与手柄交互时出现；range 同一时刻只显示一个手柄的值。若数值已在别处显示，可不启用内置值标签；也可在滑块外另设文本框，两者 **自动双向同步**，并保证 Tab 可直接移到该文本框。
- stop indicators：表示可选的预定档位，手柄吸附最近 stop；过多会拥挤难调。所有滑块默认在 inactive 轨道末端有 stop，以确保至少 **3:1** 对比度；若赛道本身已有该对比度可移除。轨道外的图标或文字也可标示范围，并代替 stop。
- 焦点先落在 **handle**；触控轻触/拖动时手柄宽度收窄并显示数值；光标悬停时指针改变，点击拖动时同样收窄并显示数值。

| Keys | Actions |
| --- | --- |
| Tab | 焦点移到滑块手柄 |
| Arrows | 按一个值或一个 stop indicator 增减 |
| Space & Arrows | 按一个更大的 interval 或一个 stop indicator 增减 |
| Home / End | 设为滑块的最小/最大端值 |

## 使用规则（Do / Don’t）

- **Do**：即时调整类设置；用图标/文字标出两端含义（如 −/+），让刻度更易理解。
- **Do**：保持同一滑块的 active 与 inactive 轨道等高；用更大尺寸提升目标面积与视觉权重；**XL 只留给 hero moment**（滑块本身是页面最重要元素）。
- **Don’t**：避免 **垂直 range slider**，两值加纵向会增加过多认知负担；不要把 centered/range 当成普通单值滑块使用。
- **Don’t**：inset icon 只用于 **standard 的 M/L/XL**，不要放在 XS/S（轨道厚度低于 40dp），也不要放在 centered 或 range 上，否则起点不清、图标会被裁切。图标应说明控制对象，无空间时从 active 移到 inactive；零值可考虑换图标（如音量变静音）。
- **Don’t**：不要堆叠过多 stop indicators；range 不要同时显示两个值指示。

## 可访问性

- 辅助技术用户应能定位滑块、沿轨道控制手柄来选择范围/数值，并获得与输入方式对应的反馈。
- 角色为 **slider**，无障碍名称通常取相邻文本标签；正确关联时先读 UI 文本再读角色。滑块外侧的加减等图标按钮角色应为 **button**，不要与滑块混读。
- 对比度：inactive 轨道末端与背景至少 **3:1**；由 stop indicator，或由达到 3:1 的图标/其他元素充当可见锚点。仅靠低对比轨道末端不够。
- 键盘键位见上表；原文另明确 Space+方向键用于更大步进，Home/End 直达两端。自建滑块时应实现相同的焦点与步进语义。

## Web 实现提示

- 以下为工程建议，不是原文规定：单值可用原生 `<input type="range">`，配 `<label for>`、`min`、`max`、`step`；需要时用 `aria-valuetext` 给出可读值（如带单位），原生已提供 slider 角色与方向键/Home/End。
- Range 需要两个 thumb：可组合两个带标签的 range 输入，或自建 `role="slider"` 的可聚焦手柄并维护 `aria-valuemin/max/now` 与键盘步进；确保两个值不交叉，外部数字输入与滑块双向同步。
- 官方 Web 在快照中仅列表实现可用；官方 Web 组件库处于维护模式，M3 Expressive 未在官方 Web 实现。Standard 之外的 Expressive 外观（垂直、包裹式轨道、inset icon、S/M/L/XL）需按本 Skill 的 tokens 自建。
