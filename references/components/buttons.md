---
title: 按钮
source: ../../raw/official-en/components/buttons.md
---
# 按钮

> 原文：[buttons.md](../../raw/official-en/components/buttons.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 按钮表达用户可执行的**离散动作**，可出现在对话框、模态窗、表单、卡片、工具栏和按钮组中；它也表达动作，不负责导航目的地。
- 一个界面不要堆满按钮，否则破坏视觉层级。低优先级动作可移到 overflow menu、chips、文本链接、icon button 或 navigation rail。
- 按强调层级选 color style：**filled** 用于完成流程的关键终局动作（Save、Join now、Confirm），通常每页只突出一个；**elevated** 仅在背景视觉干扰强、确需与背景分离时使用；**tonal** 比 outlined 略重要但低于 filled；**outlined** 用于中等强度的次要动作；**text** 用于最低优先级动作。
- 多项并列选项优先考虑 text button；仅靠 icon 难以看懂主要动作时用 extended FAB；需要多个同类主次动作时可组织为 button group，而不是继续叠加高强调按钮。
- 二元可逆选择用 toggle button；需要在两个以上选项间选择、切换视图或排序时，改用 button group/connected button group，而非一组互相独立的 toggle。

## 变体与配置

| 维度 | 配置（M3 / M3 Expressive） | 要点 |
| --- | --- | --- |
| Variant | Default；Toggle（Expressive 新增） | Toggle 用于 Save、Favorite 等二元选择或可逆开关；没有 toggle text button |
| Color | Elevated、Filled（默认）、Tonal、Outlined、Text | 现在是配置而非独立变体；默认与 toggle 用不同颜色映射 |
| Size | XS、S（默认）、M、L、XL | XS/M/L/XL 为 Expressive 新增 |
| Shape | Round（默认）、Square | Round 为全圆角；Square 随尺寸改变圆角 |
| Small padding | 16dp（Expressive 推荐）；24dp（不再推荐） | 适用于 small button |
| Icon | 可选，置于标签起始侧 | 标准图标尺寸 20dp；LTR 在文字左侧，RTL 在右侧 |

M3 Expressive（2025-05）为按钮加入五种尺寸、两种形状、toggle 形态、按压缩放/变形及选中变形；小按钮内边距从 24dp 改为推荐 16dp。与 M2 相比，M3 默认按钮更高（40dp，M2 36dp）、全圆角、图标与文字同色、前/后置图标标准化为 20dp，并支持动态色。

## 解剖与规格

- 解剖为 **Container、Label text、Icon（可选）**；图标只用于帮助识别动作，不放两个 icon，标签与图标不堆成垂直两行。
- 下列为原文明确数值；其余可交互 token 见 `raw/source/dsdb`。

| 项目 | 原文数值 |
| --- | --- |
| M3 默认按钮高度 | 40dp（M2 为 36dp） |
| 标准 leading/trailing icon | 20dp |
| Small button padding | 16dp（推荐）；24dp（不再推荐） |
| Elevated elevation | 默认 1；disabled 为 0 |
| XS/S 可访问目标 | 至少 48×48dp（原文强调 extra small、small 按钮） |

| 形状/状态 | XS | S | M | L | XL |
| --- | --- | --- | --- | --- | --- |
| Round | Full | Full | Full | Full | Full |
| Square | 12dp | 12dp | 16dp | 28dp | 28dp |
| Pressed state | 8dp | 8dp | 12dp | 16dp | 16dp |

颜色角色（容器 / 图标与文字）：Elevated 默认 `Surface container low / Primary`；Filled 默认 `Primary / On primary`，toggle 未选中 `Surface container / On surface variant`、选中 `Primary / On primary`；Tonal 默认与未选中 `Secondary container / On secondary container`，选中 `Secondary / On secondary`；Outlined 默认与未选中 `Outline variant / On surface variant`，选中 `Inverse surface / Inverse on surface`；Text 仅用 `Primary`。也可另选角色，但容器与文字对比度须达 **3:1**（原文示例 `tertiary / on tertiary`）。

## 状态与行为

- 默认按钮列出 Enabled、Disabled、Hovered、Focused、Pressed；toggle 还区分未选中/选中。按钮按压缩紧成更方的形状，round 与 square 按下后的圆角相同；toggle 被选中时静态形状在 round 与 square 间互换（默认 round→square，square→round）。
- Outlined 与 text 的容器静止时不可见：outlined 有描边、无默认填充；text 连描边也没有，但 hover/focus/pressed 与 disabled 的透明度和 state layer 与其他按钮同一规则。
- Toggle 只用于二元选择，按下可改变颜色、形状与文案。未选中建议 outlined icon，选中用 filled icon；无 filled 版本时加粗图标。选中态若改文案，两态字数尽量一致，避免显著改变宽度。
- 标签采用 **sentence case**，理想 1–3 个词，不截断、不换行，始终单行完整可见；容器宽度默认跟随标签，可响应式增宽，但不得窄于文字导致溢出。
- 自适应布局中可调整位置、大小、对齐，但图标与文字必须作为一个整体保持居中/分组；跨断点保持按钮之间的相对顺序，便于键盘与读屏。
- Elevated 仅用于必须脱离显眼背景时；Outlined 与 Text 应放在简单背景，放在图片/视频上时改用 filled 或为 outlined 增加对比填充。Dialog 的 text button 靠尾边缘对齐（LTR 右、RTL 左）。

## 使用规则（Do / Don’t）

- **Do**：为最重要、完成流程的动作使用 filled；按优先级逐级降为 tonal、outlined、text；在组内用尺寸、颜色或形状突出主次。
- **Do**：用简短动词句说明动作结果；用清晰、含义明确的图标；需要多个次级动作时改用 overflow、chips、navigation 或 text link。
- **Don’t**：不要在同一页面过量使用 filled/high-emphasis 按钮；不要在 button 内放两个图标或把 icon 与 label 上下叠；不要固定成比标签更窄的宽度。
- **Don’t**：不要给 text button 加下划线（需强调链接时用正文超链接）；不要在芯片或大字号文本旁放心智上易与其混淆的 outlined/text button。
- **Don’t**：不要把普通按钮用于单选组、视图切换或空间导航；这些分别由 button group/connected button group 或导航组件承担。

## 可访问性

- **键盘**：`Tab` 移到按钮；`Space` 或 `Enter` 激活（toggle 则切换）。焦点必须可见，high contrast mode 下焦点环尤其重要。
- **对比度**：Enabled 按钮与背景至少 **3:1**；elevated/filled/tonal 以容器测量，outlined/text 以标签文字测量。
- **标签**：可访问名称与可见文字一致（如 Done、Send、Reply）；必要时可补充上下文。图标辅助可隐藏装饰性重复，不覆盖可见名称。
- **放大文字**：Android 上字号增至 **200%** 后，标签仍应足够简短以容纳在两行内；若截断，须提供单次点按即可访问完整内容的替代方式。
- **快速连点**：Web 上若预期连续多次点击，可用修改后的 motion curve，避免重叠动画产生共振感。
- **目标尺寸**：extra small 与 small 按钮的触控目标至少 48×48dp；不能把可见按钮变小当作省略热区的理由。

## Web 实现提示

- 原文实现状态：官方 Material Web 的普通 Web 实现为 **Available**，**Web: Expressive 为 Unavailable**。官方 Material Web 库处于维护模式，Expressive 的尺寸、toggle 变形与动效尚未在官方 Web 实现；需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：动作优先用原生 `<button type="button">`，导航用 `<a href>`，不要给 `<div>` 补 `role="button"` 后仅靠点击监听。
- Toggle 用 `aria-pressed="true|false"` 并由 UI 同步填充/轮廓图标；普通动作不要误加 `aria-pressed`。文字与图标放在同一按钮内，图标设 `aria-hidden="true"`；有可见标签时勿再重复 `aria-label`。
- 以 `:hover`、`:focus-visible`、`:active` 绘制状态层，用 disabled 属性与样式表达不可用；保持至少 48px 热区，200% 缩放下允许布局扩展而不遮字。
