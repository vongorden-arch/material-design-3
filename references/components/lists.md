---
title: 列表（Lists）
source: ../../raw/official-en/components/lists.md
---
# 列表（Lists）
> 原文：[官方英文快照 · Lists](../../raw/official-en/components/lists.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 列表是文字、图标、图像等元素的**纵向组**，用于帮助用户找到并操作某个条目，也用于单选/多选离散项；按字母、数字等逻辑排序，条目简短、可扫读、格式一致。
- 优先用 **expressive list**；它提供分段视觉、圆角、强调选中态和可定制 slots。Baseline list 仅适合存量维护，新设计不再推荐。
- 它是图像、文字、动作的紧凑组合；大屏可改用 **cards** 或 **carousel**，或保留列表并采用 list-detail 双栏，而不是把手机列表机械放大。
- 断点：**compact** 时列表 edge-to-edge，点条目进入详情页；**medium / expanded** 可同一视图并列列表与详情；更宽时可转 carousel。compact 可到 expanded 变双列，并调整每条显示的信息量。

## 变体与配置

| 维度 | 可用配置 | 要点 |
| --- | --- | --- |
| 代际 | Expressive / Baseline | 2025-12 加入 expressive；baseline 仍可用，但缺新形态、选中处理与 slots |
| 视觉 | Standard / Segmented | 纯视觉选择，不改变行为；segmented 使用分组感与圆角 |
| 选择模式 | Single-action / Multi-action / Single-select / Multi-select | 另有 non-interactive；同一列表同一时刻只能一种模式 |
| 交互 | Expand / collapse、Swipe to reveal | Swipe 仅 Android Views；Web 不提供官方滑动交互 |

- 颜色走 token 与动态色：涉及 `Surface`、`On surface`、`On surface variant`、`Outline variant`、`Primary container`、`On primary container` 等角色；不要写死配色。
- Slots 分为 **leading、content、trailing**，且需自行编写并维护。Leading 可放头像、复选框、图标、图片、单选按钮、switch、视频缩略图；content 放标签、辅助文字及附加文本；trailing 可放选择控件、图标、icon button、文本。
- Leading/trailing slot 必须比 content 窄，content 是最宽的中部。Badge 在 Web 不支持；leading 的 badge 扩展也须核对平台支持。

## 解剖与规格

- 必需：**container + label text**。可选：overline、supporting text、trailing text、trailing icon、divider、leading avatar/icon/media（图片或视频）。
- 高度由条目内最高元素决定：**56dp、72dp 或 88dp**。通常垂直居中；高度 **≥88dp 或文字达三行及以上**时改为顶部对齐。
- 选中形状变形：未选中为 **内侧 4dp、外侧 16dp** 圆角；选中为四周 **16dp**。Baseline 条目为方角，不具此形态规则。
- 基线测量的明确值：label 左 padding 16dp；leading 左 padding 16dp；trailing 左/右 padding 16/24dp；target 48dp。Leading icon 顶部 padding 8dp，高度 ≥88dp 时 12dp。Divider 上下 padding 0dp，可满宽或左/右 inset 16/24dp。
- icon button 高度是动态的，自动撑满列表项高度。Expressive 其余 padding、间距与尺寸以交互式 token 表为准；原文正文未再单列固定数值。

## 状态与行为

- 条目状态：enabled、disabled、hovered、focused、pressed、dragged；选中条目也分别呈现这些状态。选中态作用于**整个条目**，带复选框时条目和控件同时显示选中。
- **Single-select**：配 radio button，不支持多动作、不能有次级嵌套动作，不应使用 checkbox。
- **Multi-select**：可同时开启多项，适合 checkbox 或 switch，不能有次级嵌套动作，不应使用 radio button。
- **Single-action**：整个条目执行一个动作（如跳转），不能含次级动作，也不能切换成持久选中态。
- **Multi-action**：主操作占 leading/content 大部分空间，次操作放 trailing，限 **2–3 个**；整条不可选，只有各独立动作可选。
- **Non-interactive**：只组织可扫读信息，不执行动作，也不能被选中。
- 含子项的条目可像文件夹一样 **expand/collapse**：点击后纵向展开并以 container transform 显示子项。Swipe reveal 的**主操作必须是最后一个 end-aligned 选项**；full swipe 直接触发它并把其他动作移出屏幕。
- Trailing icon 表示锁定、置顶等状态，**本身不可交互**；需要动作时改用 icon button。

## 使用规则（Do / Don’t）

- **Do**：标签简短；辅助文字限 **1–3 行**并按屏幕裁切；同类条目的主文本和视觉锚点保持一致位置，视觉元素靠 leading edge。
- **Do**：用 checkbox 多选、switch 表示开关设置、radio 单选；头像可用圆形或 expressive 形状表示人或实体，产品/视频用方形或矩形图。
- **Do**：文本动作的视觉必须让重要性可辨；主操作区使用更大面积，价格、日期、计数等元信息放 trailing text。
- **Do**：contained list 用 **gaps** 分隔并借助 expressive 形状；仅在非容器化或较复杂列表、确需更强分隔时使用 dividers。
- **Don’t**：不要改变条目内元素位置、把图片放行中间，或让列表难以扫读。不要在单条目中放多个选择交互（如同时 checkbox 和 bookmark）。
- **Don’t**：不要仅靠颜色表示选中；增加 radio/checkbox、前后图标或下划线等非颜色线索。不要用 swipe 作为隐藏动作的唯一入口。
- 流式长文本的舒适行长通常 **40–60 字符**，大屏可至 **120 字符/行**；接近 120 时增大 line-height，并调边距或改多列，不要无脑拉宽。

## 可访问性

- 辅助技术必须能到达条目、选择条目；选中用两种以上线索，例如 leading checkmark + 填充色。
- **Single-action**：`Tab` 进入列表，焦点落在首项；若已有选中项则落在该项。方向键在条目间移动，`Space` 或 `Enter` 激活。键盘表：`Down/Right` 下一元素、末尾回到顶部；`Up/Left` 上一元素、开头回到末尾。
- **Multi-action**：`Tab` 到条目并聚焦第一个元素；方向键在同一项的所有可聚焦元素间移动，`Space`/`Enter` 激活；整条不是可选项，只有独立操作可聚焦。
- `Tab` 可进入首项、末项或离开组件。焦点必须可见；触摸有 ripple，hover 提供可交互线索。
- Swipe 必须提供等价操作，如 **more** icon 或单击、双击、长按、其他单点交互。自定义 slots 的 target 至少 **48×48dp**，保持标准 padding，不加入妨碍屏幕阅读器导航的嵌套交互。
- 标注：单/多选列表项的无障碍名称通常等于可见 label + supporting text。Web 上容器 `role=listbox`、容器名称描述选择类型（如“选择面包、饼或饭”），项 `role=option`，状态 selected/not selected；不可选择时只读文本、不加角色。

## Web 实现提示

- **原文状态**：Web 通用组件列为 Available，Web Expressive 列为 Unavailable；基线说明另称 Web expressive 建于 baseline 之上，不能据此假定有稳定的官方 Expressive 入口。本 Snapshot 没有 Web 的 Expressive API。
- 官方 Material Web 库处于**维护模式**，且 **Expressive 尚未在官方 Web 实现**。需要 expressive 分段圆角、形状变形、强调选中或 slots 时，按本 Skill 的 tokens 自建，并逐项验证跨浏览器键盘与读屏行为。
- 语义建议（非原文 API）：静态信息用 `<ul>/<li>`；跳转用条目内链接或按钮；多动作把主、次 action 做成并列的独立可聚焦元素，不要把 button 嵌套进另一个 button/option。
- 选择列表按原文 Web 模型采用 `listbox/option` 与 `aria-selected`；容器 `aria-label` 说明“可单选/多选什么”。若使用原生 checkbox/radio，保持可感知的选中语义，不用可点击 `<div>` 代替控件。
- Swipe-to-reveal、badge 等平台限制要在 Web 端另设等价按钮；展开动画可用 CSS/JS 实现，但保留焦点顺序和 `Space`/`Enter` 激活。
