---
title: 悬浮操作按钮（FAB）
source: ../../raw/official-en/components/floating-action-button.md
---
# 悬浮操作按钮（FAB）

> 原文：[floating-action-button.md](../../raw/official-en/components/floating-action-button.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- FAB 用于当前屏幕**最重要或最常见的单一建设性动作**，浮在全部内容之前，因此不属于某个卡片或表面。它可触发当前页动作，也可新建页面，例如 Create、Favorite、Share、Start a process。
- 图标本身无法表达动作时改用 extended FAB；一个主要动作下有多类相关动作、需要展开 FAB menu 时用 FAB menu；仅需要一般强调则用 filled button，而不是到处放 FAB。
- 不用于次要、破坏性或含糊的动作：Archive/Trash、提醒/错误、剪贴文字等临时任务、音量或字体颜色等更适合 toolbar 的控制。图片本身已是主操作时，屏幕不必有 FAB。
- 每屏只出现一个 FAB；不要让每张卡片各带一个 FAB，也不要把它作为通知徽章的载体。FAB 可选对齐左侧、居中或右侧，放在 navigation bar 上方或嵌入其中。

## 变体与配置

| 配置 | 选项 | 说明 |
| --- | --- | --- |
| Variant（按尺寸） | FAB、Medium FAB、Large FAB | Medium 为 Expressive 新增，**最推荐**；Large 适合需要醒目主操作的大屏；普通 FAB 适合紧凑窗口 |
| 不再推荐 | Small FAB、Surface color FAB | 仍可用但官方不建议；小尺寸改用更大 FAB |
| Color | Primary container（默认）、Secondary container、Tertiary container、Primary、Secondary、Tertiary | 每种用配对的 on-color 作 icon；Expressive 新增非容器 primary/secondary/tertiary，并把旧 tonal 样式按实际角色更名 |

M3 Expressive（2025-05）加入 medium FAB，小 FAB 改为不再推荐，并扩展六种色彩配置；FAB 和 large FAB 尺寸保持不变，**变体按尺寸划分，不按颜色划分**。与 M2 的纯圆、必有投影不同，M3 FAB 更方、支持 dynamic color，并增加 large 尺寸。

## 解剖与规格

- 只有 **Container + Icon**。容器通常为圆角方形，不能被其他元素（如 badge）遮挡；容器色必须与所在 surface 有足够对比。图标应简单、清楚，优先 filled icon，不使用 outlined icon。
- 本页明确的状态数值：Hovered state layer **8%**，Focused **10%**，Pressed **10%**；Hovered 时 elevation 为 **4**。原文尺寸/内边距以图给出，正文未列常规、medium、large FAB 的具体 dp 高度或图标尺寸；交互式 token 表见 `raw/source/dsdb`。
- 非默认颜色映射时，state layer 颜色应与 icon 颜色一致；例如 `primary` 样式的状态层用 `md.sys.color.primary`。
- 图标与容器对比度至少 **3:1**。颜色配置成对使用，如 `primary` + `on-primary`，以保证可读性与功能一致。

## 状态与行为

- 原文状态图为 **Enabled、Hovered、Focused、Pressed**；没有可用的 disabled 规范，且可访问性明确要求：**不要禁用 FAB**。动作不可用时，FAB 应直接不出现。
- **出现**：FAB 从中心点扩展进场，图标可同时动画。滚动时 FAB 固定不动；页面布局变化或跨 tab 切换时先消失、新内容到位后再出现，且只有与新页面相关时才重现，尽量回到原位置。不要把 FAB 绑在正文滚动动画上。
- **扩展**：可用 container transform 扩展成任意形状的 surface（含整屏）；选中时也可转为 FAB menu，并随页面尺寸从 FAB 变为 extended FAB。
- **滚动**：普通 FAB 保持位置；extended FAB 可收成 FAB，在触底或向上滚动时重新展开。
- **Web hover**：悬停显示说明动作的 tooltip（文字与图标一致）；鼠标反馈不能只把图标名当作提示。
- **自适应**：compact/medium 优先放右下角，易触达且少遮挡；expanded 可放左上区域或 navigation rail。移动布局宜用 medium FAB，平板/大屏可用 large FAB；单屏仍只保留一个。

## 使用规则（Do / Don’t）

- **Do**：选清晰的心智动作（add、edit、compose、share）；根据断点和层级选尺寸：紧凑窗口用 FAB，常规优先 medium，大屏或主操作需突出时用 large。
- **Do**：需要悬浮在 nav bar 之上时保持足够边距；允许用 dynamic color，但必须验证容器与背景的分离度。
- **Don’t**：不要用次要、破坏性、含糊或仅适合 toolbar 的动作；不要同时显示多个 FAB；不要把 FAB 放在卡片等局部容器里。
- **Don’t**：不要为 FAB 添加通知点或重复页面已有动作；不要把 FAB 与正文一起横向移动，也不要在切页时让旧 FAB 跟随内容滑走。
- **Don’t**：不要用低对比颜色；不要通过灰化来表达不可用，直接隐藏即可。

## 可访问性

- 图标与容器对比度至少 **3:1**；容器与背景也需足够对比，避免只凭阴影辨认。
- 在整体焦点顺序中优先让用户到达 FAB：移动端可依次经过 app bar、navigation bar，再越过正文到达 FAB；桌面可把 FAB 放 expanded navigation rail 的左上区域，但必须用键盘用户测试各窗口位置。
- Web hover 或获得焦点时提供 tooltip，内容为动作说明（如 **Compose a new message**），不是图标名称；标签描述动作而非形状。
- `Tab` 聚焦 FAB；`Space` 或 `Enter` 执行默认动作。Web 上不要让 FAB 完全盖住任何可操作元素的 focus indicator；部分遮挡但焦点环仍清楚可见才可以。

## Web 实现提示

- 原文实现状态：官方 Material Web 的普通实现 **Available**，**Web: Expressive Unavailable**；Android/Compose/Flutter 已有 Expressive 实现。官方 Material Web 库处于维护模式，Expressive 的 medium/size/color 更新与形变动效尚未在官方 Web 实现，需要时按本 Skill 的 tokens 自建。
- 以下为工程建议，非原文 API：使用原生 `<button type="button" aria-label="Compose a new message">`，图标 SVG 设 `aria-hidden="true"`；不要用空文本的可聚焦 `div`。
- 若自建 tooltip，按钮与说明用 `aria-describedby` 关联，并在 hover 与 `:focus-visible` 都出现；不要用 `title` 作为唯一可访问标签。
- `position: fixed` 的容器不参与文档流，但 DOM 顺序仍应让键盘先到达首要动作；用 `:hover`/`:focus-visible`/`:active` 叠加 8%/10% 状态层，容器配色沿 token 对，不自行发明高度数值。
