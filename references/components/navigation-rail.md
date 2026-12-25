---
title: 导航栏轨（Navigation rail）
source: ../../raw/official-en/components/navigation-rail.md
---
# 导航栏轨（Navigation rail）
> 原文：[官方英文快照 · Navigation rail](../../raw/official-en/components/navigation-rail.md) ｜ 需逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- Navigation rail 是在窗口 **leading edge 竖向排列**的导航：导航项、可选 menu 与可选 FAB。用于 **medium、expanded、large、extra-large**，含 **3–7 个目的地 + 可选 FAB**，在各屏幕放在同一位置。
- Rail 应位于所有 pane 之外、紧贴窗口 leading edge；LTR 在左、RTL 在右。始终竖向，不做横向 rail；横向导航改用 navigation bar。
- **Compact**：空间不足，不用标准 rail；用 navigation bar。**Medium**：优先考虑 rail，尤其重视持续竖向导航；若目的地少，可考虑 bar；按横向/纵向空间权衡。**Expanded 及以上**：用 rail，不用 bar；按可用横向空间与目的地数选 standard 或 modal。
- 超过 **5 个目的地**时考虑 modal expanded rail；rail 和 bar 不能同时使用。Rail 可与 tabs 叠出额外可见层级，但 rails 仍是唯一的主导航组件。
- M3 Expressive 中，**expanded navigation rail 取代 navigation drawer**；navigation drawer 已不再推荐。Rail 的 expanded 可展示 collapsed 看不到的次级目的地，与 tabs 的“同页内容”职责不同。

## 变体与配置

| 维度 | 配置 | 行为/适用 |
| --- | --- | --- |
| M3 Expressive（2025-05） | **Collapsed** | 取代 baseline rail；沿 leading edge，始终可见，不应隐藏 |
| M3 Expressive | **Expanded** | 取代 navigation drawer；新设计优先 expanded，可显示次级目的地 |
| Expanded modality | **Standard / non-modal（默认）** | 放在 body 旁；适合空间充裕的大窗 |
| Expanded modality | **Modal** | 覆盖 body，须由 menu icon 打开；适合密集、空间有限或目的地多的产品 |
| Expanded behavior | Transition to collapsed / Hide when collapsed | 后者为 Expressive 新增；沉浸场景可整条隐藏，仅由 menu icon 唤出 |

- Baseline rail 不再推荐，由 collapsed rail 取代。Collapsed 与 expanded 视觉一致，通过 menu button 相互转换；展开后 menu icon 应变成“可收起”的表示。
- 颜色：支持动态色与 token。纵向项 active label 由 `On surface variant` 改为 `Secondary`；token 还涉及 `Surface container`、`Secondary container`、`On secondary container`、`On surface variant` 与 error 角色。
- Container 的 fill 可关闭，让 rail 直接落在 surface 上；此时**所有 items 至少 3:1 对比度**。可选 vertical divider 放在 rail 靠内容区的一边，或让 rail 升到 level 1，以区分横向滚动内容。
- 可选 **FAB 或 extended FAB** 放顶部；嵌入 rail 后 FAB resting elevation 为 **level 0**。展开时 FAB 可过渡为 extended FAB。可选 menu 放顶部；可放 logo，但不要像按钮或拿 logo 当展开按钮。
- Badge：collapsed 时放 icon 右上角；expanded 时放 label text 旁；可用 small badge、large badge 与 large badge label。

## 解剖与规格

- 解剖：container、可选 menu、可选 FAB/extended FAB、icon、active indicator、label text、可选 large badge、可选 large badge label、可选 small badge。
- **原文正文未单列 rail 固定宽高、圆角、间距或最小触摸数值**；expanded/collapsed 的 padding、尺寸与形状见交互式 token 表，不要用其他组件的 80dp 等数值替代。
- 明确的结构约束：rails 竖向；目的地 **3–7 个**；menu 与 FAB 始终 top-aligned；目的地组可 top 或 center 对齐，平板上建议 center 方便触及。
- 状态：enabled、hovered、focused、pressed。**item 的 target area 始终横跨 rail 全宽**，即使内部 item container 或 active indicator 紧贴内容。
- Expanded rail 的 indicator 视觉上 hugs label/icon；可改为填满 container 以近似旧 drawer，但 target 仍保持全宽。Rail 本身需全宽/侧边布局逻辑，不能只放大 indicator 缩小热区。
- 容器填充关闭时所有项至少 **3:1**；横向滚动时可加 divider 或 elevation，保证内容在 rail 下滚动的区分。其余 token 明示尺寸以表格为准。

## 状态与行为

