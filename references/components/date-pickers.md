---
title: 日期选择器（Date pickers）
source: ../../raw/official-en/components/date-pickers.md
---
# 日期选择器（Date pickers）
> 原文：[官方英文快照 · Date pickers](../../raw/official-en/components/date-pickers.md) ｜ 需逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Date picker 用于选择**日期或日期范围**，可显示过去、现在、未来；应清楚区分今天、选中日、月份外日期等关键日期，并遵循日历等常见心智模型。
- 三变体：**Docked date picker、Modal date picker、Modal date input**。M2 按设备命名，M3 改为强调交互方式；原 desktop picker 即 docked，原 mobile picker/input 即两种 modal。
- **Compact（手机）**：可用 dialog；推荐 **full-screen modal date picker** 提升可读性与触控目标大小，可盖满整屏。
- **Medium / expanded**：日期字段 dropdown 合适，**docked date picker** 表现最好：默认显示输入框，点输入框出现下拉日历，字段与日历两种方式都可用；模态也可用。
- **Distant dates**：modal calendar 不适合提示出生日期等久远日期，应改 **modal date input** 或 docked picker；modal date input 也可在不需要日历 UI 时作为默认视图。
- Modal calendar 与 modal input 可通过 **edit / calendar icon** 互换；输入型仍是日期选择器家族，不是任意文本字段。两者都是 dialog，关闭前需确认或取消。

## 变体与配置

| 变体 | 结构与能力 | 适用/行为 |
| --- | --- | --- |
| Docked | 带标签的日期文本字段 + 下拉日历容器；含月/年菜单按钮、日期网格、文本按钮 | 可手动输入或点选；适合大屏，能覆盖远近日期；日历出现在字段下方，可随月动态调整尺寸 |
| Modal date picker | Dialog 内日历；含 headline、supporting text、月/年导航、周标签、日期、OK/Cancel | 支持单日期、日期范围、年份选择；位于 scrim 上方，touch 优先 |
| Modal date input | Dialog 内日期输入框；含 headline、supporting text、edit/calendar 切换、OK/Cancel | 键盘数字手输单个日期或范围；适合久远日期或日历不便的场景 |

- M3 相对 M2：标题/标签更大、间距增加以容纳 **48dp target**；更新颜色并支持动态色、圆角、无投影。原文此快照**没有 M3 Expressive 专节或新变体**，不要补造 expressive 配置。
- Docked 的 month/year 选择既可点菜单，也可用对应 back/next arrow；年选择菜单会替换日历视图。Modal 的日期范围状态会单列 start/end、in-between highlight 等元素与颜色。
- 颜色使用 token/dynamic color：常见角色有 `On surface`、`On surface variant`、`Surface container high`、`Primary`、`On primary`、`Outline variant`；range 额外用 `Secondary container`、`On secondary container` 表达区间。不要硬编码。

## 解剖与规格

- Docked：可选月份的 outlined text field、月/年菜单按钮、icon button、星期标签、未选日期、今天、月份外日期、文本按钮、选中日期、container；展开菜单时还有 header、menu、selected/unselected list item。
- Modal date picker：headline、supporting text、container、icon button、previous/next month buttons、星期标签、今天、未选日期、selected date、text buttons、menu button/divider；range 模式还有 in-range indicator、月份小标题等。
- Modal date input：headline、supporting text、container、icon button、date input field、text buttons、divider。
- **原文未单列 dialog 宽高、圆角、日期格大小、间距等固定数值，见交互式 token 表；正文仅明确可访问性目标 48×48dp。** 不要拿其他组件的 dialog/日期尺寸套用。
- Modal/全屏尺寸不随断点放大：不要为了填满大屏把 docked/modal 等比撑大，应该改用合适变体/布局。日期元素状态含 default(enabled)、disabled、hovered、focused、pressed(ripple)。

## 状态与行为

- **Docked**：默认显示日期输入字段；点日历入口出现下方日历，字段和 UI 都可立即使用，键盘或日历导航均可录入。月份、年份可用前后箭头或下拉菜单切换；选择月份时容器动态适配。
- **Modal 单日期**：左右滑动跨月；点年份打开 year picker 后纵向滚动年份。日历要避免用于久远日期，改用 docked/input。
- **Modal 范围**：在日历依次点 start、end；跨月用**纵向滚动**（与单日期横向滑月不同）。起止日期突出选中，中间日期用低强调连接高亮，今天与选中范围通过颜色/填充区别。
- **Modal date input**：点字段唤起键盘，用数字手动输入；edit icon 从日历切到输入，calendar icon 从输入切回日历；范围也可手输。
- Selection 主要通过颜色吸引注意，但必须让今天、起止、范围内日期可区分，不可让区间色误认成另一选中日。
- **出现/消失**：modal 用 dialog 式 enter/exit transition。`OK` 确认、`Cancel` 取消关闭；点 dialog 外部也关闭。移动端 full-screen 另有 **× close icon button** 与 **Save** 确认。Docked 出现在输入字段下方。

