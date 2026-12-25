---
title: 分段按钮（Segmented buttons）
source: ../../raw/official-en/components/segmented-buttons.md
---
# 分段按钮（Segmented buttons）

> 原文：[segmented-buttons.md](../../raw/official-en/components/segmented-buttons.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

> **状态：不再推荐。** M3 Expressive（2025-05）起，分段按钮应由 **connected button group** 取代；后者功能大体相同但视觉语言更新。新项目直接选 connected button group，本页仅用于维护基线实现与理解迁移。

- 旧用途：在较少选项中做简单选择、切换视图或排序（例如餐厅/酒吧切换、尺码、价格区间筛选）。每个 segment 可含文字、图标或两者。
- 选项应为 **2–5 个**；超过五个或选择较复杂时改用 chips，不要塞入第六段。
- 两个变体：**single-select** 一次只能选一个，必有一个选中；**multi-select** 可从全部选项里同时选 0 个到全部，选择不是必需的。
- 与相关按钮组的区别：segmented button 是基线旧组件；M3 Expressive 的 connected button group 继承单/多选体验，但改变形状、间距、颜色与动效，并有 tighter 规范。

## 变体与配置

| 维度 | Single-select | Multi-select |
| --- | --- | --- |
| 选择模型 | 同一时间只有一个 segment 选中，类似 radio | 可同时多个选中，类似 checkbox |
| 取消选择 | 原文键盘行为明确可 unselect focused segment | 可全部取消，选择不是必需的 |
| 典型用途 | 切换视图、互斥的选项 | 筛选、排序条件 |
| 选择指示 | 颜色/Container 变化；同时有图标与文字时，选中项的图标替换为 checkmark | 同左；颜色绝不能是唯一线索 |

- M3 相比 M2：新颜色映射并支持动态色；标签由全大写改为 sentence case；高度提高到 **40dp**；默认全圆角；M2 曾把这类控件叫 toggle buttons，现分为上述两个变体。
- 颜色角色图标注：`on surface`、`outline`、`secondary container`、`on secondary container`，深浅主题共用语义。

## 解剖与规格

- 解剖：Segment、Container、Icon（可选）、Label text（可选）、Selected icon。每段由清晰分隔线切开，容器默认全圆角。
- 图标可单独作标签或与文字并存；单独图标必须能让人立即明白所代表选项。标签尽量短、长度一致；不要混用“纯图标段”和“文字段”，整组统一一种标签形式。
- 文字太长放不下时考虑只留清楚图标，但不要让 segment 换行或让整组折行。

| 属性 | 明确值 |
| --- | --- |
| Container width | 动态，取决于标签 |
| Segment width | Container width ÷ segment 总数（例如三等分为 1/3） |
| Height | **40dp** |
| Outline width | **1dp** |
| Label alignment | 居中 |
| 左/右内 padding | 至少 **12dp** |
| 元素之间 padding | **8dp** |
| Target size | **48dp** |

- **Density** 只改变高度：每降低一级减少 **4dp**，适合空间紧张的高密度界面。
- 本页未给图标像素尺寸、全圆角的具体圆角值或字号；不要从旧版本猜数，交互式 token 表见 `raw/source/dsdb`。

## 状态与行为

- Unselected：Enabled、Disabled、Hovered、Focused、Pressed；Selected：Selected、Hovered on selected、Focused on selected、Pressed on selected，状态层叠加在选中颜色上。
- **单选**：同一时间只选中一个 segment；原文键盘规则写 `Space`/`Enter` 可选中或取消当前聚焦段，自建时不要擅自改成另一套切换模型。
- **多选**：可同时选中多个乃至全部，选择不是必填；每个段独立表达 checked 状态。
- **选中图标替换**：当 segment 同时有图标与文本时，选中项的 icon 被 checkmark 替换，文本保持；此变化只发生在选中项。
- **放置**：与视口/容器边缘留足 margin，大屏给所有 segment 设置最大宽度或 padding，不能铺满整屏把文字两侧撑出空洞；可放在 bottom sheet、全屏 dialog 等容器上。
- 响应式/大屏不是无限拉伸：原文强调大屏上限，以免每段 padding 过大降低可用性。

## 使用规则（Do / Don’t）

- **Do**：把它用于 2–5 个简短互斥/可多选的选项；统一标签类型与长度；需要图标时让图标自身足够清楚，并与文字保持唯一对应。
- **Do**：让容器与边缘保持足够间距；大屏限制整组宽度，不让 segment 在整屏上被拉稀；提供清晰选中线索（颜色 + checkmark）。
- **Don’t**：不要在新设计中使用；不要放 6 个及以上 segment；不要混用 icon-only 与 text labels；不要让组或 segment 换行；不要让长标签溢出。
- **Don’t**：不要把这种旧分段按钮与 M3 Expressive 的 connected button group 混为同名 API；迁移时用 connected，而不是继续 custom skin。

## 可访问性

- **角色**：single-select 的行为类似 radio buttons，读屏标签/角色为 **Radiogroup**；multi-select 类似 checkboxes，角色为 **Checkbox**。每项选中状态必须可由辅助技术读出。
- **初始焦点**：落在第一段，与当前选中哪一段无关；LTR 是最左段，RTL 是最右段。整个组件应作为一个 Tab 停靠点，随后用方向键在各 segment 间移动。
- **键盘**：`Tab` 进入/离开组件，方向键在段间移动，`Space` 或 `Enter` 激活当前段。原文列出的行为：single-select 为 select or unselect focused segment；multi-select 为 select an unselected segment、select all of the segments、unselect a selected segment。自建时应按目标版本核对这组键盘约定。
- **对比**：整组描边与背景/表面至少 **3:1**，否则相邻段难以分辨。
- **不靠颜色**：颜色变化与 checkmark/图标变化共同表示选中；只改颜色不合格。文本标签读屏取可见文字；纯图标项给动作/选项语义（如用 `$` 表示 **Inexpensive**）。

## Web 实现提示

- 原文实现状态：**Web — Unavailable**；Android Views、Flutter、Jetpack Compose 有基线实现，但没有官方 Web 或 Web Expressive 版本。官方 Material Web 库处于维护模式，Expressive 也没有把它作为 Web 组件恢复；新项目请用本 Skill 的 tokens 自建 connected button group。
- 以下为工程建议，非原文 API：若仅为维护旧界面自建，可把整组设为 `role="radiogroup"`（单选）或 `role="group"`（多选）。单选每段 `role="radio"` + `aria-checked`；多选每段用原生 checkbox 或 `role="checkbox"` + `aria-checked`，不要与 `aria-pressed` 语义混用。
- 单选用 roving `tabindex` 与方向键切换焦点；原生 radio 的 Space/Enter 行为与原文列出的“可取消”不一致时，需要显式确认规格，避免自造互相冲突的键盘模型。
- 用 CSS 等宽 grid 分段、gap 和 border 实现 1dp 描边与 48px 目标；选中时 SVG 在普通图标与 checkmark 间切换，不要删除可见文本。高对比度、forced-colors 与 `:focus-visible` 都单独验证。
