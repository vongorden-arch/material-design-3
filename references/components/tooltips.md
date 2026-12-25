---
title: 提示气泡
source: ../../raw/official-en/components/tooltips.md
---
# 提示气泡（Tooltips）

> 原文：[tooltips.md](../../raw/official-en/components/tooltips.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Tooltip 为 UI 元素提供额外上下文，两变体：**Plain** 与 **Rich**。
- **Plain**：简短描述一个 UI 元素；最适合给**没有文字标签**的元素（纯图标按钮、字段）命名。元素本身已有可见文字标签时无需再加 plain tooltip。
- **Rich**：提供更详细的补充说明，可含可选的 subhead、按钮与超链接；适合定义、解释、新功能介绍等较长文本。可用来说明某功能的价值。
- 关键信息不要藏在 tooltip 里（容易错过）；例如会永久删除文件的破坏性说明，应改用会打断用户的 **dialog**。

## 变体与配置

- **Plain 配置**：仅 Container + supporting text；不支持标题、图标、按钮。
- **Rich 配置**：headline/subhead、body、最多 **两个 text buttons**，均可选。原文常见五种组合：subhead + supporting text + 两个按钮；subhead + supporting text + 一个按钮；subhead + supporting text；supporting text + 一个按钮；supporting text + 两个按钮。
- 行为配置：默认 **transient**（离开目标区域 1.5 秒后消失）；Rich 另有 **persistent** 变体（点击触发或页面加载时自动出现）。
- 相对 M2：新颜色映射并兼容动态色；**rich tooltip 圆角更大**。
- 平台：Jetpack Compose、Figma 可用；Android Views（MDC）、Flutter、Web 均标注 Unavailable。原文未列出 M3 Expressive 专项更新。

## 解剖与规格

- **Plain**：Container、Supporting text。颜色：`Inverse surface`（容器）、`Inverse on surface`（文字）。
- **Rich**：Container、Subhead（可选）、Supporting text、Text button（可选）。颜色：`Surface container`（容器）、`On surface variant`（文字）、`Primary`（text button）。

| 属性 | Plain | Rich |
| --- | --- | --- |
| 容器高度 | 最小 24dp | 原文未单列固定数值，见交互式 token 表 |
| 内边距 | 8dp | 上 12dp、下 8dp、左/右 16dp |

- 文字：plain 文本应简短，**避免换行或多条信息堆叠**（原文反例是把姓名与邮箱分行放入）。rich 的 subhead 保持简短、最好一行，概括 rich tooltip 的主题；**自动出现时（如页面加载）必须包含 subhead**。按钮文案要短，尽量并排，不堆叠。

## 状态与行为

- **触发**：桌面端 hover 父元素，移动端 tap and hold；persistent rich tooltip 只在 click/tap 时出现（页面加载解释新功能时除外）。带操作的 rich tooltip 也可通过选中元素触发。
- **默认短暂显示**：plain 与普通 rich 在离开目标区域 **1.5 秒**后消失；触发新的 tooltip 会立即关闭其他已打开的 tooltip，始终只显示一个。
- **Persistent rich**：父元素被点击，或页面加载时介绍新功能时出现；离开目标区域后仍保持，只有用户与另一个 UI 元素交互才消失；hover **不会**触发它。**不要**把 persistent rich tooltip 用在纯图标按钮上。
- **定位**：
  - Plain 默认在父元素正上方；父元素有视觉边界（如按钮）时距离 **4dp**，无视觉边界（如文字基线）时距离 **8dp**；若在 app bar 内，则改为出现在元素下方，距离相同。
  - Rich 默认位于父元素右下方，会调整位置避免出屏，且**不应遮住父元素**；动态定位以 **8dp 为增量**；桌面端可居中显示在父元素下方，并在指针于目标区域内移动时保持可见。

## 使用规则（Do / Don’t）

- Plain 只用于简短命名或描述；不要在已有标签文字的按钮上重复提示；不要多行、不要塞多条信息。
- Rich 用于补充信息与操作（如 “Learn more”）；破坏性后果等关键信息不要只用 rich tooltip 表达。
- Subhead 简洁、一行、概括消息；自动出现时必须有 subhead。
- 按钮最多两个、简短且与 supporting text 相关；尽量并排，避免上下堆叠。
- Persistent rich tooltip 用于说明新功能、可点击展开说明；不要用在 icon button 上。

## 可访问性

- 辅助技术用户应能：接收到 tooltip 消息；用键盘或 switch 输入激活 tooltip。无必需操作的 plain 与 rich tooltip 应在屏幕上保留足够长时间供阅读，同时不打断用户当前任务。
- Tooltip 可在可操作元素（按钮、navigation rail）被 hover 或 focus 时出现，但不得遮挡关键信息；rich tooltip 也可在元素被选中（selected）时出现。
- **焦点顺序**：tooltip 容器不得挡住重要信息或阻碍完成操作；rich tooltip 内在可交互元素之间**自上而下**移动焦点；不要让屏幕阅读器或键盘焦点困在 rich tooltip 中，用户应能继续线性浏览页面其余内容（父元素 → 内联链接 → text button）。
- **键盘**：`Tab` → 若存在按钮则焦点落到按钮；`Space` / `Enter` → 激活聚焦元素。
- **标注**：tooltip 使用 **Tooltip** 角色或类似角色；tooltip 内的所有元素按各自的无障碍规范标注。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Unavailable**；官方 Material Web 库整体处于维护模式，M3 Expressive 未在官方 Web 实现。需按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：Plain tooltip 用 `role="tooltip"`，触发元素以 `aria-describedby` 指向它；hover 与 `:focus-visible` 都触发（原文要求键盘 focus 可出现）。纯图标按钮同时需要 `aria-label` 作为可访问名称，tooltip 只是补充描述，不能互相替代。
- 原文未单列 Esc 键；按通用可访问性实践，Web 自建时应支持 `Escape` 关闭并把指针移开后延迟 1.5 秒消失。不要给 tooltip 本身加 `tabindex`，也不要让它拦截指针事件。
- Rich tooltip 含可交互按钮/链接：推荐用非模态的 popover（如 Popover API），点击触发时保持打开，Tab 可自上而下进入其中控件；不要套用会困住焦点的模态对话框。不要把 rich tooltip 做成 hover-only，否则键盘用户无法操作其中按钮。
- Persistent 版本只在 click/tap 或页面加载时出现，hover 不触发；不要在 icon button 上放 persistent rich tooltip。带自动出现说明时加上 subhead，且不阻挡页面线性阅读。
- 移动端没有 hover，用长按触发 plain；`prefers-reduced-motion` 下取消缩放/位移动画，仅淡入淡出。
