---
title: 导航抽屉（Navigation drawer）
source: ../../raw/official-en/components/navigation-drawer.md
---
# 导航抽屉（Navigation drawer）
> 原文：[官方英文快照 · Navigation drawer](../../raw/official-en/components/navigation-drawer.md) ｜ 需逐字核对请查原文；本页是中文工程参考。

## 定位与选型

- **M3 Expressive 起 navigation drawer 不再推荐**：优先用 **expanded navigation rail**，它覆盖 drawer 的大部分功能，并更好适配不同断点/窗口尺寸。以下是 baseline drawer 的兼容与迁移参考。
- Drawer 是位于侧边 sheet 内、本质为 list 的导航表面，提供目的地及应用功能入口，如切换账户；可常驻或由 menu icon 开合，**始终有一个 active destination**。
- Legacy 适用场景：**5 个及以上顶层目的地**、**2 层及以上导航层级**、不相关目的地间快速跳转、以及大屏上替代 rail/bar。
- 旧版断点：**standard drawer** 用于 expanded、large、extra-large；**modal drawer** 主要用于 compact、medium，也可用于任何断点。新项目请直接评估 expanded rail 替代。
- 不要与 bar 等其他 primary navigation 同时用；旧指南要求按需求与断点只选一个。与 rail 共用 modal drawer 时，drawer 可重复 rail 中的目的地，但必须提供足够的层级视觉区分。
- Compact：用 modal drawer 或换成 bar；**Web 视口小于 320 CSS px** 时应换 bar 以保证可访问性。Large/XL Web 旧建议为 standard drawer，或 rail 转 modal drawer。

## 变体与配置

| 变体 | 展示/开合 | 布局与遮罩 |
| --- | --- | --- |
| Standard | 可永久可见（适合频繁切换），也可由可见 menu icon 开合（适合聚焦内容）；permanent 不可被用户关闭 | 与 body 并列；适合 expanded、large、extra-large；dismissible 用 menu icon 切换 |
| Modal | 始终由 drawer 外的动作打开，如 rail/menu 的导航图标 | 有 scrim 阻止与其余 app 内容交互；不改变页面布局 grid；主要 compact/medium，空间足够时可与 standard 互换 |

- 打开位置：从屏幕 **start edge** 展开；LTR 在左、RTL 在右。M3 相对 M2 增加结束侧圆角、新颜色映射/动态色、选中态的新颜色与形状，并明确区分 standard/modal。
- Expressive 没有新增 drawer 变体；它本身被标记 no longer recommended。迁移时使用 rail 的 collapsed/expanded（含 standard/modal）而非继续新建 drawer。
- 颜色按 token：`Surface container low`、`On surface variant`、`Secondary container`、`On secondary container` 等，divider 另按 divider specs。不要写死 M2 方角样式。
- Modal 的 scrim 在 sheet 后方，可点按关闭；standard 无 scrim。Drawer item 是 actionable list item：**label text 必需、icon 可选**，可带 badge；长列表可加 header/subhead section label、divider。

## 解剖与规格

| 属性 | Standard drawer | Modal drawer |
| --- | --- | --- |
| Container height | 100% | 100% |
| Container width | 360dp | 360dp |
| Container shape | `0, 16, 16, 0dp` corner radii | 表中未列；M3 总则称 ending edge 圆角 |
| Icon size | 24dp | 24dp |
| Active indicator | 高 56dp、宽 336dp、shape 28dp | 高 56dp、宽 336dp、shape 28dp |
| Label alignment | Start-aligned | Start-aligned |
| Padding | 左/右 28dp；indicator padding 12dp；元素间 0dp | 左/右 28dp；indicator padding 12dp；元素间 0dp |

- Shape 一行按原表记为 `0,16,16,0dp corner radii`；modal 表没有单独 shape 行，不能把 standard 数值硬套给 modal。
- 可选 divider 用**全宽**线分隔目的地组，不用来隔开每一个单项。可选 section label 用短标题分组。
- 图标若采用，始终放文字前、只用可识别约定图标；**所有目的地都配图标，或全部不配**，不要部分有部分无。
- Label 清楚简洁到不被 sheet 裁切；超出容器宽度时可 truncate，但不要换行，也不要为塞进一行缩小字号。

## 状态与行为

