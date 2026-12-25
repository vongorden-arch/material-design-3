---
title: 侧边面板
source: ../../raw/official-en/components/side-sheets.md
---
# 侧边面板

> 原文：[side-sheets.md](../../raw/official-en/components/side-sheets.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 侧边面板从屏幕侧边出现，提供**可选的、非阻断主内容**的内容与操作；通常贴屏幕边缘、占满屏幕高度。
- **Standard**：主要用于 medium 到 expanded 断点（平板、桌面），为主内容提供稳定的上下文操作与信息区域；显示期间用户仍可与主内容交互。典型用途：影响主内容的操作列表（如筛选器）、补充内容与功能。
- **Modal**：在 compact 断点（手机）因屏幕有限而优先使用；内容与 standard 类似，但必须关闭后才能与底层内容交互，带 scrim。
- Standard 展开时主体区域会收缩以让出宽度，同时在主体 trailing 边缘保留边距；Modal 在小屏可于大屏过渡为 Standard。
- 原文未列出 M3 Expressive 专项更新。

## 变体与配置

- 两变体：Standard、Modal。
- 相对 M2：支持 RTL（左侧面板）；新颜色映射并兼容动态色；**Modal 侧边面板为 16dp 圆角**。
- 颜色角色（按原文图注列举）：
  - Standard：`Outline variant`、`On surface variant`、`Surface`、`On surface variant`。
  - Modal：`On surface variant`、`On surface variant`、`Surface container low`、`On surface variant`；并带 scrim。
- 面板沿屏幕边缘放置，通常放**右侧**，避免干扰左边缘的导航组件；可略微内缩 **16dp**（detached 时）。
- RTL：面板出现在窗口**左边缘**，所有图标与按钮方向反转。

## 解剖与规格

- **Standard**：Container（唯一必需）、Headline、Close icon button、Divider（可选）；Close 在解剖图中列作可选组件，但可访问性要求它**始终存在**（见下）。
- **Modal**：Container（唯一必需）、Back icon button（可选）、Headline、Close icon button、Divider（可选）、Action buttons（可选）、Scrim。
- 可选内容：动作列表（如 Save、Edit、Download）、表单控件、表格化补充内容等；用 elevation、fill、tone 强调特定操作；divider 用于隔开操作按钮与内容，或用户生成内容与系统生成内容。

| 属性 | Standard | Modal |
| --- | --- | --- |
| Start/end 内边距 | 24dp | 24dp；顶部元素带 icon 时 start padding 为 16dp |
| 顶部元素之间间距 | 12dp | 12dp |
| 底部操作区高度 | 72dp | 72dp |
| 底部操作区上/下内边距 | 16dp / 24dp | 16dp / 24dp |
| 底部操作区水平对齐 | 左对齐 | 左对齐 |
| 最大宽度 | 400dp | 400dp |
| 边框/外边距（detached 时） | 16dp | 16dp |

- 面板宽度固定（有默认宽度，可随布局需要调整），高度通常跨满屏幕；具体尺寸取决于应用如何划分布局区域。圆角、阴影等其余 token 见原文交互式 token 表。

## 状态与行为

- **滚动**：面板可**独立纵向滚动**，与页面滚动互不影响——面板滚动位置与内容持久保留；**不能横向滚动**，也不要让布局暗示可横向滚动。窄宽度不足以完整展示横向条目。
- **Predictive back（Android）**：可在面板上左右滑动；面板从屏幕**上、下边缘脱离**以示即将关闭，预览上一屏；面板及其内容始终沿手势方向缩放。
- 关闭方式：以关闭图标按钮为主，原文要求侧边面板始终提供关闭 affordance；Modal 带 scrim 且必须被关闭后才能操作底层内容（本篇原文未逐条列出模态关闭手势）。Standard 不遮拦主内容，不要求用户先关闭。

## 使用规则（Do / Don’t）

- 侧边面板是补充表面，不要用承载核心主流程；复杂或长期存在的任务考虑其他表面。
- **关闭 affordance 始终存在**：原文 Accessibility 明确 “Material requires that a close affordance, such as a close icon button, is always present within a side sheet.” 这提高了可访问性并使获得焦点的面板易于关闭。
- 不要从屏幕边缘内缩太远：超过推荐边距会让面板位置与滚动行为不清晰，并遮挡主内容。
- 避免横向滚动的布局；不得暗示可横向滚动。
- Modal 适合 compact，Standard 适合 medium/expanded；两者可随断点互相转换。
- 顶部可放返回图标进入面板内另一区域；底部可放操作按钮，并用 divider 明确分区。

## 可访问性

- 用户必须能用辅助技术**关闭**侧边面板；关闭图标按钮（icon button）是必需项且应高度推荐，不能省。
- **焦点**：面板内操作可通过键盘或 switch 控制按 tab 顺序聚焦，并显示可见焦点（原文图示列出 Headline、Close、Save、Cancel 等焦点位）。
- **键盘**：`Tab` → 焦点落到（未禁用的）icon button；`Space` / `Enter` → 激活该（未禁用的）icon button。禁用的按钮不进入焦点。
- **标注**：侧边面板的无障碍角色为 **Dialog**。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Unavailable**，Jetpack Compose 与 Flutter 亦为 Unavailable（Android Views 可用）；官方 Material Web 库整体处于维护模式且未实现 M3 Expressive，需按本 Skill 的 tokens 自建。
- 以下为与原文区分的工程建议：Modal 用原生 `<dialog>`（`showModal()`）获得焦点管理与背景 inert，根节点 `role="dialog"`、`aria-modal="true"`、`aria-labelledby` 指向 headline；Standard 用 `<aside aria-label="筛选">`，不锁背景焦点。
- 开头放真实关闭 `<button aria-label="关闭">`，Modal 点击遮罩关闭后焦点归还触发元素；工程上同时支持 Esc（原生 dialog 已提供）。侧滑关闭需配按钮替代，不可作为唯一方式。
- 布局：面板固定贴 inline-end 边缘；`max-width` 按本 Skill token（原文最大 400dp）；内容区 `overflow-y: auto; overscroll-behavior: contain`，阻止横向滚动 `overflow-x: hidden`。Modal 才加遮罩；原文只给出 Modal 的 16dp 圆角，Standard 未给圆角值，靠内容一侧的圆角按设计取向处理。
- RTL 用 CSS 逻辑属性（`inset-inline-end`、`border-start-start-radius` 等）自动镜像到左侧并反转图标方向；不要用固定 `right`。`prefers-reduced-motion` 下取消滑入缩放动画。
