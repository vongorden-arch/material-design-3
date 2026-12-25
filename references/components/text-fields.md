---
title: 文本输入框（Text fields）
source: ../../raw/official-en/components/text-fields.md
---
# 文本输入框（Text fields）

> 原文：[Text fields（官方英文快照）](../../raw/official-en/components/text-fields.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 用于向界面录入文本，例如联系人信息、支付信息，常见于表单和对话框；empty、populated、error 状态应一眼可辨，标签与错误信息应简短、可操作。
- **Filled** 有容器填充色，是默认选择；**Outlined** 无容器填充，只应在 filled 与背景对比不足时使用。同一表单只用一种变体，不要混排。
- 宽度随窗口变化：仅在 compact 窗口可占满整行；medium/expanded 用弹性边距、容器或与其他元素并排约束；large/extra-large 不要横跨整屏，用分栏、多窗格或容器限制最大宽度以利阅读。
- 只读字段（read-only）用于展示预填但不可编辑的文本，用 supporting text 标注“只读”。需要用户输入时不要做成禁用或只读外观而不解释。

## 变体与配置

- **Filled** 与 **Outlined** 在 M3 基线与 M3 Expressive 都可用。基线版本仍受支持，但没有最新视觉样式与形状；新设计推荐 Expressive。Expressive 外观更圆、颜色更新、布局更紧凑。
- **M3 Expressive（2026-06）更新**：移除 active indicator；由直角改为 **fully-round** 形状；outlined 的标签位置改为与 filled 一致；标签文字颜色由 **primary** 改为 **on surface variant**；filled 的填充色改用 **surface container** 角色。
- 文本布局：**Single-line** 到达边缘后横向滚动，不适合长回答；**Multi-line** 随输入纵向增高，初始紧凑、可自适应；**Fixed-height** 保持较高的固定高度并按需滚动，Web 上鼓励较长输入时优先于 multi-line。
- 可选配置：leading/trailing icon、prefix、suffix、supporting text，以及把少量相关字段分组的 **connected text fields**（非组件内建，每次使用需显式设置，见使用规则）。

## 解剖与规格

- Expressive 有 10 个部分：filled 的 **Container** 或 outlined 的 **Outline**、Leading icon（可选）、空字段标签、Trailing icon（可选）、Supporting text（可选）、Suffix（可选）、已输入文本、Caret、已填充时标签、Prefix（可选）。基线为 9 个部分，多出的关键项是 **focused active indicator**，Expressive 已移除它。
- 基线 vs Expressive 的正文对照：

| 属性 | Baseline | Expressive |
| --- | --- | --- |
| 输入框左右内边距 | 12dp | 16dp |
| Supporting text 内缩 | 12dp | 16dp |
| Supporting text 与字符计数上间距 | 4dp | 2dp |
| Supporting text 高度 | 16dp | 12dp |
| Corner radius | 4dp | 16dp（fully-round） |

- 独立字段间距：标准字段间保持一致的平衡间距，最小 **20dp**，为错误信息与 supporting text 预留空间而不推动周围内容。字段内图标大小正文未单列；图像必须为 **24dp 高**，以保留最佳上下内边距。
- 颜色：Expressive 色板列出 **Surface container、On surface variant、On surface、Outline、Primary**；基线有 12 项角色。精确映射（容器、标签、描边、光标等）见 token 表。Connected fields 的圆角与间距规格仅在图中给出，正文只说明通过调整圆角、缩小间距来分组。

## 状态与行为

- 交互状态（filled、outlined 及基线与 Expressive 均展示）：**empty / populated** 各自叠加 Enabled、Focused、Hovered、Error、Disabled。
- 激活线索：出现光标与取消/清除图标，标签上移；聚焦或已填时标签移动到容器顶部（Expressive 的 outlined 与 filled 位置一致）。
- 只读：预填文本不可修改，用 supporting text 标示；不要与可编辑空字段混淆。
- 错误：用 error text **替换** supporting text，保持布局高度、不把内容向下推；错误图标作为第二视觉指示。connected 字段的错误显示在被影响字段下方，推开下一个连接字段；错误解决后重新连接。

## 使用规则（Do / Don’t）

- **标签**：必须始终可见、与输入文本对齐、简短清晰、垂直居中，聚焦或有值时移到顶部；不得截断，不得换行成两行。
- **必填标识**：所有必填项都应明确标识——统一说明全部必填/选填；用 supporting text 写 “Required/Optional”；或加星号并解释星号（解释最好同色）。多数项必填时，可用 supporting text 标出可选项。
- **Prefix / suffix**：用于显示输入限制与所需信息类型（货币符号、上限、邮箱域名等）；有 suffix 时输入文本可右对齐。
- **辅助文本与计数**：supporting text 最好一行、可换行、始终可见；有长度限制时使用字符或词计数器，文本靠前、计数靠后。
- **错误文案**：只有一种可能错误时说明如何修复；同一字段可能有多错时，说明最可能错误的修复方法。不要保留原 supporting text 再追加错误（会移动布局）；较长错误可换行，但字段间距须自动调整，避免过长。
- **字段内图标/按钮**：常见有图标按钮（日期、麦克风）、成功/错误图标、清除图标（默认是字段一部分）、语音输入、下拉箭头（嵌套菜单）、上下文图像。按钮与字段都要满足最小点击目标；图标按钮要有动作标签。
- **Connected fields**：只把 **三个或更少** 相关字段分组；更多选项改用下拉字段。错误文本只能占一行且属于各字段，不能合并；若错误需要第二行，改用标准字段。
- **RTL**：文本输入、图标位置等全部镜像；仅按双向性指南镜像图标符号本身。

## 可访问性

- 辅助技术用户应能定位并激活字段、输入信息、理解 supporting text 与错误、定位并选择字段内交互图标。
- 对比度：标签与输入文本相对背景/容器至少 **4:5:1**（原文如此书写，照录不改）；图标至少 **3:1**。不要选用达不到这些比例的配色。
- 键盘：**Tab** 焦点先到前导图标按钮（若有），再到文本字段；禁用字段跳过焦点。原文未列出更多字段专属键位。
- 角色与名称：无障碍名称取字段标签文本，角色为 **Input field**。图标按钮名称说明动作（如 **Show password / Hide password**，角色 button）；非按钮图标标注状态或意图（如 **Error**）。
- Supporting text 应作为辅助描述提供给辅助技术（原文举例 Web 的 **aria-describedby**）；兜底可把标签与 supporting text 合并进主标签，但优先分开关联。错误时用 **Alert** 角色，错误文案替换 supporting text。
- 计数器名称要报出当前与上限，例如 “Character count, 148 of 200 characters entered.”；星号若出现在可见标签中，也要包含在无障碍名称里。

## Web 实现提示

- 以下为工程建议，不是原文规定：用 `<label for>` 关联 `<input>`/`<textarea>`；支持文本与错误文本放独立元素并用 `aria-describedby` 关联，出错时设 `aria-invalid="true"`，错误信息用 live region/`role="alert"` 通报。
- 按布局选语义：单行用对应 `type`，多行用 `<textarea>`（固定高度时控制 rows/height 与 overflow），只读用 `readonly` 而非禁用；`disabled` 字段会被跳过焦点，符合原文。合理设置 `autocomplete`、`inputmode`；connected 分组用 `fieldset` 或视觉连接，但不要伪造原生组件自动行为。
- 图标按钮用真实 `<button>`（如清除、显示密码）并给出动作型可访问名称；装饰或状态图标对辅助技术隐藏或提供文字状态。
- 官方 Web 在快照中仅基线实现可用；官方 Web 组件库处于维护模式，M3 Expressive 未在官方 Web 实现。Expressive 的 16dp 圆角、移除 active indicator、新标签位置/颜色与 16dp 内边距等，需按本 Skill 的 tokens 自建。