- 状态呈现：enabled、hovered、focused、pressed。Active indicator 是背景形状，指出当前正在显示的目的地；选中图标改为 filled、颜色改变并叠加 indicator，未选保持 outlined。
- 触摸选中：indicator 就位、ripple 穿过、图标 outlined→filled、变色（light 更暗，dark 更亮以增对比）；hover 出现 hover indicator。始终只有一个 active item。
- 纵向滚动：drawer 独立于 body 滚动；目的地多于高度时可只在 drawer 内滚，body 保持不动。
- **Dismissible standard**：由 app bar 等处可见 menu icon 打开/关闭，再次点 menu icon 关闭。**Permanently visible standard** 则不可被用户关闭或 dismiss，适合桌面快速跳转。
- **Modal**：由外部 menu icon 打开；可通过选中 drawer item、点击 scrim、或朝 drawer 附着的屏幕边缘滑动关闭。例：左对齐 drawer 用从右向左滑动关闭。
- Appearing 使用 enter/exit transition pattern；从 portrait 换到 landscape 等布局变化应平滑过渡到合适导航组件。

## 使用规则（Do / Don’t）

- **Do**：把最常用目的地放上方，相关目的地成组；先考虑 expanded rail，只有维护旧布局/旧版本才保留 drawer。
- **Do**：modal 用 scrim 隔离并支持点 scrim、选中项、朝附着边缘滑动关闭；standard dismissible 提供明确 menu icon。
- **Do**：全有或全无图标；label 清楚、图标遵循既有约定；只用 section label 做短分组。
- **Don’t**：不要在同一屏与 bar 等第二个主导航搭用；不要用两个导航组件互相争夺全局入口。
- **Don’t**：不要用 divider 分隔单个目的地，避免每个 item 都插线；group 才需要。
- **Don’t**：不要 wrap label、不要缩小字号硬塞一行；截断可接受但优先写短。不要让 modal 常驻挡住 body 或永久遮挡导航。
- **Don’t**：不要把 rail 与 modal drawer 的重复目的地当成可以不给层级区分的理由。

## 可访问性

- 辅助技术需能移动、选择目的地，并按输入类型收到反馈；初始焦点直接落在**第一个 navigation item**（drawer 的第一个交互元素）。
- 键盘：`Tab` 聚焦第一个目的地；方向键在 drawer 内目的地间移动；`Space`/`Enter` 选中当前项，若适用，焦点移到新打开的分区。
- 选中视觉不能只靠颜色：用 filled icon + active indicator，同时图标明暗随主题调整；不要选中和未选都保持同一种 outlined icon。
- Modal 的 scrim 是可被选择关闭的遮罩；关闭后焦点管理要可预测，别让键盘用户回到不可见元素。打开后焦点进入 drawer，不能跑到背景内容。
- 无障碍名称通常与 destination name 相同；文字正确关联时，读屏会先读可见文本再读 role。可见 **Recents** 可补充为 **Recent images**。
- 原文截图示例将 drawer item 的 role 标为 **tab**；Android Views（MDC-Android）不能设定更具描述性的名称且 role 不播报。原文未列 drawer item 固定最小 dp，勿把其他组件的 48dp 当本页规格。

## Web 实现提示

- **原文状态**：Web 列为 **Unavailable**；没有官方 Web drawer/Expressive API。官方 Material Web 库处于**维护模式**，且 **Expressive 尚未在官方 Web 实现**；优先按本 Skill 的 tokens 自建 **expanded navigation rail**，仅为兼容旧稿才自建 drawer。
- 语义建议（非原文 API）：standard 用 `<nav aria-label="主导航">` + 列表链接/按钮，当前项 `aria-current="page"`；触发器用 `<button aria-expanded aria-controls>`。
- Modal 建议用 `<dialog>` 或等价层管理 `aria-modal`、背景 inert、初始焦点与关闭后焦点归还；`Escape`、点 scrim、点目的地均可关闭。左/右附着与 RTL 用逻辑属性实现。
- Drawer 内部 `overflow-y: auto` 独立滚动，scrollbar 焦点与背景滚动锁分离；小于 320 CSS px 视口切换 bar（原文明示的 Web 规则）。
- 旧稿视觉按 token 保持 360dp 宽、56dp indicator 高、28dp indicator shape 与 28dp 左右 padding 等；用真实可聚焦元素，不靠 hover/颜色独占状态。
