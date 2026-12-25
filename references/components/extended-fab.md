---
title: 扩展悬浮操作按钮（Extended FAB）
source: ../../raw/official-en/components/extended-fab.md
---
# 扩展悬浮操作按钮（Extended FAB）

> 原文：[extended-fab.md](../../raw/official-en/components/extended-fab.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Extended FAB 在普通 FAB 的主操作层级上增加可见文字，用于**仅靠图标难以理解，或需要额外强调的单一主操作**；也适合长时间滚动、必须持续可达的页面（如结账）。
- 常规 FAB 已足够清楚时不要加宽；若它只是与其他按钮并列的一个选项，应改用 filled button 表达同等强调，而不是 extended FAB。
- 每屏只显示一个 extended FAB；需要更多高层级动作，把其他动作放到页面上的 buttons、toolbars 等位置。需要展开 2–6 个相关动作时用 FAB menu，而不是 extended FAB。
- 它比普通 FAB 更显眼、更占空间；会随文案长度增减宽度，长滚动中可临时收成 FAB。

## 变体与配置

| 项目 | M3 Expressive（2025-05 起） | 旧 baseline |
| --- | --- | --- |
| 推荐尺寸 | Small **56dp**、Medium **80dp**、Large **96dp** | Extended FAB 56dp：**不再推荐**，由 small extended FAB 取代 |
| Typography | 字体整体加大；small 由 `label large` 改为 `title medium` | 使用旧 `label large`，内边距更大 |
| Color | Primary container（默认）、Secondary container、Tertiary container、Primary、Secondary、Tertiary；每种用配对 on-color | `surface` / `surface container` 等 surface 色仍可用，但**不再推荐** |
| Icon | 可选；有 icon 时必须也有 label | 可带或不带 icon |

- 三档新尺寸与 FAB 尺寸体系对齐，便于在普通 FAB 与 extended FAB 之间转换；不要继续新建旧 baseline 或 surface extended FAB。
- 原文六种颜色映射的对比度和功能等价，选用看视觉偏好，而不是可读性高低。默认 `primary container` 搭配 `on-primary container`。

## 解剖与规格

- **Container + Label text + Icon（可选）**。容器是贴合内容的圆角矩形，宽度随文字增长/缩短；标签是必需的，只有 icon 而没有文字不成立。标签用 1–2 个词、清楚描述动作，不换行、不截断，并预留本地化变长空间。
- Expressive 三档的尺寸测量图未在正文列出完整数值表；正文明确高度为 **56 / 80 / 96dp**、外边距 **16dp**。交互式 token 表见 `raw/source/dsdb`。

| Baseline extended FAB 属性 | 原文值 |
| --- | --- |
| Container height | 56dp |
| Container width | Dynamic，最小 80dp |
| Container corner radius | 16dp |
| Icon size | 24dp |
| Padding（旧 baseline） | 16dp |

- 原文另注明：Expressive small 对旧 baseline 减少了内边距，并放大文字；不要将旧 baseline 的 16dp padding 直接套到新 small 上。
- 状态图为 Enabled、Hovered、Focused、Pressed；Hovered 时 elevation 为 **4**。采用非默认颜色映射时，state layer 颜色与 icon 颜色一致（如 `primary` 映射用 `md.sys.color.primary`）。

## 状态与行为

- **被动出现**：用 enter/exit transition 扩展开场；可随时保持可见，也可随滚动隐藏/重现。
- **滚动折叠**：向下滚动时从 extended FAB 收成 FAB，向上滚动时展开。FAB → extended FAB 的过渡包括：容器改形、icon 移到起始侧、文字 label 淡入。
- **扩展/变形**：选中时可用 container transform 扩成任意形状的 surface（含整屏）；普通 FAB 与 extended FAB 可按空间互相转换，例如 collapsed navigation rail 用 FAB、展开 rail 时变成 extended FAB。
- **布局**：compact/medium 放屏幕底部，可居中或靠尾边缘；expanded 及以上可放窗口右下（LTR、RTL 均如此）或展开的 navigation rail 顶部。
- **RTL**：整体镜像，LTR 的 icon 在 label 左侧，RTL 的 icon 在右侧。不要放在移动屏幕上半天，不要压住 toolbar、卡片或其他容器；其他悬浮组件中，FAB 可搭配 floating toolbar，extended FAB 不可。

## 使用规则（Do / Don’t）

- **Do**：当持续可见的文字能消除图标歧义、或需比普通 FAB 更强强调时选它；按页面层级选 small/medium/large，紧凑页一个很醒目的主操作也可用 large。
- **Do**：标签用 1–2 个词，icon 与标签语义一致；空间有限或滚动时缩成 FAB；放在主内容之外，不阻挡其他可操作元素与焦点环。
- **Don’t**：不要放两个 extended FAB，或让多个卡片各带一个；不要仅用 icon、不写 label；不要用换行或截断硬塞长文案。
- **Don’t**：不要把它当一组按钮中的一个选项；不要放在 top app bar、toolbar、cards、dialogs 内；不要搭配另一个 floating toolbar。

## 可访问性

- 在整体焦点顺序中优先到达 extended FAB；移动端可依次经过 app bar、navigation bar，然后越过正文落到主操作。扩展导航 rail 中的 FAB 可作为左上区域先到达的入口。
- 可见 label 与 icon 必须被读屏当作**同一个可聚焦元素**；已有可见 label，因此不需要 tooltip，也不要再让 icon 单独获得焦点。
- 可访问名称与可见文字一致或至少使用相同首词：可见 **Create** 时，可写 **Create a new invite**；图标应与 label 表达同一用途（如 Compose icon + Compose label）。
- `Tab` 聚焦；`Space` 或 `Enter` 激活。大屏可考虑扩展 rail 左上位置以方便读屏，但须实际测试；小窗口放右下区域且不要盖住其他交互。不要把可访问名称仅写成图标名。

## Web 实现提示

- 原文实现状态：官方 Material Web 的普通实现 **Available**，**Web: Expressive Unavailable**；expressive 三档与更新字体没有官方 Web 实现。官方 Material Web 库处于维护模式，需要新尺寸时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：用原生 `<button type="button">`，内部为装饰性 SVG（`aria-hidden="true"`）+ 可见 `<span>` 文案；按钮的 accessible name 直接来自可见文字，必要时用 `aria-label` 补充上下文但保留相同首词。
- 用 flex 自适应内容宽度，文字单行不折断；56/80/96px 对应 token 高度而非把所有尺寸做成同一高度。滚动折叠可监听滚动方向切换视觉状态，但不要因视觉隐藏把键盘可达的按钮移出可访问树。
- 保留 `:focus-visible`，用 `:hover`/`:active` 状态层；不要为已有可见 label 的按钮再加 hover tooltip。