- 选中：点击目的地使用 **top level transition**；图标由 outlined→filled 并变色，active indicator 出现在图标后并从中心扩展。只有当前页显示 indicator，不可多项同时 active。
- Hover 给可交互提示；触摸有 ripple。选中图标/文字颜色变化，文本也应保持清晰对比，不只用颜色传递状态。
- **纵向滚动**：目的地始终可见并 fixed，只有 body 内容滚。**横向滚动**：rail 可固定，也可滚出屏幕；若固定，需 divider 或 elevation 区分滚动层。
- **Back（Android）**：预测式返回（predictive back）可在左右滑动返回时预览前一屏；**只适用于 modal expanded rail**，不套到 collapsed/standard。
- 展开/收起：菜单图标切换二者；标准展开时页面内容自动重排，rail 内容填满空间，FAB 可变 extended；modal 从 menu 打开并覆盖 body。
- **Predictive back** 与模态展开是平台交互；其他平台用显式 menu button 和可见焦点收展。Collapsed 不隐藏；expanded 可一直展开，也可在沉浸式体验中完全隐藏，只保留可访问的 menu icon。

## 使用规则（Do / Don’t）

- **Do**：始终放 leading edge、垂直；跨屏固定位置；保留同一图标语义，选中 filled、未选 outlined；无 filled 版时选中用 semibold。
- **Do**：collapsed 用于空间紧但需持续可见导航；standard expanded 用于大窗且有次级目的地；modal expanded 用于信息密集、空间有限或项多。
- **Do**：把 FAB 放顶部；logo 可放顶部，但不能被误认为动作。只有必要才用 divider。
- **Don’t**：不要横向使用 rail；不要放 body 内或 pane 之间；不要把 collapsed rail 隐藏起来。
- **Don’t**：不要同时显示 rail 与 bar；compact 不硬放标准 rail；expanded 及以上不用 bar。
- **Don’t**：不要让 menu/FAB 沉到底部；不要在 rail 用超过两种目的地颜色或低对比颜色；不要把 FAB 放导航项下面。
- **Don’t**：标签保持短而明确，避免换行与截断；必要时只能在词间断行或连字符拆分，**不要缩字号或显示省略号**。Badge 放错角/位置会破坏 icon 与 label 关系。

## 可访问性

- 辅助技术应能在目的地间导航、选中特定项，并获得输入类型对应的反馈。触摸有 ripple、图标 outlined→filled、图标与文字变色；hover 有提示。
- **初始焦点**落在第一个交互项，可能是 menu、FAB 或首个目的地。若从 FAB/menu 开始，`Tab` 进入导航项；`Tab` 或方向键在交互元素之间移动，`Space`/`Enter` 选择。
- Expanded rail 的 target 覆盖整行宽度；不要因 indicator 只包住图标/文字而缩小点击区。原文未给通用最小 dp，按完整全宽热区实现。
- 约两色目的地配色即可；不要用多色或低对比。Active 用 filled，无 filled 用 semibold；不要选中/未选都用同一 outlined 形式。
- 无障碍名称通常等于相邻可见 label；含混时补充语境，如可见 **Recent** 可读作 **Recent images**。Android Views（MDC-Android）不支持更具描述性的 label，且 role 不播报。
- **文字缩放**：放大字号时 rail items 纵向增高并保留默认 padding，允许 label 换行；到 **2×** 时完整 label 必须在屏内可见，超过 2× 才可截断。默认单行内不要用省略号或缩字。

## Web 实现提示

- **原文状态**：Web 与 Web Expressive **均列为 Unavailable**；Expressive 仅 Android Views、Compose 等平台提供。官方 Material Web 库处于**维护模式**，且 **Expressive 尚未在官方 Web 实现**；collapsed/expanded/modal rail 都需按本 Skill 的 tokens 自建。
- 语义建议（非原文 API）：用 `<nav aria-label="主导航">` 包纵向链接/按钮，当前项用 `aria-current="page"`；展开按钮用真实 `<button aria-expanded aria-controls>`，收起后改成对应 label/icon。
- Modal expanded 可用 `<dialog>` 或等价焦点管理，使背景 inert、`Escape` 关闭并把焦点还给触发 menu；这只是 Web 落地建议。标准 expanded 则处于正常 DOM/焦点顺序。
- CSS 保证 item target 跨满 rail 宽，active indicator 可视觉收紧；实装 3:1 对比、filled/outlined 区分、2× 字号下自动增高和换行。横向内容滚动只有在固定 rail 时才加分隔/阴影。
- 断点策略用 CSS/布局切换 bar↔rail，别在同一视口同时渲染两套主导航；用 `prefers-reduced-motion` 等 Web 偏好降级切换动画，属于实现建议。
