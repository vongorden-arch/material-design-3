---
title: 时间选择器（Time pickers）
source: ../../raw/official-en/components/time-pickers.md
---
# 时间选择器（Time pickers）
> 原文：[官方英文快照 · Time pickers](../../raw/official-en/components/time-pickers.md) ｜ 需逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Time picker 用于输入一个具体时间；**Usage 明确只用于选择 hours 和 minutes**。可用于设闹钟、安排会议、选择时间范围等。
- 可放页面内、列表/底部/侧边 sheet、menu 等表面，或作为 modal。**能 inline 就优先 inline**，让用户在决策时仍看见周围内容。
- 三变体：**scroll**（紧凑，最适合 inline，也可放 sheet/menu/modal，想让周围内容保持可见时优先于 dial）；**input**（键盘手输，可 inline 或 modal，任何表面）；**dial**（最吸引人但最占空间，只有 modal，不可 inline）。
- **Scroll 与 dial 都必须能切到 input**，保障可访问的时间输入；input 也可反向切回 scroll/dial。不要用 dial 做毫秒级等精细选择，如秒表。
- 仅当**任意时间都可选到分钟粒度**时才用 time picker。若只能从预设时刻/间隔中选（如 15 分钟档位），用更小的 button group、menu 或 combo box；不可用时段用 button group 表达。
- 自适应：scroll/input 随容器调整，各字段均匀伸缩；dial 不滚动，按断点和纵向空间换方向或变体。

## 变体与配置

- **M3 Expressive（2026-10 更新）**新增 **scroll time picker**，并更新 input、dial 的 expressive 样式。Baseline input/dial **不再推荐**。Jetpack Compose 中 expressive styling 名为 **vibrant**。
- Expressive 外观：提高 hour/minute 字段与 dial selector 的对比；AM/PM 按钮采用 expressive 形状、颜色与行为；移除 **select time** 标签。
- 平台：Android Views（MDC-Android）Expressive 不可用；Compose Expressive 可用；Flutter 有通用实现；**Web 与 Web Expressive 均不可用**。原文另列 Android Views/Compose/Flutter 的 baseline 可用。
- Inline/modal：Expressive 的 **scroll、input 可 inline**；baseline 只有 input 可 inline；modal 各变体可用。**Dial input 只在 modal**（原文 Dial usage 明确）。
- 时制：支持 **12h / 24h**。24h 去掉 AM/PM，modal 宽度更小；dial 外圈 **0–11**、内圈 **12–23**，第 24 小时回到外圈 `00`。12h dial 只在外圈显示数字。
- Dial 方向：**vertical（移动端默认）/ horizontal**。更大断点空间充足时竖→横；手机旋转/纵向空间变小改横向，避免滚动或裁切 dial；纵向空间极少或界面放大时，从 dial 换到 scroll/input。
- Typography 可更 expressive：拉伸、压窄、圆润字形。用更窄/更大的字时，scroll field 要增高，使上下的候选项至少**半可见**。
- 自定义颜色时，active 与 inactive 数值对 scroll field 背景都要保持所需对比度；原文未给具体比值。Modal 容器须在 scrim 上方始终可见；inline 通常不需要 container。

## 解剖与规格

- Scroll anatomy：scroll field、separator、period selector、input mode toggle。Input/dial anatomy：小时/分钟字段、selected active value、separator、container、toggle label button、period selector、text buttons、icon button、dial selector 的容器/轨道/中心/手柄、dial labels 等。
- 状态：scroll（默认）、文本输入、AM/PM 按钮呈 enabled、hovered、focused、pressed、disabled、error；clock dials 呈 enabled、hovered、focused。错误文字出现在 picker 下方，并用 error color highlight 无效字段。
- **Expressive 的尺寸、圆角、padding 未在正文列数值，见交互式 token 表**；不可把 baseline 数值当 expressive 规格。Baseline 明确值如下：

| Baseline 项目 | 明确规格 |
| --- | --- |
| Input container | 宽高 dynamic；headline 左对齐；上下/左右 padding 均 24dp |
| Input 字段 / period selector | 96×72dp / 52×72dp |
| Dial container、padding | 宽高 dynamic；headline 左对齐；四边 padding 24dp |
| Time selector | 宽 96dp（24h vertical 为 114dp），高 80dp |
| Period selector | vertical 52×80dp；horizontal 216×38dp |
| Clock dial | container 256dp；handle 48dp；center 8dp；track 宽 2dp |

- 基线 vertical 与 horizontal dial 两个测量表在快照中除标题外列出的数值相同；以原文表和图为准。不要据此推导 expressive 的固定尺寸。

## 状态与行为