## 使用规则（Do / Don’t）

- **Do**：按设备/任务选变体：小屏全屏 modal；大屏 docked；久远日期或范围密集手输用 modal date input；相关日期可用范围模式。
- **Do**：提供清晰标题、辅助说明、当前日期与选中日期线索；起止日期强强调、中间日期用 subtle highlight 并保持连续感。
- **Do**：让字段和日历保持可互换；在 modal 中保留 edit icon，让用户随时改用键盘手输。
- **Don’t**：不要用 modal calendar 逼用户翻多年找生日等久远日期；不要输入框与日历只能二选一。
- **Don’t**：不要将日期选择器随大屏响应式等比放大；不要添加文字标签过长/截断后不提供 tooltip；不要把 range 中间日与起止日用同样强度混淆。
- **Don’t**：不要用 icon-only 或颜色-only 表达关键操作/选中；不要提升 density 压缩日期 target。

## 可访问性

- 用户必须能在不打开 picker 的情况下**手动输入日期**，并可用多种输入方式。Docked 用文本字段；modal date picker 必须有 edit icon 进入日期输入。
- 原文：所有交互元素目标满足 **48×48dp**，增大 density 会缩小点击区、损害可访问性；不要压缩日历/按钮/图标目标。
- Date entry 两种方式：直接文本输入 + 通过 picker。**日历图标是打开 picker 的专属入口**，两个输入各是独立 tab stop；这样 picker 可选使用，减少键盘/读屏用户的按键数并提高可发现性。
- 可接受 `-`、空格、`/`、`.`、单位数月/日前导 0 等格式。**只在按 `Enter` 或离开字段后自动格式化**；输入过程中不要自动插斜杠等 input mask，读屏会听到被改写的内容。
- 非必要就移除 **Clear** 按钮，减少键盘 tab stops；为快捷键提供可发现性：在 tooltip 中显示，并在 hint description 里供读屏朗读。例：`Shift + Page up` 是上一年的快捷键。
- 标签：文本框无障碍名称说明用途（event date、reservation date），空字段时与 placeholder 匹配；helper text 说明格式并作为描述，默认 `MM/DD/YYYY`，可自定义。
- 月/年前后按钮及 dropdown 的 label 用 `"{label}"`、role 为 button；星期为 column header，月份网格为 grid。读屏念完整日期，如 “Monday, August 17”，不只念 17。
- 日期文字与背景对比至少 **4.5:1**。截断标签可在 hover/focus 时用 tooltip 显示全文；星期标签不可交互、不可键盘聚焦，但 hover 可显示 “Tuesday” 等 tooltip，需保留常见缩写约定。

| 键位 | 行为 |
| --- | --- |
| Enter / Return | 关闭日历并保存所选日期 |
| Page up / Page down | 到上一/下一月的同一天 |
| Home / End | 原文记作移到本月第一天 |
| Shift + Page up/down | 到上一/下一年的同一日期 |
| Shift + M | 移到月份列表 dropdown |
| Shift + Y | 移到年份列表 dropdown |

## Web 实现提示

- **原文状态**：Web 列为 **Unavailable**，且本快照无 Expressive date picker。官方 Material Web 库处于**维护模式**，且 **Expressive 尚未在官方 Web 实现**；需按本 Skill 的 tokens 自建，不能假设官方 Web 日期组件可直接调用。
- 语义建议（非原文 API）：modal 用 `<dialog>`/等价 dialog 语义与 scrim，按钮为真实 `<button>`；docked 的触发器用 `aria-haspopup`、`aria-expanded`、`aria-controls` 关联日历。
- 输入用有 `<label>` 的 text input，以 `aria-describedby` 关联格式说明；不要输入时 mask。`inputmode` 可作为移动端键盘优化建议，但 format 提示与错误关联必须保留。
- 日历建议用 `<table>` 或 `role=grid`，星期列头与 grid 语义按原表；每个日期按钮的 accessible name 含完整星期、月、日、年。上一/下一月/年、月份/年菜单保持 48×48 CSS px 目标，支持上述键位。
- Range 选中不要只靠背景色；给起止日期 `aria-pressed`/选中语义并让读屏知道范围。关闭时归还焦点到触发器，错误信息紧邻字段并文本可读，均属 Web 实现建议。
