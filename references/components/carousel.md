---
title: 轮播
source: ../../raw/official-en/components/carousel.md
---
# 轮播

> 原文：[carousel.md](../../raw/official-en/components/carousel.md) ｜ 需要逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- 轮播是**可横向滚动的一组视觉条目**（图片、视频），可带简短的标签文字；适合探索大量同类视觉内容、图片流、影片/节目推荐、沉浸式图文。
- 条目文字可选且应简短；需要大量文字时改用 **uncontained 布局**或直接改用一组 **cards**。
- 原文 Usage 段写“四种布局”，但 Overview/Updates 已列六种（新增 uncontained multi-aspect ratio）——以实现与选型表为准。
- 这是 Material 3 新增组件（M2 没有）。

## 变体与配置

| 布局 | 典型用途 | 滚动方式 |
| --- | --- | --- |
| Multi-browse | 一次浏览多个视觉条目（照片） | 推荐 snap-scrolling |
| Uncontained | 高度自定义、文字较多、图文上下堆叠、传统轮播 | default 或 snap 均可 |
| Uncontained multi-aspect ratio（2025-11 新增） | 条目宽高比各异 | default（同 uncontained） |
| Hero | 突出超大视觉条目（电影、精选应用） | 推荐 snap-scrolling |
| Center-aligned hero | 居中放大的视觉条目 | snap-scrolling |
| Full-screen | 纵向滚动的视频/图片流、沉浸体验 | 必须 snap-scrolling |

- 各布局可 start-aligned 或 center-aligned；居中轮播中最常见的是 center-aligned hero。
- 相对 M2（原文将其列为 M3 特性）：条目随滚动**动态改变形状**；内容相对条目产生 **parallax**；滚动后条目吸附回布局；hero 一次滑过一条，multi-browse 一次可滑过多条。
- 原文未以 “M3 Expressive” 单列专项更新；最新更新为 2025-11 新增 uncontained multi-aspect ratio 布局。
- 颜色角色：Container、Surface。状态：Enabled、Hovered、Focused、Pressed、Disabled。

## 解剖与规格

- 组成：Container（矩形，可拉伸到任意尺寸，可见条目数随布局与断点变化）+ 三种动态宽度条目 **large / medium / small**；large 有可自定义的最大宽度，medium 随容器动态调整，small 为 **40–56dp**。条目无固定宽度，移动中尺寸会变。
- 条目视觉为主；文字随容器与断点自适应，小条目可缩写标签或隐藏标题。

| 布局 | 对齐 | 前/后内边距 | 上/下内边距 | 条目间距 | 条目圆角 |
| --- | --- | --- | --- | --- | --- |
| Multi-browse | 垂直居中 | 16dp / 16dp | 8dp | 8dp | 28dp |
| Uncontained | 垂直居中 | leading 16dp | 8dp | 8dp | 28dp |
| Uncontained multi-aspect | 垂直居中 | leading 16dp | 8dp | 8dp | 28dp |
| Hero | 垂直居中 | 16dp / 16dp | 8dp | 8dp | 28dp |
| Center-aligned hero | 垂直居中 | 16dp / 16dp | 8dp | 8dp | 28dp |
| Full-screen | 居中 | 0dp | 0dp | 16dp | 原文未列 |

- Uncontained multi-aspect ratio 的条目宽度可在 **9:16（最窄）到 16:9（最宽）**之间；仅当条目确实宽度各异时使用。
- Full-screen 只显示**一个** edge-to-edge 的 large 条目；其他 token 值见原文交互式 token 表。

## 状态与行为

