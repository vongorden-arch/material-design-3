---
title: 对话框
source: ../../raw/official-en/components/dialogs.md
---
# 对话框

> 原文：[dialogs.md](../../raw/official-en/components/dialogs.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 对话框是**模态窗口**，出现在应用内容之前，提供关键信息或要求用户做出决定；出现时会禁用其余应用功能，直到确认、关闭或完成必需操作。
- 它**故意具有打断性**，应少用；两变体：**basic** 与 **full-screen**，每次只聚焦完成**单一任务**，常用于确认删除进度等高风险操作。
- 优先级不高的信息不要用对话框：低/中优先级改用可自动消失的 **snackbar**；只是给选项、不想打断体验时可用 **dropdown menu**。
- 原文对比：Snackbar = 低重要性、操作可选、可自动消失；Dialog = 高重要性、必须操作、阻断主内容直到确认。

## 变体与配置

- **Basic**：提醒、快速选择、确认；可有 icon、headline、supporting text、divider、按钮与 scrim 的多种组合，也可容纳列表、date picker、time picker。默认居中，可自定义位置。
- **Full-screen**：占满全屏，承载需要一系列步骤完成的任务（如新建日历事件）；是**唯一可以再被其他对话框覆盖的对话框**。适用于：含键盘输入组件（表单字段）、更改不即时保存、内部组件会打开额外对话框的场景。**仅用于 compact 断点**（手机）；medium/expanded 改用 basic。可用 container transform 从 FAB 过渡进入。
- **XR**（原文专节）：空间对话框目前仅在 **full space** 可用，home space 按一般对话框规则；full space 可用 depth 提升对话框层级。推荐 basic，避免 full-screen（必需操作可能落在视野之外）。颜色只用 `surface container high` 或 `surface container highest`，且须是全产品最高 elevation；背后加 scrim。
- 相对 M2：新颜色映射并兼容动态色；为更大圆角与标题字号增加内边距；basic 可自定义位置；圆角增大；标题更大更重。
- 原文未列出 M3 Expressive 专项更新。

## 解剖与规格

**Basic**：Container、Icon（可选）、Headline（可选）、Supporting text、Divider（可选）、按钮标签、Scrim。
**Full-screen**：Container、Header、关闭图标（close affordance）、Headline（可选）、Text button、Divider（可选）、底部 action bar。

| 属性 | Basic | Full-screen |
| --- | --- | --- |
| 容器形状 | 28dp 圆角 | 0dp 圆角 |
| 容器高度 | Dynamic | Dynamic |
| 容器宽度 | 最小 280dp；最大 560dp | 容器宽；最大 560dp |
| 图标尺寸 | 24dp（可选 icon） | 关闭图标 24dp |
| Divider 高度 | 1dp | 1dp |
| Header / 底部 action bar | — | 各高 56dp、宽为容器宽 |
| 对齐 | 有 icon 时居中；无 icon 时 start-aligned | Headline start-aligned |
| 内边距 | 上/左/右/下均 24dp | 上/左/右 24dp |
| 元素间距 | 标题与正文 16dp；图标与标题 16dp；正文与操作 24dp；按钮之间 8dp | 元素之间 8dp |

- 颜色：basic 为 `surface container high`、`secondary`、`on surface`、`on surface variant`、`primary`、`scrim`；full-screen 为 `surface container high`、`on surface`、`on surface`（含按钮/关闭图标）、`primary`、`on surface variant`。其余动态尺寸见原文 token 表。

## 状态与行为

- **出现/消失**：使用 enter and exit 过渡（淡入淡出）；关闭时对话框与背景 scrim 一起淡出。对话框保留焦点直到被关闭或执行操作；不应被其他元素遮挡或只露半截（full-screen 除外，可被 basic 覆盖）。
- **滚动**：大多数内容应避免滚动；确需滚动时标题**钉在顶部**、按钮**钉在底部**，内容滚动时二者保持可见；对话框不随背景元素滚动。
- **关闭方式**：alert 类必须选择一个操作；其他对话框可通过 Cancel 按钮、选择列表项、键盘 **Esc**、点击 scrim（Android、iOS）、Android 系统 **Back**、iOS VoiceOver escape 手势等关闭。若产品禁用了关闭能力，用户必须选择某个对话框操作才能继续。

## 使用规则（Do / Don’t）

- **标题**：简短明确的陈述或提问；避免道歉（“Sorry for the interruption”）、惊吓式措辞（“Warning!”）或含糊提问（“Are you sure?”）。尽量一行，可折到第二行；过长会被截断——full-screen 的长标题或长度随翻译变化的标题放在内容区，不要塞进 app bar。
- **按钮**：操作放 trailing 端，确认按钮**始终最靠边**（RTL 自动镜像到左侧）。至少有一个选项未完成时禁用确认按钮；**取消/ dismissing 动作永不禁用**。最多两个操作：只给一个时必须是确认/知悉动作；给两个时一个确认、一个取消。两个按钮可并排；文案较长时可上下堆叠，此时确认在上、取消在下。不建议加第三个动作如 “Learn more”（会把用户带离而未完成任务）——改用 inline expansion，或在进入对话框前提供信息。
- **Full-screen 保存/确认**：保存用 **Save**；关闭图标或取消类操作（Cancel、Back）只负责关闭。确认按钮文案要说清下一步（Send、Create），避免 Done/OK/Close；**不要禁用确认按钮**；确认成功时不弹额外的 basic 对话框，仅失败时弹。
- **放弃更改**：关闭有未保存更改的 full-screen 对话框时，用 basic 对话框确认是否丢弃。错误：字段错误就地 inline 显示（文本框内置提示，checkbox/radio 等在字段旁加错误信息）；网络等一般错误在确认失败时用 basic 对话框；简明说明原因与修复方法，并一次显示页面上的全部错误。
- **导航**：full-screen 的 app bar 只保留关闭 “X”，不要放其他导航。

## 可访问性

- 仅用于关键信息；非关键信息用非阻断方式放在内容流中。对话框可包含文本字段、按钮等，它们各自遵循对应组件的无障碍要求。
- **200% 字体**：文案要精简，避免过度换行或截断；Android 标题在 200% 下应控制在 **四行**内，若仍被截断需提供单击可达完整内容的替代方式。
- **焦点**：出现时焦点自动落到对话框内**第一个可交互元素**；`Tab` 移到下一个交互元素、到末尾后回到第一个；`Shift + Tab` 反向、在第一个时回绕到最后一个；`Space`/`Enter` 触发或提交当前元素；`Escape` 关闭。
- **标注**：无障碍标签通常取自对话框标题/headline。**Web 上 basic 对话框使用 `alert dialog` 角色**；内部按钮、输入框等按各自规范标注。辅助技术应能打开/关闭、填写并提交交互内容、在内容超出容器时滚动查看。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Available**（Material Web 的 dialog）；但官方 Web 库整体处于维护模式，且 M3 Expressive 未在官方 Web 实现，带 Expressive 细节的样式需按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：用原生 `<dialog>` 配合 `showModal()`，天然提供顶层渲染、Esc 关闭与背景 inert；basic 对话框设 `role="alertdialog"`、`aria-modal="true"`、`aria-labelledby` 指向标题、`aria-describedby` 指向正文。
- 关闭后把焦点还给触发元素；alert 类在 `cancel` 事件上 `preventDefault()`，强制用户选择动作。Scrim 点击关闭只在允许时绑定，点击对话框内容不要冒泡关闭。
- 全屏变体在小屏用固定定位铺满视口，`@media (min-width: 600px)` 一类断点切回居中 modal；这是工程映射，具体断点值取本 Skill 的 tokens，不来自原文。滚动区域只给正文，标题与按钮保持固定。
- 200% 字号下测试标题与按钮换行；长按钮在窄屏可堆叠，确认按钮在 DOM 与视觉上都先于取消按钮。禁止背景滚动并保留滚动条宽度，避免布局跳动。
