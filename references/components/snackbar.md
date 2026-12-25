---
title: 轻提示条
source: ../../raw/official-en/components/snackbar.md
---
# 轻提示条（Snackbar）

> 原文：[snackbar.md](../../raw/official-en/components/snackbar.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Snackbar 告知用户应用**已执行或即将执行**的某个过程的状态，通常短暂出现在界面底部；**不应打断体验**，用户无需与它交互也能继续浏览页面。
- 适用于**低优先级、可无需操作**的消息；同一时刻**只能显示一个**。
- 与 Dialog 的分界：Snackbar 低优先级、操作可选、可自动消失；Dialog 高优先级、必须由用户操作、会阻断应用直到作出选择。低/中优先级提示不要升级成 dialog。

## 变体与配置

- 无独立 variants，原文给出 **5 种配置**：单行、单行 + 操作、两行、两行 + 操作、两行 + 较长操作（操作文字可另起第三行）。
- 结构元素：Container、Supporting text、Action（可选，**最多一个 text button**）、Icon（可选，作为 close affordance）。Guidelines 建议不要额外添加图标；Dismiss/cancel 类操作可加可不加。
- 颜色：`Inverse surface`（容器）、`Inverse on surface`（正文/关闭图标）、`Inverse primary`（操作文字）。相对 M2：新颜色映射并兼容动态色；明确区分**临时自动消失（dismissive）**与**持续到用户操作（non-dismissive）**两种行为。
- 原文未列出 M3 Expressive 专项更新。

## 解剖与规格

- **文本**：直接对应当前过程；compact 断点下最多两行，尽量一行；宽屏扩展容器以容纳较长文本，理想行长约 **40–60 字符**。
- **容器**：矩形、灰色系反色背景，应完全不透明以保证可读；带阴影以从内容中区分出来。可施加轻微透明，但文字须仍清晰可辨；**不要显著改变容器形状**。宽布局下可扩展宽度以容纳长文本。
- 原文各属性（形状、padding 等）见交互式 token 表；正文明确的高度与时长如下：

| 属性 | 值 |
| --- | --- |
| Compact 断点单行高度 | 48dp |
| Compact 断点两行高度 | 64dp |
| 无操作时自动消失 | 4–10 秒（因平台而异） |
| 有操作时 | 不自动消失，保留到用户操作或关闭 |

## 状态与行为

- **出现/消失**：无预警出现，但不阻断与页面内容交互；无操作的自动消失，带操作的一直保留直到用户对其操作或关闭。
- **连续出现**：必须**逐个显示**，不可堆叠；带更新的新 Snackbar 可立即替换已过时的旧条；不要把连续两条并排放在一起。
- 其他组件（如 FAB）不应随 Snackbar 动画一起移动；全宽 Snackbar 出现时可以把 FAB 向上推，但 Snackbar 应位于 FAB **上方**，不要放在 FAB 前面或后面。

## 使用规则（Do / Don’t）

- 文案要短、清晰，直接关联被执行的流程；不要加粗体、内联超链接（增加复杂度），要链接就改用按钮或换组件；需要图标的提示改用 dialog 等组件。
- **操作**：用单个 text button，颜色须与正文区分（用 colored text），不要用 filled/elevated button（太抢眼）；文案过长时可放第三行。适合 “Undo”；默认会自动消失时无需 “Dismiss”。Snackbar 不能是某个核心用例的唯一入口。
- **放置**：底部、主内容前方；靠近底部有 FAB 或 docked toolbar 时可向上避让；不要挡住高频触控目标或导航；Web 上不要完全盖住可聚焦元素。
- 只有界面**没有** app bar、navigation bar 等常驻导航时，Snackbar 才可横跨整屏。
- **宽布局**：medium/expanded 优先单行 + 可选按钮；可左对齐或居中，但必须始终放在底部同一位置；不要紧贴布局边缘；连续 Snackbar 不要并排或相邻。

## 可访问性

- **自动消失**：有操作的 Snackbar **不得自动消失**，让用户按自己的节奏阅读与操作；无操作的可用足够长的时长，常见可接受范围为 **4–10 秒**。Web 上自动消失对低视力或需要更多时间的用户不可访问，两种解决方式：
  1. **补充 inline 反馈**：在触发动作处或附近以另一种可访问方式传达同一信息，例如 Save 按钮文字变为 “Saved”，同时弹出自动消失的 Snackbar。
  2. **使其可操作**：加操作使其不自动消失。
- **焦点**：出现时只播报消息，**不要移动焦点**；不得把焦点困在 Snackbar 内；Web 应提供快捷键（原文示例 `Alt+G`）把焦点移到带操作的 Snackbar，并在帮助文档等处清晰说明。
- 焦点离开后：理想情况回到触发它的元素，或页面上下一个最合理的元素（Android Compose 可能落到最近可见元素或页面第一个可操作项）。
- **键盘**：`Tab` 在可交互元素间移动焦点；焦点在 Snackbar 内时按 `Esc` 关闭。
- **播报**：出现一次即播报；Android 与 Web 使用 **polite（排队）** 的 live region，而非 assertive；iOS 17+ 默认 polite。若在应用启动时出现，应在页面标题之后播报，且不抢焦点。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Unavailable**，并注明 Material Web 尚未包含 snackbar，但上述网络无障碍要求同样适用于自建组件。官方 Web 库整体处于维护模式，M3 Expressive 未在官方 Web 实现。
- 以下为与原文区分的工程建议：容器用 `role="status"` + `aria-live="polite"` + `aria-atomic="true"`（即 polite live region 的 ARIA 映射）；不要给容器 `tabindex` 抢焦点，也不要设 `aria-modal`。出现前就应把 live region 挂到 DOM，再填入文本，确保稳定播报。
- 带操作的 Snackbar 不设自动关闭定时器；无操作的按平台策略定时并在鼠标悬停/键盘聚焦时暂停（属工程增强，原文只规定时长范围）。关闭后把焦点留在原处，只有用户通过操作或快捷键进入后才移动。
- Web 上增加文档已说明的快捷键（如 `Alt+G`）聚焦可操作 Snackbar；按 `Esc` 关闭。若坚持自动消失，必须在触发按钮附近同步更新状态文字（如 “Saved”），不能只靠提示条。
- 布局用 `position: fixed` 置于底部并在安全区之上；为 FAB 预留偏移；同一容器复用单例，新消息替换旧消息而不是追加 DOM，避免堆叠。`prefers-reduced-motion` 下仅淡入淡出，不做位移。