- **滚动**：default 不吸附，条目可停在容器任意位置，仅用于 uncontained；snap-scrolling 在松手后把条目对齐回布局网格，用于 multi-browse、hero、full-screen。Full-screen 条目必须吸附到容器边缘，避免停在半途。
- 条目滚动时带 parallax；条目尺寸随位置变化。除 uncontained 外，条目必须**完整可见**；滚动后自动改变尺寸并吸附以维持布局。
- **反馈**：点击条目时形状轻微变化并出现 ripple；hover 态提示可交互，点击（无论 active 还是 inactive）都有 ripple。
- **断点**：容器越大，同屏条目越多且尺寸随之缩放；compact 通常最多舒适展示三个条目（有文字时超过三个须确保内容易辨识）；large 最大宽度变窄可同屏放更多，但 compact 下仅建议用于简单图像。

## 使用规则（Do / Don’t）

- 不要设置过小的条目导致图片不可辨认；确保 large 条目中的图文易读。
- compact 断点下，有文字的轮播最多显示至多三个条目；需展示更多时，图文必须简单易识别。
- 有文字条目在 compact 下**避免超过两行**，除非背景简单（如纯色）；不要用大量文案。
- Multi-browse 不适合文字很多或图像复杂的条目；Hero 用 snap 让用户逐个浏览；Full-screen 适合纵向内容，**只在 compact 与 medium 的竖屏使用，勿用于横屏**。
- 自适应：随容器增大增加可见条目；Full-screen 任意断点只显示一个条目。

## 可访问性

- **纵向滚动页面上的要求**：轮播必须提供不靠横向滚动也能查看全部条目的方式（full-screen 除外）。推荐在下方加 **Show all** 按钮，打开独立纵向页面列出全部条目；该按钮应带 **4dp** padding。
- 若轮播有标题，可在标题旁或同一行放 **箭头 icon button**（原文称 arrow icon button，尺寸 **48dp**）替代 Show all；标题应与 leading edge 对齐，并同样出现在全部条目页上。
- 避免把箭头或其他图标放进轮播容器内或紧贴其两侧，也不要覆盖在轮播边缘遮住条目；必须时把按钮放到上方或下方。尽量不自定义无障碍方案；确需替代时可用邻近导航中的 Show all 或靠近轮播的替代控制按钮。
- **键盘与焦点**：`Tab` 将初始焦点落在第一个条目（避免聚焦容器本身）；`Tab` 或方向键在条目间前后移动；`Space`/`Enter` 激活当前条目；上下方向键离开轮播，前往页面下一个元素（如 Show all 按钮）。
- **标注**：容器为 **container** 角色并带适当标签；每个条目的标签需读出当前焦点是第几项以及总项数。
- **减少动态效果**：开启后移除 parallax，条目进入视口时不再放大，所有条目同样大小；轮播须触及窗口边缘避免裁切；hero 的小条目只部分显示。

## Web 实现提示

- 原文标注 Web（LIT_IMPLEMENTATION）为 **Unavailable**；官方 Material Web 库整体处于维护模式，M3 Expressive 也未在官方 Web 实现。多层 morph 与 parallax 需按本 Skill 的 tokens 自建或降级。
- 以下为与原文区分的工程建议：优先用原生横向滚动容器 + CSS `scroll-snap-type: x mandatory`（uncontained 用 proximity 或关闭）；每个条目一个 `<li>`，外层 `<section aria-roledescription="轮播" aria-label="…">`。条目可点则内层用 `<a>`/`<button>`，不要给容器加 `tabindex`，让 Tab 直接进入第一个条目。
- 原生滚动元素默认可键盘横向滚动；不要拦截 Tab 改成 roving tabindex 除非你完整实现方向键与离开行为（上下键须能离开轮播）。可加 `aria-label="第 1 项，共 10 项"` 或在视觉隐藏文本中提供同样信息。
- `@media (prefers-reduced-motion: reduce)` 下关闭 parallax、尺寸插值与平滑滚动，条目等宽并铺到视口边缘；自动播放类效果原文未定义，如自加须提供暂停。
- 滑动高度依赖视觉的条目必须保留 Show all 入口；它应出现在条目页的标题之后，保证页面可线性阅读。