- **Scroll**：滑动小时/分钟字段选值，松手后吸附到项；点上方/下方非当前值可直接跳到它。点 keyboard icon 切 input。
- **Dial**：打开时默认小时字段选中；在 dial 选完小时后，分钟字段激活，再在 dial 选分钟；点任一字段重新激活对应 dial。Keyboard icon 切 input。
- **Input**：点文本字段激活键盘并输入；输入错误显示在下方并标红字段。Input 的 swipe icon 切到 scroll；dial 的 keyboard icon 到 input，clock icon 回 dial，scroll 的 swipe icon 对应 scroll。
- **切换入口不能丢**：dial/scroll 必须有 icon button 进入 input。若不用内置按钮，也必须把等价切换入口放在附近；不能移除唯一可达路径。
- Modal 使用类似 dialog 的 appear/disappear transitions：**OK** 确认并关闭；**Cancel** 或点 scrim 放弃改动并关闭。Inline 的 scroll/input 随容器等比调整字段，不把 dial 塞进滚动或裁切。

## 使用规则（Do / Don’t）

- **Do**：先评估 inline scroll/input；需要持续看周围内容选 scroll；需要键盘手输给 input；只有适合 modal、强调视觉的分钟级时间才用 dial。
- **Do**：根据空间在 vertical/horizontal dial、scroll/input 间切换；所有变体提供 AM/PM 与 24h 自动适配；明确当前激活的是小时还是分钟。
- **Do**：保留内置 keyboard/clock/swipe 切换按钮或附近等价入口；错误在 picker 下方、以文字+错误色标出无效字段。
- **Don’t**：不要把 dial 用作 inline，不要给它加滚动、裁切它，或在分钟以下精度使用；不要把 dial 换成滚动列表而不调整断点。
- **Don’t**：不要用 time picker 代替只含若干时段的选择控件；不要用 scroll picker 在狭小/未适配区域导致周围选项几乎不可见。
- **Don’t**：不要移除 input toggle；不要让 24h 仍显示 AM/PM；不要只靠颜色表示 active/error。

## 可访问性

- **Material 要求 time picker 提供文本直接输入**，不能只有 scroll/dial；该 toggle 默认内建。可访问性需支持选择/输入时和分、选择 12/24h，并直接键入。原文可访问性用例还列秒/毫秒，但 Usage 明确只选时分，选型按 Usage。
- 目标：scroll field 的**非当前值**目标至少 **48dp 高**（图示要求当前与非当前字段均至少 48dp 高）；AM/PM 和 input toggle 至少 **48×48dp**；dial 每一项至少 **48×48dp**。
- **初始焦点在 hour field**。`Tab` 聚焦非禁用时间槽并移到下一元素；`Shift+Tab` 上一元素。选中小时/分钟字段后方向键在其值间移动；AM/PM radio group 内方向键切换；scroll 的 `Up/Down` 到上/下一项。
- `Space`/`Enter` 激活非禁用时间槽或按钮；在 input 中允许直接输入数字；在 dial/input/scroll 中确认小时和分钟。
- **Dial 键盘**：`Tab` 穿过 hour、minute、AM/PM；`Enter` 点小时/分钟字段后可选择具体数字。焦点进入 dial 时起点为 minute 0 或 hour 12；`Right/Down` 顺时针，`Left/Up` 逆时针；`Enter` 确认。
- 角色/标签：input 的小时/分钟为 text input；scroll 为 **Rotor**；dial 为 **Toggle**（原表把 minute dial 列作 Rotor、另列 minute toggle 为 Toggle）；AM/PM 为 **radio group**，标签 `AM PM`，一次只选一个。
- Toggle button 的标签随目标为 **Toggle input picker / Toggle dial picker / Toggle scroll picker**，role Button；`Cancel`、`OK` 也为 Button。Dial 选项读作 “Hour 7 of 12”（12h）、“Hour 23”（24h）、“Minute 24 of 60”，clock time selection role Button。

## Web 实现提示

- **原文状态**：Web 与 Web Expressive **均不可用**；Android Views 无 expressive、Compose 有 vibrant。官方 Material Web 库处于**维护模式**，且 **Expressive 尚未在官方 Web 实现**；scroll/vibrant/dial 均需按本 Skill 的 tokens 自建。
- 语义建议（非原文 API）：始终保留可键盘输入的 `<input>`（小时、分钟各有可访问名称），不要用不可输入的 `contenteditable` 模拟。AM/PM 用原生 radio 或 `radiogroup`，标签为 AM、PM。
- Scroll 可做带上下按钮的可访问 listbox/自定义 rotor，但必须保留输入路径；Dial 每个可选项用真实 `<button>`，accessible name 按原表如 “Hour 7 of 12”“Minute 24 of 60”，`aria-pressed`/状态要能读出当前选择。
- Modal 用 `<dialog>`/等价语义，初始焦点 hour，关闭归还焦点；点 scrim/Cancel 不提交、OK 确认；错误用 `aria-describedby`/实时区域并提供文本。目标至少 48×48 CSS px。
- 不要照搬 Android 的 Rotor/Toggle 角色名称到 Web ARIA；用 Web 原生语义表达相同的可操作性与当前值，并把上述角色表视为跨平台设计参考。
