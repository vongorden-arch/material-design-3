---
title: 底部面板
source: ../../raw/official-en/components/bottom-sheets.md
---
# 底部面板

> 原文：[bottom-sheets.md](../../raw/official-en/components/bottom-sheets.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 底部面板从屏幕底部升起，展示**补充性内容与操作**；内容应是次要的，不能是产品主内容。用于 compact 与 medium 断点。
- **Standard**：与主界面共存，可同时查看和操作两个区域，尤其适合主界面频繁滚动或平移时；展示与主内容互补的内容，例如音乐应用中的播放控制器。
- **Modal**：像对话框一样出现在应用内容之前，出现时禁用其余功能，直到确认、关闭或完成必需操作。是移动端 inline menu 或简单 dialog 的替代，尤其适合**较长的操作列表**或需要**较长描述与图标**的条目；仅用于移动应用。
- 桌面等 expanded 断点可改用 **side sheet** 展示同类内容；复杂任务与流程可考虑非暂时的 floating sheet。

## 变体与配置

- 两变体：Standard、Modal。除“是否有 scrim”外规格完全相同；Modal 有 scrim，Standard 没有。
- 相对 M2：新颜色映射并兼容动态色；**顶部 28dp 圆角**；新增 **640dp 最大宽度**；可选 drag handle，带可访问的 **48dp 命中区域**。
- 颜色角色：Scrim（仅 modal）、On surface variant、Surface container low；原文注明在 Android 上 scrim 的颜色与不透明度由系统 UI 自动处理。
- 原文未列出 M3 Expressive 专项更新（本页基于 2026-12-03 更新版）。

## 解剖与规格

- **Container 是唯一必需元素**，尺寸由内容占用的空间决定；可选：Drag handle、Scrim（仅 modal）、list items（可含标签、图标、文本按钮）、dividers（inset 用于分隔相关内容）、媒体（thumbnail、image、video）。
- 原文明确数值：

| 属性 | 值 |
| --- | --- |
| Drag handle 水平对齐 | 居中 |
| Drag handle 上/下内边距 | 16dp |
| 顶部外边距（默认） | 72dp |
| 顶部外边距（窗口宽度 > 640dp） | 56dp |
| Start/end 外边距（窗口宽度 > 640dp） | 56dp |
| 宽度 | 全宽，最大 640dp |
| 高度 | 可变（Variable） |

- 正文表述：面板撑满窗口宽度直到 640dp；窗口宽度超过 640dp 时改为顶部 56dp、两侧 56dp 边距。顶部 72dp 为表中默认值，按原文并列保留。

## 状态与行为

- **Standard**：可处于 full-screen height；此时在 app bar 内提供 collapse 图标，点击回到初始位置。可承载延伸到屏幕下方的补充内容（如地图上的位置信息）。
- **Modal 可见性**：初始垂直位置**不超过屏幕高度的 50%**，保证顶部操作可见；内容超过 50% 时可上拉到全屏并在内部滚动查看其余条目。全屏的 modal 底部面板要显示关闭 affordance。
- **关闭 Modal**：点击面板内菜单项/操作、点击 scrim、向下滑动面板、使用其 app bar 内的关闭 affordance（如有）。通过按钮或 overflow 图标等操作触发出现。
- **展开/收起**：面板可完全升起并在 collapsed 与 expanded 之间切换，由系统设定或用户切换，以获得可预期的占位。
- **自定义高度**：drag handle 可拖动，也可被“选中”来改变高度；应能不拖动即循环预设高度并完全关闭。选中 drag handle 应切换到下一预设高度或关闭；选中 scrim 始终关闭。若有多个预设高度却无法使用 drag handle，**必须**提供单指针替代来改变高度。
- **滚动**：原文 Scrolling 段说明底部面板可独立于屏幕其余内容滚动（配图说明：内容超出初始可视区域时应可滚动；该段同时写有 horizontally scrolled）。
- **Predictive back（Android）**：可在面板上左右滑动；面板从左右边缘脱离以示即将关闭，并预览上一屏。

## 使用规则（Do / Don’t）

- 只放补充或次要内容，不要用面板承载产品主内容或要求复杂流程的任务。
- Standard 用于与主界面并存的辅助体验；需要用户专注选择、必须处理后才可继续时用 Modal。
- 大屏（medium/expanded）依赖默认 max-width 防止别扭的布局与间距；虽可覆盖，但复杂任务优先 floating sheet 或 side sheet。
- 内容超出初始可视区时要可滚动；面板内可用 divider 分隔相关内容。

## 可访问性

- 用户必须能**不依赖触摸手势**调整面板大小；可拖动完成的任意动作都要有单指针替代。
- **命中区**：当支持用户调整大小且存在 drag handle 时，面板**顶部 48dp** 区域为可交互区。
- **焦点**：可选 drag handle 可进入 tab 顺序，并用键盘或 switch 等非触摸输入操作，且有可见焦点。
- **键盘**：`Tab` → 焦点落到 drag handle；`Space` / `Enter` → 在可用高度之间切换（或关闭）。
- **标注**：只给 drag handle 加标签；drag handle 的无障碍角色为 **button**。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Unavailable**；官方 Material Web 库整体处于维护模式，且 M3 Expressive 尚未在官方 Web 实现。需按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：Modal 用原生 `<dialog>`（`showModal()`）获得焦点圈闭、Esc、背景 inert；Standard 用非模态的 `<aside>` 或底部固定区域，不劫持背景。面板根节点给 `role="dialog"`（modal 时 `aria-modal="true"`）与 `aria-labelledby`。
- Drag handle 用真实 `<button>` 并带描述性名称（如“调整分享面板高度”）；样式上做成顶部居中的 pill，但可点击区域至少覆盖顶部 48dp 区域。点击按顺序切换预设高度，最后可关闭；同时用 pointer events 支持拖动并在松手时吸附到预设高度。
- Modal 关闭：点击遮罩用事件目标判断，不要监听整个 document；Esc 与返回键关闭。关闭后焦点回到触发按钮；打开时把焦点移到面板标题或第一个操作。
- 内容区 `overflow: auto; overscroll-behavior: contain`；移动端用 `dvh` 处理地址栏变化。`prefers-reduced-motion` 下取消升起/吸附动画。Android 预测式返回是原生能力，Web 只做常规关闭，不要声称等效。
